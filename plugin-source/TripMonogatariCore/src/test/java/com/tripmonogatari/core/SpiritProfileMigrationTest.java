package com.tripmonogatari.core;

import com.tripmonogatari.core.db.DatabaseManager;
import com.tripmonogatari.core.spirit.SpiritElement;
import com.tripmonogatari.core.spirit.SpiritProfile;
import com.tripmonogatari.core.spirit.SpiritProfileManager;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.io.File;
import java.nio.file.Path;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Statement;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.OptionalInt;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.logging.Logger;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Wave D1 Verification Suite:
 * Covers 9->4 non-destructive legacy migration, scoped custom_data Soul/Gem validation,
 * and atomic SQLite Spirit Soul binding + rollback + audit logging on a real temporary SQLite DB.
 */
class SpiritProfileMigrationTest {

    private static final Logger TEST_LOGGER = Logger.getLogger("SpiritProfileMigrationTest");

    @Test
    void legacy9To4MapperMapsFourCanonicalElementsAndPreservesFiveUnmappedElements() {
        assertEquals(Optional.of(SpiritElement.FIRE), SpiritElement.mapLegacyElement("FIRE"));
        assertEquals(Optional.of(SpiritElement.FIRE), SpiritElement.mapLegacyElement(" fire "));
        assertEquals(Optional.of(SpiritElement.WATER), SpiritElement.mapLegacyElement("WATER"));
        assertEquals(Optional.of(SpiritElement.AIR), SpiritElement.mapLegacyElement("WIND"));
        assertEquals(Optional.of(SpiritElement.AIR), SpiritElement.mapLegacyElement("AIR"));
        assertEquals(Optional.of(SpiritElement.EARTH), SpiritElement.mapLegacyElement("EARTH"));

        for (String unmapped : List.of("LIGHTNING", "ICE", "LIGHT", "SHADOW", "VOID")) {
            assertTrue(
                SpiritElement.mapLegacyElement(unmapped).isEmpty(),
                "Legacy element must NOT be silently remapped: " + unmapped
            );
            assertTrue(SpiritElement.isLegacyUnmappedElement(unmapped));
        }
        assertTrue(SpiritElement.mapLegacyElement(null).isEmpty());
        assertTrue(SpiritElement.mapLegacyElement("").isEmpty());
        assertFalse(SpiritElement.isLegacyUnmappedElement("FIRE"));
    }

