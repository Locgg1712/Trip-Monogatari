package com.tripmonogatari.testsuite.session;

import com.tripmonogatari.testsuite.logging.SessionReportWriter;
import com.tripmonogatari.testsuite.model.ScenarioDefinition.ReportOptions;
import com.tripmonogatari.testsuite.model.TestEnums.AssertionStatus;
import com.tripmonogatari.testsuite.model.TestEnums.SafetyMode;
import com.tripmonogatari.testsuite.model.TestEnums.Severity;
import com.tripmonogatari.testsuite.model.TestEnums.TestStatus;
import com.tripmonogatari.testsuite.model.TestRecords;
import com.tripmonogatari.testsuite.model.TestRecords.AssertionRecord;
import com.tripmonogatari.testsuite.model.TestRecords.CleanupReport;
import com.tripmonogatari.testsuite.model.TestRecords.ErrorRecord;
import com.tripmonogatari.testsuite.model.TestRecords.EventRecord;
import com.tripmonogatari.testsuite.model.TestRecords.MetricSample;
import org.bukkit.scheduler.BukkitTask;

import java.time.Instant;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.atomic.AtomicInteger;

/**
 * Stateful, thread-safe Test Session holding ownership registries and structured log buffers.
 * Enforces monotonically unique event/assertion/error IDs and strict entity ownership tracking.
 */
public final class TestSession {

    private final String sessionId;
    private final UUID ownerUuid;
    private final SafetyMode safetyMode;
    private final Instant startedAt;

    public record EntityAnchor(String worldName, int chunkX, int chunkZ) {}

    private volatile Instant endedAt;
    private volatile TestStatus status = TestStatus.TESTING;
    private volatile String scenarioId = "MANUAL_SESSION";
    private volatile Integer scenarioVersion = null;
    private volatile ReportOptions reportOptions = ReportOptions.DEFAULTS;
    private volatile UUID activeBossUuid = null;
    private volatile String activeBossMobId = null;
    private volatile CleanupReport lastCleanupReport = null;

    private final AtomicInteger eventSeq = new AtomicInteger(0);
    private final AtomicInteger assertionSeq = new AtomicInteger(0);
    private final AtomicInteger errorSeq = new AtomicInteger(0);

    private final List<EventRecord> events = Collections.synchronizedList(new ArrayList<>());
    private final List<AssertionRecord> assertions = Collections.synchronizedList(new ArrayList<>());
    private final List<ErrorRecord> errors = Collections.synchronizedList(new ArrayList<>());
    private final List<MetricSample> metrics = Collections.synchronizedList(new ArrayList<>());

    private final Set<UUID> ownedEntities = Collections.synchronizedSet(new LinkedHashSet<>());
    private final Map<UUID, EntityAnchor> entityAnchors = new java.util.concurrent.ConcurrentHashMap<>();
    private final Set<UUID> ownedMarkers = Collections.synchronizedSet(new LinkedHashSet<>());
    private final List<BukkitTask> ownedTasks = Collections.synchronizedList(new ArrayList<>());

    public TestSession(String sessionId, UUID ownerUuid, SafetyMode safetyMode, Instant startedAt) {
        if (sessionId == null || sessionId.isBlank()) {
            throw new IllegalArgumentException("Session ID is required");
        }
        if (ownerUuid == null) {
            throw new IllegalArgumentException("Session owner UUID is required");
        }
        this.sessionId = sessionId;
        this.ownerUuid = ownerUuid;
        this.safetyMode = safetyMode == null ? SafetyMode.SAFE : safetyMode;
        this.startedAt = startedAt == null ? Instant.now() : startedAt;
    }

    public String getSessionId() { return sessionId; }
    public UUID getOwnerUuid() { return ownerUuid; }
    public SafetyMode getSafetyMode() { return safetyMode; }
    public Instant getStartedAt() { return startedAt; }
    public Instant getEndedAt() { return endedAt; }
    public TestStatus getStatus() { return status; }
    public String getScenarioId() { return scenarioId; }
    public Integer getScenarioVersion() { return scenarioVersion; }
    public ReportOptions getReportOptions() { return reportOptions; }
    public UUID getActiveBossUuid() { return activeBossUuid; }
    public String getActiveBossMobId() { return activeBossMobId; }
    public CleanupReport getLastCleanupReport() { return lastCleanupReport; }

    public void setScenario(String scenarioId, Integer version) {
        this.scenarioId = scenarioId;
        this.scenarioVersion = version;
    }

    public void setScenario(String scenarioId, Integer version, ReportOptions opts) {
        this.scenarioId = scenarioId;
        this.scenarioVersion = version;
        if (opts != null) this.reportOptions = opts;
    }

    public void setActiveBoss(UUID uuid, String mobId) {
        setActiveBoss(uuid, mobId, null);
    }

    public void setActiveBoss(UUID uuid, String mobId, EntityAnchor anchor) {
        this.activeBossUuid = uuid;
        this.activeBossMobId = mobId;
        if (uuid != null) {
            registerOwnedEntity(uuid, anchor);
        }
    }

    public void setLastCleanupReport(CleanupReport report) {
        this.lastCleanupReport = report;
    }

    public void markClosed(TestStatus finalStatus) {
        this.endedAt = Instant.now();
        this.status = finalStatus == null ? TestStatus.TESTED : finalStatus;
    }

