package com.tripmonogatari.testsuite.logging;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.tripmonogatari.testsuite.model.ScenarioDefinition.ReportOptions;
import com.tripmonogatari.testsuite.model.TestEnums.AssertionStatus;
import com.tripmonogatari.testsuite.model.TestEnums.CleanupStatus;
import com.tripmonogatari.testsuite.model.TestEnums.SafetyMode;
import com.tripmonogatari.testsuite.model.TestRecords;
import com.tripmonogatari.testsuite.model.TestRecords.AssertionRecord;
import com.tripmonogatari.testsuite.model.TestRecords.CleanupReport;
import com.tripmonogatari.testsuite.model.TestRecords.EnvironmentManifest;
import com.tripmonogatari.testsuite.model.TestRecords.ErrorRecord;
import com.tripmonogatari.testsuite.model.TestRecords.EventRecord;
import com.tripmonogatari.testsuite.model.TestRecords.MetricSample;
import com.tripmonogatari.testsuite.model.TestRecords.SessionManifest;
import com.tripmonogatari.testsuite.privacy.PrivacyRedactor;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.time.ZoneOffset;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Stream;

/**
 * Pure Java/NIO writer for AI-Readable Test Logs (Guide V1 Sections 4 & 5).
 * Sanitizes ALL output files through PrivacyRedactor and enforces honest verdict calculation.
 */
public final class SessionReportWriter {

    private static final Gson COMPACT_GSON = new GsonBuilder().disableHtmlEscaping().serializeNulls().create();
    private static final Gson PRETTY_GSON = new GsonBuilder().disableHtmlEscaping().serializeNulls().setPrettyPrinting().create();
    private static final DateTimeFormatter YEAR_FMT = DateTimeFormatter.ofPattern("yyyy").withZone(ZoneOffset.UTC);
    private static final DateTimeFormatter MONTH_FMT = DateTimeFormatter.ofPattern("MM").withZone(ZoneOffset.UTC);

    private final Path reportsRoot;
    private final PrivacyRedactor redactor;
    private final int maxAiStackFrames;

    public SessionReportWriter(Path reportsRoot, PrivacyRedactor redactor, int maxAiStackFrames) {
        this.reportsRoot = reportsRoot;
        this.redactor = redactor == null ? PrivacyRedactor.strictDefault() : redactor;
        this.maxAiStackFrames = Math.max(5, maxAiStackFrames);
    }

    public Path getReportsRoot() {
        return reportsRoot;
    }

    public Path resolveSessionDir(String sessionId, Instant startedAt) {
        Instant ts = startedAt == null ? Instant.now() : startedAt;
        return reportsRoot
            .resolve(YEAR_FMT.format(ts))
            .resolve(MONTH_FMT.format(ts))
            .resolve(sessionId);
    }

    /**
     * Scans reports/<YYYY>/<MM>/ for existing TMTS-<YYYYMMDD>-NNNN folders so restarts
     * on the same UTC day never overwrite prior session reports.
     */
    public int scanMaxSequenceForDay(Instant now, String utcDayYyyyMmDd) {
        if (reportsRoot == null || utcDayYyyyMmDd == null) return 0;
        Path monthDir = reportsRoot.resolve(YEAR_FMT.format(now)).resolve(MONTH_FMT.format(now));
        if (!Files.isDirectory(monthDir)) return 0;
        Pattern pat = Pattern.compile("^TMTS-" + Pattern.quote(utcDayYyyyMmDd) + "-(\\d+)$");
        int max = 0;
        try (Stream<Path> list = Files.list(monthDir)) {
            for (Path p : list.toList()) {
                if (!Files.isDirectory(p) || p.getFileName() == null) continue;
                Matcher m = pat.matcher(p.getFileName().toString());
                if (m.matches()) {
                    int n = Integer.parseInt(m.group(1));
                    if (n > max) max = n;
                }
            }
        } catch (IOException ignored) {
            return max;
        }
        return max;
    }

