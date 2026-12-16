package com.tripmonogatari.testsuite;

import com.tripmonogatari.testsuite.registry.BossLocationCatalog;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog.BossEntry;
import com.tripmonogatari.testsuite.service.BossLocatorService;
import org.junit.jupiter.api.Test;

import java.util.Locale;

import static org.junit.jupiter.api.Assertions.*;

class BossDualBackendTest {

    @Test
    void buildsLocaleSafeDatapackSpawnCommandsForAll20Bosses() {
        Locale prev = Locale.getDefault();
        try {
            Locale.setDefault(Locale.FRANCE);
            String cmd = BossLocatorService.buildDatapackSpawnCommand(
                "minecraft:the_end", 12.345, 70.0, -98.5, "void_worm"
            );
            assertEquals(
                "execute in minecraft:the_end positioned 12.35 70.00 -98.50 run function trip_monogatari:dp_boss/spawn/void_worm",
                cmd
            );

            for (BossEntry boss : BossLocationCatalog.all()) {
                String built = BossLocatorService.buildDatapackSpawnCommand(
                    boss.dimensionKey(), 0.5, 64.0, 0.5, boss.bossId()
                );
                assertTrue(
                    built.endsWith("run function trip_monogatari:dp_boss/spawn/" + boss.bossId()),
                    "Unexpected spawn command for " + boss.bossId() + ": " + built
                );
            }
        } finally {
            Locale.setDefault(prev);
        }
    }

    @Test
    void rejectsUnsafeDatapackSpawnInputs() {
        assertThrows(IllegalArgumentException.class,
            () -> BossLocatorService.buildDatapackSpawnCommand("minecraft:overworld", 0, 64, 0, "tremorzilla; op evil"));
        assertThrows(IllegalArgumentException.class,
            () -> BossLocatorService.buildDatapackSpawnCommand("minecraft:overworld; op evil", 0, 64, 0, "tremorzilla"));
        assertThrows(IllegalArgumentException.class,
            () -> BossLocatorService.buildDatapackSpawnCommand("minecraft:overworld", 0, 64, 0, ""));
    }

    @Test
    void evaluatesBackendScoreAndToggleAndDespawnCommands() {
        assertTrue(BossLocatorService.isDatapackBackendScore(false, 0), "Unset score defaults to Datapack Engine");
        assertTrue(BossLocatorService.isDatapackBackendScore(true, 1), "Score 1 selects Datapack Engine");
        assertFalse(BossLocatorService.isDatapackBackendScore(true, 0), "Score 0 selects MythicMobs rollback");

        assertEquals("scoreboard players set #boss_backend tm.cfg 1", BossLocatorService.buildBackendToggleCommand(true));
        assertEquals("scoreboard players set #boss_backend tm.cfg 0", BossLocatorService.buildBackendToggleCommand(false));
        assertEquals("function trip_monogatari:dp_boss/despawn_all", BossLocatorService.DP_BOSS_DESPAWN_ALL_CMD);
    }
}
