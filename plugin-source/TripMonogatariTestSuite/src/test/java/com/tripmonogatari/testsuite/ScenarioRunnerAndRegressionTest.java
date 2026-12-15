package com.tripmonogatari.testsuite;

import com.tripmonogatari.testsuite.logging.SessionReportWriter;
import com.tripmonogatari.testsuite.model.ScenarioDefinition;
import com.tripmonogatari.testsuite.model.TestEnums.AssertionStatus;
import com.tripmonogatari.testsuite.model.TestEnums.CleanupStatus;
import com.tripmonogatari.testsuite.model.TestEnums.SafetyMode;
import com.tripmonogatari.testsuite.model.TestEnums.Severity;
import com.tripmonogatari.testsuite.model.TestRecords;
import com.tripmonogatari.testsuite.model.TestRecords.CleanupReport;
import com.tripmonogatari.testsuite.privacy.PrivacyRedactor;
import com.tripmonogatari.testsuite.scenario.ScenarioActionRegistry;
import com.tripmonogatari.testsuite.scenario.ScenarioRunner;
import com.tripmonogatari.testsuite.session.SessionManager;
import com.tripmonogatari.testsuite.session.TestSession;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.atomic.AtomicInteger;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Regression tests covering critical/high safety, redaction, persistence,
 * and mid-scenario cleanup invariants.
 */
class ScenarioRunnerAndRegressionTest {

    @Test
    void midScenarioCleanupDoesNotCancelRunnerAndExportsReport(@TempDir Path tmp) {
        SessionReportWriter writer = new SessionReportWriter(tmp, PrivacyRedactor.strictDefault(), 10);
        SessionManager mgr = new SessionManager(null, writer, null, 5, false, true, false, 60, "UNKNOWN", "");
        ScenarioActionRegistry reg = new ScenarioActionRegistry();
        AtomicInteger postCleanupSteps = new AtomicInteger(0);
        reg.register("test.mark", (ctx, step) -> {
            postCleanupSteps.incrementAndGet();
            ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "mark-ok",
                Map.of("ok", true), Map.of("ok", true), AssertionStatus.PASS, List.of(), 1L, Severity.INFO);
        });

        String yaml = """
            id: MID_CLEANUP_TEST
            name: Mid-Scenario Cleanup Resilience
            version: 1
            session:
              safety_mode: CONTROLLED
              timeout_seconds: 30
            steps:
              - id: step1
                action: test.mark
              - id: clean1
                action: session.cleanup
              - id: step2_after_cleanup
                action: test.mark
              - id: clean2
                action: session.cleanup
            """;
        ScenarioDefinition sc = ScenarioDefinition.parseYaml(yaml);
        TestSession session = mgr.createSession(UUID.randomUUID(), SafetyMode.CONTROLLED, "world");

        ScenarioRunner runner = new ScenarioRunner(null, reg, mgr, null, Map.of());
        ScenarioRunner.RunState finalState = runner.runSynchronouslyForTest(sc, session);

