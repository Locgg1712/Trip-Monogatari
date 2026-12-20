package com.tripmonogatari.core;

import com.tripmonogatari.core.boss.BossMechanicsEngine;
import com.tripmonogatari.core.boss.BossMechanicsEngine.FatigueRewardScale;
import com.tripmonogatari.core.boss.BossMechanicsEngine.PhaseGateResult;
import com.tripmonogatari.core.character.ElementType;
import com.tripmonogatari.core.character.PlayerProfile;
import com.tripmonogatari.core.survival.BackpackManager;
import org.junit.jupiter.api.Test;

import java.util.List;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

class BossMechanicsEngineTest {
    @Test
    void arenaIgnoresObjectsBelongingToNearbyBosses() {
        assertEquals(2, BossMechanicsEngine.linkedObjects(java.util.Set.of("tm.v4.arena", "tm.v4.nodes2"),
                () -> { throw new AssertionError("Unexpected proximity lookup"); }));
        assertEquals(0, BossMechanicsEngine.linkedObjects(java.util.Set.of("tm.v4.arena"), () -> 3));
        assertEquals(0, BossMechanicsEngine.linkedObjects(java.util.Set.of("tm.v4.arena", "tm.v4.nodes0"), () -> 3));
        assertEquals(3, BossMechanicsEngine.linkedObjects(java.util.Set.of(), () -> 3));
    }


    @Test
    void phaseGateClampsBurstDamageAndBlocksDuringTransition() {
        BossMechanicsEngine engine = new BossMechanicsEngine();
        UUID bossId = UUID.randomUUID();
        long now = 10_000L;

        // 1000/1000 HP, incoming 500 DMG tries to cross 65% gate -> clamped to 349.5 DMG, 2.5s invuln
        PhaseGateResult first = engine.evaluateDamage(
            bossId, 1000.0, 1000.0, 500.0, now, false,
            BossMechanicsEngine.DEFAULT_BOSS_THRESHOLDS, 2500L
        );
        assertFalse(first.cancelled());
        assertTrue(first.triggeredPhaseGate());
        assertEquals(0.65, first.crossedThreshold(), 0.001);
        assertEquals(349.5, first.clampedDamage(), 0.01);

        // Next hit 500ms later inside transition window is cancelled
        PhaseGateResult during = engine.evaluateDamage(
            bossId, 650.5, 1000.0, 100.0, now + 500L, false,
            BossMechanicsEngine.DEFAULT_BOSS_THRESHOLDS, 2500L
        );
        assertTrue(during.cancelled());
        assertEquals(0.0, during.clampedDamage(), 0.001);

        // After 2500ms transition ends, next gate is 45%
        PhaseGateResult second = engine.evaluateDamage(
            bossId, 650.5, 1000.0, 400.0, now + 2600L, false,
            BossMechanicsEngine.DEFAULT_BOSS_THRESHOLDS, 2500L
        );
        assertFalse(second.cancelled());
        assertTrue(second.triggeredPhaseGate());
        assertEquals(0.45, second.crossedThreshold(), 0.001);
        assertEquals(200.0, second.clampedDamage(), 0.01);
    }

    @Test
    void recoveryWindowMultipliesDamageAndExpiresOnTime() {
        BossMechanicsEngine engine = new BossMechanicsEngine();
        UUID bossId = UUID.randomUUID();
        engine.openRecoveryWindow(bossId, 2500L, 1.50, 1000L);

        assertEquals(1.50, engine.getRecoveryMultiplier(bossId, 2000L), 0.001);
        assertEquals(1.0, engine.getRecoveryMultiplier(bossId, 3600L), 0.001);
    }

    @Test
    void fatigueCurveDecaysRewardsAfterTwoKills() {
        FatigueRewardScale k2 = BossMechanicsEngine.recordFatigueTier(2);
        FatigueRewardScale k3 = BossMechanicsEngine.recordFatigueTier(3);
        FatigueRewardScale k5 = BossMechanicsEngine.recordFatigueTier(5);

        assertEquals(1.0, k2.expMultiplier(), 0.001);
        assertEquals(1.0, k2.trophyChanceMultiplier(), 0.001);

        assertEquals(0.50, k3.expMultiplier(), 0.001);
        assertEquals(1.0, k3.trophyChanceMultiplier(), 0.001);

        assertEquals(0.25, k5.expMultiplier(), 0.001);
        assertEquals(0.50, k5.trophyChanceMultiplier(), 0.001);
    }

    @Test
    void altarRankScalesWithinThreeRankCap() {
        assertEquals(1.00, BossMechanicsEngine.altarDamageMultiplier(0, 3, 0.04), 0.001);
        assertEquals(1.12, BossMechanicsEngine.altarDamageMultiplier(3, 3, 0.04), 0.001);
        assertEquals(1.12, BossMechanicsEngine.altarDamageMultiplier(9, 3, 0.04), 0.001);
        assertEquals(0.85, BossMechanicsEngine.altarCooldownMultiplier(3, 3, 0.05), 0.001);
    }

