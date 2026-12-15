package com.tripmonogatari.testsuite.session;

import com.tripmonogatari.testsuite.logging.SessionReportWriter;
import com.tripmonogatari.testsuite.model.ScenarioDefinition.ReportOptions;
import com.tripmonogatari.testsuite.model.TestEnums.CleanupStatus;
import com.tripmonogatari.testsuite.model.TestEnums.SafetyMode;
import com.tripmonogatari.testsuite.model.TestEnums.Severity;
import com.tripmonogatari.testsuite.model.TestEnums.TestStatus;
import com.tripmonogatari.testsuite.model.TestRecords;
import com.tripmonogatari.testsuite.model.TestRecords.CleanupReport;
import com.tripmonogatari.testsuite.model.TestRecords.EnvironmentManifest;
import com.tripmonogatari.testsuite.model.TestRecords.MetricSample;
import com.tripmonogatari.testsuite.registry.DynamicRegistryScanner;
import com.tripmonogatari.testsuite.session.TestSession.EntityAnchor;
import org.bukkit.Bukkit;
import org.bukkit.World;
import org.bukkit.entity.Entity;
import org.bukkit.plugin.Plugin;
import org.bukkit.scheduler.BukkitTask;

import java.io.IOException;
import java.nio.file.Path;
import java.time.Instant;
import java.time.ZoneOffset;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicInteger;

/**
 * Manages Test Session lifecycle, DESTRUCTIVE & EXPORT two-step confirmation tokens,
 * restart-safe session sequence numbering, ownership-only cleanup (with unloaded-chunk awareness),
 * metrics sampling, and AI-readable report export.
 */
public final class SessionManager {

    private static final DateTimeFormatter DAY_FMT = DateTimeFormatter.ofPattern("yyyyMMdd").withZone(ZoneOffset.UTC);

    public record ConfirmationToken(String token, UUID requester, Instant expiresAt) {}

    private final Plugin plugin; // nullable in pure unit tests
    private final SessionReportWriter reportWriter;
    private final DynamicRegistryScanner scanner;
    private final int metricsIntervalSeconds;
    private final boolean includeMetrics;
    private final boolean generateAiBundle;
    private final boolean exportRequiresConfirmation;
    private final int confirmationTtlSeconds;
    private final String resourcePackBuild;
    private final String configRawText;

    private final Object seqLock = new Object();
    private String lastUtcDay = "";
    private final AtomicInteger dailySeq = new AtomicInteger(0);

    private volatile TestSession activeSession;
    private volatile BukkitTask metricsTask;
    private volatile Runnable beforeCloseHook;
    private final Map<UUID, ConfirmationToken> pendingDestructiveTokens = new ConcurrentHashMap<>();
    private final Map<UUID, ConfirmationToken> pendingExportTokens = new ConcurrentHashMap<>();

    public SessionManager(
        Plugin plugin,
        SessionReportWriter reportWriter,
        DynamicRegistryScanner scanner,
        int metricsIntervalSeconds,
        boolean includeMetrics,
        boolean generateAiBundle,
        int confirmationTtlSeconds,
        String resourcePackBuild,
        String configRawText
    ) {
        this(plugin, reportWriter, scanner, metricsIntervalSeconds, includeMetrics, generateAiBundle,
            false, confirmationTtlSeconds, resourcePackBuild, configRawText);
    }

    public SessionManager(
        Plugin plugin,
        SessionReportWriter reportWriter,
        DynamicRegistryScanner scanner,
        int metricsIntervalSeconds,
        boolean includeMetrics,
        boolean generateAiBundle,
        boolean exportRequiresConfirmation,
        int confirmationTtlSeconds,
        String resourcePackBuild,
        String configRawText
    ) {
        this.plugin = plugin;
        this.reportWriter = reportWriter;
        this.scanner = scanner;
        this.metricsIntervalSeconds = Math.max(1, metricsIntervalSeconds);
        this.includeMetrics = includeMetrics;
        this.generateAiBundle = generateAiBundle;
        this.exportRequiresConfirmation = exportRequiresConfirmation;
        this.confirmationTtlSeconds = Math.max(10, confirmationTtlSeconds);
        this.resourcePackBuild = resourcePackBuild;
        this.configRawText = configRawText;
    }

