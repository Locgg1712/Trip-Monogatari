package com.tripmonogatari.testsuite;

import com.tripmonogatari.testsuite.privacy.PrivacyRedactor;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.attribute.FileTime;
import java.time.Instant;
import java.time.temporal.ChronoUnit;
import java.util.List;
import java.util.Map;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

class PrivacyRedactorTest {

    @Test
    void redactsSecretsTokensAndIps() {
        PrivacyRedactor r = PrivacyRedactor.strictDefault();
        String raw = "Connecting with password=SuperSecret123 token:abc987xyz Bearer eyJhbGciOiJIUzI1NiJ9 https://admin:p4ss@db.local/app from 192.168.1.42";
        String clean = r.sanitizeText(raw);

        assertFalse(clean.contains("SuperSecret123"));
        assertFalse(clean.contains("abc987xyz"));
        assertFalse(clean.contains("eyJhbGciOiJIUzI1NiJ9"));
        assertFalse(clean.contains("p4ss"));
        assertFalse(clean.contains("192.168.1.42"));
        assertTrue(clean.contains("[REDACTED]"));
        assertTrue(clean.contains("[REDACTED_IP]"));
    }

    @Test
    void redactsSensitiveMapKeysAndPlayerNames() {
        PrivacyRedactor r = PrivacyRedactor.strictDefault();
        Map<String, Object> clean = r.sanitizeMap(Map.of(
            "api_key", "sk-live-9999",
            "safe_note", "Boss HP 65%"
        ));
        assertEquals("[REDACTED]", clean.get("api_key"));
        assertEquals("Boss HP 65%", clean.get("safe_note"));

        UUID u = UUID.fromString("12345678-1111-2222-3333-444444444444");
        assertEquals("player:12345678", r.formatPlayerIdentity(u, "SecretPlayerName"));
        assertFalse(PrivacyRedactor.isAutoUploadAllowed());
    }

    @Test
    void retentionPrunesExpiredAndOverLimitSessions(@TempDir Path tmp) throws Exception {
        Path monthDir = tmp.resolve("2026").resolve("12");
        Path s1 = Files.createDirectories(monthDir.resolve("TMTS-20261201-0001"));
        Path s2 = Files.createDirectories(monthDir.resolve("TMTS-20261214-0002"));
        Path s3 = Files.createDirectories(monthDir.resolve("TMTS-20261215-0003"));
        Files.writeString(s1.resolve("manifest.json"), "{}");
        Files.writeString(s2.resolve("manifest.json"), "{}");
        Files.writeString(s3.resolve("manifest.json"), "{}");

        Files.setLastModifiedTime(s1, FileTime.from(Instant.now().minus(45, ChronoUnit.DAYS)));
        Files.setLastModifiedTime(s2, FileTime.from(Instant.now().minus(2, ChronoUnit.DAYS)));
        Files.setLastModifiedTime(s3, FileTime.from(Instant.now()));

        // retentionDays=30 prunes s1; maxSessions=1 then also prunes s2, leaving only s3
        List<String> pruned = PrivacyRedactor.pruneOldReports(tmp, 30, 1);
        assertEquals(List.of("TMTS-20261201-0001", "TMTS-20261214-0002"), pruned);
        assertFalse(Files.exists(s1));
        assertFalse(Files.exists(s2));
        assertTrue(Files.exists(s3));
    }
}
