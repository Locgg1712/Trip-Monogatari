package com.tripmonogatari.core;

import com.tripmonogatari.core.boss.BossScalingCalculator;
import com.tripmonogatari.core.curios.CuriosGuiManager.CurioSlot;
import org.junit.jupiter.api.Test;

import static com.tripmonogatari.core.curios.CuriosGuiManager.isCuriosPouchComponentString;
import static org.junit.jupiter.api.Assertions.*;

class CuriosRulesTest {

    @Test
    void curioSlotLookupByGuiIndexAndIdIsComplete() {
        assertEquals(6, CurioSlot.values().length);
        assertEquals(CurioSlot.HEAD, CurioSlot.byGuiIndex(10));
        assertEquals(CurioSlot.NECKLACE, CurioSlot.byGuiIndex(11));
        assertEquals(CurioSlot.RING, CurioSlot.byGuiIndex(12));
        assertEquals(CurioSlot.BELT, CurioSlot.byGuiIndex(14));
        assertEquals(CurioSlot.HANDS, CurioSlot.byGuiIndex(15));
        assertEquals(CurioSlot.BOOTS, CurioSlot.byGuiIndex(16));
        assertNull(CurioSlot.byGuiIndex(13));
        assertNull(CurioSlot.byGuiIndex(0));

        for (CurioSlot slot : CurioSlot.values()) {
            assertEquals(slot, CurioSlot.byId(slot.id));
            assertEquals(slot, CurioSlot.byId(slot.id.toUpperCase()));
        }
        assertNull(CurioSlot.byId("cape"));
    }

    @Test
    void curiosPouchComponentParsingHandlesValidAndSpoofedStrings() {
        assertTrue(isCuriosPouchComponentString("[minecraft:custom_data={\"trip_monogatari:item\":\"curios_pouch\"}]"));
        assertTrue(isCuriosPouchComponentString("[minecraft:custom_data={'trip_monogatari:item': 'curios_pouch'}]"));
        assertTrue(isCuriosPouchComponentString("[minecraft:custom_data={trip_monogatari:item:\"curios_pouch\",extra:1}]"));
        assertFalse(isCuriosPouchComponentString(null));
        assertFalse(isCuriosPouchComponentString(""));
        assertFalse(isCuriosPouchComponentString("[minecraft:custom_name='\"trip_monogatari:item\":\"curios_pouch\"']"));
        assertFalse(isCuriosPouchComponentString("[minecraft:custom_data={note:\"other\"}]"));
        assertFalse(isCuriosPouchComponentString("[minecraft:custom_data={\"trip_monogatari:item\":\"other_pouch\"}]"));
        assertFalse(isCuriosPouchComponentString("[minecraft:custom_data={unclosed:1"));
    }

    @Test
    void curiosPouchComponentParsingHandlesNestedBracesInsideCustomData() {
        String nested = "[minecraft:custom_data={meta:{label:\"a}b\"},\"trip_monogatari:item\":\"curios_pouch\"}]";
        assertTrue(isCuriosPouchComponentString(nested));
    }

    @Test
    void curiosB2StatCapsLeaveHpAndDamageOpenWhileClampingArmorSpeedLuckReach() {
        assertEquals(20.0, BossScalingCalculator.clampStat(20.0, 0.0), 1e-6);
        assertEquals(15.0, BossScalingCalculator.clampStat(15.0, 0.0), 1e-6);
        assertEquals(6.0, BossScalingCalculator.clampStat(12.0, 6.0), 1e-6);
        assertEquals(0.20, BossScalingCalculator.clampStat(0.45, 0.20), 1e-6);
        assertEquals(4.0, BossScalingCalculator.clampStat(9.0, 4.0), 1e-6);
        assertEquals(0.5, BossScalingCalculator.clampStat(2.0, 0.5), 1e-6);
    }
}
