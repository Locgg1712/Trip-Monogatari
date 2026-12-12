package com.tripmonogatari.core;

import com.tripmonogatari.core.boss.BossScalingCalculator;
import com.tripmonogatari.core.boss.BossScalingCalculator.BossTier;
import org.junit.jupiter.api.Test;

import java.util.Map;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

class BossScalingCalculatorTest {

    @Test
    void soloBossKeepsBaseHealthAndWorldSoloFactorApplies() {
        assertEquals(2600.0, BossScalingCalculator.scaledMaxHealth(2600.0, 1, BossTier.WORLD_BOSS, 10), 0.001);
        assertEquals(850.0, BossScalingCalculator.scaledMaxHealth(850.0, 1, BossTier.DUNGEON_BOSS, 10), 0.001);
        // V3 World Boss Solo Factor (0.75x HP, 0.85x DMG when N=1)
        assertEquals(1950.0, BossScalingCalculator.scaledMaxHealth(2600.0, 1, BossTier.WORLD_BOSS.hpCoeffA, BossTier.WORLD_BOSS.hpExponentB, 10, 0.75), 0.001);
        assertEquals(17.0, BossScalingCalculator.scaledDamage(20.0, 1, BossTier.WORLD_BOSS.dmgPerExtraPlayer, 6, 0.85), 0.001);
    }

    @Test
    void diminishingReturnScalingIncreasesSubLinearlyAndCapsAtMaxPlayers() {
        double hp1 = BossScalingCalculator.scaledMaxHealth(1000.0, 1, BossTier.WORLD_BOSS, 10);
        double hp2 = BossScalingCalculator.scaledMaxHealth(1000.0, 2, BossTier.WORLD_BOSS, 10);
        double hp4 = BossScalingCalculator.scaledMaxHealth(1000.0, 4, BossTier.WORLD_BOSS, 10);
        double hp6 = BossScalingCalculator.scaledMaxHealth(1000.0, 6, BossTier.WORLD_BOSS, 10);
        double hp10 = BossScalingCalculator.scaledMaxHealth(1000.0, 10, BossTier.WORLD_BOSS, 10);
        double hp20 = BossScalingCalculator.scaledMaxHealth(1000.0, 20, BossTier.WORLD_BOSS, 10);

        // Formula: 1000 * (1 + 0.65 * (N - 1)^0.75)
        assertEquals(1000.0, hp1, 0.001);
        assertEquals(1650.0, hp2, 0.001);
        assertTrue(hp4 < 2950.0, "4-player scaling must stay below old linear 1+0.60*3=2.8x? Actually 1+0.65*3^0.75=2.48x < 2.8x");
        assertTrue(hp6 < hp10 && hp10 < 1000.0 * 7.0);
        assertEquals(hp10, hp20, 0.001);
    }

    @Test
    void preservedHealthMaintainsExactRatioMidFight() {
        double current = BossScalingCalculator.preservedCurrentHealth(500.0, 1000.0, 2000.0);
        assertEquals(1000.0, current, 0.001);
    }

    @Test
    void damageScalingCapsAtSixExtraPlayers() {
        double dmg7 = BossScalingCalculator.scaledDamage(20.0, 7, BossTier.WORLD_BOSS, 6);
        double dmg15 = BossScalingCalculator.scaledDamage(20.0, 15, BossTier.WORLD_BOSS, 6);
        assertEquals(29.6, dmg7, 0.001);
        assertEquals(dmg7, dmg15, 0.001);
    }

    @Test
    void eligibleContributorsFiltersLeechersAndSortsDescending() {
        UUID a = UUID.randomUUID();
        UUID b = UUID.randomUUID();
        UUID leech = UUID.randomUUID();

        var list = BossScalingCalculator.eligibleContributors(
            Map.of(a, 600.0, b, 360.0, leech, 40.0),
            0.10
        );
        assertEquals(2, list.size());
        assertEquals(a, list.get(0).getKey());
        assertEquals(b, list.get(1).getKey());
    }

    @Test
    void curiosStatCapClampsHighStackedValues() {
        assertEquals(12.0, BossScalingCalculator.clampStat(24.0, 12.0), 0.001);
        assertEquals(6.0, BossScalingCalculator.clampStat(6.0, 12.0), 0.001);
        // <= 0 disables cap (uncapped HP & attack damage)
        assertEquals(24.0, BossScalingCalculator.clampStat(24.0, 0.0), 0.001);
        assertEquals(12.5, BossScalingCalculator.clampStat(12.5, -1.0), 0.001);
    }
}