    @Test
    void spiritSoulAndBendingGemMatchersRequireScopedCustomDataAndRejectSpoofs() {
        String validFireSoul = "[minecraft:custom_data={\"trip_monogatari:spirit_soul\":\"FIRE\",\"trip_monogatari:item\":\"spirit_soul_flame\"}]";
        String validWaterSoulUnquoted = "[minecraft:custom_data={tier:1,trip_monogatari:spirit_soul:\"water\"}]";
        String spoofedAnvilSoul = "[minecraft:custom_name='\"trip_monogatari:spirit_soul\":\"FIRE\"']";
        String spoofedBookSoul = "[minecraft:written_book_content={pages:['trip_monogatari:spirit_soul:\"FIRE\"']}]";
        String spoofedOutsideCustomData = "[minecraft:custom_data={other:1},minecraft:custom_name='{\"trip_monogatari:spirit_soul\":\"FIRE\"}']";
        String invalidLegacySoul = "[minecraft:custom_data={\"trip_monogatari:spirit_soul\":\"LIGHTNING\"}]";
        String fakeSuffixSoul = "[minecraft:custom_data={\"trip_monogatari:spirit_soul\":\"FIRE_FAKE\"}]";

        assertTrue(SpiritProfileManager.isValidSpiritSoulComponentString(validFireSoul));
        assertTrue(SpiritProfileManager.isValidSpiritSoulComponentString(validFireSoul, SpiritElement.FIRE));
        assertFalse(SpiritProfileManager.isValidSpiritSoulComponentString(validFireSoul, SpiritElement.WATER));
        assertTrue(SpiritProfileManager.isValidSpiritSoulComponentString(validWaterSoulUnquoted, SpiritElement.WATER));

        assertFalse(SpiritProfileManager.isValidSpiritSoulComponentString(spoofedAnvilSoul, SpiritElement.FIRE));
        assertFalse(SpiritProfileManager.isValidSpiritSoulComponentString(spoofedBookSoul, SpiritElement.FIRE));
        assertFalse(SpiritProfileManager.isValidSpiritSoulComponentString(spoofedOutsideCustomData, SpiritElement.FIRE));
        assertFalse(SpiritProfileManager.isValidSpiritSoulComponentString(invalidLegacySoul));
        assertFalse(SpiritProfileManager.isValidSpiritSoulComponentString(fakeSuffixSoul));
        assertFalse(SpiritProfileManager.isValidSpiritSoulComponentString(""));
        assertFalse(SpiritProfileManager.isValidSpiritSoulComponentString(null));

        // Bending skill gems
        String validFireGem1 = "[minecraft:custom_data={\"trip_monogatari:bending_skill\":\"fire_1\"}]";
        String validEarthGem3 = "[minecraft:custom_data={trip_monogatari:bending_skill:\"EARTH_03\",v:1}]";
        String validFlagGem = "[minecraft:custom_data={\"trip_monogatari:bending_skill\":1b}]";
        String spoofedGemName = "[minecraft:custom_name='\"trip_monogatari:bending_skill\":\"fire_1\"']";
        String spoofedGemBook = "[minecraft:written_book_content={pages:['{\"trip_monogatari:bending_skill\":\"fire_1\"}']}]";
        String falseFlagGem = "[minecraft:custom_data={\"trip_monogatari:bending_skill\":\"false\"}]";

        assertTrue(SpiritProfileManager.isBendingGemComponentString(validFireGem1));
        assertTrue(SpiritProfileManager.isBendingGemComponentString(validEarthGem3));
        assertTrue(SpiritProfileManager.isBendingGemComponentString(validFlagGem));
        assertFalse(SpiritProfileManager.isBendingGemComponentString(spoofedGemName));
        assertFalse(SpiritProfileManager.isBendingGemComponentString(spoofedGemBook));
        assertFalse(SpiritProfileManager.isBendingGemComponentString(falseFlagGem));
        assertFalse(SpiritProfileManager.isBendingGemComponentString(null));

        assertEquals(OptionalInt.of(1), SpiritProfileManager.extractBendingSkillSlot(validFireGem1, SpiritElement.FIRE));
        assertEquals(OptionalInt.empty(), SpiritProfileManager.extractBendingSkillSlot(validFireGem1, SpiritElement.WATER));
        assertEquals(OptionalInt.of(3), SpiritProfileManager.extractBendingSkillSlot(validEarthGem3, SpiritElement.EARTH));

        // Scoreboard tag parsers
        assertEquals(
            Set.of(SpiritElement.FIRE, SpiritElement.AIR),
            SpiritProfileManager.extractCompletedTrialElements(Set.of(
                "tm.spirit_trial_done.fire", "TM.SPIRIT_TRIAL_DONE.AIR", "tm.spirit_trial_done.lightning", "other_tag"
            ))
        );
        assertEquals(
            Optional.of(SpiritElement.WATER),
            SpiritProfileManager.extractPedestalElement(Set.of("tm.spirit_pedestal.water", "foo"))
        );
        assertTrue(SpiritProfileManager.extractPedestalElement(Set.of("tm.spirit_pedestal.void")).isEmpty());
    }

