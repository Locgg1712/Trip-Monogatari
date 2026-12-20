package com.tripmonogatari.core.boss;

import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Pure, framework-independent combat mechanics engine for Boss Combat Redesign V3 (Wave 1):
 * - Phase Gate: clamps burst damage at phase thresholds & enforces minimum transition invulnerability
 * - Recovery / Stagger Window: amplifies incoming damage for a bounded window after large/ultimate skills
 * - Boss Fatigue: 24h anti-farm reward decay curve
 * - Altar Rank I-III: capped Trophy upgrade multipliers (+4% DMG / -5% CD per rank, max 3)
 */
public final class BossMechanicsEngine {

    public static final double[] DEFAULT_BOSS_THRESHOLDS = {0.65, 0.45, 0.35};
    public static final double[] DEFAULT_MINI_THRESHOLDS = {0.50};

    /** The trial counts linked objects in the datapack using the owner's UID.
     * Only the original pack uses the radius-based fallback. */
    public static int linkedObjects(Set<String> tags, java.util.function.IntSupplier legacyCount) {
        if (!tags.contains("tm.v4.arena")) return legacyCount.getAsInt();
        for (int i = 0; i <= 3; i++) {
            if (tags.contains("tm.v4.nodes" + i)) return i;
        }
        return 0;
    }

    public record PhaseGateResult(
        boolean cancelled,
        double clampedDamage,
        boolean triggeredPhaseGate,
        double crossedThreshold
    ) {}

    public record FatigueRewardScale(
        int killsInWindow,
        double trophyChanceMultiplier,
        double expMultiplier
    ) {}

    public record RageResult(double rage, boolean triggeredEnrage) {}

    private record PlagueEntry(int stacks, long expiresAtMs) {}

    private record NoiseEntry(double noise, long updatedAtMs) {}

    private static final class BossPhaseState {
        final Set<Integer> crossedPercentKeys = new HashSet<>();
        long invulnUntilMs = 0L;
        long recoveryUntilMs = 0L;
        double recoveryMult = 1.0;
    }

    private final Map<UUID, BossPhaseState> states = new ConcurrentHashMap<>();

    public PhaseGateResult evaluateDamage(
        UUID bossId,
        double currentHp,
        double maxHp,
        double incomingDamage,
        long nowMs,
        boolean isMiniBoss,
        double[] configuredThresholds,
        long transitionMs
    ) {
        if (bossId == null || currentHp <= 0.0 || maxHp <= 0.0 || incomingDamage <= 0.0) {
            return new PhaseGateResult(false, Math.max(0.0, incomingDamage), false, 0.0);
        }

        BossPhaseState st = states.computeIfAbsent(bossId, id -> new BossPhaseState());
        synchronized (st) {
            if (nowMs < st.invulnUntilMs) {
                return new PhaseGateResult(true, 0.0, false, 0.0);
            }

            double[] thresholds = (configuredThresholds != null && configuredThresholds.length > 0)
                ? configuredThresholds
                : (isMiniBoss ? DEFAULT_MINI_THRESHOLDS : DEFAULT_BOSS_THRESHOLDS);

            // Sort descending so highest uncrossed threshold (e.g. 0.65 before 0.45 before 0.35) triggers first
            double[] sorted = Arrays.copyOf(thresholds, thresholds.length);
            Arrays.sort(sorted);

            double curRatio = currentHp / maxHp;
            double postRatio = Math.max(0.0, (currentHp - incomingDamage) / maxHp);

            for (int i = sorted.length - 1; i >= 0; i--) {
                double th = sorted[i];
                if (th <= 0.0 || th >= 1.0) {
                    continue;
                }
                int key = (int) Math.round(th * 1000.0);
                if (st.crossedPercentKeys.contains(key)) {
                    continue;
                }
                // Crossed if boss is currently above/at threshold+margin and hit would drop below threshold
                if (curRatio > th && postRatio <= th) {
                    st.crossedPercentKeys.add(key);
                    st.invulnUntilMs = nowMs + Math.max(0L, transitionMs);
                    double floorHp = th * maxHp + 0.5;
                    double allowedDmg = Math.max(0.0, currentHp - floorHp);
                    return new PhaseGateResult(false, Math.min(incomingDamage, allowedDmg), true, th);
                }
            }

            return new PhaseGateResult(false, incomingDamage, false, 0.0);
        }
    }

    public void openRecoveryWindow(UUID bossId, long durationMs, double damageMult, long nowMs) {
        if (bossId == null || durationMs <= 0L) {
            return;
        }
        double safeMult = (Double.isFinite(damageMult) && damageMult > 1.0)
            ? Math.min(2.0, damageMult)
            : 1.15;
        BossPhaseState st = states.computeIfAbsent(bossId, id -> new BossPhaseState());
        synchronized (st) {
            st.recoveryUntilMs = Math.max(st.recoveryUntilMs, nowMs + durationMs);
            st.recoveryMult = Math.max(st.recoveryMult, safeMult);
        }
    }

