package com.tripmonogatari.testsuite.model;

import com.tripmonogatari.testsuite.model.TestEnums.AssertionStatus;
import com.tripmonogatari.testsuite.model.TestEnums.CleanupStatus;
import com.tripmonogatari.testsuite.model.TestEnums.SafetyMode;
import com.tripmonogatari.testsuite.model.TestEnums.Severity;

import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * Immutable data records for AI-Readable Test Logs (Section 4 of Guide V1).
 */
public final class TestRecords {
    private TestRecords() {}

    public static final int SCHEMA_VERSION = 1;

    public record EventRecord(
        int schemaVersion,
        String eventId,
        String timestamp,
        String sessionId,
        String level,
        String module,
        String event,
        String actorUuid,
        String world,
        String message,
        Map<String, Object> details
    ) {
        public EventRecord {
            details = details == null ? Map.of() : Collections.unmodifiableMap(new LinkedHashMap<>(details));
        }

        public Map<String, Object> toFlatMap() {
            Map<String, Object> out = new LinkedHashMap<>();
            out.put("schema_version", schemaVersion);
            out.put("event_id", eventId);
            out.put("timestamp", timestamp);
            out.put("session_id", sessionId);
            out.put("level", level);
            out.put("module", module);
            out.put("event", event);
            if (actorUuid != null) out.put("actor_uuid", actorUuid);
            if (world != null) out.put("world", world);
            out.put("message", message);
            for (Map.Entry<String, Object> e : details.entrySet()) {
                out.putIfAbsent(e.getKey(), e.getValue());
            }
            return out;
        }
    }

    public record AssertionRecord(
        int schemaVersion,
        String sessionId,
        String testId,
        String stepId,
        String assertionId,
        Map<String, Object> expected,
        Map<String, Object> actual,
        AssertionStatus status,
        List<String> evidence,
        long durationMs,
        Severity severity
    ) {
        public AssertionRecord {
            expected = expected == null ? Map.of() : Collections.unmodifiableMap(new LinkedHashMap<>(expected));
            actual = actual == null ? Map.of() : Collections.unmodifiableMap(new LinkedHashMap<>(actual));
            evidence = evidence == null ? List.of() : List.copyOf(evidence);
            severity = severity == null ? (status == AssertionStatus.FAIL ? Severity.HIGH : Severity.INFO) : severity;
        }

        public Map<String, Object> toJsonMap() {
            Map<String, Object> out = new LinkedHashMap<>();
            out.put("schema_version", schemaVersion);
            out.put("session_id", sessionId);
            out.put("test_id", testId);
            out.put("step_id", stepId);
            out.put("assertion_id", assertionId);
            out.put("expected", expected);
            out.put("actual", actual);
            out.put("status", status.name());
            out.put("evidence", evidence);
            out.put("duration_ms", durationMs);
            out.put("severity", severity.name());
            return out;
        }
    }

    public record ErrorRecord(
        int schemaVersion,
        String sessionId,
        String errorId,
        String timestamp,
        String module,
        String operation,
        String targetId,
        String exceptionClass,
        String message,
        List<String> stackTrace,
        List<String> relatedEventIds,
        Severity severity,
        String reproducible
    ) {
        public ErrorRecord {
            stackTrace = stackTrace == null ? List.of() : List.copyOf(stackTrace);
            relatedEventIds = relatedEventIds == null ? List.of() : List.copyOf(relatedEventIds);
            severity = severity == null ? Severity.HIGH : severity;
            reproducible = (reproducible == null || reproducible.isBlank()) ? "UNKNOWN" : reproducible;
        }

        public Map<String, Object> toJsonMap() {
            Map<String, Object> out = new LinkedHashMap<>();
            out.put("schema_version", schemaVersion);
            out.put("session_id", sessionId);
            out.put("error_id", errorId);
            out.put("timestamp", timestamp);
            out.put("module", module);
            out.put("operation", operation);
            out.put("target_id", targetId);
            out.put("exception_class", exceptionClass);
            out.put("message", message);
            out.put("stack_trace", stackTrace);
            out.put("related_event_ids", relatedEventIds);
            out.put("severity", severity.name());
            out.put("reproducible", reproducible);
            return out;
        }
    }

    public record MetricSample(
        String timestamp,
        String sessionId,
        String tps1m,
        String msptAvg,
        String msptP95,
        String heapUsedMb,
        String heapMaxMb,
        String entities,
        String loadedChunks,
        int activeTestTasks
    ) {
        public static final String CSV_HEADER =
            "timestamp,session_id,tps_1m,mspt_avg,mspt_p95,heap_used_mb,heap_max_mb,entities,loaded_chunks,active_test_tasks";

        public String toCsvRow() {
            return String.join(",",
                safeCsv(timestamp),
                safeCsv(sessionId),
                safeCsv(tps1m),
                safeCsv(msptAvg),
                safeCsv(msptP95),
                safeCsv(heapUsedMb),
                safeCsv(heapMaxMb),
                safeCsv(entities),
                safeCsv(loadedChunks),
                String.valueOf(activeTestTasks)
            );
        }

        private static String safeCsv(String val) {
            if (val == null || val.isBlank()) return "NA";
            return val.replace(",", ";").replace("\n", " ").replace("\r", " ");
        }
    }

    public record CleanupReport(
        int schemaVersion,
        String sessionId,
        String timestamp,
        int entitiesCreated,
        int entitiesRemoved,
        int entitiesAlreadyMissing,
        int entitiesRemaining,
        int tasksCancelled,
        int markersRemoved,
        boolean stateRestored,
        List<String> worldChanges,
        List<String> errors,
        CleanupStatus status
    ) {
        public CleanupReport {
            worldChanges = worldChanges == null ? List.of() : List.copyOf(worldChanges);
            errors = errors == null ? List.of() : List.copyOf(errors);
        }

        public static CleanupStatus evaluateStatus(int entitiesRemaining, List<String> errors) {
            if (errors != null && !errors.isEmpty()) {
                return entitiesRemaining == 0 ? CleanupStatus.PARTIAL : CleanupStatus.FAILED;
            }
            return entitiesRemaining == 0 ? CleanupStatus.CLEAN : CleanupStatus.PARTIAL;
        }
    }

    public record EnvironmentManifest(
        int schemaVersion,
        String capturedAt,
        String minecraftVersion,
        String paperVersion,
        String javaVersion,
        String osName,
        String osVersion,
        String testSuiteVersion,
        String scenarioId,
        Integer scenarioVersion,
        String resourcePackBuild,
        String configHash,
        Map<String, Map<String, Object>> plugins,
        List<Map<String, Object>> datapacks
    ) {
        public EnvironmentManifest {
            plugins = plugins == null ? Map.of() : Collections.unmodifiableMap(new LinkedHashMap<>(plugins));
            datapacks = datapacks == null ? List.of() : List.copyOf(datapacks);
        }
    }

    public record SessionManifest(
        int schemaVersion,
        String sessionId,
        String ownerUuid,
        String scenarioId,
        Integer scenarioVersion,
        SafetyMode safetyMode,
        String startedAt,
        String endedAt,
        String verdict,
        int metricsIntervalSeconds,
        boolean redacted,
        boolean autoUpload,
        int eventCount,
        int assertionCount,
        int errorCount,
        List<String> generatedFiles
    ) {
        public SessionManifest {
            generatedFiles = generatedFiles == null ? List.of() : List.copyOf(generatedFiles);
        }
    }
}
