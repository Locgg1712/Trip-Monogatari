package com.tripmonogatari.core.character;

/**
 * Pure, framework-independent mathematical and safeguard rules for Race & Element System V0.2.
 * All numerical tuning proposals live here for deterministic JUnit 5 verification.
 */
public final class RaceBalanceRules {

    private RaceBalanceRules() {}

    /**
     * Global non-stacking reduction rule (Section 6): identical defense effects do not stack additively;
     * uses the strongest applicable reduction clamped to [0.0, 0.75].
     */
    public static double strongestOnlyReduction(double... reductions) {
        double max = 0.0;
        if (reductions != null) {
            for (double r : reductions) {
                if (Double.isFinite(r) && r > max) {
                    max = r;
                }
            }
        }
        return Math.max(0.0, Math.min(0.75, max));
    }

    /**
     * Applies damage reduction fraction r in [0, 1].
     */
    public static double applyDamageReduction(double rawDamage, double reductionFraction) {
        if (rawDamage <= 0.0 || !Double.isFinite(rawDamage)) {
            return 0.0;
        }
        double r = Math.max(0.0, Math.min(0.75, reductionFraction));
        return rawDamage * (1.0 - r);
    }

    /**
     * Applies duration reduction fraction r in [0, 1] with a 1-tick minimum floor if positive.
     */
    public static int reduceDurationTicks(int baseTicks, double reductionFraction) {
        if (baseTicks <= 0) {
            return 0;
        }
        double r = Math.max(0.0, Math.min(0.75, reductionFraction));
        return Math.max(1, (int) Math.round(baseTicks * (1.0 - r)));
    }

    /**
     * Human Race cooldown rule: FinalCooldown = max(BaseCooldown * 0.85, 8 seconds).
     */
    public static long computeElementCooldownMs(
        long baseCooldownMs,
        RaceType race,
        double humanMultiplier,
        long minCooldownMs
    ) {
        long base = Math.max(0L, baseCooldownMs);
        if (base == 0L) {
            return 0L;
        }
        if (race == RaceType.HUMAN) {
            long scaled = Math.round(base * Math.max(0.1, Math.min(1.0, humanMultiplier)));
            return Math.max(minCooldownMs, scaled);
        }
        return base;
    }

    /**
     * Human utility: +15% EXP strictly on Trip Monogatari quest/advancement XP sources.
     */
    public static int computeHumanQuestExpBonus(int baseQuestExp, RaceType race, double bonusRatio) {
        if (baseQuestExp <= 0 || race != RaceType.HUMAN || bonusRatio <= 0.0) {
            return 0;
        }
        return Math.max(1, (int) Math.round(baseQuestExp * bonusRatio));
    }

    /**
     * Beastkin opening multiplier: +12% damage ONLY against ordinary mobs strictly above 80% HP.
     * Bosses, Mini-Bosses, and PvP players never receive this bonus.
     */
    public static double beastkinOpeningMultiplier(
        RaceType race,
        boolean isOrdinaryMob,
        double targetCurrentHp,
        double targetMaxHp,
        double bonusRatio,
        double hpThresholdRatio
    ) {
        if (race != RaceType.BEASTKIN || !isOrdinaryMob || targetMaxHp <= 0.0) {
            return 1.0;
        }
        double ratio = targetCurrentHp / targetMaxHp;
        if (ratio > hpThresholdRatio) {
            return 1.0 + Math.max(0.0, bonusRatio);
        }
        return 1.0;
    }

    /**
     * Element skill damage scaling under Boss and PvP safeguards.
     */
    public static double scaleSkillDamage(
        double baseDamage,
        boolean isBoss,
        boolean isPvp,
        double bossMultiplier,
        double pvpMultiplier
    ) {
        if (baseDamage <= 0.0) {
            return 0.0;
        }
        double mult = 1.0;
        if (isBoss) {
            mult *= Math.max(0.1, Math.min(1.5, bossMultiplier));
        }
        if (isPvp) {
            mult *= Math.max(0.0, Math.min(1.0, pvpMultiplier));
        }
        return baseDamage * mult;
    }

    /**
     * Element crowd-control duration scaling under Boss and PvP safeguards.
     */
    public static int scaleControlDurationTicks(
        int baseTicks,
        boolean isBoss,
        boolean isPvp,
        double pvpCcMultiplier,
        boolean bossImmune
    ) {
        return scaleControlDurationTicks(baseTicks, isBoss, isPvp, 0.50, pvpCcMultiplier, bossImmune);
    }

    /**
     * Element crowd-control duration scaling with configurable Boss CC multiplier (V3 Sec 6.1: 0.50x).
     */
    public static int scaleControlDurationTicks(
        int baseTicks,
        boolean isBoss,
        boolean isPvp,
        double bossCcMultiplier,
        double pvpCcMultiplier,
        boolean bossImmune
    ) {
        if (baseTicks <= 0 || (isBoss && bossImmune)) {
            return 0;
        }
        double mult = 1.0;
        if (isBoss) {
            mult *= Math.max(0.0, Math.min(1.0, bossCcMultiplier));
        }
        if (isPvp) {
            mult *= Math.max(0.0, Math.min(1.0, pvpCcMultiplier));
        }
        int scaled = (int) Math.round(baseTicks * mult);
        return Math.max(0, scaled);
    }
}