    public double getRecoveryMultiplier(UUID bossId, long nowMs) {
        if (bossId == null) {
            return 1.0;
        }
        BossPhaseState st = states.get(bossId);
        if (st == null) {
            return 1.0;
        }
        synchronized (st) {
            if (nowMs >= st.recoveryUntilMs) {
                st.recoveryMult = 1.0;
                return 1.0;
            }
            return st.recoveryMult;
        }
    }

    public void clearBoss(UUID bossId) {
        if (bossId != null) {
            states.remove(bossId);
            parryWindowsMs.remove(bossId);
            immortalRevived.remove(bossId);
            grimgarRage.remove(bossId);
            grimgarRageLockUntilMs.remove(bossId);
            interruptWindowsMs.remove(bossId);
            luxMeteorBreaks.remove(bossId);
        }
    }

    public static FatigueRewardScale recordFatigueTier(int killsInWindow) {
        int k = Math.max(1, killsInWindow);
        if (k <= 2) {
            return new FatigueRewardScale(k, 1.0, 1.0);
        }
        if (k <= 4) {
            return new FatigueRewardScale(k, 1.0, 0.50);
        }
        return new FatigueRewardScale(k, 0.50, 0.25);
    }

    public static double altarDamageMultiplier(int rank, int maxRank, double dmgPerRank) {
        int clamped = Math.max(0, Math.min(rank, Math.max(0, maxRank)));
        return 1.0 + clamped * Math.max(0.0, dmgPerRank);
    }

    public static double altarCooldownMultiplier(int rank, int maxRank, double cdReductionPerRank) {
        int clamped = Math.max(0, Math.min(rank, Math.max(0, maxRank)));
        return Math.max(0.5, 1.0 - clamped * Math.max(0.0, cdReductionPerRank));
    }

    private final java.util.Map<java.util.UUID, Long> parryWindowsMs = new java.util.concurrent.ConcurrentHashMap<>();

    public void openParryWindow(java.util.UUID bossId, long nowMs, long durationMs) {
        if (bossId == null || durationMs <= 0L) {
            return;
        }
        parryWindowsMs.put(bossId, nowMs + durationMs);
    }

    public boolean isParryActive(java.util.UUID bossId, long nowMs) {
        if (bossId == null) {
            return false;
        }
        Long until = parryWindowsMs.get(bossId);
        return until != null && nowMs < until;
    }

    public void clearParryWindow(java.util.UUID bossId) {
        if (bossId != null) {
            parryWindowsMs.remove(bossId);
        }
    }

    /**
     * Checks whether an attacker stands within the frontal half-angle cone of the boss's facing direction (XZ plane).
     */
    public static boolean isFrontalAttack(double lookX, double lookZ, double toAttackerX, double toAttackerZ, double halfAngleDeg) {
        double lookLen = Math.hypot(lookX, lookZ);
        double atkLen = Math.hypot(toAttackerX, toAttackerZ);
        if (lookLen < 1.0e-6 || atkLen < 1.0e-6) {
            return false;
        }
        double dot = (lookX / lookLen) * (toAttackerX / atkLen) + (lookZ / lookLen) * (toAttackerZ / atkLen);
        double threshold = Math.cos(Math.toRadians(Math.max(0.0, Math.min(180.0, halfAngleDeg))));
        return dot >= threshold;
    }

    /**
     * Witch Sisters covenant link: when at least 2 sisters remain within link range, damage is reduced by 35%.
     */
    public static double witchLinkMultiplier(int nearbyLivingSisters) {
        return nearbyLivingSisters >= 2 ? 0.65 : 1.0;
    }

    /**
     * Fair Challenger duelist mark: unmarked attackers deal 40% damage (60% DR), marked duelist deals 100%.
     */
    public static double duelistMarkMultiplier(java.util.UUID attackerId, java.util.UUID markedId) {
        if (markedId == null || attackerId == null) {
            return 1.0;
        }
        return markedId.equals(attackerId) ? 1.0 : 0.40;
    }

    /**
     * Redstone Golem pylon shield: each alive pylon grants -12% incoming damage (capped at 4 pylons = 52% floor).
     */
    public static double redstonePylonMultiplier(int alivePylons) {
        int clamped = Math.max(0, Math.min(4, alivePylons));
        return Math.max(0.52, 1.0 - clamped * 0.12);
    }

    // ==================== Wave 3 Signature Boss Mechanics ====================

    private final Set<UUID> immortalRevived = ConcurrentHashMap.newKeySet();
    private final Map<UUID, Double> grimgarRage = new ConcurrentHashMap<>();
    private final Map<UUID, Long> grimgarRageLockUntilMs = new ConcurrentHashMap<>();
    private final Map<UUID, PlagueEntry> plagueStacks = new ConcurrentHashMap<>();
    private final Map<UUID, NoiseEntry> playerNoise = new ConcurrentHashMap<>();
    private final Map<UUID, Long> interruptWindowsMs = new ConcurrentHashMap<>();
    private final Map<UUID, Deque<Long>> luxMeteorBreaks = new ConcurrentHashMap<>();