    public void setBeforeCloseHook(Runnable hook) {
        this.beforeCloseHook = hook;
    }

    public boolean isExportRequiresConfirmation() {
        return exportRequiresConfirmation;
    }

    /**
     * Restart-safe & UTC-day-rollover-safe session ID generator: scans existing
     * reports/<YYYY>/<MM>/TMTS-<YYYYMMDD>-NNNN folders so restarts never overwrite prior reports.
     */
    public String nextSessionId(Instant now) {
        Instant ts = now == null ? Instant.now() : now;
        String day = DAY_FMT.format(ts);
        synchronized (seqLock) {
            if (!day.equals(lastUtcDay)) {
                int existingMax = reportWriter != null ? reportWriter.scanMaxSequenceForDay(ts, day) : 0;
                dailySeq.set(existingMax);
                lastUtcDay = day;
            }
            return "TMTS-" + day + "-" + String.format(Locale.ROOT, "%04d", dailySeq.incrementAndGet());
        }
    }

    public Optional<TestSession> getActiveSession() {
        return Optional.ofNullable(activeSession);
    }

    public ConfirmationToken requestDestructiveConfirmation(UUID requester) {
        return issueToken(pendingDestructiveTokens, requester);
    }

    public boolean verifyAndConsumeDestructiveToken(UUID requester, String suppliedToken) {
        return consumeToken(pendingDestructiveTokens, requester, suppliedToken);
    }

    public ConfirmationToken requestExportConfirmation(UUID requester) {
        return issueToken(pendingExportTokens, requester);
    }

    public boolean verifyAndConsumeExportToken(UUID requester, String suppliedToken) {
        return consumeToken(pendingExportTokens, requester, suppliedToken);
    }

    private ConfirmationToken issueToken(Map<UUID, ConfirmationToken> store, UUID requester) {
        if (requester == null) throw new IllegalArgumentException("Requester UUID is required");
        String token = UUID.randomUUID().toString().substring(0, 6).toUpperCase(Locale.ROOT);
        ConfirmationToken ct = new ConfirmationToken(token, requester, Instant.now().plusSeconds(confirmationTtlSeconds));
        store.put(requester, ct);
        return ct;
    }

    private boolean consumeToken(Map<UUID, ConfirmationToken> store, UUID requester, String suppliedToken) {
        if (requester == null || suppliedToken == null || suppliedToken.isBlank()) return false;
        ConfirmationToken ct = store.get(requester);
        if (ct == null) return false;
        if (Instant.now().isAfter(ct.expiresAt())) {
            store.remove(requester);
            return false;
        }
        if (!ct.token().equalsIgnoreCase(suppliedToken.trim())) {
            return false;
        }
        store.remove(requester);
        return true;
    }

    public TestSession createSession(UUID ownerUuid, SafetyMode mode, String worldName) {
        if (ownerUuid == null) {
            throw new IllegalArgumentException("Cannot create test session without owner UUID");
        }
        if (activeSession != null) {
            throw new IllegalStateException("Active session already exists: " + activeSession.getSessionId() + ". Close it first.");
        }
        Instant now = Instant.now();
        String id = nextSessionId(now);
        TestSession session = new TestSession(id, ownerUuid, mode, now);
        session.recordEvent(
            "INFO",
            "SESSION",
            "SESSION_STARTED",
            ownerUuid.toString(),
            worldName,
            "Test session started in mode " + mode.name(),
            Map.of("safety_mode", mode.name())
        );
        this.activeSession = session;
        startMetricsSampler(session);
        return session;
    }

