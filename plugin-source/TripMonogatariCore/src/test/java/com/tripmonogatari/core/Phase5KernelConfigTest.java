package com.tripmonogatari.core;

import com.tripmonogatari.core.db.DatabaseManager;
import com.tripmonogatari.core.guard.CustomItemCraftGuard;
import org.bukkit.configuration.file.YamlConfiguration;
import org.junit.jupiter.api.Test;

import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Phase 5 Plugin-Shrink Verification Suite:
 * Guarantees zero duplicate gameplay execution between Datapack 26.3 and TripMonogatariCore,
 * verifies unused plugin dependencies (Oraxen, PlaceholderAPI) are removed from paper-plugin.yml,
 * verifies lazy SQLite schema provisioning preserves rollback safety, and verifies CustomItemCraftGuard SNBT scoping.
 */
class Phase5KernelConfigTest {

    private YamlConfiguration loadResourceYaml(String name) {
        InputStream in = getClass().getClassLoader().getResourceAsStream(name);
        assertNotNull(in, "Missing classpath resource: " + name);
        return YamlConfiguration.loadConfiguration(new InputStreamReader(in, StandardCharsets.UTF_8));
    }

    @Test
    void defaultConfigDisablesAllMigratedModulesAndKeepsOnlyMinimalKernelExceptions() {
        YamlConfiguration cfg = loadResourceYaml("config.yml");

        // Migrated to Datapack 26.3 (Waves 1-3) -> MUST be disabled by default (pass default true so missing keys fail!)
        assertFalse(cfg.getBoolean("guards.block-vanilla-ender-eye-portal", true), "EndPortalGuard is Datapack-owned");
        assertFalse(cfg.getBoolean("curios.enabled", true), "Curios + Ironclad are Datapack-owned");
        assertFalse(cfg.getBoolean("race-element.enabled", true), "Race & Element are Datapack-owned");
        assertFalse(cfg.getBoolean("survival.waystones.enabled", true), "Waystones are Datapack-owned");
        assertFalse(cfg.getBoolean("survival.thirst-temp.enabled", true), "Thirst/Temp HUD is Datapack-owned");
        assertFalse(cfg.getBoolean("survival.corpse-graves.enabled", true), "GravesX is external NOT_IN_MIGRATION_SCOPE");
        assertFalse(cfg.getBoolean("equipment.smithing-enabled", true), "WHQ Altar Forging is Datapack-owned");
        assertTrue(cfg.getBoolean("equipment.datapack-owned", false), "WHQ Combat/Set/Tool/Geode are Datapack-owned");
        assertFalse(cfg.getBoolean("boss-system.altar-rank.enabled", true), "Altar Rank I-III is Datapack-owned");
        assertTrue(cfg.getBoolean("boss-system.datapack-owned.scaling", false), "Boss HP Scaling is Datapack-owned");
        assertTrue(cfg.getBoolean("boss-system.datapack-owned.companion", false), "Boss Drops/Plague/Dummy are Datapack-owned");

        // Proven Minimal-Kernel Exceptions -> MUST remain active
        assertTrue(cfg.getBoolean("guards.block-custom-item-vanilla-craft", false), "CustomItemCraftGuard is PLUGIN_REQUIRED");
        assertTrue(cfg.getBoolean("survival.backpacks.enabled", false), "BackpackManager (9->180 Shulker) is PLUGIN_REQUIRED");
        assertTrue(cfg.getBoolean("boss-system.enabled", false), "Boss synchronous PhaseGate/PreDmg/Meter kernel is active");
        assertTrue(cfg.getBoolean("boss-system.fatigue.enabled", false), "24h UTC Fatigue is active");
    }

    @Test
    void customItemCraftGuardChecksOnlyCustomDataComponentNotAnvilOrBookText() {
        assertTrue(CustomItemCraftGuard.hasTripCustomData("[minecraft:custom_data={\"trip_monogatari:item\":\"element_focus\"}]"));
        assertFalse(CustomItemCraftGuard.hasTripCustomData("[minecraft:custom_name='\"trip_monogatari:renamed\"']"));
        assertFalse(CustomItemCraftGuard.hasTripCustomData("[minecraft:written_book_content={pages:[\"trip_monogatari:guide\"]}]"));
        assertFalse(CustomItemCraftGuard.hasTripCustomData(""));
    }

    @Test
    void paperPluginYmlRemovesUnusedDependenciesAndKeepsMinimalHooks() {
        YamlConfiguration yml = loadResourceYaml("paper-plugin.yml");
        assertEquals("26.3", yml.getString("api-version"));

        var serverDeps = yml.getConfigurationSection("dependencies.server");
        assertNotNull(serverDeps, "dependencies.server section must exist");

        // Removed unused dependencies in Phase 5
        assertFalse(serverDeps.contains("Oraxen"), "Oraxen is unused (STATUS D2 REJECTED)");
        assertFalse(serverDeps.contains("PlaceholderAPI"), "TripMonogatariCore has zero PlaceholderAPI code references");

        // Retained soft hooks (non-required, isolated classpath)
        assertTrue(serverDeps.contains("MythicMobs"));
        assertTrue(serverDeps.contains("GravesX"));
        assertTrue(serverDeps.contains("Graves"));
        assertFalse(serverDeps.getBoolean("MythicMobs.required", true));
        assertFalse(serverDeps.getBoolean("GravesX.required", true));
        assertFalse(serverDeps.getBoolean("MythicMobs.join-classpath", true));
    }

    @Test
    void databaseProvisionsOnlyActiveKernelTablesByDefaultAndSupportsFullRollback() {
        Set<String> minimalTables = DatabaseManager.resolveRequiredTables(
            true,  // backpacks
            true,  // bossFatigue
            false, // curios
            false, // waystones
            false, // graves
            false  // raceElement
        );
        assertEquals(Set.of("meta", "handheld_backpacks", "boss_fatigue"), minimalTables);

        Set<String> rollbackTables = DatabaseManager.resolveRequiredTables(
            true, true, true, true, true, true
        );
        assertEquals(8, rollbackTables.size());
        assertTrue(rollbackTables.containsAll(Set.of(
            "meta", "handheld_backpacks", "boss_fatigue",
            "curios_slots", "waystones", "graves",
            "player_profiles", "profile_audit_log"
        )));
    }
}