    @Test
    void profileCandidatesClearOnceElementLocked() {
        PlayerProfile profile = new PlayerProfile(UUID.randomUUID());
        profile.setElementCandidates(List.of(ElementType.FIRE, ElementType.ICE, ElementType.VOID));
        assertEquals(3, profile.getElementCandidates().size());
        profile.setElement(ElementType.VOID, System.currentTimeMillis());
        assertTrue(profile.hasElement());
        assertTrue(profile.getElementCandidates().isEmpty());
    }

    @Test
    void parryWindowLifecycleAndClear() {
        BossMechanicsEngine engine = new BossMechanicsEngine();
        UUID bossId = UUID.randomUUID();
        long t0 = 1_000_000L;

        assertFalse(engine.isParryActive(bossId, t0));
        engine.openParryWindow(bossId, t0, 1500L);
        assertTrue(engine.isParryActive(bossId, t0 + 500L));
        assertFalse(engine.isParryActive(bossId, t0 + 1500L));

        engine.openParryWindow(bossId, t0 + 2000L, 2000L);
        assertTrue(engine.isParryActive(bossId, t0 + 2500L));
        engine.clearParryWindow(bossId);
        assertFalse(engine.isParryActive(bossId, t0 + 2500L));
    }

    @Test
    void frontalAttackDetectsFrontVsFlankAndRear() {
        // Boss facing +Z (0, 1)
        assertTrue(BossMechanicsEngine.isFrontalAttack(0.0, 1.0, 0.0, 5.0, 60.0));
        assertTrue(BossMechanicsEngine.isFrontalAttack(0.0, 1.0, 3.0, 4.0, 60.0));   // ~37 deg
        assertFalse(BossMechanicsEngine.isFrontalAttack(0.0, 1.0, 5.0, 0.0, 60.0));  // 90 deg flank
        assertFalse(BossMechanicsEngine.isFrontalAttack(0.0, 1.0, 0.0, -5.0, 60.0)); // 180 deg rear
        assertFalse(BossMechanicsEngine.isFrontalAttack(0.0, 0.0, 1.0, 1.0, 60.0));  // zero vector guard
    }

    @Test
    void wave2MultipliersMatchSpec() {
        // Witch Coven Link: -35% when >= 2 sisters nearby
        assertEquals(1.00, BossMechanicsEngine.witchLinkMultiplier(1), 0.001);
        assertEquals(0.65, BossMechanicsEngine.witchLinkMultiplier(2), 0.001);
        assertEquals(0.65, BossMechanicsEngine.witchLinkMultiplier(3), 0.001);

        // Fair Challenger Duelist Mark: 100% marked, 40% unmarked
        UUID duelist = UUID.randomUUID();
        UUID bystander = UUID.randomUUID();
        assertEquals(1.00, BossMechanicsEngine.duelistMarkMultiplier(duelist, duelist), 0.001);
        assertEquals(0.40, BossMechanicsEngine.duelistMarkMultiplier(bystander, duelist), 0.001);
        assertEquals(1.00, BossMechanicsEngine.duelistMarkMultiplier(bystander, null), 0.001);

        // Redstone Golem Pylon Shield: -12% per pylon up to 4 (52% floor)
        assertEquals(1.00, BossMechanicsEngine.redstonePylonMultiplier(0), 0.001);
        assertEquals(0.88, BossMechanicsEngine.redstonePylonMultiplier(1), 0.001);
        assertEquals(0.52, BossMechanicsEngine.redstonePylonMultiplier(4), 0.001);
        assertEquals(0.52, BossMechanicsEngine.redstonePylonMultiplier(8), 0.001);
    }

    @Test
    void immortalPhylacteryRevivesOnceOnlyWhenLanternsAlive() {
        BossMechanicsEngine engine = new BossMechanicsEngine();
        UUID bossId = UUID.randomUUID();

        // Above 20% -> no revive; 0 lanterns -> no revive
        assertFalse(engine.tryTriggerPhylacteryRevive(bossId, 0.25, 3));
        assertFalse(engine.tryTriggerPhylacteryRevive(bossId, 0.15, 0));

        // <=20% with alive lanterns -> triggers once, never twice
        assertTrue(engine.tryTriggerPhylacteryRevive(bossId, 0.15, 2));
        assertFalse(engine.tryTriggerPhylacteryRevive(bossId, 0.10, 2));
    }

