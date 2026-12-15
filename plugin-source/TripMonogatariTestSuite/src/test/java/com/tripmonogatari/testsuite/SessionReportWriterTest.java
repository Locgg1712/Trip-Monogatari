package com.tripmonogatari.testsuite;

import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.tripmonogatari.testsuite.logging.SessionReportWriter;
import com.tripmonogatari.testsuite.model.TestEnums.AssertionStatus;
import com.tripmonogatari.testsuite.model.TestEnums.CleanupStatus;
import com.tripmonogatari.testsuite.model.TestEnums.SafetyMode;
import com.tripmonogatari.testsuite.model.TestEnums.Severity;
import com.tripmonogatari.testsuite.model.TestRecords;
import com.tripmonogatari.testsuite.model.TestRecords.CleanupReport;
import com.tripmonogatari.testsuite.model.TestRecords.EnvironmentManifest;
import com.tripmonogatari.testsuite.model.TestRecords.MetricSample;
import com.tripmonogatari.testsuite.privacy.PrivacyRedactor;
import com.tripmonogatari.testsuite.session.TestSession;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

class SessionReportWriterTest {

    @Test
    void writesAllNineAiReadableFilesWithValidJsonAndJsonl(@TempDir Path tempDir) throws Exception {
        Instant started = Instant.parse("2026-12-15T04:10:00Z");
        Instant ended = Instant.parse("2026-12-15T04:12:30Z");
        UUID owner = UUID.fromString("00000000-0000-0000-0000-000000000001");

        TestSession session = new TestSession("TMTS-20261215-0001", owner, SafetyMode.CONTROLLED, started);
        session.setScenario("BOSS_TREMORZILLA_FULL", 1);

        var ev1 = session.recordEvent("INFO", "BOSS", "SESSION_STARTED", owner.toString(), "world",
            "Started test with secret_token=TOP_SECRET_VAL", Map.of("api_key", "key-123"));
        var ev2 = session.recordEvent("WARN", "BOSS", "COMBAT_GATE_CHECK", owner.toString(), "world",
            "Observed burst HP drop", Map.of("health_percent", 61.0));

        session.recordAssertion("BOSS_TREMORZILLA_FULL", "phase-65", "boss-health-gate",
            Map.of("health_floor_percent", 65),
            Map.of("health_percent", 61.0),
            AssertionStatus.FAIL,
            List.of(ev1.eventId(), ev2.eventId()),
            12L,
            Severity.HIGH);

        session.recordError("MYTHICMOBS", "SKILL_EXECUTION", "TremorAtomicBreath",
            new IllegalStateException("Simulated error password=badpass"),
            List.of(ev2.eventId()),
            Severity.HIGH);

        session.recordMetric(new MetricSample("2026-12-15T04:10:05Z", session.getSessionId(),
            "20.00", "14.20", "NA", "1024", "4096", "120", "400", 1));

        CleanupReport cleanup = new CleanupReport(
            TestRecords.SCHEMA_VERSION, session.getSessionId(), "2026-12-15T04:12:25Z",
            1, 1, 0, 0, 1, 0, true, List.of(), List.of(), CleanupStatus.CLEAN
        );
        EnvironmentManifest env = new EnvironmentManifest(
            TestRecords.SCHEMA_VERSION, "2026-12-15T04:10:00Z",
            "26.3", "Paper 26.3.build.220-stable", "25.0.5", "Linux", "6.8",
            "1.0.0", "BOSS_TREMORZILLA_FULL", 1, "UNKNOWN", "abcd1234",
            Map.of("TripMonogatariCore", Map.of("version", "1.0.0", "enabled", true)),
            List.of(Map.of("name", "zzzz_trip_monogatari_26_3.zip", "enabled", true))
        );

        SessionReportWriter writer = new SessionReportWriter(tempDir, PrivacyRedactor.strictDefault(), 10);
        Path dir = writer.writeFullReport(
            session.getSessionId(), owner.toString(), session.getScenarioId(), session.getScenarioVersion(),
            session.getSafetyMode(), started, ended, 5, env,
            session.snapshotEvents(), session.snapshotAssertions(), session.snapshotErrors(),
            session.snapshotMetrics(), cleanup, true
        );

        // Verify exact YYYY/MM/SESSION_ID layout
        assertEquals(tempDir.resolve("2026").resolve("12").resolve("TMTS-20261215-0001"), dir);

        for (String name : List.of("manifest.json", "summary.md", "events.jsonl", "assertions.jsonl",
            "errors.jsonl", "environment.json", "metrics.csv", "cleanup.json", "ai-analysis-input.md")) {
            assertTrue(Files.exists(dir.resolve(name)), "Missing expected report file: " + name);
        }

        // Parse every JSONL line & check unique event_id + session_id + secret redaction
        List<String> eventLines = Files.readAllLines(dir.resolve("events.jsonl"));
        assertEquals(2, eventLines.size());
        Set<String> seenEventIds = new HashSet<>();
        for (String ln : eventLines) {
            JsonObject obj = JsonParser.parseString(ln).getAsJsonObject();
            assertEquals("TMTS-20261215-0001", obj.get("session_id").getAsString());
            assertTrue(seenEventIds.add(obj.get("event_id").getAsString()));
            assertFalse(ln.contains("TOP_SECRET_VAL"));
            assertFalse(ln.contains("key-123"));
        }

        // Verify assertion JSONL
        List<String> assertLines = Files.readAllLines(dir.resolve("assertions.jsonl"));
        assertEquals(1, assertLines.size());
        JsonObject aObj = JsonParser.parseString(assertLines.get(0)).getAsJsonObject();
        assertEquals("FAIL", aObj.get("status").getAsString());
        assertEquals("boss-health-gate", aObj.get("assertion_id").getAsString());

        // Verify error JSONL redaction & related_event_ids
        String errText = Files.readString(dir.resolve("errors.jsonl"));
        assertFalse(errText.contains("badpass"));
        JsonObject errObj = JsonParser.parseString(errText.trim()).getAsJsonObject();
        assertEquals("evt-000002", errObj.getAsJsonArray("related_event_ids").get(0).getAsString());

        // Verify manifest verdict & auto_upload=false
        JsonObject manifest = JsonParser.parseString(Files.readString(dir.resolve("manifest.json"))).getAsJsonObject();
        assertEquals("FAILED", manifest.get("verdict").getAsString());
        assertFalse(manifest.get("autoUpload").getAsBoolean());

        // Verify AI input contains standard §5.3 prompt
        String aiInput = Files.readString(dir.resolve("ai-analysis-input.md"));
        assertTrue(aiInput.contains("OBSERVED, INFERRED"));
        assertTrue(aiInput.contains("FINAL VERDICT"));
    }