    public void registerOwnedEntity(UUID entityUuid) {
        registerOwnedEntity(entityUuid, null);
    }

    public void registerOwnedEntity(UUID entityUuid, EntityAnchor anchor) {
        if (entityUuid != null) {
            ownedEntities.add(entityUuid);
            if (anchor != null) {
                entityAnchors.put(entityUuid, anchor);
            }
        }
    }

    public EntityAnchor getEntityAnchor(UUID entityUuid) {
        return entityUuid == null ? null : entityAnchors.get(entityUuid);
    }

    public void removeOwnedTask(BukkitTask task) {
        if (task != null) ownedTasks.remove(task);
    }

    public void registerOwnedMarker(UUID markerUuid) {
        if (markerUuid != null) ownedMarkers.add(markerUuid);
    }

    public void registerOwnedTask(BukkitTask task) {
        if (task != null) ownedTasks.add(task);
    }

    public Set<UUID> snapshotOwnedEntities() {
        synchronized (ownedEntities) {
            return new LinkedHashSet<>(ownedEntities);
        }
    }

    public Set<UUID> snapshotOwnedMarkers() {
        synchronized (ownedMarkers) {
            return new LinkedHashSet<>(ownedMarkers);
        }
    }

    public List<BukkitTask> snapshotOwnedTasks() {
        synchronized (ownedTasks) {
            return new ArrayList<>(ownedTasks);
        }
    }

    public void removeOwnedEntity(UUID id) {
        ownedEntities.remove(id);
        if (id != null) {
            entityAnchors.remove(id);
            if (id.equals(activeBossUuid)) {
                activeBossUuid = null;
                activeBossMobId = null;
            }
        }
    }

    public void removeOwnedMarker(UUID id) {
        ownedMarkers.remove(id);
    }

    public void clearOwnedTasks() {
        ownedTasks.clear();
    }

    public EventRecord recordEvent(String level, String module, String eventName, String actorUuid, String world, String message, Map<String, Object> details) {
        String id = String.format("evt-%06d", eventSeq.incrementAndGet());
        EventRecord rec = new EventRecord(
            TestRecords.SCHEMA_VERSION,
            id,
            SessionReportWriter.formatIsoUtc(Instant.now()),
            sessionId,
            level == null ? "INFO" : level,
            module == null ? "CORE" : module,
            eventName == null ? "EVENT" : eventName,
            actorUuid,
            world,
            message == null ? "" : message,
            details
        );
        events.add(rec);
        return rec;
    }

    public AssertionRecord recordAssertion(
        String testId,
        String stepId,
        String assertionId,
        Map<String, Object> expected,
        Map<String, Object> actual,
        AssertionStatus status,
        List<String> evidenceIds,
        long durationMs,
        Severity severity
    ) {
        // Never allow PASS if actual data is missing (Guide V1 §4.4)
        AssertionStatus effectiveStatus = status;
        if (effectiveStatus == AssertionStatus.PASS && (actual == null || actual.isEmpty())) {
            effectiveStatus = AssertionStatus.INCONCLUSIVE;
        }
        int seq = assertionSeq.incrementAndGet();
        String effectiveId = (assertionId == null || assertionId.isBlank())
            ? String.format("assertion-%04d", seq)
            : assertionId;
        AssertionRecord rec = new AssertionRecord(
            TestRecords.SCHEMA_VERSION,
            sessionId,
            testId == null ? scenarioId : testId,
            stepId == null ? "manual" : stepId,
            effectiveId,
            expected,
            actual,
            effectiveStatus,
            evidenceIds,
            Math.max(0L, durationMs),
            severity
        );
        assertions.add(rec);
        return rec;
    }

    public ErrorRecord recordError(
        String module,
        String operation,
        String targetId,
        Throwable throwable,
        List<String> relatedEventIds,
        Severity severity
    ) {
        String id = String.format("err-%06d", errorSeq.incrementAndGet());
        List<String> frames = new ArrayList<>();
        String exClass = "java.lang.RuntimeException";
        String msg = "Unknown error";
        if (throwable != null) {
            exClass = throwable.getClass().getName();
            msg = throwable.getMessage() == null ? exClass : throwable.getMessage();
            for (StackTraceElement ste : throwable.getStackTrace()) {
                frames.add(ste.toString());
            }
        }
        ErrorRecord rec = new ErrorRecord(
            TestRecords.SCHEMA_VERSION,
            sessionId,
            id,
            SessionReportWriter.formatIsoUtc(Instant.now()),
            module == null ? "CORE" : module,
            operation == null ? "UNKNOWN" : operation,
            targetId == null ? "UNKNOWN" : targetId,
            exClass,
            msg,
            frames,
            relatedEventIds,
            severity == null ? Severity.HIGH : severity,
            "UNKNOWN"
        );
        errors.add(rec);
        return rec;
    }

    public void recordMetric(MetricSample sample) {
        if (sample != null) metrics.add(sample);
    }

    public List<EventRecord> snapshotEvents() {
        synchronized (events) { return List.copyOf(events); }
    }

    public List<AssertionRecord> snapshotAssertions() {
        synchronized (assertions) { return List.copyOf(assertions); }
    }

    public List<ErrorRecord> snapshotErrors() {
        synchronized (errors) { return List.copyOf(errors); }
    }

    public List<MetricSample> snapshotMetrics() {
        synchronized (metrics) { return List.copyOf(metrics); }
    }
}