    /**
     * Enforces Guide V1 §3.1: no dangerous or temporary-resource operations without an active session & matching mode.
     */
    public TestSession requireActiveSession(SafetyMode requiredMinimumMode) {
        return requireSessionAccess(null, true, requiredMinimumMode);
    }

    /**
     * Enforces active session, safety mode, and owner/admin authorization.
     */
    public TestSession requireSessionAccess(UUID actorUuid, boolean allowNonOwnerOverride, SafetyMode requiredMinimumMode) {
        TestSession s = this.activeSession;
        if (s == null || s.getSessionId() == null || s.getOwnerUuid() == null) {
            throw new IllegalStateException("No active Test Session. Run /tmtest session create <SAFE|CONTROLLED|DESTRUCTIVE> first.");
        }
        if (!allowNonOwnerOverride && actorUuid != null && !s.getOwnerUuid().equals(actorUuid)) {
            throw new IllegalStateException("Session " + s.getSessionId() + " belongs to another operator; only the owner or an operator with admin override may mutate/close it.");
        }
        if (requiredMinimumMode == SafetyMode.CONTROLLED && !s.getSafetyMode().allowsTemporaryResources()) {
            throw new IllegalStateException("Operation requires CONTROLLED or DESTRUCTIVE session (current: " + s.getSafetyMode() + ").");
        }
        if (requiredMinimumMode == SafetyMode.DESTRUCTIVE && !s.getSafetyMode().isDestructive()) {
            throw new IllegalStateException("Operation requires DESTRUCTIVE session with confirmation (current: " + s.getSafetyMode() + ").");
        }
        return s;
    }

    /**
     * Ownership-only cleanup (Guide V1 §4.8): removes ONLY entities/markers/tasks tracked by this session.
     * Detects unloaded chunks so living entities in unloaded chunks are NEVER falsely reported as CLEAN.
     */
    public CleanupReport cleanupSession(TestSession session, String actorUuid) {
        if (session == null) {
            throw new IllegalArgumentException("Session is null");
        }
        Set<UUID> entityIds = session.snapshotOwnedEntities();
        Set<UUID> markerIds = session.snapshotOwnedMarkers();
        List<BukkitTask> tasks = session.snapshotOwnedTasks();

        int created = entityIds.size();
        int removed = 0;
        int alreadyMissing = 0;
        int remaining = 0;
        int markersRemoved = 0;
        int tasksCancelled = 0;
        List<String> errors = new ArrayList<>();

        for (BukkitTask t : tasks) {
            try {
                if (!t.isCancelled()) {
                    t.cancel();
                }
                tasksCancelled++;
                session.removeOwnedTask(t);
            } catch (Throwable ex) {
                errors.add("Task cancel failed: " + ex.getMessage());
            }
        }

        if (plugin != null) {
            for (UUID eid : entityIds) {
                try {
                    Entity ent = Bukkit.getEntity(eid);
                    if (ent == null) {
                        EntityAnchor anchor = session.getEntityAnchor(eid);
                        if (anchor != null) {
                            World w = Bukkit.getWorld(anchor.worldName());
                            if (w != null && !w.isChunkLoaded(anchor.chunkX(), anchor.chunkZ())) {
                                // Chunk unloaded: do NOT falsely mark alreadyMissing/CLEAN!
                                remaining++;
                                errors.add("Entity " + eid + " resides in unloaded chunk (" + anchor.worldName() + " " + anchor.chunkX() + "," + anchor.chunkZ() + ")");
                                continue;
                            }
                        }
                        alreadyMissing++;
                        session.removeOwnedEntity(eid);
                    } else if (!ent.isValid() || ent.isDead()) {
                        alreadyMissing++;
                        session.removeOwnedEntity(eid);
                    } else {
                        ent.remove();
                        if (!ent.isValid() || ent.isDead()) {
                            removed++;
                            session.removeOwnedEntity(eid);
                        } else {
                            remaining++;
                            errors.add("Entity still valid after remove(): " + eid);
                        }
                    }
                } catch (Throwable ex) {
                    remaining++;
                    errors.add("Entity cleanup error (" + eid + "): " + ex.getMessage());
                }
            }
            for (UUID mid : markerIds) {
                try {
                    Entity m = Bukkit.getEntity(mid);
                    if (m == null || !m.isValid()) {
                        session.removeOwnedMarker(mid);
                    } else {
                        m.remove();
                        if (!m.isValid() || m.isDead()) {
                            markersRemoved++;
                            session.removeOwnedMarker(mid);
                        } else {
                            remaining++;
                            errors.add("Marker still valid after remove(): " + mid);
                        }
                    }
                } catch (Throwable ex) {
                    remaining++;
                    errors.add("Marker cleanup error (" + mid + "): " + ex.getMessage());
                }
            }
        } else {
            alreadyMissing = created;
            for (UUID eid : entityIds) session.removeOwnedEntity(eid);
            for (UUID mid : markerIds) session.removeOwnedMarker(mid);
        }

        CleanupStatus status = CleanupReport.evaluateStatus(remaining, errors);
        boolean stateRestored = status == CleanupStatus.CLEAN && errors.isEmpty();
        CleanupReport report = new CleanupReport(
            TestRecords.SCHEMA_VERSION,
            session.getSessionId(),
            SessionReportWriter.formatIsoUtc(Instant.now()),
            created,
            removed,
            alreadyMissing,
            remaining,
            tasksCancelled,
            markersRemoved,
            stateRestored,
            List.of(),
            errors,
            status
        );
        session.setLastCleanupReport(report);
        session.recordEvent(
            status == CleanupStatus.CLEAN ? "INFO" : "WARN",
            "CLEANUP",
            "SESSION_CLEANUP",
            actorUuid,
            null,
            "Cleanup completed with status " + status.name(),
            Map.of(
                "entities_created", created,
                "entities_removed", removed,
                "entities_already_missing", alreadyMissing,
                "entities_remaining", remaining,
                "tasks_cancelled", tasksCancelled,
                "cleanup_status", status.name()
            )
        );
        return report;
    }

