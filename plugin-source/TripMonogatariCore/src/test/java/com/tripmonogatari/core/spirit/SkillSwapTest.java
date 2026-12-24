package com.tripmonogatari.core.spirit;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.assertEquals;

class SkillSwapTest {
    @Test void mapsMovementToExistingTriggers() {
        assertEquals(11, SpiritSoulListener.skillTrigger(false, false));
        assertEquals(12, SpiritSoulListener.skillTrigger(true, false));
        assertEquals(13, SpiritSoulListener.skillTrigger(false, true));
        assertEquals(12, SpiritSoulListener.skillTrigger(true, true));
    }

    @Test void mapsFastKeysAndSwapOnlyMode() {
        // Default fast mode: F -> 11, Shift+F -> 12, S+F -> 13, Shift+A/D+F -> 12/13
        assertEquals(11, SpiritSoulListener.skillTrigger(false, false, false, false, false));
        assertEquals(12, SpiritSoulListener.skillTrigger(true, false, false, false, false));
        assertEquals(13, SpiritSoulListener.skillTrigger(false, true, false, false, false));
        assertEquals(13, SpiritSoulListener.skillTrigger(true, true, false, false, false));
        assertEquals(12, SpiritSoulListener.skillTrigger(true, false, true, false, false));
        assertEquals(13, SpiritSoulListener.skillTrigger(true, false, false, true, false));

        // Optional fSwapOnly mode: bare F stays offhand swap (0)
        assertEquals(0, SpiritSoulListener.skillTrigger(false, false, false, false, true));
        assertEquals(11, SpiritSoulListener.skillTrigger(true, false, false, false, true));
        assertEquals(12, SpiritSoulListener.skillTrigger(true, false, true, false, true));
        assertEquals(13, SpiritSoulListener.skillTrigger(true, false, false, true, true));
        assertEquals(13, SpiritSoulListener.skillTrigger(true, true, false, false, true));
        assertEquals(12, SpiritSoulListener.skillTrigger(false, true, false, false, true));
    }
}
