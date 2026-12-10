package com.tripmonogatari.core.curios;

import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

/**
 * Pure per-player state machine for Bao Tay Thiết Kỵ (`ironclad_counter_gauntlets`).
 * Handles 3-stack Chấn Lực charge, 10s stack decay, 1.5s per-attacker ICD, and 10s discharge cooldown.
 */
public final class IroncladCounterState {

    public static final int MAX_STACKS = 3;
    public static final long STACK_EXPIRE_MS = 10_000L;
    public static final long PER_SOURCE_ICD_MS = 1_500L;
    public static final long COOLDOWN_MS = 10_000L;
    public static final double PRIMARY_MAGIC_DAMAGE = 3.0;
    public static final double SECONDARY_MAGIC_DAMAGE = 2.0;
    public static final double SHOCKWAVE_RADIUS = 3.0;
    public static final int MAX_SECONDARY_TARGETS = 3;

    private int stacks = 0;
    private long expiresAtMs = 0L;
    private long cooldownUntilMs = 0L;
    private final Map<UUID, Long> lastHitByAttacker = new HashMap<>();

    public synchronized int getActiveStacks(long nowMs) {
        pruneIfExpired(nowMs);
        return stacks;
    }

    public synchronized boolean isOnCooldown(long nowMs) {
        return nowMs < cooldownUntilMs;
    }

    public synchronized long getRemainingCooldownSeconds(long nowMs) {
        long remMs = Math.max(0L, cooldownUntilMs - nowMs);
        return (remMs + 999L) / 1000L;
    }

    /**
     * Records a valid incoming enemy hit.
     *
     * @return new stack count (1..3) if a stack was gained, or -1 if blocked by cooldown/ICD/already full.
     */
    public synchronized int onValidDamageTaken(UUID attackerId, long nowMs) {
        if (attackerId == null || isOnCooldown(nowMs)) {
            return -1;
        }
        pruneIfExpired(nowMs);

        Long lastHit = lastHitByAttacker.get(attackerId);
        if (lastHit != null && (nowMs - lastHit) < PER_SOURCE_ICD_MS) {
            return -1;
        }
        lastHitByAttacker.put(attackerId, nowMs);

        if (stacks >= MAX_STACKS) {
            // Keep ready window fresh while capped at 3/3 without re-notifying
            expiresAtMs = nowMs + STACK_EXPIRE_MS;
            return -1;
        }

        stacks++;
        expiresAtMs = nowMs + STACK_EXPIRE_MS;
        return stacks;
    }

    /**
     * Consumes 3 active stacks on a qualifying player melee hit and starts the 10s cooldown.
     */
    public synchronized boolean tryConsumeForCounter(long nowMs) {
        if (isOnCooldown(nowMs) || getActiveStacks(nowMs) < MAX_STACKS) {
            return false;
        }
        stacks = 0;
        expiresAtMs = 0L;
        lastHitByAttacker.clear();
        cooldownUntilMs = nowMs + COOLDOWN_MS;
        return true;
    }

    /**
     * Clears active charges when unequipped while keeping active cooldown intact.
     */
    public synchronized void onUnequip() {
        stacks = 0;
        expiresAtMs = 0L;
        lastHitByAttacker.clear();
    }

    /**
     * Clears all state (death, quit, world switch).
     */
    public synchronized void resetAll() {
        onUnequip();
        cooldownUntilMs = 0L;
    }

    private void pruneIfExpired(long nowMs) {
        if (stacks > 0 && nowMs >= expiresAtMs) {
            stacks = 0;
            expiresAtMs = 0L;
        }
    }
}
