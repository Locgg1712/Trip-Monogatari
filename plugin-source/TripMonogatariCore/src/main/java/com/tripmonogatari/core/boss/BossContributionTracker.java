package com.tripmonogatari.core.boss;

import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Pure, framework-independent multi-role boss encounter contribution tracker (Gameplay Rework V1).
 * Measures effective damage, effective healing (anti-overheal + self-damage lockout),
 * and damage prevented for teammates/tank mitigation with per-player diminishing caps.
 */
public final class BossContributionTracker {

    public record ContributionSummary(
        UUID playerId,
        double totalScore,
        double shareRatio,
        double effectiveDamage,
        double effectiveHealing,
        double damagePrevented
    ) {}

    private static final class PlayerAccum {
        double effectiveDamage;
        double effectiveHealing;
        double damagePrevented;
    }

    private final double bossBaseHp;
    private final double damageWeight;
    private final double healWeight;
    private final double maxHealRaw;
    private final double mitigationWeight;
    private final double maxMitigationRaw;
    private final long selfDamageLockoutMs;

    private final Map<UUID, PlayerAccum> entries = new ConcurrentHashMap<>();
    private final Map<UUID, Long> lastSelfDamageMs = new ConcurrentHashMap<>();

    public BossContributionTracker(double bossBaseHp) {
        this(bossBaseHp, 1.0, 0.65, 0.35, 0.55, 0.30, 4000L);
    }

    public BossContributionTracker(
        double bossBaseHp,
        double damageWeight,
        double healWeight,
        double healMaxShareOfBase,
        double mitigationWeight,
        double mitigationMaxShareOfBase,
        long selfDamageLockoutMs
    ) {
        this.bossBaseHp = Math.max(100.0, bossBaseHp);
        this.damageWeight = Math.max(0.0, damageWeight);
        this.healWeight = Math.max(0.0, healWeight);
        this.maxHealRaw = this.bossBaseHp * Math.max(0.0, healMaxShareOfBase);
        this.mitigationWeight = Math.max(0.0, mitigationWeight);
        this.maxMitigationRaw = this.bossBaseHp * Math.max(0.0, mitigationMaxShareOfBase);
        this.selfDamageLockoutMs = Math.max(0L, selfDamageLockoutMs);
    }

    public void recordDamage(UUID playerId, double effectiveDamage) {
        if (playerId == null || effectiveDamage <= 0.0 || !Double.isFinite(effectiveDamage)) {
            return;
        }
        entries.computeIfAbsent(playerId, k -> new PlayerAccum()).effectiveDamage += effectiveDamage;
    }

    public void recordSelfDamage(UUID playerId, long nowMs) {
        if (playerId != null) {
            lastSelfDamageMs.put(playerId, nowMs);
        }
    }

    public void recordHealing(
        UUID healerId,
        UUID targetId,
        double rawHealAmount,
        double targetMissingHp,
        long nowMs
    ) {
        if (healerId == null || targetId == null || rawHealAmount <= 0.0 || targetMissingHp <= 0.0) {
            return;
        }
        if (healerId.equals(targetId)) {
            long lastSelf = lastSelfDamageMs.getOrDefault(healerId, 0L);
            if (lastSelf > 0L && (nowMs - lastSelf) <= selfDamageLockoutMs) {
                return; // Reject self-damage followed by self-heal farming
            }
        }
        double effective = Math.min(rawHealAmount, targetMissingHp);
        if (effective <= 0.0 || !Double.isFinite(effective)) {
            return;
        }
        PlayerAccum acc = entries.computeIfAbsent(healerId, k -> new PlayerAccum());
        acc.effectiveHealing = Math.min(maxHealRaw, acc.effectiveHealing + effective);
    }

    public void recordDamagePrevented(UUID playerId, double preventedAmount) {
        if (playerId == null || preventedAmount <= 0.0 || !Double.isFinite(preventedAmount)) {
            return;
        }
        PlayerAccum acc = entries.computeIfAbsent(playerId, k -> new PlayerAccum());
        acc.damagePrevented = Math.min(maxMitigationRaw, acc.damagePrevented + preventedAmount);
    }

    public double totalScore(UUID playerId) {
        PlayerAccum acc = entries.get(playerId);
        if (acc == null) {
            return 0.0;
        }
        return acc.effectiveDamage * damageWeight
            + acc.effectiveHealing * healWeight
            + acc.damagePrevented * mitigationWeight;
    }

    public double totalEncounterScore() {
        double sum = 0.0;
        for (PlayerAccum acc : entries.values()) {
            sum += acc.effectiveDamage * damageWeight
                + acc.effectiveHealing * healWeight
                + acc.damagePrevented * mitigationWeight;
        }
        return sum;
    }

    public boolean isEmpty() {
        return entries.isEmpty();
    }

    public List<ContributionSummary> eligibleContributors(double minShareRatio, double minEffectiveScore) {
        double total = totalEncounterScore();
        if (total <= 0.0) {
            return List.of();
        }
        double shareGate = Math.max(0.0, minShareRatio);
        double scoreGate = Math.max(0.0, minEffectiveScore);

        return entries.entrySet().stream()
            .map(e -> {
                PlayerAccum acc = e.getValue();
                double score = acc.effectiveDamage * damageWeight
                    + acc.effectiveHealing * healWeight
                    + acc.damagePrevented * mitigationWeight;
                double share = score / total;
                return new ContributionSummary(
                    e.getKey(),
                    score,
                    share,
                    acc.effectiveDamage,
                    acc.effectiveHealing,
                    acc.damagePrevented
                );
            })
            .filter(s -> s.totalScore() >= scoreGate && s.shareRatio() >= shareGate)
            .sorted(Comparator.comparingDouble(ContributionSummary::totalScore).reversed())
            .toList();
    }
}