    public Path exportReport(TestSession session, String actorUuid) throws IOException {
        if (session == null) throw new IllegalArgumentException("No session to export");
        EnvironmentManifest env = (plugin != null && scanner != null)
            ? scanner.captureEnvironment(
                plugin.getPluginMeta().getVersion(),
                session.getScenarioId(),
                session.getScenarioVersion(),
                resourcePackBuild,
                configRawText
            )
            : null;
        session.recordEvent(
            "INFO",
            "REPORT",
            "REPORT_EXPORTED",
            actorUuid,
            null,
            "Exported session report locally (auto_upload=false)",
            Map.of("auto_upload", false)
        );
        Instant end = session.getEndedAt() != null ? session.getEndedAt() : Instant.now();
        ReportOptions baseOpts = session.getReportOptions();
        ReportOptions effectiveOpts = new ReportOptions(
            baseOpts.includeEvents(),
            baseOpts.includeAssertions(),
            baseOpts.includeMetrics() && includeMetrics,
            baseOpts.generateAiBundle() && generateAiBundle
        );
        return reportWriter.writeFullReport(
            session.getSessionId(),
            session.getOwnerUuid().toString(),
            session.getScenarioId(),
            session.getScenarioVersion(),
            session.getSafetyMode(),
            session.getStartedAt(),
            end,
            metricsIntervalSeconds,
            env,
            session.snapshotEvents(),
            session.snapshotAssertions(),
            session.snapshotErrors(),
            session.snapshotMetrics(),
            session.getLastCleanupReport(),
            effectiveOpts
        );
    }

