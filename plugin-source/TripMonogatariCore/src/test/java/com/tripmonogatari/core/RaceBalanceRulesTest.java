package com.tripmonogatari.core;

import com.tripmonogatari.core.character.ElementType;
import com.tripmonogatari.core.character.RaceBalanceRules;
import com.tripmonogatari.core.character.RaceType;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class RaceBalanceRulesTest {

    @Test
    void raceAndElementCountsMatchV02Specification() {
        assertEquals(8, RaceType.values().length);
        assertEquals(9, ElementType.values().length);
        assertEquals(72, RaceType.values().length * ElementType.values().length);
    }

    @Test
    void humanCooldownReductionApplies15PercentWith8SecondFloor() {
        // Holy Ray: 12s * 0.85 = 10.2s (above 8s floor)
        assertEquals(10_200L, RaceBalanceRules.computeElementCooldownMs(12_000L, RaceType.HUMAN, 0.85, 8_000L));
        // Earth Stone Guard: 22s * 0.85 = 18.7s
        assertEquals(18_700L, RaceBalanceRules.computeElementCooldownMs(22_000L, RaceType.HUMAN, 0.85, 8_000L));
        // Hypothetical 9s * 0.85 = 7.65s -> clamped up to 8.0s floor
        assertEquals(8_000L, RaceBalanceRules.computeElementCooldownMs(9_000L, RaceType.HUMAN, 0.85, 8_000L));
        // Non-human retains base cooldown
        assertEquals(12_000L, RaceBalanceRules.computeElementCooldownMs(12_000L, RaceType.ELF, 0.85, 8_000L));
    }

    @Test
    void beastkinOpeningBonusAppliesOnlyToOrdinaryMobsAbove80PercentHp() {
        // Ordinary mob at 90% HP -> +12%
        assertEquals(1.12, RaceBalanceRules.beastkinOpeningMultiplier(RaceType.BEASTKIN, true, 90.0, 100.0, 0.12, 0.80), 0.001);
        // Ordinary mob at exactly 80% HP -> no bonus
        assertEquals(1.0, RaceBalanceRules.beastkinOpeningMultiplier(RaceType.BEASTKIN, true, 80.0, 100.0, 0.12, 0.80), 0.001);
        // Boss / Mini-Boss at 100% HP -> strictly excluded
        assertEquals(1.0, RaceBalanceRules.beastkinOpeningMultiplier(RaceType.BEASTKIN, false, 1000.0, 1000.0, 0.12, 0.80), 0.001);
        // Non-Beastkin -> no bonus
        assertEquals(1.0, RaceBalanceRules.beastkinOpeningMultiplier(RaceType.HUMAN, true, 95.0, 100.0, 0.12, 0.80), 0.001);
    }

    @Test
    void nonStackingRuleTakesStrongestInsteadOfAdding() {
        assertEquals(0.24, RaceBalanceRules.strongestOnlyReduction(0.20, 0.24), 0.001);
        assertEquals(0.75, RaceBalanceRules.strongestOnlyReduction(0.50, 0.90), 0.001);
    }

    @Test
    void bossAndPvpSkillSafeguardsReduceCoefficientsAndCc() {
        assertEquals(4.0, RaceBalanceRules.scaleSkillDamage(8.0, true, false, 0.50, 0.50), 0.001);
        assertEquals(4.0, RaceBalanceRules.scaleSkillDamage(8.0, false, true, 0.50, 0.50), 0.001);
        assertEquals(0, RaceBalanceRules.scaleControlDurationTicks(60, true, false, 0.50, 0.50, true));
        assertEquals(30, RaceBalanceRules.scaleControlDurationTicks(60, true, false, 0.50, 0.50, false));
        assertEquals(30, RaceBalanceRules.scaleControlDurationTicks(60, false, true, 0.50, 0.50, true));
    }
}