    /**
     * Honest verdict calculation per Guide V1 Sections 1.1, 4.4 & 4.8:
     * Never upgrades INCONCLUSIVE / BLOCKED / FAILED / PARTIAL cleanup to PASS.
     */
    public static String computeHonestVerdict(
        List<AssertionRecord> assertions,
        List<ErrorRecord> errors,
        CleanupReport cleanup
    ) {
        boolean hasFail = false;
        boolean hasBlocked = false;
        boolean hasInconclusive = false;
        boolean hasPass = false;

        if (assertions != null) {
            for (AssertionRecord a : assertions) {
                switch (a.status()) {
                    case FAIL -> hasFail = true;
                    case BLOCKED -> hasBlocked = true;
                    case INCONCLUSIVE -> hasInconclusive = true;
                    case PASS -> hasPass = true;
                }
            }
        }
        boolean hasErrors = errors != null && !errors.isEmpty();
        boolean cleanupFailed = cleanup != null && (
            cleanup.status() == CleanupStatus.FAILED
                || (cleanup.status() == CleanupStatus.PARTIAL && cleanup.entitiesRemaining() > 0)
        );
        boolean cleanupPartial = cleanup != null && cleanup.status() == CleanupStatus.PARTIAL && cleanup.entitiesRemaining() == 0;

        if (hasFail || hasErrors || cleanupFailed) return "FAILED";
        if (hasBlocked) return "BLOCKED";
        if (hasInconclusive || cleanupPartial || !hasPass) return "INCONCLUSIVE";
        return "PASS";
    }

    public Path writeFullReport(
        String sessionId,
        String ownerUuid,
        String scenarioId,
        Integer scenarioVersion,
        SafetyMode safetyMode,
        Instant startedAt,
        Instant endedAt,
        int metricsIntervalSeconds,
        EnvironmentManifest environment,
        List<EventRecord> events,
        List<AssertionRecord> assertions,
        List<ErrorRecord> errors,
        List<MetricSample> metrics,
        CleanupReport cleanup,
        boolean generateAiBundle
    ) throws IOException {
        return writeFullReport(
            sessionId, ownerUuid, scenarioId, scenarioVersion, safetyMode,
            startedAt, endedAt, metricsIntervalSeconds, environment,
            events, assertions, errors, metrics, cleanup,
            new ReportOptions(true, true, true, generateAiBundle)
        );
    }

