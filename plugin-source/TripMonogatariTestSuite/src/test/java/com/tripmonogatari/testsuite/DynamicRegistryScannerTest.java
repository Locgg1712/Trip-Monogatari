package com.tripmonogatari.testsuite;

import com.tripmonogatari.testsuite.registry.DynamicRegistryScanner;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class DynamicRegistryScannerTest {

    @Test
    void dynamicallyDiscoversBossesMobsSkillsAndModelsWithoutHardcoding(@TempDir Path pluginsDir) throws Exception {
        Path mobsDir = Files.createDirectories(pluginsDir.resolve("MythicMobs").resolve("Mobs"));
        Files.writeString(mobsDir.resolve("group_test.yml"), """
            TRIP_BOSS_MIMIC:
              Type: ZOMBIE
            TRIP_BOSS_TREMORZILLA:
              Type: IRON_GOLEM
            TRIP_DUMMY:
              Type: ARMOR_STAND
            """);

        Path skillsDir = Files.createDirectories(pluginsDir.resolve("MythicMobs").resolve("Skills"));
        Files.writeString(skillsDir.resolve("skills_test.yml"), """
            MimicTongueLash:
              Cooldown: 6
            TremorAtomicBreath:
              Cooldown: 10
            """);

        Path modelsDir = Files.createDirectories(pluginsDir.resolve("BetterModel").resolve("models"));
        Files.writeString(modelsDir.resolve("trip_mimic.bbmodel"), "{}");
        Files.writeString(modelsDir.resolve("trip_tremorzilla.bbmodel"), "{}");

        DynamicRegistryScanner scanner = new DynamicRegistryScanner(pluginsDir);
        var snap = scanner.scanDirectories(Map.of("MythicMobs", "ENABLED:5.14.0"));

        assertEquals(2, snap.bossIds().size());
        assertTrue(snap.bossIds().contains("TRIP_BOSS_MIMIC"));
        assertTrue(snap.bossIds().contains("TRIP_BOSS_TREMORZILLA"));
        assertEquals(3, snap.mobIds().size());
        assertEquals(2, snap.skillIds().size());
        assertEquals(2, snap.modelIds().size());
        assertEquals("ENABLED:5.14.0", snap.pluginVersions().get("MythicMobs"));
    }

    @Test
    void handlesMissingPluginDirectoriesGracefully(@TempDir Path emptyPluginsDir) {
        DynamicRegistryScanner scanner = new DynamicRegistryScanner(emptyPluginsDir);
        var snap = scanner.scanDirectories(Map.of());
        assertTrue(snap.bossIds().isEmpty());
        assertTrue(snap.mobIds().isEmpty());
        assertTrue(snap.skillIds().isEmpty());
        assertTrue(snap.modelIds().isEmpty());
    }
}
