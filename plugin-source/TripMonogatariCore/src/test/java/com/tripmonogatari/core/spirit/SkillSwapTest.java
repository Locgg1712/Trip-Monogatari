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
}