    public Path writeFullReport(
        String sessionId,
        String ownerUuid,
        String scenarioId,
        Integer scenarioVersion,
        SafetyMode safetyMode,
        Instant startedAt,
        Instant endedAt,
        int metricsIntervalSeconds,
        EnvironmentManifest environment,
        List<EventRecord> events,
        List<AssertionRecord> assertions,
        List<ErrorRecord> errors,
        List<MetricSample> metrics,
        CleanupReport cleanup,
        ReportOptions reportOptions
    ) throws IOException {
        ReportOptions opts = reportOptions == null ? ReportOptions.DEFAULTS : reportOptions;
        Path dir = resolveSessionDir(sessionId, startedAt);
        Files.createDirectories(dir);

        List<String> generated = new ArrayList<>();
        String verdict = computeHonestVerdict(assertions, errors, cleanup);

        // 1. events.jsonl
        if (opts.includeEvents() && events != null && !events.isEmpty()) {
            StringBuilder sb = new StringBuilder();
            for (EventRecord e : events) {
                Map<String, Object> sanitized = redactor.sanitizeMap(e.toFlatMap());
                sb.append(COMPACT_GSON.toJson(sanitized)).append('\n');
            }
            Files.writeString(dir.resolve("events.jsonl"), sb.toString(), StandardCharsets.UTF_8);
            generated.add("events.jsonl");
        }

        // 2. assertions.jsonl
        if (opts.includeAssertions() && assertions != null && !assertions.isEmpty()) {
            StringBuilder sb = new StringBuilder();
            for (AssertionRecord a : assertions) {
                Map<String, Object> sanitized = redactor.sanitizeMap(a.toJsonMap());
                sb.append(COMPACT_GSON.toJson(sanitized)).append('\n');
            }
            Files.writeString(dir.resolve("assertions.jsonl"), sb.toString(), StandardCharsets.UTF_8);
            generated.add("assertions.jsonl");
        }

        // 3. errors.jsonl (only created when errors exist — Guide V1 §4.2)
        if (errors != null && !errors.isEmpty()) {
            StringBuilder sb = new StringBuilder();
            for (ErrorRecord err : errors) {
                Map<String, Object> sanitized = redactor.sanitizeMap(err.toJsonMap());
                sb.append(COMPACT_GSON.toJson(sanitized)).append('\n');
            }
            Files.writeString(dir.resolve("errors.jsonl"), sb.toString(), StandardCharsets.UTF_8);
            generated.add("errors.jsonl");
        }

        // 4. environment.json (sanitized through PrivacyRedactor)
        if (environment != null) {
            EnvironmentManifest cleanEnv = sanitizeEnvironment(environment);
            Files.writeString(dir.resolve("environment.json"), PRETTY_GSON.toJson(cleanEnv) + "\n", StandardCharsets.UTF_8);
            generated.add("environment.json");
        }

        // 5. metrics.csv (only created when metrics exist — Guide V1 §4.2)
        if (opts.includeMetrics() && metrics != null && !metrics.isEmpty()) {
            StringBuilder csv = new StringBuilder(MetricSample.CSV_HEADER).append('\n');
            for (MetricSample m : metrics) {
                csv.append(m.toCsvRow()).append('\n');
            }
            Files.writeString(dir.resolve("metrics.csv"), csv.toString(), StandardCharsets.UTF_8);
            generated.add("metrics.csv");
        }

        // 6. cleanup.json (sanitized through PrivacyRedactor)
        CleanupReport cleanCleanup = cleanup == null ? null : sanitizeCleanup(cleanup);
        if (cleanCleanup != null) {
            Files.writeString(dir.resolve("cleanup.json"), PRETTY_GSON.toJson(cleanCleanup) + "\n", StandardCharsets.UTF_8);
            generated.add("cleanup.json");
        }

        // 7. summary.md
        String summaryMd = buildSummaryMarkdown(sessionId, scenarioId, safetyMode, startedAt, endedAt, verdict, assertions, errors, cleanCleanup);
        Files.writeString(dir.resolve("summary.md"), summaryMd, StandardCharsets.UTF_8);
        generated.add("summary.md");

        // 8. ai-analysis-input.md
        if (opts.generateAiBundle()) {
            String aiInput = buildAiAnalysisInput(sessionId, scenarioId, verdict, environment == null ? null : sanitizeEnvironment(environment), assertions, errors, cleanCleanup);
            Files.writeString(dir.resolve("ai-analysis-input.md"), aiInput, StandardCharsets.UTF_8);
            generated.add("ai-analysis-input.md");
        }

        // 9. manifest.json (written last with exact list of generated files)
        generated.add("manifest.json");
        SessionManifest manifest = new SessionManifest(
            TestRecords.SCHEMA_VERSION,
            sessionId,
            ownerUuid,
            scenarioId == null ? "MANUAL_SESSION" : scenarioId,
            scenarioVersion,
            safetyMode,
            formatIsoUtc(startedAt),
            formatIsoUtc(endedAt),
            verdict,
            metricsIntervalSeconds,
            redactor.isRedactSecrets() || redactor.isRedactPlayerNames(),
            PrivacyRedactor.isAutoUploadAllowed(),
            events == null ? 0 : events.size(),
            assertions == null ? 0 : assertions.size(),
            errors == null ? 0 : errors.size(),
            generated
        );
        Files.writeString(dir.resolve("manifest.json"), PRETTY_GSON.toJson(manifest) + "\n", StandardCharsets.UTF_8);
        return dir;
    }