        assertEquals(ScenarioRunner.RunState.COMPLETED, finalState);
        assertEquals(2, postCleanupSteps.get(), "Steps AFTER mid-scenario session.cleanup must still execute!");
        assertTrue(Files.exists(writer.resolveSessionDir(session.getSessionId(), session.getStartedAt()).resolve("manifest.json")));
    }

    @Test
    void restartPreservesSameDaySequenceAndNeverOverwritesPriorReport(@TempDir Path tmp) throws Exception {
        SessionReportWriter writer = new SessionReportWriter(tmp, PrivacyRedactor.strictDefault(), 10);
        Instant day = Instant.parse("2026-12-15T10:00:00Z");

        // Pre-create TMTS-20261215-0001 and TMTS-20261215-0002 simulating previous server run
        Files.createDirectories(tmp.resolve("2026").resolve("12").resolve("TMTS-20261215-0001"));
        Files.createDirectories(tmp.resolve("2026").resolve("12").resolve("TMTS-20261215-0002"));

        // Fresh SessionManager simulating server restart
        SessionManager restarted = new SessionManager(null, writer, null, 5, false, true, true, 60, "UNKNOWN", "");
        assertEquals("TMTS-20261215-0003", restarted.nextSessionId(day));
        assertEquals("TMTS-20261215-0004", restarted.nextSessionId(day));
    }

    @Test
    void partialCleanupNeverProducesPassVerdict() {
        UUID owner = UUID.randomUUID();
        TestSession s = new TestSession("TMTS-20261215-0099", owner, SafetyMode.CONTROLLED, Instant.now());
        s.recordAssertion("T1", "s1", "a1", Map.of("x", 1), Map.of("x", 1), AssertionStatus.PASS, List.of(), 1L, Severity.INFO);

        CleanupReport partialWithLeak = new CleanupReport(
            TestRecords.SCHEMA_VERSION, s.getSessionId(), "2026-12-15T10:00:00Z",
            1, 0, 0, 1, 0, 0, false, List.of(), List.of("unloaded chunk"), CleanupStatus.PARTIAL
        );
        assertEquals("FAILED", SessionReportWriter.computeHonestVerdict(s.snapshotAssertions(), List.of(), partialWithLeak));

        CleanupReport partialNoLeak = new CleanupReport(
            TestRecords.SCHEMA_VERSION, s.getSessionId(), "2026-12-15T10:00:00Z",
            1, 1, 0, 0, 0, 0, false, List.of(), List.of("non-fatal warn"), CleanupStatus.PARTIAL
        );
        assertEquals("INCONCLUSIVE", SessionReportWriter.computeHonestVerdict(s.snapshotAssertions(), List.of(), partialNoLeak));
    }

    @Test
    void rejectsCommandInjectionAndYamlPathInjectionInScenarios() {
        String badYaml = """
            id: INJECTION_TEST
            version: 1
            session:
              safety_mode: CONTROLLED
            steps:
              - id: s1
                action: boss.summon
                mob_id: "TRIP_BOSS_MIMIC 500"
              - id: s2
                action: boss.skill_smoke_test
                skill: "FakeSkill @PlayersInRadius{r=999}"
              - id: s3
                action: location.teleport
                target: "arena.nested.path"
            """;
        ScenarioDefinition def = ScenarioDefinition.parseYaml(badYaml);
        List<String> errs = def.validateAgainstRegistry(new ScenarioActionRegistry().registeredActionNames());
        assertEquals(3, errs.size());
    }

    @Test
    void exportConfirmationTokenAndSessionOwnershipAreEnforced(@TempDir Path tmp) {
        SessionReportWriter writer = new SessionReportWriter(tmp, PrivacyRedactor.strictDefault(), 10);
        SessionManager mgr = new SessionManager(null, writer, null, 5, false, true, true, 60, "UNKNOWN", "");
        assertTrue(mgr.isExportRequiresConfirmation());

        UUID owner = UUID.randomUUID();
        UUID intruder = UUID.randomUUID();
        mgr.createSession(owner, SafetyMode.CONTROLLED, "world");

        // Intruder without admin override must be blocked from mutating owner's session
        assertThrows(IllegalStateException.class, () -> mgr.requireSessionAccess(intruder, false, SafetyMode.CONTROLLED));
        assertNotNull(mgr.requireSessionAccess(owner, false, SafetyMode.CONTROLLED));

        var tok = mgr.requestExportConfirmation(owner);
        assertFalse(mgr.verifyAndConsumeExportToken(intruder, tok.token()));
        assertTrue(mgr.verifyAndConsumeExportToken(owner, tok.token()));
        assertFalse(mgr.verifyAndConsumeExportToken(owner, tok.token()));
    }

    @Test
    void redactsSecretsInSummaryMarkdownAndCleanupJson(@TempDir Path tmp) throws Exception {
        SessionReportWriter writer = new SessionReportWriter(tmp, PrivacyRedactor.strictDefault(), 10);
        UUID owner = UUID.randomUUID();
        TestSession s = new TestSession("TMTS-20261215-0010", owner, SafetyMode.CONTROLLED, Instant.parse("2026-12-15T10:00:00Z"));
        s.recordAssertion("T1", "s1", "a1",
            Map.of("api_key", "SECRET_EXPECTED_999"),
            Map.of("db_password", "SECRET_ACTUAL_888", "note", "secret_token=PLAIN_777"),
            AssertionStatus.FAIL, List.of(), 5L, Severity.HIGH);
        CleanupReport cleanup = new CleanupReport(
            TestRecords.SCHEMA_VERSION, s.getSessionId(), "2026-12-15T10:01:00Z",
            1, 0, 0, 1, 0, 0, false, List.of(), List.of("err auth_token=CLEANUP_666"), CleanupStatus.FAILED
        );
        Path dir = writer.writeFullReport(
            s.getSessionId(), owner.toString(), "T1", 1, SafetyMode.CONTROLLED,
            s.getStartedAt(), Instant.parse("2026-12-15T10:01:00Z"), 5, null,
            s.snapshotEvents(), s.snapshotAssertions(), s.snapshotErrors(), s.snapshotMetrics(), cleanup, true
        );
        String summary = Files.readString(dir.resolve("summary.md"));
        assertFalse(summary.contains("SECRET_EXPECTED_999"));
        assertFalse(summary.contains("SECRET_ACTUAL_888"));
        assertFalse(summary.contains("PLAIN_777"));

        String cleanupJson = Files.readString(dir.resolve("cleanup.json"));
        assertFalse(cleanupJson.contains("CLEANUP_666"));
        assertTrue(cleanupJson.contains("[REDACTED]"));
    }
}
