package com.tripmonogatari.core;

import com.tripmonogatari.core.equipment.EquipmentSetBonusListener;
import com.tripmonogatari.core.equipment.SmithingEquipmentListener;
import org.bukkit.Material;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class SmithingEquipmentTest {

    @Test
    void templateDuplicationRequires7DiamondsAndExactBranchCatalyst() {
        Material[] echoGrid = {
            Material.DIAMOND, Material.NETHERITE_UPGRADE_SMITHING_TEMPLATE, Material.DIAMOND,
            Material.DIAMOND, Material.SCULK_CATALYST, Material.DIAMOND,
            Material.DIAMOND, Material.DIAMOND, Material.DIAMOND
        };
        assertTrue(SmithingEquipmentListener.matchesDuplicationPattern(SmithingEquipmentListener.BRANCH_WARDEN, echoGrid));
        assertFalse(SmithingEquipmentListener.matchesDuplicationPattern(SmithingEquipmentListener.BRANCH_HELL, echoGrid));

        Material[] witherGrid = echoGrid.clone();
        witherGrid[4] = Material.WITHER_SKELETON_SKULL;
        assertTrue(SmithingEquipmentListener.matchesDuplicationPattern(SmithingEquipmentListener.BRANCH_HELL, witherGrid));

        Material[] prismGrid = echoGrid.clone();
        prismGrid[4] = Material.AMETHYST_BLOCK;
        assertTrue(SmithingEquipmentListener.matchesDuplicationPattern(SmithingEquipmentListener.BRANCH_QUARTZ, prismGrid));

        // Missing diamond fails
        Material[] badGrid = prismGrid.clone();
        badGrid[8] = Material.AIR;
        assertFalse(SmithingEquipmentListener.matchesDuplicationPattern(SmithingEquipmentListener.BRANCH_QUARTZ, badGrid));
    }

    @Test
    void all12ArmorAnd11WeaponUpgradesResolveWithNetheriteDefense20() {
        Material[] armorMats = {
            Material.NETHERITE_HELMET, Material.NETHERITE_CHESTPLATE,
            Material.NETHERITE_LEGGINGS, Material.NETHERITE_BOOTS
        };
        for (String branch : new String[]{
            SmithingEquipmentListener.BRANCH_WARDEN,
            SmithingEquipmentListener.BRANCH_HELL,
            SmithingEquipmentListener.BRANCH_QUARTZ
        }) {
            double totalDef = 0;
            for (Material m : armorMats) {
                var out = SmithingEquipmentListener.resolveSmithingOutput(branch, m);
                assertNotNull(out, "Missing armor output for " + branch + " " + m);
                assertTrue(out.isArmor());
                totalDef += out.defense();
            }
            assertEquals(20.0, totalDef, 0.001, "Total defense must equal vanilla Netherite (20)");
            // Reject diamond armor directly (must upgrade from Netherite!)
            assertNull(SmithingEquipmentListener.resolveSmithingOutput(branch, Material.DIAMOND_CHESTPLATE));
        }

        // Verify all 11 weapons/tools
        assertEquals("echo_greatsword", SmithingEquipmentListener.resolveSmithingOutput("warden", Material.NETHERITE_SWORD).itemId());
        assertEquals("sonic_hammer", SmithingEquipmentListener.resolveSmithingOutput("warden", Material.NETHERITE_AXE).itemId());
        assertEquals("sculk_pickaxe", SmithingEquipmentListener.resolveSmithingOutput("warden", Material.NETHERITE_PICKAXE).itemId());

        assertEquals("witherblade", SmithingEquipmentListener.resolveSmithingOutput("hell", Material.NETHERITE_SWORD).itemId());
        assertEquals("soul_reaper", SmithingEquipmentListener.resolveSmithingOutput("hell", Material.NETHERITE_HOE).itemId());
        assertEquals("infernal_axe", SmithingEquipmentListener.resolveSmithingOutput("hell", Material.NETHERITE_AXE).itemId());
        assertEquals("hell_pickaxe", SmithingEquipmentListener.resolveSmithingOutput("hell", Material.NETHERITE_PICKAXE).itemId());

        assertEquals("prismatic_sword", SmithingEquipmentListener.resolveSmithingOutput("quartz", Material.NETHERITE_SWORD).itemId());
        assertEquals("crystal_rapier", SmithingEquipmentListener.resolveSmithingOutput("quartz", Material.DIAMOND_SWORD).itemId());
        assertEquals("quartz_bow", SmithingEquipmentListener.resolveSmithingOutput("quartz", Material.BOW).itemId());
        assertEquals("prism_pickaxe", SmithingEquipmentListener.resolveSmithingOutput("quartz", Material.NETHERITE_PICKAXE).itemId());
    }

    @Test
    void fullSetBonusRequiresExact4OfSameBranch() {
        assertEquals("warden", EquipmentSetBonusListener.resolveFullSet("warden", "warden", "warden", "warden"));
        assertEquals("hell", EquipmentSetBonusListener.resolveFullSet("hell", "hell", "hell", "hell"));
        assertEquals("quartz", EquipmentSetBonusListener.resolveFullSet("quartz", "quartz", "quartz", "quartz"));
        // Reject 3+1 and 2+2 mixed sets
        assertNull(EquipmentSetBonusListener.resolveFullSet("warden", "warden", "warden", "hell"));
        assertNull(EquipmentSetBonusListener.resolveFullSet("hell", "hell", "quartz", "quartz"));
        assertNull(EquipmentSetBonusListener.resolveFullSet("warden", "warden", "warden", null));
    }
}