    private EnvironmentManifest sanitizeEnvironment(EnvironmentManifest env) {
        Map<String, Map<String, Object>> cleanPlugins = new LinkedHashMap<>();
        for (Map.Entry<String, Map<String, Object>> e : env.plugins().entrySet()) {
            cleanPlugins.put(redactor.sanitizeText(e.getKey()), redactor.sanitizeMap(e.getValue()));
        }
        List<Map<String, Object>> cleanPacks = new ArrayList<>();
        for (Map<String, Object> dp : env.datapacks()) {
            cleanPacks.add(redactor.sanitizeMap(dp));
        }
        return new EnvironmentManifest(
            env.schemaVersion(),
            env.capturedAt(),
            redactor.sanitizeText(env.minecraftVersion()),
            redactor.sanitizeText(env.paperVersion()),
            redactor.sanitizeText(env.javaVersion()),
            redactor.sanitizeText(env.osName()),
            redactor.sanitizeText(env.osVersion()),
            redactor.sanitizeText(env.testSuiteVersion()),
            redactor.sanitizeText(env.scenarioId()),
            env.scenarioVersion(),
            redactor.sanitizeText(env.resourcePackBuild()),
            redactor.sanitizeText(env.configHash()),
            cleanPlugins,
            cleanPacks
        );
    }

    private CleanupReport sanitizeCleanup(CleanupReport c) {
        return new CleanupReport(
            c.schemaVersion(),
            c.sessionId(),
            c.timestamp(),
            c.entitiesCreated(),
            c.entitiesRemoved(),
            c.entitiesAlreadyMissing(),
            c.entitiesRemaining(),
            c.tasksCancelled(),
            c.markersRemoved(),
            c.stateRestored(),
            redactor.sanitizeStringList(c.worldChanges()),
            redactor.sanitizeStringList(c.errors()),
            c.status()
        );
    }

    public static String formatIsoUtc(Instant instant) {
        Instant ts = instant == null ? Instant.now() : instant;
        return ZonedDateTime.ofInstant(ts, ZoneOffset.UTC).format(DateTimeFormatter.ISO_INSTANT);
    }

