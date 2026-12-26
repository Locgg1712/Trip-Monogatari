package com.tripmonogatari.core.spirit;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.assertEquals;

class SkillSwapTest {
    @Test void wrapsSkillSelection() {
        assertEquals(1, SpiritSoulListener.selectedSlot(0, 0));
        assertEquals(2, SpiritSoulListener.selectedSlot(2, 0));
        assertEquals(1, SpiritSoulListener.selectedSlot(3, 1));
        assertEquals(3, SpiritSoulListener.selectedSlot(1, -1));
    }

    @Test void ignoresNonAdjacentHotbarChanges() {
        assertEquals(0, SpiritSoulListener.wheelStep(1, 5));
        assertEquals(1, SpiritSoulListener.wheelStep(8, 0));
        assertEquals(-1, SpiritSoulListener.wheelStep(0, 8));
    }
}