    @Test
    void neverUpgradesInconclusiveOrEmptyActualToPass(@TempDir Path tempDir) throws Exception {
        UUID owner = UUID.randomUUID();
        TestSession s = new TestSession("TMTS-20261215-0002", owner, SafetyMode.SAFE, Instant.now());
        // Attempting to log PASS with empty actual map must downgrade to INCONCLUSIVE (Guide V1 §4.4)
        var rec = s.recordAssertion("T1", "s1", "a1", Map.of("x", 1), Map.of(), AssertionStatus.PASS, List.of(), 1L, Severity.INFO);
        assertEquals(AssertionStatus.INCONCLUSIVE, rec.status());
        assertEquals("INCONCLUSIVE", SessionReportWriter.computeHonestVerdict(s.snapshotAssertions(), List.of(), null));

        // Ensure errors.jsonl and metrics.csv are NOT created when empty (Guide V1 §4.2)
        SessionReportWriter writer = new SessionReportWriter(tempDir, PrivacyRedactor.strictDefault(), 10);
        Path dir = writer.writeFullReport(
            s.getSessionId(), owner.toString(), "MANUAL_SESSION", null, SafetyMode.SAFE,
            s.getStartedAt(), Instant.now(), 5, null,
            s.snapshotEvents(), s.snapshotAssertions(), s.snapshotErrors(), s.snapshotMetrics(), null, true
        );
        assertFalse(Files.exists(dir.resolve("errors.jsonl")));
        assertFalse(Files.exists(dir.resolve("metrics.csv")));
    }
}