    private String buildSummaryMarkdown(
        String sessionId,
        String scenarioId,
        SafetyMode safetyMode,
        Instant startedAt,
        Instant endedAt,
        String verdict,
        List<AssertionRecord> assertions,
        List<ErrorRecord> errors,
        CleanupReport cleanup
    ) {
        int pass = 0, fail = 0, blocked = 0, inconclusive = 0;
        List<AssertionRecord> failures = new ArrayList<>();
        if (assertions != null) {
            for (AssertionRecord a : assertions) {
                switch (a.status()) {
                    case PASS -> pass++;
                    case FAIL -> { fail++; failures.add(a); }
                    case BLOCKED -> blocked++;
                    case INCONCLUSIVE -> inconclusive++;
                }
            }
        }

        StringBuilder md = new StringBuilder();
        md.append("# Test Session Summary\n\n");
        md.append("- Session: ").append(sessionId).append('\n');
        md.append("- Scenario: ").append(scenarioId == null ? "MANUAL_SESSION" : scenarioId).append('\n');
        md.append("- Safety Mode: ").append(safetyMode.name()).append('\n');
        md.append("- Status: ").append(verdict).append('\n');
        md.append("- Started: ").append(formatIsoUtc(startedAt)).append('\n');
        md.append("- Ended: ").append(formatIsoUtc(endedAt)).append("\n\n");

        md.append("## Results\n\n");
        md.append("| Status | Count |\n|---|---:|\n");
        md.append("| PASS | ").append(pass).append(" |\n");
        md.append("| FAIL | ").append(fail).append(" |\n");
        md.append("| BLOCKED | ").append(blocked).append(" |\n");
        md.append("| INCONCLUSIVE | ").append(inconclusive).append(" |\n\n");

        if (!failures.isEmpty() || (errors != null && !errors.isEmpty())) {
            md.append("## Failures & Errors\n\n");
            int idx = 1;
            for (AssertionRecord f : failures) {
                md.append("### F-").append(String.format("%03d", idx++)).append(": ")
                    .append(f.testId()).append(" / ").append(f.assertionId()).append("\n\n");
                // Sanitize maps BEFORE JSON serialization so quoted keys are also redacted
                md.append("- Expected: `").append(COMPACT_GSON.toJson(redactor.sanitizeMap(f.expected()))).append("`\n");
                md.append("- Actual: `").append(COMPACT_GSON.toJson(redactor.sanitizeMap(f.actual()))).append("`\n");
                md.append("- Evidence: ").append(String.join(", ", f.evidence())).append('\n');
                md.append("- Severity: ").append(f.severity().name()).append('\n');
                md.append("- Classification: UNKNOWN\n\n");
            }
            if (errors != null) {
                for (ErrorRecord err : errors) {
                    md.append("### ").append(err.errorId()).append(": ")
                        .append(err.module()).append(" / ").append(err.operation()).append("\n\n");
                    md.append("- Exception: `").append(err.exceptionClass()).append("`\n");
                    md.append("- Message: ").append(redactor.sanitizeText(err.message())).append('\n');
                    md.append("- Related Events: ").append(String.join(", ", err.relatedEventIds())).append('\n');
                    md.append("- Severity: ").append(err.severity().name()).append("\n\n");
                }
            }
        }

        md.append("## Cleanup\n\n");
        if (cleanup != null) {
            md.append("- Session entities created: ").append(cleanup.entitiesCreated()).append('\n');
            md.append("- Removed: ").append(cleanup.entitiesRemoved()).append('\n');
            md.append("- Already missing before cleanup: ").append(cleanup.entitiesAlreadyMissing()).append('\n');
            md.append("- Remaining: ").append(cleanup.entitiesRemaining()).append('\n');
            md.append("- Tasks cancelled: ").append(cleanup.tasksCancelled()).append('\n');
            md.append("- Cleanup status: ").append(cleanup.status().name()).append("\n\n");
        } else {
            md.append("- Cleanup status: NOT_EXECUTED\n\n");
        }

        md.append("## Verdict\n\n");
        md.append(verdict).append("\n\n");
        if (!"PASS".equals(verdict)) {
            md.append("AI review is required. Root cause is not confirmed.\n");
        } else {
            md.append("All executed assertions passed with verified actual data.\n");
        }
        return md.toString();
    }

