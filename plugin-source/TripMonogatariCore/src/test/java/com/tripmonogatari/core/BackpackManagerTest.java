package com.tripmonogatari.core;

import com.tripmonogatari.core.survival.BackpackManager;
import org.bukkit.Material;
import org.junit.jupiter.api.Test;

import java.util.Arrays;
import java.util.HashSet;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

class BackpackManagerTest {

    @Test
    void upgradeTiersScaleGenerouslyFrom9To180Across4Pages() {
        assertEquals(6, BackpackManager.TIERS.size());
        int[] expectedSlots = {9, 18, 27, 45, 90, 180};
        int[] expectedPages = {1, 1, 1, 1, 2, 4};

        for (int i = 0; i < expectedSlots.length; i++) {
            assertEquals(expectedSlots[i], BackpackManager.TIERS.get(i).slots());
            assertEquals(expectedPages[i], BackpackManager.pagesForSlots(expectedSlots[i]));
        }
        assertNull(BackpackManager.nextTierFor(180), "180 slots is max Tier VI");
    }

    @Test
    void fiveSharedSkinsPlusElevenUniqueTier6SkinsEqualSixteen() {
        Set<String> sharedSkins = new HashSet<>();
        for (int i = 0; i < 5; i++) {
            sharedSkins.add(BackpackManager.TIERS.get(i).sharedSkinId());
        }
        assertEquals(5, sharedSkins.size());

        assertEquals(11, BackpackManager.TIER6_VARIANTS.size());
        Set<Material> catalysts = new HashSet<>();
        Set<String> tier6Skins = new HashSet<>();
        for (var v : BackpackManager.TIER6_VARIANTS) {
            assertTrue(catalysts.add(v.catalyst()), "Duplicate Tier VI catalyst: " + v.catalyst());
            assertTrue(tier6Skins.add(v.skinId()), "Duplicate Tier VI skin: " + v.skinId());
            assertFalse(sharedSkins.contains(v.skinId()), "Tier VI skin overlaps shared tier: " + v.skinId());
        }
        assertEquals(16, sharedSkins.size() + tier6Skins.size());
    }

    @Test
    void craftingTableSurroundRecipesMatchTiersIIThroughVI() {
        Material[] iron8 = new Material[8];
        Arrays.fill(iron8, Material.IRON_INGOT);
        var m2 = BackpackManager.matchCraftingUpgrade(9, iron8);
        assertNotNull(m2);
        assertEquals(2, m2.targetTier());
        assertEquals(18, m2.targetSlots());
        assertEquals("scavenger_default", m2.targetSkinId());

        Material[] gold8 = new Material[8];
        Arrays.fill(gold8, Material.GOLD_INGOT);
        var m3 = BackpackManager.matchCraftingUpgrade(18, gold8);
        assertNotNull(m3);
        assertEquals(27, m3.targetSlots());

        Material[] diamond8 = new Material[8];
        Arrays.fill(diamond8, Material.DIAMOND);
        var m4 = BackpackManager.matchCraftingUpgrade(27, diamond8);
        assertNotNull(m4);
        assertEquals(45, m4.targetSlots());

        Material[] netherite8 = new Material[8];
        Arrays.fill(netherite8, Material.NETHERITE_INGOT);
        var m5 = BackpackManager.matchCraftingUpgrade(45, netherite8);
        assertNotNull(m5);
        assertEquals(90, m5.targetSlots());

        // Tier V -> VI: 3 Nether Stars + 1 unique catalyst -> matching Tier VI skin (180 slots)
        for (var v : BackpackManager.TIER6_VARIANTS) {
            Material[] tier6Outer = {
                Material.NETHER_STAR, Material.NETHER_STAR, Material.NETHER_STAR,
                v.catalyst(), Material.AIR, Material.AIR, Material.AIR, Material.AIR
            };
            var m6 = BackpackManager.matchCraftingUpgrade(90, tier6Outer);
            assertNotNull(m6, "Expected match for Tier VI catalyst " + v.catalyst());
            assertEquals(6, m6.targetTier());
            assertEquals(180, m6.targetSlots());
            assertEquals(v.skinId(), m6.targetSkinId());
        }

        // Reject incomplete star count (only 2 stars)
        Material[] only2Stars = {
            Material.NETHER_STAR, Material.NETHER_STAR, Material.AIR,
            Material.TRIDENT, Material.AIR, Material.AIR, Material.AIR, Material.AIR
        };
        assertNull(BackpackManager.matchCraftingUpgrade(90, only2Stars));
    }

    @Test
    void normalizeSlotsClampsProperly() {
        assertEquals(9, BackpackManager.normalizeSlots(0));
        assertEquals(18, BackpackManager.normalizeSlots(18));
        assertEquals(27, BackpackManager.normalizeSlots(30));
        assertEquals(45, BackpackManager.normalizeSlots(45));
        assertEquals(90, BackpackManager.normalizeSlots(90));
        assertEquals(180, BackpackManager.normalizeSlots(180));
        assertEquals(180, BackpackManager.normalizeSlots(250));
    }
}