    public Path closeActiveSession(String actorUuid) throws IOException {
        TestSession s = this.activeSession;
        if (s == null) {
            throw new IllegalStateException("No active session to close.");
        }
        if (beforeCloseHook != null) {
            try {
                beforeCloseHook.run();
            } catch (Throwable ignored) {}
        }
        stopMetricsSampler();
        try {
            CleanupReport cleanup = cleanupSession(s, actorUuid);
            String verdict = SessionReportWriter.computeHonestVerdict(s.snapshotAssertions(), s.snapshotErrors(), cleanup);
            TestStatus finalStatus = switch (verdict) {
                case "PASS" -> TestStatus.TESTED;
                case "FAILED" -> TestStatus.FAILED;
                case "BLOCKED" -> TestStatus.BLOCKED;
                default -> TestStatus.TESTING;
            };
            s.markClosed(finalStatus);
            s.recordEvent("INFO", "SESSION", "SESSION_CLOSED", actorUuid, null, "Session closed with verdict " + verdict, Map.of("verdict", verdict));
            return exportReport(s, actorUuid);
        } finally {
            // Always clear activeSession even if report I/O throws so no zombie session remains stuck
            this.activeSession = null;
        }
    }

    public void shutdownSafely() {
        stopMetricsSampler();
        TestSession s = this.activeSession;
        if (s != null) {
            try {
                closeActiveSession("SERVER_SHUTDOWN");
            } catch (Exception ex) {
                if (plugin != null) {
                    plugin.getLogger().warning("Failed to flush active TestSuite session on shutdown: " + ex.getMessage());
                }
            }
        }
    }

    public MetricSample captureMetricSample(TestSession session) {
        String ts = SessionReportWriter.formatIsoUtc(Instant.now());
        if (plugin == null) {
            return new MetricSample(ts, session.getSessionId(), "NA", "NA", "NA", "NA", "NA", "NA", "NA", session.snapshotOwnedTasks().size());
        }
        String tps1m = "NA";
        String msptAvg = "NA";
        try {
            double[] tps = Bukkit.getTPS();
            if (tps != null && tps.length > 0) {
                tps1m = String.format(Locale.ROOT, "%.2f", tps[0]);
            }
        } catch (Throwable ignored) {}
        try {
            double avg = Bukkit.getAverageTickTime();
            msptAvg = String.format(Locale.ROOT, "%.2f", avg);
        } catch (Throwable ignored) {}

        Runtime rt = Runtime.getRuntime();
        long usedMb = (rt.totalMemory() - rt.freeMemory()) / (1024L * 1024L);
        long maxMb = rt.maxMemory() / (1024L * 1024L);

        int totalEntities = 0;
        int totalChunks = 0;
        for (World w : Bukkit.getWorlds()) {
            totalEntities += w.getEntityCount();
            totalChunks += w.getChunkCount();
        }
        return new MetricSample(
            ts,
            session.getSessionId(),
            tps1m,
            msptAvg,
            "NA",
            String.valueOf(usedMb),
            String.valueOf(maxMb),
            String.valueOf(totalEntities),
            String.valueOf(totalChunks),
            session.snapshotOwnedTasks().size()
        );
    }

    private void startMetricsSampler(TestSession session) {
        stopMetricsSampler();
        if (plugin == null || !includeMetrics) return;
        long periodTicks = metricsIntervalSeconds * 20L;
        metricsTask = Bukkit.getScheduler().runTaskTimer(plugin, () -> {
            if (activeSession != session) {
                stopMetricsSampler();
                return;
            }
            try {
                session.recordMetric(captureMetricSample(session));
            } catch (Throwable ex) {
                session.recordError("METRICS", "SAMPLE", session.getSessionId(), ex, List.of(), Severity.LOW);
            }
        }, 20L, periodTicks);
    }

    private void stopMetricsSampler() {
        BukkitTask task = this.metricsTask;
        this.metricsTask = null;
        if (task != null && !task.isCancelled()) {
            task.cancel();
        }
    }
}