    @Test
    void sqliteLegacyMigrationMapsFourElementsAndPreservesFiveUnmappedWithoutDestroyingPlayerProfiles(
        @TempDir Path tempDir
    ) {
        File dbFile = tempDir.resolve("migration_test.db").toFile();
        DatabaseManager db = DatabaseManager.createStandalone(dbFile, TEST_LOGGER);
        try {
            // Seed legacy player_profiles table with all 9 old elements + 1 unbound player
            UUID uFire = UUID.randomUUID();
            UUID uWater = UUID.randomUUID();
            UUID uWind = UUID.randomUUID();
            UUID uEarth = UUID.randomUUID();
            UUID uLightning = UUID.randomUUID();
            UUID uIce = UUID.randomUUID();
            UUID uLight = UUID.randomUUID();
            UUID uShadow = UUID.randomUUID();
            UUID uVoid = UUID.randomUUID();
            UUID uNone = UUID.randomUUID();

            db.runSync(conn -> {
                try (Statement st = conn.createStatement()) {
                    st.execute("""
                        CREATE TABLE IF NOT EXISTS player_profiles (
                            player_uuid TEXT PRIMARY KEY,
                            race TEXT,
                            element TEXT,
                            element_candidates TEXT,
                            race_selected_at BIGINT NOT NULL DEFAULT 0,
                            element_awakened_at BIGINT NOT NULL DEFAULT 0,
                            element_cooldown_until BIGINT NOT NULL DEFAULT 0,
                            profile_version INTEGER NOT NULL DEFAULT 1
                        );
                    """);
                }
                insertLegacyRow(conn, uFire, "FIRE", 1001L);
                insertLegacyRow(conn, uWater, "WATER", 1002L);
                insertLegacyRow(conn, uWind, "WIND", 1003L);
                insertLegacyRow(conn, uEarth, "EARTH", 1004L);
                insertLegacyRow(conn, uLightning, "LIGHTNING", 1005L);
                insertLegacyRow(conn, uIce, "ICE", 1006L);
                insertLegacyRow(conn, uLight, "LIGHT", 1007L);
                insertLegacyRow(conn, uShadow, "SHADOW", 1008L);
                insertLegacyRow(conn, uVoid, "VOID", 1009L);
                insertLegacyRow(conn, uNone, null, 0L);
            });

            SpiritProfileManager manager = new SpiritProfileManager(db, TEST_LOGGER);
            SpiritProfileManager.MigrationReport report = manager.migrateLegacyProfilesIfNeeded();

            assertFalse(report.alreadyCompleted());
            assertEquals(10, report.totalScanned());
            assertEquals(4, report.mappedCount());
            assertEquals(5, report.unmappedCount());
            assertEquals(1, report.skippedCount());

            // 4 mapped elements
            SpiritProfile pFire = manager.getOrLoadSync(uFire);
            assertEquals(SpiritElement.FIRE, pFire.element());
            assertEquals(SpiritProfile.ElementSource.LEGACY_MIGRATION, pFire.elementSource());
            assertFalse(pFire.needsMigration());
            assertNull(pFire.legacyElement());
            assertEquals(1001L, pFire.awakenedAtEpochMs());

            SpiritProfile pWater = manager.getOrLoadSync(uWater);
            assertEquals(SpiritElement.WATER, pWater.element());

            SpiritProfile pWind = manager.getOrLoadSync(uWind);
            assertEquals(SpiritElement.AIR, pWind.element());
            assertEquals(3, pWind.scoreboardElementId());
            assertFalse(pWind.needsMigration());

            SpiritProfile pEarth = manager.getOrLoadSync(uEarth);
            assertEquals(SpiritElement.EARTH, pEarth.element());

            // 5 unmapped legacy elements preserved in legacy_element with needs_migration = true
            assertUnmappedPreserved(manager.getOrLoadSync(uLightning), "LIGHTNING");
            assertUnmappedPreserved(manager.getOrLoadSync(uIce), "ICE");
            assertUnmappedPreserved(manager.getOrLoadSync(uLight), "LIGHT");
            assertUnmappedPreserved(manager.getOrLoadSync(uShadow), "SHADOW");
            assertUnmappedPreserved(manager.getOrLoadSync(uVoid), "VOID");

            // Rollback safety: original player_profiles table still intact with all 10 rows
            int legacyRowCount = db.callSync(conn -> {
                try (Statement st = conn.createStatement();
                     ResultSet rs = st.executeQuery("SELECT COUNT(*) FROM player_profiles")) {
                    return rs.next() ? rs.getInt(1) : 0;
                }
            });
            assertEquals(10, legacyRowCount, "Legacy player_profiles must NEVER be destroyed during migration");

            // Schema version & migration metadata recorded
            String schemaVersion = db.callSync(conn -> DatabaseManager.readMeta(conn, "schema_version"));
            assertEquals(String.valueOf(DatabaseManager.SCHEMA_VERSION), schemaVersion);
            assertEquals("completed", db.callSync(conn -> DatabaseManager.readMeta(conn, "spirit_legacy_migration_v1")));
            assertNotNull(db.callSync(conn -> DatabaseManager.readMeta(conn, "spirit_legacy_migration_snapshot_v1")));

            // Audit log contains all 9 migration events
            int auditCount = db.callSync(conn -> {
                try (Statement st = conn.createStatement();
                     ResultSet rs = st.executeQuery("SELECT COUNT(*) FROM profile_audit_log")) {
                    return rs.next() ? rs.getInt(1) : 0;
                }
            });
            assertEquals(9, auditCount);

            // Idempotent re-run does nothing
            SpiritProfileManager.MigrationReport secondRun = manager.migrateLegacyProfilesIfNeeded();
            assertTrue(secondRun.alreadyCompleted());
        } finally {
            db.shutdown();
        }
    }

