package com.tripmonogatari.core;

import com.tripmonogatari.core.wildlife.RibbitInstrument;
import com.tripmonogatari.core.wildlife.RibbitProfession;
import com.tripmonogatari.core.wildlife.WildlifeBehaviorLogic;
import com.tripmonogatari.core.wildlife.WildlifeType;
import org.bukkit.Material;
import org.junit.jupiter.api.Test;

import java.util.HashSet;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class QuirkyWildlifeTest {

    @Test
    void stealableFoodAllowsPlainVanillaAndProtectsValuableOrCustomItems() {
        assertTrue(WildlifeBehaviorLogic.isStealableFood(Material.BREAD, false, false, false));
        assertTrue(WildlifeBehaviorLogic.isStealableFood(Material.COOKED_BEEF, false, false, false));
        assertTrue(WildlifeBehaviorLogic.isStealableFood(Material.SWEET_BERRIES, false, false, false));

        // Reject custom, renamed, enchanted, non-edible, and high-value foods
        assertFalse(WildlifeBehaviorLogic.isStealableFood(Material.BREAD, true, false, false));
        assertFalse(WildlifeBehaviorLogic.isStealableFood(Material.BREAD, false, true, false));
        assertFalse(WildlifeBehaviorLogic.isStealableFood(Material.BREAD, false, false, true));
        assertFalse(WildlifeBehaviorLogic.isStealableFood(Material.GOLDEN_APPLE, false, false, false));
        assertFalse(WildlifeBehaviorLogic.isStealableFood(Material.ENCHANTED_GOLDEN_APPLE, false, false, false));
        assertFalse(WildlifeBehaviorLogic.isStealableFood(Material.CHORUS_FRUIT, false, false, false));
        assertFalse(WildlifeBehaviorLogic.isStealableFood(Material.ROTTEN_FLESH, false, false, false));
        assertFalse(WildlifeBehaviorLogic.isStealableFood(Material.DIAMOND_SWORD, false, false, false));
        assertFalse(WildlifeBehaviorLogic.isStealableFood(null, false, false, false));
    }

    @Test
    void crowShinyAndTamingBribeTablesMatchSpec() {
        assertTrue(WildlifeBehaviorLogic.isCrowShinyItem(Material.GOLD_NUGGET, false));
        assertTrue(WildlifeBehaviorLogic.isCrowShinyItem(Material.AMETHYST_SHARD, false));
        assertFalse(WildlifeBehaviorLogic.isCrowShinyItem(Material.GOLD_NUGGET, true));
        assertFalse(WildlifeBehaviorLogic.isCrowShinyItem(Material.DIRT, false));

        assertTrue(WildlifeBehaviorLogic.isTamingOrBribeItem(WildlifeType.RACCOON, Material.EGG));
        assertTrue(WildlifeBehaviorLogic.isTamingOrBribeItem(WildlifeType.RACCOON, Material.SWEET_BERRIES));
        assertFalse(WildlifeBehaviorLogic.isTamingOrBribeItem(WildlifeType.RACCOON, Material.COD));

        assertTrue(WildlifeBehaviorLogic.isTamingOrBribeItem(WildlifeType.SEAGULL, Material.COD));
        assertTrue(WildlifeBehaviorLogic.isTamingOrBribeItem(WildlifeType.SEAGULL, Material.SALMON));
        assertFalse(WildlifeBehaviorLogic.isTamingOrBribeItem(WildlifeType.SEAGULL, Material.PUMPKIN_SEEDS));

        assertTrue(WildlifeBehaviorLogic.isTamingOrBribeItem(WildlifeType.CROW, Material.PUMPKIN_SEEDS));
        assertFalse(WildlifeBehaviorLogic.isTamingOrBribeItem(WildlifeType.CROW, Material.EGG));
    }

    @Test
    void cooldownAndHardWorldCapEnforcementAreExact() {
        assertTrue(WildlifeBehaviorLogic.canTriggerCooldown(10_000L, 0L, 60_000L));
        assertFalse(WildlifeBehaviorLogic.canTriggerCooldown(50_000L, 10_000L, 60_000L));
        assertTrue(WildlifeBehaviorLogic.canTriggerCooldown(70_000L, 10_000L, 60_000L));

        assertTrue(WildlifeBehaviorLogic.shouldSpawnInWorld(0, 10, 0.15, 0.28));
        assertFalse(WildlifeBehaviorLogic.shouldSpawnInWorld(10, 10, 0.01, 1.0));
        assertFalse(WildlifeBehaviorLogic.shouldSpawnInWorld(12, 10, 0.0, 1.0));
        assertFalse(WildlifeBehaviorLogic.shouldSpawnInWorld(5, 10, 0.28, 0.28));
    }

    @Test
    void poseModelKeysBiomeMatchingAndTypeLookupWork() {
        assertEquals("entity/wildlife/raccoon_idle", WildlifeBehaviorLogic.modelKeyForState(WildlifeType.RACCOON, false));
        assertEquals("entity/wildlife/raccoon_wash", WildlifeBehaviorLogic.modelKeyForState(WildlifeType.RACCOON, true));
        assertEquals("entity/wildlife/seagull_fly", WildlifeBehaviorLogic.modelKeyForState(WildlifeType.SEAGULL, true));
        assertEquals("entity/wildlife/crow_fly", WildlifeBehaviorLogic.modelKeyForState(WildlifeType.CROW, true));

        assertTrue(WildlifeBehaviorLogic.isBiomeMatch(WildlifeType.RACCOON, "forest"));
        assertTrue(WildlifeBehaviorLogic.isBiomeMatch(WildlifeType.SEAGULL, "stony_shore"));
        assertTrue(WildlifeBehaviorLogic.isBiomeMatch(WildlifeType.SEAGULL, "beach"));
        assertTrue(WildlifeBehaviorLogic.isBiomeMatch(WildlifeType.CROW, "dark_forest"));
        assertFalse(WildlifeBehaviorLogic.isBiomeMatch(WildlifeType.RACCOON, "crimson_forest"));
        assertFalse(WildlifeBehaviorLogic.isBiomeMatch(WildlifeType.CROW, "the_end"));
        assertFalse(WildlifeBehaviorLogic.isBiomeMatch(WildlifeType.SEAGULL, "desert"));

        assertEquals(WildlifeType.RACCOON, WildlifeType.fromKey("raccoon"));
        assertEquals(WildlifeType.SEAGULL, WildlifeType.fromKey("SEAGULL"));
        assertEquals(WildlifeType.CROW, WildlifeType.fromKey("Crow"));
        assertNull(WildlifeType.fromKey("unknown"));
    }

    @Test
    void ribbitProfessionsInstrumentsUmbrellaAndClusterRulesWork() {
        assertEquals(RibbitProfession.NITWIT, RibbitProfession.fromKey("nitwit"));
        assertEquals(RibbitProfession.SORCERER, RibbitProfession.fromKey("SORCERER"));
        assertNull(RibbitProfession.fromKey("missing"));
        assertEquals(5, RibbitProfession.values().length);

        List<RibbitInstrument> band = WildlifeBehaviorLogic.assignBandInstruments(4);
        assertEquals(4, band.size());
        assertEquals(4, new HashSet<>(band).size());

        for (RibbitInstrument inst : RibbitInstrument.values()) {
            for (int step = 0; step < 16; step++) {
                float pitch = WildlifeBehaviorLogic.computeBandBeatPitch(inst, step);
                assertTrue(pitch == 0f || (pitch >= 0.5f && pitch <= 2.0f), "Pitch out of bounds: " + pitch);
            }
        }

        assertTrue(WildlifeBehaviorLogic.isSwampBiome("swamp"));
        assertTrue(WildlifeBehaviorLogic.isSwampBiome("mangrove_swamp"));
        assertTrue(WildlifeBehaviorLogic.isSwampBiome("orchid_swamp"));
        assertFalse(WildlifeBehaviorLogic.isSwampBiome("desert"));

        assertTrue(WildlifeBehaviorLogic.shouldDeployUmbrella(true, 0.0, 0.0, true));
        assertTrue(WildlifeBehaviorLogic.shouldDeployUmbrella(false, 2.1, -0.1, false));
        assertTrue(WildlifeBehaviorLogic.shouldDeployUmbrella(false, 0.5, -0.45, false));
        assertFalse(WildlifeBehaviorLogic.shouldDeployUmbrella(false, 0.0, 0.0, true));

        assertEquals(0f, WildlifeBehaviorLogic.computeWalkSwingRad(10, false, 0.5f));
        assertNotEquals(0f, WildlifeBehaviorLogic.computeWalkSwingRad(5, true, 0.5f));
        assertTrue(Math.abs(WildlifeBehaviorLogic.computeWingFlapRad(3, true)) <= 0.69f);
        assertEquals(1.25f, WildlifeBehaviorLogic.computeWingFlapRad(3, false));

        assertTrue(WildlifeBehaviorLogic.canSpawnRibbitCluster(0, 12, 100.0 * 100.0, 64.0));
        assertFalse(WildlifeBehaviorLogic.canSpawnRibbitCluster(10, 12, 100.0 * 100.0, 64.0));
        assertFalse(WildlifeBehaviorLogic.canSpawnRibbitCluster(0, 12, 30.0 * 30.0, 64.0));
    }
}