    public boolean tryTriggerPhylacteryRevive(UUID bossId, double postHpRatio, int aliveLanterns) {
        if (bossId == null || aliveLanterns <= 0 || postHpRatio > 0.20) {
            return false;
        }
        return immortalRevived.add(bossId);
    }

    public RageResult recordGrimgarDamage(UUID bossId, double damageTaken, long nowMs) {
        if (bossId == null || damageTaken <= 0.0) {
            return new RageResult(0.0, false);
        }
        Long lockedUntil = grimgarRageLockUntilMs.get(bossId);
        if (lockedUntil != null && nowMs < lockedUntil) {
            return new RageResult(0.0, false);
        }
        double updated = Math.min(100.0, grimgarRage.getOrDefault(bossId, 0.0) + damageTaken * 0.65);
        if (updated >= 100.0) {
            grimgarRage.put(bossId, 0.0);
            grimgarRageLockUntilMs.put(bossId, nowMs + 8500L);
            return new RageResult(100.0, true);
        }
        grimgarRage.put(bossId, updated);
        return new RageResult(updated, false);
    }

    public static double morbexOrbMultiplier(int aliveOrbs) {
        int clamped = Math.max(0, Math.min(3, aliveOrbs));
        return Math.max(0.46, 1.0 - clamped * 0.18);
    }

    public int addPlagueStack(UUID playerId, long nowMs) {
        if (playerId == null) {
            return 0;
        }
        PlagueEntry cur = plagueStacks.get(playerId);
        int next = (cur == null || nowMs >= cur.expiresAtMs()) ? 1 : Math.min(5, cur.stacks() + 1);
        plagueStacks.put(playerId, new PlagueEntry(next, nowMs + 12_000L));
        return next;
    }

    public int getPlagueStacks(UUID playerId, long nowMs) {
        if (playerId == null) {
            return 0;
        }
        PlagueEntry cur = plagueStacks.get(playerId);
        if (cur == null || nowMs >= cur.expiresAtMs()) {
            plagueStacks.remove(playerId);
            return 0;
        }
        return cur.stacks();
    }

    public void clearPlagueStacks(UUID playerId) {
        if (playerId != null) {
            plagueStacks.remove(playerId);
        }
    }

    public double addPlayerNoise(UUID playerId, double delta, long nowMs) {
        if (playerId == null) {
            return 0.0;
        }
        double current = getPlayerNoise(playerId, nowMs);
        double next = Math.max(0.0, Math.min(100.0, current + delta));
        playerNoise.put(playerId, new NoiseEntry(next, nowMs));
        return next;
    }

    public double getPlayerNoise(UUID playerId, long nowMs) {
        if (playerId == null) {
            return 0.0;
        }
        NoiseEntry entry = playerNoise.get(playerId);
        if (entry == null) {
            return 0.0;
        }
        double elapsedSec = Math.max(0.0, (nowMs - entry.updatedAtMs()) / 1000.0);
        return Math.max(0.0, Math.min(100.0, entry.noise() - 8.0 * elapsedSec));
    }

    public void openInterruptWindow(UUID bossId, long nowMs, long durationMs) {
        if (bossId == null || durationMs <= 0L) {
            return;
        }
        interruptWindowsMs.put(bossId, nowMs + durationMs);
    }

    public boolean isInterruptActive(UUID bossId, long nowMs) {
        if (bossId == null) {
            return false;
        }
        Long until = interruptWindowsMs.get(bossId);
        return until != null && nowMs < until;
    }

    public void clearInterruptWindow(UUID bossId) {
        if (bossId != null) {
            interruptWindowsMs.remove(bossId);
        }
    }

    public static double bloodSacMultiplier(int aliveSacs) {
        int clamped = Math.max(0, Math.min(4, aliveSacs));
        return Math.max(0.60, 1.0 - clamped * 0.10);
    }

    public static double voidWormHitboxMultiplier(boolean frontalHeadHit) {
        return frontalHeadHit ? 1.25 : 0.75;
    }

    public boolean recordLuxMeteorBreak(UUID bossId, long nowMs) {
        if (bossId == null) {
            return false;
        }
        Deque<Long> deque = luxMeteorBreaks.computeIfAbsent(bossId, id -> new ArrayDeque<>());
        synchronized (deque) {
            while (!deque.isEmpty() && nowMs - deque.peekFirst() > 8000L) {
                deque.pollFirst();
            }
            deque.addLast(nowMs);
            if (deque.size() >= 2) {
                deque.clear();
                return true;
            }
            return false;
        }
    }
}
