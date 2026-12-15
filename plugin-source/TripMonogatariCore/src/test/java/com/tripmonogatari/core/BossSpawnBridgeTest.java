package com.tripmonogatari.core;

import com.tripmonogatari.core.boss.BossSpawnBridgeTask;
import com.tripmonogatari.core.command.TripCommand;
import org.junit.jupiter.api.Test;

import java.util.List;
import java.util.Locale;
import java.util.Optional;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

class BossSpawnBridgeTest {

    @Test
    void extractsValidMythicBossIdFromMarkerTags() {
        Set<String> tags = Set.of("tm.spawn_boss", "tm.spawn.TRIP_BOSS_VOID_WORM", "custom_tag");
        assertEquals(Optional.of("TRIP_BOSS_VOID_WORM"), BossSpawnBridgeTask.extractValidBossId(tags));

        // Boundary lengths: 3 and 64
        String minId = "B_1";
        String maxId = "A".repeat(64);
        assertEquals(Optional.of(minId), BossSpawnBridgeTask.extractValidBossId(List.of("tm.spawn_boss", "tm.spawn." + minId)));
        assertEquals(Optional.of(maxId), BossSpawnBridgeTask.extractValidBossId(List.of("tm.spawn_boss", "tm.spawn." + maxId)));
    }

    @Test
    void returnsEmptyWhenSpawnIdTagMissing() {
        assertEquals(Optional.empty(), BossSpawnBridgeTask.extractValidBossId(Set.of("tm.spawn_boss")));
        assertEquals(Optional.empty(), BossSpawnBridgeTask.extractValidBossId(List.of()));
        assertEquals(Optional.empty(), BossSpawnBridgeTask.extractValidBossId(null));
    }

    @Test
    void rejectsCommandInjectionAndMalformedMythicIds() {
        List<String> maliciousOrInvalid = List.of(
            "foo; op evil",
            "TRIP_BOSS; op hacker",
            "TRIP_BOSS\nop evil",
            "TRIP_BOSS 1 world,0,0,0",
            "trip_boss_lower",
            "TRIP-BOSS-HYPHEN",
            "AB",
            "A".repeat(65),
            "",
            "../BOSS"
        );

        for (String bad : maliciousOrInvalid) {
            assertFalse(BossSpawnBridgeTask.isValidMythicId(bad), "Should reject ID: " + bad);
            assertEquals(
                Optional.empty(),
                BossSpawnBridgeTask.extractValidBossId(List.of("tm.spawn_boss", "tm.spawn." + bad)),
                "Tag extraction must reject ID: " + bad
            );
            assertThrows(
                IllegalArgumentException.class,
                () -> BossSpawnBridgeTask.buildSpawnCommand(bad, "world", 0.0, 64.0, 0.0),
                "Command builder must reject ID: " + bad
            );
        }
        assertFalse(BossSpawnBridgeTask.isValidMythicId(null));
    }

    @Test
    void formatsSpawnCommandWithLocaleRootTwoDecimalCoordinates() {
        Locale previous = Locale.getDefault();
        try {
            // Comma-decimal locale must NOT corrupt Minecraft coordinates
            Locale.setDefault(Locale.FRANCE);
            String cmd = BossSpawnBridgeTask.buildSpawnCommand(
                "TRIP_BOSS_LUXTRUCTOSAURUS",
                "world_nether",
                123.456,
                64.0,
                -987.1
            );
            assertEquals("mm mobs spawn TRIP_BOSS_LUXTRUCTOSAURUS 1 world_nether,123.46,64.00,-987.10", cmd);
        } finally {
            Locale.setDefault(previous);
        }
    }

    @Test
    void rejectsUnsafeWorldNamesInSpawnCommand() {
        assertThrows(IllegalArgumentException.class, () -> BossSpawnBridgeTask.buildSpawnCommand("TRIP_BOSS_VOID_WORM", "", 0, 64, 0));
        assertThrows(IllegalArgumentException.class, () -> BossSpawnBridgeTask.buildSpawnCommand("TRIP_BOSS_VOID_WORM", "world; op evil", 0, 64, 0));
        assertThrows(IllegalArgumentException.class, () -> BossSpawnBridgeTask.buildSpawnCommand("TRIP_BOSS_VOID_WORM", "world\nop evil", 0, 64, 0));
    }

    @Test
    void validatesTripCommandDialogAndScoreboardBuilders() {
        assertEquals("dialog show Steve trip_monogatari:main", TripCommand.buildDialogShowCommand("Steve", "main"));
        assertEquals("dialog show .Bedrock_1 trip_monogatari:quest_book", TripCommand.buildDialogShowCommand(".Bedrock_1", "quest_book"));
        assertNull(TripCommand.buildDialogShowCommand("Steve; op evil", "main"));
        assertNull(TripCommand.buildDialogShowCommand("Steve", "main; op evil"));

        assertEquals("scoreboard players set Steve tm_dummy 1", TripCommand.buildScoreboardSetCommand("Steve", "tm_dummy", 1));
        assertNull(TripCommand.buildScoreboardSetCommand("Steve", "tm_dummy; op evil", 1));
    }
}
