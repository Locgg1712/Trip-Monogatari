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

    @Test void mapsDirectionalKeysAndKeepsBareFForOffhand() {
        // Bare F stays normal Vanilla offhand swap (0)
        assertEquals(0, SpiritSoulListener.skillTrigger(false, false, false, false, false));
        // Shift + F -> Slot 1
        assertEquals(11, SpiritSoulListener.skillTrigger(true, false, false, false, false));
        // S + F -> Slot 2
        assertEquals(12, SpiritSoulListener.skillTrigger(false, false, true, false, false));
        // W + F -> Slot 3
        assertEquals(13, SpiritSoulListener.skillTrigger(false, true, false, false, false));
        // Shift + A + F -> Slot 2, Shift + D + F -> Slot 3
        assertEquals(12, SpiritSoulListener.skillTrigger(true, false, false, true, false));
        assertEquals(13, SpiritSoulListener.skillTrigger(true, false, false, false, true));
    }
}
