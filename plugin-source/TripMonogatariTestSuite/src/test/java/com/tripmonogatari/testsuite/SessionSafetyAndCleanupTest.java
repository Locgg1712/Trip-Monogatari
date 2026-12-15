package com.tripmonogatari.testsuite;

import com.tripmonogatari.testsuite.logging.SessionReportWriter;
import com.tripmonogatari.testsuite.model.TestEnums.CleanupStatus;
import com.tripmonogatari.testsuite.model.TestEnums.SafetyMode;
import com.tripmonogatari.testsuite.model.TestRecords.CleanupReport;
import com.tripmonogatari.testsuite.privacy.PrivacyRedactor;
import com.tripmonogatari.testsuite.session.SessionManager;
import com.tripmonogatari.testsuite.session.TestSession;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.nio.file.Path;
import java.util.List;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

class SessionSafetyAndCleanupTest {

    @Test
    void enforcesSessionRequirementSafetyModesAndDestructiveTokens(@TempDir Path tempDir) {
        SessionReportWriter writer = new SessionReportWriter(tempDir, PrivacyRedactor.strictDefault(), 20);
        SessionManager mgr = new SessionManager(null, writer, null, 5, false, true, 60, "UNKNOWN", "");

        // Must block before session exists
        assertThrows(IllegalStateException.class, () -> mgr.requireActiveSession(SafetyMode.SAFE));

        UUID dev = UUID.randomUUID();
        TestSession safe = mgr.createSession(dev, SafetyMode.SAFE, "world");
        assertNotNull(safe.getSessionId());
        assertTrue(safe.getSessionId().startsWith("TMTS-"));

        // SAFE session allows SAFE reads, blocks CONTROLLED & DESTRUCTIVE
        assertSame(safe, mgr.requireActiveSession(SafetyMode.SAFE));
        assertThrows(IllegalStateException.class, () -> mgr.requireActiveSession(SafetyMode.CONTROLLED));
        assertThrows(IllegalStateException.class, () -> mgr.requireActiveSession(SafetyMode.DESTRUCTIVE));

        // Destructive token flow: wrong token fails, valid token works once only
        var token = mgr.requestDestructiveConfirmation(dev);
        assertFalse(mgr.verifyAndConsumeDestructiveToken(dev, "WRONG"));
        assertTrue(mgr.verifyAndConsumeDestructiveToken(dev, token.token()));
        assertFalse(mgr.verifyAndConsumeDestructiveToken(dev, token.token()));
    }

    @Test
    void cleanupTracksOwnedEntitiesAndEvaluatesHonestStatus(@TempDir Path tempDir) throws Exception {
        SessionReportWriter writer = new SessionReportWriter(tempDir, PrivacyRedactor.strictDefault(), 20);
        SessionManager mgr = new SessionManager(null, writer, null, 5, false, true, 60, "UNKNOWN", "");

        UUID dev = UUID.randomUUID();
        TestSession s = mgr.createSession(dev, SafetyMode.CONTROLLED, "world");
        s.registerOwnedEntity(UUID.randomUUID());
        s.registerOwnedEntity(UUID.randomUUID());
        assertEquals(2, s.snapshotOwnedEntities().size());

        CleanupReport r = mgr.cleanupSession(s, dev.toString());
        assertEquals(2, r.entitiesCreated());
        assertEquals(0, r.entitiesRemaining());
        assertEquals(CleanupStatus.CLEAN, r.status());
        assertTrue(s.snapshotOwnedEntities().isEmpty());

        assertEquals(CleanupStatus.PARTIAL, CleanupReport.evaluateStatus(1, List.of()));
        assertEquals(CleanupStatus.FAILED, CleanupReport.evaluateStatus(1, List.of("remove failed")));
        assertEquals(CleanupStatus.PARTIAL, CleanupReport.evaluateStatus(0, List.of("non-fatal warning")));
    }
}
