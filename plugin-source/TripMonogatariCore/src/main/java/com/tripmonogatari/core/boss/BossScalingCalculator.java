package com.tripmonogatari.core.boss;

import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.UUID;

/**
 * Pure, framework-independent mathematical engine for Trip Monogatari Boss Scaling
 * and Fair Instanced Loot distribution (Gameplay Rework V1: diminishing-return curve).
 */
public final class BossScalingCalculator {

    private BossScalingCalculator() {}

    public enum BossTier {
        MINI_BOSS(0.35, 0.70, 0.06),
        DUNGEON_BOSS(0.50, 0.72, 0.08),
        RAID_BOSS(0.55, 0.72, 0.08),
        WORLD_BOSS(0.65, 0.75, 0.08);

        public final double hpCoeffA;
        public final double hpExponentB;
        public final double dmgPerExtraPlayer;

        BossTier(double hpCoeffA, double hpExponentB, double dmgPerExtraPlayer) {
            this.hpCoeffA = hpCoeffA;
            this.hpExponentB = hpExponentB;
            this.dmgPerExtraPlayer = dmgPerExtraPlayer;
        }
    }

    /**
     * HP_final = HP_base * (1 + a * (min(N, maxPlayers) - 1)^b), where b < 1 for diminishing returns.
     */
    public static double scaledMaxHealth(double baseHp, int playerCount, BossTier tier, int maxPlayers) {
        return scaledMaxHealth(baseHp, playerCount, tier.hpCoeffA, tier.hpExponentB, maxPlayers, 1.0);
    }

    /**
     * Configurable overload for HP_final = HP_base * (1 + a * (min(N, maxPlayers) - 1)^b).
     */
    public static double scaledMaxHealth(
        double baseHp,
        int playerCount,
        double coeffA,
        double exponentB,
        int maxPlayers
    ) {
        return scaledMaxHealth(baseHp, playerCount, coeffA, exponentB, maxPlayers, 1.0);
    }

    /**
     * Configurable overload with optional Solo Factor (V3 Sec 5: e.g. 0.75x HP when N=1 on World Boss).
     */
    public static double scaledMaxHealth(
        double baseHp,
        int playerCount,
        double coeffA,
        double exponentB,
        int maxPlayers,
        double soloHpFactor
    ) {
        if (baseHp <= 0) {
            throw new IllegalArgumentException("baseHp must be positive");
        }
        int clamped = Math.max(1, Math.min(playerCount, Math.max(1, maxPlayers)));
        if (clamped <= 1) {
            double safeSolo = (Double.isFinite(soloHpFactor) && soloHpFactor > 0.0) ? Math.min(2.0, Math.max(0.25, soloHpFactor)) : 1.0;
            return baseHp * safeSolo;
        }
        double a = Math.max(0.0, coeffA);
        double b = Math.max(0.05, Math.min(1.0, exponentB));
        return baseHp * (1.0 + a * Math.pow(clamped - 1, b));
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
     * DMG_final = DMG_base * (1 + k_dmg * min(N - 1, maxExtraPlayers)).
     */
    public static double scaledDamage(double baseDamage, int playerCount, BossTier tier, int maxExtraPlayers) {
        return scaledDamage(baseDamage, playerCount, tier.dmgPerExtraPlayer, maxExtraPlayers, 1.0);
    }

    /**
     * Configurable overload for DMG_final.
     */
    public static double scaledDamage(
        double baseDamage,
        int playerCount,
        double dmgPerExtra,
        int maxExtraPlayers
    ) {
        return scaledDamage(baseDamage, playerCount, dmgPerExtra, maxExtraPlayers, 1.0);
    }

    /**
     * Configurable overload with optional Solo Damage Factor (V3 Sec 5: e.g. 0.85x DMG when N=1 on World Boss).
     */
    public static double scaledDamage(
        double baseDamage,
        int playerCount,
        double dmgPerExtra,
        int maxExtraPlayers,
        double soloDmgFactor
    ) {
        if (baseDamage <= 0) {
            return 0.0;
        }
        if (playerCount <= 1) {
            double safeSolo = (Double.isFinite(soloDmgFactor) && soloDmgFactor > 0.0) ? Math.min(2.0, Math.max(0.25, soloDmgFactor)) : 1.0;
            return baseDamage * safeSolo;
        }
        int extra = Math.max(0, Math.min(playerCount - 1, Math.max(0, maxExtraPlayers)));
        return baseDamage * (1.0 + Math.max(0.0, dmgPerExtra) * extra);
    }

    /**
     * Returns all player UUIDs meeting the minimum contribution percentage, sorted descending.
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
     * Clamps stacked Curios attribute totals when hardCap > 0.0;
     * values <= 0.0 mean uncapped.
     */
    public static double clampStat(double rawTotal, double hardCap) {
        if (hardCap <= 0.0) {
            return rawTotal;
        }
        if (rawTotal <= 0.0) {
            return Math.max(-hardCap, rawTotal);
        }
        return Math.min(rawTotal, hardCap);
    }
}