    @Test
    void atomicBindingEnforcesTrialCompletionSingleElementRuleAuditLogAndRollback(@TempDir Path tempDir) {
        File dbFile = tempDir.resolve("binding_test.db").toFile();
        DatabaseManager db = DatabaseManager.createStandalone(dbFile, TEST_LOGGER);
        try {
            SpiritProfileManager manager = new SpiritProfileManager(db, TEST_LOGGER);
            UUID playerUuid = UUID.randomUUID();
            String validFireSoul = "[minecraft:custom_data={\"trip_monogatari:spirit_soul\":\"FIRE\"}]";
            String validWaterSoul = "[minecraft:custom_data={\"trip_monogatari:spirit_soul\":\"WATER\"}]";
            String fakeRenamedSoul = "[minecraft:custom_name='\"trip_monogatari:spirit_soul\":\"FIRE\"']";

            AtomicInteger consumedCount = new AtomicInteger();
            AtomicInteger syncedCount = new AtomicInteger();

            // 1. Reject renamed/spoofed item
            var spoofRes = manager.bindElementAtomically(
                playerUuid, "Tester", SpiritElement.FIRE, fakeRenamedSoul, true,
                () -> { consumedCount.incrementAndGet(); return true; },
                syncedCount::incrementAndGet
            );
            assertEquals(SpiritProfileManager.BindOutcome.INVALID_SOUL_ITEM, spoofRes.outcome());
            assertEquals(0, consumedCount.get());
            assertEquals(0, syncedCount.get());

            // 2. Reject when trial NOT completed
            var noTrialRes = manager.bindElementAtomically(
                playerUuid, "Tester", SpiritElement.FIRE, validFireSoul, false,
                () -> { consumedCount.incrementAndGet(); return true; },
                syncedCount::incrementAndGet
            );
            assertEquals(SpiritProfileManager.BindOutcome.TRIAL_NOT_COMPLETED, noTrialRes.outcome());
            assertEquals(0, consumedCount.get());
            assertNull(manager.getOrLoadSync(playerUuid).element());

            // 3. Record trial completed in SQLite, then simulate item consumption failure -> must roll back SQLite!
            manager.recordTrialCompleted(playerUuid, SpiritElement.FIRE, "TEST:TRIAL");
            var rollbackRes = manager.bindElementAtomically(
                playerUuid, "Tester", SpiritElement.FIRE, validFireSoul, false,
                () -> false,
                syncedCount::incrementAndGet
            );
            assertEquals(SpiritProfileManager.BindOutcome.SOUL_CONSUME_FAILED_ROLLED_BACK, rollbackRes.outcome());
            assertEquals(0, syncedCount.get());
            assertNull(manager.getOrLoadSync(playerUuid).element(), "Failed soul consumption must roll back SQLite element!");

            // 4. Valid soul + completed trial -> atomic bind succeeds & persists
            var okRes = manager.bindElementAtomically(
                playerUuid, "Tester", SpiritElement.FIRE, validFireSoul, false,
                () -> { consumedCount.incrementAndGet(); return true; },
                syncedCount::incrementAndGet
            );
            assertTrue(okRes.isSuccess());
            assertEquals(SpiritElement.FIRE, okRes.profile().element());
            assertEquals(SpiritProfile.ElementSource.SPIRIT_TRIAL, okRes.profile().elementSource());
            assertEquals(SpiritElement.FIRE, okRes.profile().spiritSoulClaimed());
            assertEquals(SpiritProfile.TrialState.COMPLETED, okRes.profile().trialFire());
            assertTrue(okRes.profile().awakenedAtEpochMs() > 0L);
            assertEquals(1, consumedCount.get());
            assertEquals(1, syncedCount.get());

            // Reload fresh from SQLite (bypass cache) to prove durability
            manager.evictFromCache(playerUuid);
            SpiritProfile persisted = manager.getOrLoadSync(playerUuid);
            assertEquals(SpiritElement.FIRE, persisted.element());
            assertEquals(1, persisted.scoreboardElementId());

            // 5. Reject attempting to bind a second element (1 element per player)
            manager.recordTrialCompleted(playerUuid, SpiritElement.WATER, "TEST:TRIAL");
            var secondElemRes = manager.bindElementAtomically(
                playerUuid, "Tester", SpiritElement.WATER, validWaterSoul, true,
                () -> { consumedCount.incrementAndGet(); return true; },
                syncedCount::incrementAndGet
            );
            assertEquals(SpiritProfileManager.BindOutcome.ALREADY_BOUND_OTHER, secondElemRes.outcome());
            assertEquals(1, consumedCount.get(), "Rejected second element must NOT consume Soul");
            assertEquals(SpiritElement.FIRE, manager.getOrLoadSync(playerUuid).element());

            // 6. Admin reset & override write audit logs cleanly
            SpiritProfile resetProfile = manager.adminResetElement(playerUuid, "ADMIN:Console");
            assertNull(resetProfile.element());
            assertEquals(0, resetProfile.scoreboardElementId());

            SpiritProfile adminSet = manager.adminSetElement(playerUuid, SpiritElement.EARTH, "ADMIN:Console");
            assertEquals(SpiritElement.EARTH, adminSet.element());
            assertEquals(SpiritProfile.ElementSource.ADMIN_OVERRIDE, adminSet.elementSource());

            List<String> actions = db.callSync(conn -> {
                List<String> out = new ArrayList<>();
                try (PreparedStatement ps = conn.prepareStatement(
                    "SELECT action FROM profile_audit_log WHERE player_uuid = ? ORDER BY id ASC"
                )) {
                    ps.setString(1, playerUuid.toString());
                    try (ResultSet rs = ps.executeQuery()) {
                        while (rs.next()) {
                            out.add(rs.getString(1));
                        }
                    }
                }
                return out;
            });
            assertTrue(actions.contains("SPIRIT_TRIAL_COMPLETED"));
            assertTrue(actions.contains("BIND_SPIRIT_SOUL_ROLLBACK"));
            assertTrue(actions.contains("BIND_SPIRIT_SOUL"));
            assertTrue(actions.contains("ADMIN_RESET_ELEMENT"));
            assertTrue(actions.contains("ADMIN_SET_ELEMENT"));
        } finally {
            db.shutdown();
        }
    }

