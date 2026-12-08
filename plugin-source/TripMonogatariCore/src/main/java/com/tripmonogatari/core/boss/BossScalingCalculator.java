package com.tripmonogatari.core.boss;

import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.UUID;

/**
 * Pure, framework-independent mathematical engine for Trip Monogatari Boss Scaling
 * and Fair Instanced Loot distribution (per BOSS_SYSTEM_SPECIFICATION.md Section 5.3).
 */
public final class BossScalingCalculator {

    private BossScalingCalculator() {}

    public enum BossTier {
        MINI_BOSS(0.30, 0.06),
        DUNGEON_BOSS(0.45, 0.08),
        RAID_BOSS(0.45, 0.08),
        WORLD_BOSS(0.60, 0.08);

        public final double hpPerExtraPlayer;
        public final double dmgPerExtraPlayer;

        BossTier(double hpPerExtraPlayer, double dmgPerExtraPlayer) {
            this.hpPerExtraPlayer = hpPerExtraPlayer;
            this.dmgPerExtraPlayer = dmgPerExtraPlayer;
        }
    }

    /**
     * HP_final = HP_base * (1 + k_hp * (min(N, maxPlayers) - 1))
     */
    public static double scaledMaxHealth(double baseHp, int playerCount, BossTier tier, int maxPlayers) {
        if (baseHp <= 0) {
            throw new IllegalArgumentException("baseHp must be positive");
        }
        int clamped = Math.max(1, Math.min(playerCount, Math.max(1, maxPlayers)));
        return baseHp * (1.0 + tier.hpPerExtraPlayer * (clamped - 1));
    }

    /**
     * Preserves exact HP ratio when scaling dynamically mid-fight so boss never unfairly heals.
     */
    public static double preservedCurrentHealth(double oldCurrentHp, double oldMaxHp, double newMaxHp) {
        if (oldMaxHp <= 0 || newMaxHp <= 0) {
            return Math.max(1.0, newMaxHp);
        }
        double ratio = Math.max(0.0, Math.min(1.0, oldCurrentHp / oldMaxHp));
        return Math.max(1.0, Math.min(newMaxHp, ratio * newMaxHp));
    }

    /**
     * DMG_final = DMG_base * (1 + 0.08 * min(N - 1, 6))  (capped at +48% to avoid unfair 1-shots).
     */
    public static double scaledDamage(double baseDamage, int playerCount, BossTier tier, int maxExtraPlayers) {
        if (baseDamage <= 0) {
            return 0.0;
        }
        int extra = Math.max(0, Math.min(playerCount - 1, Math.max(0, maxExtraPlayers)));
        return baseDamage * (1.0 + tier.dmgPerExtraPlayer * extra);
    }

    /**
     * Returns all player UUIDs meeting the minimum contribution percentage for fair instanced loot,
     * sorted descending by damage dealt.
     */
    public static List<Map.Entry<UUID, Double>> eligibleContributors(
        Map<UUID, Double> damageByPlayer,
        double minShareRatio
    ) {
        double total = damageByPlayer.values().stream().mapToDouble(Double::doubleValue).sum();
        if (total <= 0.0) {
            return List.of();
        }
        double threshold = Math.max(0.0, minShareRatio);
        return damageByPlayer.entrySet().stream()
            .filter(e -> e.getValue() != null && (e.getValue() / total) >= threshold)
            .sorted(Map.Entry.<UUID, Double>comparingByValue(Comparator.reverseOrder()))
            .toList();
    }

    /**
     * Clamps stacked Curios attribute totals so no combination of Artifacts breaks PvE balance.
     */
    public static double clampStat(double rawTotal, double hardCap) {
        if (rawTotal <= 0.0) {
            return Math.max(-hardCap, rawTotal);
        }
        return Math.min(rawTotal, hardCap);
    }
}
