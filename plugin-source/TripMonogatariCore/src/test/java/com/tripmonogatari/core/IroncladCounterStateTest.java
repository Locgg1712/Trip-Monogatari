package com.tripmonogatari.core;

import com.tripmonogatari.core.curios.IroncladCounterState;
import org.junit.jupiter.api.Test;

import java.util.UUID;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

final class IroncladCounterStateTest {

    @Test
    void reachesMaxThreeStacksWithPerAttackerIcdAndTriggersTenSecondCooldown() {
        IroncladCounterState state = new IroncladCounterState();
        UUID mobA = UUID.randomUUID();
        UUID mobB = UUID.randomUUID();

        // Hit 1 gains stack 1; repeat hit within 1.5s from same mob is ignored
        assertEquals(1, state.onValidDamageTaken(mobA, 1_000L));
        assertEquals(-1, state.onValidDamageTaken(mobA, 2_000L));
        assertEquals(1, state.getActiveStacks(2_100L));

        // Different mob can grant stack 2 immediately without waiting on mobA's ICD
        assertEquals(2, state.onValidDamageTaken(mobB, 2_200L));

        // After 1.5s from mobA's first hit, mobA grants stack 3 (max)
        assertEquals(3, state.onValidDamageTaken(mobA, 2_600L));
        assertTrue(state.tryConsumeForCounter(2_600L));
        assertTrue(state.isOnCooldown(12_599L));
    }

    @Test
    void consumeStartsTenSecondCooldownAndBlocksChargingDuringCooldown() {
        IroncladCounterState state = new IroncladCounterState();
        UUID mobA = UUID.randomUUID();
        UUID mobB = UUID.randomUUID();
        UUID mobC = UUID.randomUUID();

        assertEquals(1, state.onValidDamageTaken(mobA, 1_000L));
        assertEquals(2, state.onValidDamageTaken(mobB, 1_100L));
        assertEquals(3, state.onValidDamageTaken(mobC, 1_200L));

        assertTrue(state.tryConsumeForCounter(2_000L));
        assertEquals(0, state.getActiveStacks(2_000L));
        assertTrue(state.isOnCooldown(11_999L));
        assertEquals(-1, state.onValidDamageTaken(mobA, 5_000L));

        assertFalse(state.isOnCooldown(12_000L));
        assertEquals(1, state.onValidDamageTaken(mobA, 12_000L));
    }

    @Test
    void stacksExpireAfterTenSecondsUnlessRefreshed() {
        IroncladCounterState state = new IroncladCounterState();
        UUID mobA = UUID.randomUUID();
        UUID mobB = UUID.randomUUID();

        assertEquals(1, state.onValidDamageTaken(mobA, 1_000L));
        assertEquals(2, state.onValidDamageTaken(mobB, 6_000L)); // refreshes expiry to 16_000L
        assertEquals(2, state.getActiveStacks(15_999L));
        assertEquals(0, state.getActiveStacks(16_000L));
        assertFalse(state.tryConsumeForCounter(16_000L));
    }

    @Test
    void unequipClearsStacksButPreservesActiveCooldown() {
        IroncladCounterState state = new IroncladCounterState();
        UUID mobA = UUID.randomUUID();
        UUID mobB = UUID.randomUUID();
        UUID mobC = UUID.randomUUID();

        state.onValidDamageTaken(mobA, 1_000L);
        state.onValidDamageTaken(mobB, 1_100L);
        state.onUnequip();
        assertEquals(0, state.getActiveStacks(1_200L));

        // Discharge then unequip: cooldown must stay enforced
        state.onValidDamageTaken(mobA, 2_000L);
        state.onValidDamageTaken(mobB, 2_100L);
        state.onValidDamageTaken(mobC, 2_200L);
        assertTrue(state.tryConsumeForCounter(3_000L));
        state.onUnequip();
        assertTrue(state.isOnCooldown(8_000L));
        assertEquals(-1, state.onValidDamageTaken(mobA, 8_500L));

        state.resetAll();
        assertFalse(state.isOnCooldown(8_500L));
    }
}