    private String buildAiAnalysisInput(
        String sessionId,
        String scenarioId,
        String verdict,
        EnvironmentManifest env,
        List<AssertionRecord> assertions,
        List<ErrorRecord> errors,
        CleanupReport cleanup
    ) {
        StringBuilder sb = new StringBuilder();
        sb.append("# AI QA Analysis Input Bundle — ").append(sessionId).append("\n\n");
        sb.append("> Đính kèm file này cùng `manifest.json`, `summary.md`, `events.jsonl`, `assertions.jsonl`, `environment.json`, `cleanup.json` (và `errors.jsonl` / `metrics.csv` nếu có).\n\n");

        sb.append("## Standard Prompt (Guide V1 §5.3)\n\n");
        sb.append("```text\n");
        sb.append(STANDARD_AI_QA_PROMPT);
        sb.append("\n```\n\n");

        sb.append("## Compact Session Snapshot\n\n");
        sb.append("- **Session ID:** `").append(sessionId).append("`\n");
        sb.append("- **Scenario:** `").append(scenarioId == null ? "MANUAL_SESSION" : scenarioId).append("`\n");
        sb.append("- **Verdict:** `").append(verdict).append("`\n");
        if (env != null) {
            sb.append("- **Minecraft / Paper:** `").append(env.minecraftVersion()).append("` / `").append(env.paperVersion()).append("`\n");
            sb.append("- **Java:** `").append(env.javaVersion()).append("`\n");
        }
        sb.append("- **Cleanup:** `").append(cleanup == null ? "NOT_EXECUTED" : cleanup.status().name()).append("`\n\n");

        if (errors != null && !errors.isEmpty()) {
            sb.append("## Error Excerpts (Stack Traces Capped at ").append(maxAiStackFrames).append(" Frames)\n\n");
            for (ErrorRecord err : errors) {
                sb.append("### ").append(err.errorId()).append(" — `").append(err.exceptionClass()).append("`\n");
                sb.append("- Message: ").append(redactor.sanitizeText(err.message())).append('\n');
                sb.append("- Related Events: `").append(err.relatedEventIds()).append("`\n");
                int limit = Math.min(err.stackTrace().size(), maxAiStackFrames);
                sb.append("```text\n");
                for (int i = 0; i < limit; i++) {
                    sb.append(redactor.sanitizeText(err.stackTrace().get(i))).append('\n');
                }
                if (err.stackTrace().size() > maxAiStackFrames) {
                    sb.append("... [TRUNCATED: ").append(err.stackTrace().size() - maxAiStackFrames)
                        .append(" additional frames omitted; full stack trace preserved in errors.jsonl]\n");
                }
                sb.append("```\n\n");
            }
        }

        if (assertions != null && !assertions.isEmpty()) {
            sb.append("## Non-PASS Assertions\n\n");
            boolean any = false;
            for (AssertionRecord a : assertions) {
                if (a.status() != AssertionStatus.PASS) {
                    any = true;
                    sb.append("- **[").append(a.status().name()).append("]** `").append(a.testId())
                        .append("` / `").append(a.stepId()).append("` / `").append(a.assertionId())
                        .append("` — evidence: `").append(a.evidence()).append("`\n");
                }
            }
            if (!any) {
                sb.append("- None (all recorded assertions are PASS).\n");
            }
        }
        return sb.toString();
    }

    public static final String STANDARD_AI_QA_PROMPT = """
        Bạn là QA Analyst chuyên phân tích log Minecraft Paper, Java,
        MythicMobs, BetterModel, Datapack và plugin Trip Monogatari.

        Hãy phân tích các file log được đính kèm.

        QUY TẮC:
        1. Chỉ kết luận từ dữ liệu có trong file.
        2. Không bịa thông tin, event, stack trace hoặc version.
        3. Phân biệt rõ OBSERVED, INFERRED và UNKNOWN.
        4. Mọi phát hiện phải trích event_id, assertion_id hoặc error_id.
        5. Nếu thiếu dữ liệu, nói rõ cần log nào.
        6. Không tự đề xuất xóa world/database/player data.
        7. Không khẳng định lỗi thuộc plugin nào nếu chưa đủ bằng chứng.
        8. Phân biệt lỗi code, lỗi cấu hình, thiếu dependency,
           sai điều kiện test và lỗi môi trường.

        HÃY TRẢ KẾT QUẢ THEO CẤU TRÚC:
        A. EXECUTIVE SUMMARY (Session ID, Scenario/Test ID, PASS/FAIL/BLOCKED/INCONCLUSIVE, Severity, Kết luận)
        B. ENVIRONMENT (Paper/MC, Java, Dependencies, UNKNOWN)
        C. FAILURE ANALYSIS (Failure ID, Module, Mô tả, Bằng chứng event_id/assertion_id/error_id, Expected vs Actual, Confidence, Nguyên nhân có thể, Dữ liệu thiếu)
        D. ROOT CAUSE HYPOTHESES (Confirmed / Strongly supported / Possible / Unknown)
        E. REPRODUCTION STEPS (Dựa trên log; đánh dấu bước chưa xác minh)
        F. RECOMMENDED FIXES (File/class/config liên quan, thay đổi đề xuất, rủi ro, cách kiểm chứng)
        G. REGRESSION TESTS
        H. DATA QUALITY (Log thiếu, timestamp lệch, event trùng, assertion thiếu evidence, cleanup)
        I. FINAL VERDICT (PASS / FAIL / BLOCKED / INCONCLUSIVE — không nâng cấp trạng thái nếu thiếu bằng chứng)""";
}