    @Test
    void grimgarRageTriggersAt100AndLocksDuringEnrage() {
        BossMechanicsEngine engine = new BossMechanicsEngine();
        UUID bossId = UUID.randomUUID();
        long t0 = 5_000_000L;

        BossMechanicsEngine.RageResult r1 = engine.recordGrimgarDamage(bossId, 100.0, t0);
        assertFalse(r1.triggeredEnrage());
        assertEquals(65.0, r1.rage(), 0.001);

        BossMechanicsEngine.RageResult r2 = engine.recordGrimgarDamage(bossId, 60.0, t0 + 1000L);
        assertTrue(r2.triggeredEnrage());
        assertEquals(100.0, r2.rage(), 0.001);

        // Locked for 8500ms (6.0s enrage + 2.5s exhaustion)
        BossMechanicsEngine.RageResult locked = engine.recordGrimgarDamage(bossId, 80.0, t0 + 4000L);
        assertFalse(locked.triggeredEnrage());
        assertEquals(0.0, locked.rage(), 0.001);

        // Unlocks after 8500ms
        BossMechanicsEngine.RageResult unlocked = engine.recordGrimgarDamage(bossId, 50.0, t0 + 10_000L);
        assertEquals(32.5, unlocked.rage(), 0.001);
    }

    @Test
    void plagueStacksCapAtFiveExpireAndClear() {
        BossMechanicsEngine engine = new BossMechanicsEngine();
        UUID playerId = UUID.randomUUID();
        long t0 = 8_000_000L;

        for (int i = 1; i <= 7; i++) {
            int expected = Math.min(5, i);
            assertEquals(expected, engine.addPlagueStack(playerId, t0 + i * 500L));
        }
        assertEquals(5, engine.getPlagueStacks(playerId, t0 + 10_000L));
        assertEquals(0, engine.getPlagueStacks(playerId, t0 + 20_000L)); // expired after 12s

        engine.addPlagueStack(playerId, t0 + 21_000L);
        assertEquals(1, engine.getPlagueStacks(playerId, t0 + 21_500L));
        engine.clearPlagueStacks(playerId);
        assertEquals(0, engine.getPlagueStacks(playerId, t0 + 21_500L));
    }

    @Test
    void forsakenNoiseAccumulatesAndDecays() {
        BossMechanicsEngine engine = new BossMechanicsEngine();
        UUID playerId = UUID.randomUUID();
        long t0 = 10_000_000L;

        assertEquals(25.0, engine.addPlayerNoise(playerId, 25.0, t0), 0.001);
        assertEquals(40.0, engine.addPlayerNoise(playerId, 15.0, t0), 0.001);
        // After 3s -> decays by 24.0 -> 16.0
        assertEquals(16.0, engine.getPlayerNoise(playerId, t0 + 3000L), 0.001);
        // Clamped at 0 after long idle
        assertEquals(0.0, engine.getPlayerNoise(playerId, t0 + 20_000L), 0.001);
    }

    @Test
    void wave3MultipliersInterruptAndMeteorBreak() {
        assertEquals(1.00, BossMechanicsEngine.morbexOrbMultiplier(0), 0.001);
        assertEquals(0.46, BossMechanicsEngine.morbexOrbMultiplier(3), 0.001);
        assertEquals(0.60, BossMechanicsEngine.bloodSacMultiplier(4), 0.001);
        assertEquals(1.25, BossMechanicsEngine.voidWormHitboxMultiplier(true), 0.001);
        assertEquals(0.75, BossMechanicsEngine.voidWormHitboxMultiplier(false), 0.001);

        BossMechanicsEngine engine = new BossMechanicsEngine();
        UUID bossId = UUID.randomUUID();
        long t0 = 12_000_000L;

        engine.openInterruptWindow(bossId, t0, 1000L);
        assertTrue(engine.isInterruptActive(bossId, t0 + 500L));
        engine.clearInterruptWindow(bossId);
        assertFalse(engine.isInterruptActive(bossId, t0 + 500L));

        assertFalse(engine.recordLuxMeteorBreak(bossId, t0));
        assertFalse(engine.recordLuxMeteorBreak(bossId, t0 + 9000L)); // first expired (>8000ms)
        assertTrue(engine.recordLuxMeteorBreak(bossId, t0 + 10_000L)); // 2 within 8000ms -> shatter
    }

    @Test
    void handheldBackpackMetadataParsesSafely() {
        String raw = "{\"trip_monogatari:is_backpack\":1b,\"trip_monogatari:backpack_slots\":27}";
        assertEquals(27, BackpackManager.parseBackpackSlots(raw));
        assertEquals("scavenger_adventurer", BackpackManager.resolveActiveSkin(27, "unknown_skin"));
        assertEquals(18, BackpackManager.parseBackpackSlots("trip_monogatari:backpack_slots:18"));
        assertEquals(9, BackpackManager.parseBackpackSlots("trip_monogatari:backpack_slots:3"));
        assertEquals("nomad_caravan", BackpackManager.resolveActiveSkin(180, "nomad_caravan"));
        assertEquals(BackpackManager.DEFAULT_SKIN, BackpackManager.resolveActiveSkin(9, ""));
    }
}