    @Test
    void sentinelConfirmationDoesNotGrantSoulAndFocusItemIsProtected() {
        // Canon Role Lock: Sentinel tag alone MUST NOT be treated as Spirit-granted trial_done!
        Set<String> sentinelOnlyTags = Set.of(
            SpiritProfileManager.SENTINEL_CONFIRMED_TAG_PREFIX + "FIRE",
            SpiritProfileManager.SENTINEL_CONFIRMED_TAG_PREFIX + "WATER"
        );
        assertTrue(SpiritProfileManager.extractCompletedTrialElements(sentinelOnlyTags).isEmpty());

        Set<String> spiritGrantedTags = Set.of(
            SpiritProfileManager.SENTINEL_CONFIRMED_TAG_PREFIX + "FIRE",
            SpiritProfileManager.TRIAL_DONE_TAG_PREFIX + "FIRE",
            SpiritProfileManager.SOUL_GRANTED_TAG_PREFIX + "FIRE"
        );
        assertEquals(Set.of(SpiritElement.FIRE), SpiritProfileManager.extractCompletedTrialElements(spiritGrantedTags));

        // Element Focus item protection
        assertTrue(SpiritProfileManager.isElementFocusComponentString(
            "[minecraft:custom_data={\"trip_monogatari:item\":\"element_focus\"}]"
        ));
        assertFalse(SpiritProfileManager.isElementFocusComponentString(
            "[minecraft:custom_name='\"element_focus\"']"
        ));
    }

    private static void assertUnmappedPreserved(SpiritProfile profile, String expectedLegacy) {
        assertNull(profile.element(), "Unmapped legacy element must leave bound element NULL");
        assertEquals(expectedLegacy, profile.legacyElement());
        assertTrue(profile.needsMigration(), "Unmapped legacy element must set needs_migration=true");
        assertEquals(0, profile.scoreboardElementId());
    }

    private static void insertLegacyRow(java.sql.Connection conn, UUID uuid, String element, long awakenedAt) throws java.sql.SQLException {
        try (PreparedStatement ps = conn.prepareStatement("""
            INSERT INTO player_profiles(player_uuid, race, element, element_awakened_at)
            VALUES(?, 'HUMAN', ?, ?)
            """)) {
            ps.setString(1, uuid.toString());
            ps.setString(2, element);
            ps.setLong(3, awakenedAt);
            ps.executeUpdate();
        }
    }
}
