package com.tripmonogatari.core;

import com.tripmonogatari.core.boss.BossHitboxBridgeListener;
import com.tripmonogatari.core.boss.BossHitboxBridgeListener.CoreCandidate;
import org.junit.jupiter.api.Test;

import java.util.List;
import java.util.Optional;
import java.util.Set;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

class BossHitboxBridgeTest {

    @Test
    void computesZoneMultipliersForVoidWormAndNormalBosses() {
        // Void Worm head -> 1.25x
        assertEquals(1.25, BossHitboxBridgeListener.computeZoneMultiplier(
            Set.of("tm.dp_hitbox", "tm.bid.void_worm", "tm.hitbox_head")
        ), 1e-6);

        // Void Worm body & tail -> 0.75x
        assertEquals(0.75, BossHitboxBridgeListener.computeZoneMultiplier(
            Set.of("tm.dp_hitbox", "tm.bid.void_worm", "tm.hitbox_body")
        ), 1e-6);
        assertEquals(0.75, BossHitboxBridgeListener.computeZoneMultiplier(
            Set.of("tm.dp_hitbox", "tm.bid.void_worm", "tm.hitbox_tail")
        ), 1e-6);

        // Void Worm without zone tag -> 1.0x
        assertEquals(1.0, BossHitboxBridgeListener.computeZoneMultiplier(
            Set.of("tm.dp_hitbox", "tm.bid.void_worm")
        ), 1e-6);

        // Normal bosses (Tremorzilla, Luxtructosaurus, Hullbreaker) -> always 1.0x even with zone tags
        assertEquals(1.0, BossHitboxBridgeListener.computeZoneMultiplier(
            Set.of("tm.dp_hitbox", "tm.bid.tremorzilla", "tm.hitbox_head")
        ), 1e-6);
        assertEquals(1.0, BossHitboxBridgeListener.computeZoneMultiplier(
            Set.of("tm.dp_hitbox", "tm.bid.luxtructosaurus", "tm.hitbox_tail")
        ), 1e-6);
        assertEquals(1.0, BossHitboxBridgeListener.computeZoneMultiplier(
            Set.of("tm.dp_hitbox", "tm.bid.hullbreaker", "tm.hitbox_body")
        ), 1e-6);

        // Null / empty / missing boss ID -> 1.0x
        assertEquals(1.0, BossHitboxBridgeListener.computeZoneMultiplier(Set.of("tm.dp_hitbox", "tm.hitbox_head")), 1e-6);
        assertEquals(1.0, BossHitboxBridgeListener.computeZoneMultiplier(List.of()), 1e-6);
        assertEquals(1.0, BossHitboxBridgeListener.computeZoneMultiplier(null), 1e-6);
    }

    @Test
    void extractsBossIdTagSafely() {
        assertEquals(Optional.of("tremorzilla"), BossHitboxBridgeListener.extractBossId(
            Set.of("tm.dp_hitbox", "tm.bid.tremorzilla", "tm.hitbox_body")
        ));
        assertEquals(Optional.of("void_worm"), BossHitboxBridgeListener.extractBossId(
            Set.of("tm.bid.VOID_WORM")
        ));
        assertEquals(Optional.empty(), BossHitboxBridgeListener.extractBossId(Set.of("tm.dp_hitbox", "tm.bid.")));
        assertEquals(Optional.empty(), BossHitboxBridgeListener.extractBossId(Set.of("tm.dp_hitbox")));
        assertEquals(Optional.empty(), BossHitboxBridgeListener.extractBossId(null));
    }

    @Test
    void resolvesOwningCoreByPrimaryUidWithin28BlocksBeforeFallbackBid() {
        // Core A is closer (4 blocks) and same boss_id, but DIFFERENT tm.boss_uid
        CoreCandidate<String> wrongUidClose = new CoreCandidate<>(
            "worm_other", 101, Set.of("tm.dp_boss_core", "tm.bid.void_worm"), 16.0
        );
        // Core B is 25 blocks away (625 <= 28^2=784) with MATCHING tm.boss_uid
        CoreCandidate<String> rightUidFarther = new CoreCandidate<>(
            "worm_owner", 202, Set.of("tm.dp_boss_core", "tm.bid.void_worm"), 625.0
        );
        // Core C is 30 blocks away (900 > 784) with matching tm.boss_uid -> out of range
        CoreCandidate<String> rightUidOutOfRange = new CoreCandidate<>(
            "worm_too_far", 202, Set.of("tm.dp_boss_core", "tm.bid.void_worm"), 900.0
        );

        assertEquals(
            Optional.of("worm_owner"),
            BossHitboxBridgeListener.resolveOwningCore(202, "void_worm", List.of(wrongUidClose, rightUidFarther, rightUidOutOfRange))
        );

        // When matching UID is strictly out of 28-block range, falls back to nearest matching tm.bid.* within 16 blocks
        assertEquals(
            Optional.of("worm_other"),
            BossHitboxBridgeListener.resolveOwningCore(202, "void_worm", List.of(wrongUidClose, rightUidOutOfRange))
        );
    }

    @Test
    void fallbackBidResolutionEnforcesCoreTagAnd16BlockRadius() {
        CoreCandidate<String> nonCoreEntity = new CoreCandidate<>(
            "fake_entity", null, Set.of("tm.bid.tremorzilla"), 4.0
        );
        CoreCandidate<String> farCore = new CoreCandidate<>(
            "tremor_far", null, Set.of("tm.dp_boss_core", "tm.bid.tremorzilla"), 17.0 * 17.0
        );
        CoreCandidate<String> nearCore = new CoreCandidate<>(
            "tremor_near", null, Set.of("tm.dp_boss_core", "tm.bid.tremorzilla"), 15.0 * 15.0
        );
        CoreCandidate<String> nearerCore = new CoreCandidate<>(
            "tremor_nearest", null, Set.of("tm.dp_boss_core", "tm.bid.tremorzilla"), 5.0 * 5.0
        );

        assertEquals(
            Optional.of("tremor_nearest"),
            BossHitboxBridgeListener.resolveOwningCore(null, "tremorzilla", List.of(nonCoreEntity, farCore, nearCore, nearerCore))
        );
        assertEquals(
            Optional.empty(),
            BossHitboxBridgeListener.resolveOwningCore(null, "tremorzilla", List.of(nonCoreEntity, farCore))
        );
    }

    @Test
    void computesMeleeCooldownCritAndProjectileDamageFormulas() {
        // Full cooldown (1.0), non-crit, 1.0x zone -> exact base attack damage
        assertEquals(8.0, BossHitboxBridgeListener.computeMeleeDamage(8.0, 1.0f, false, 1.0), 1e-6);

        // Half cooldown (0.5): scale = 0.2 + 0.25 * 0.8 = 0.4 -> 8.0 * 0.4 = 3.2
        assertEquals(3.2, BossHitboxBridgeListener.computeMeleeDamage(8.0, 0.5f, false, 1.0), 1e-6);

        // Falling crit with cooldown >= 0.9 -> 1.5x crit applied
        double expectedCrit = 8.0 * (0.2 + 0.9 * 0.9 * 0.8) * 1.5 * 1.25;
        assertEquals(expectedCrit, BossHitboxBridgeListener.computeMeleeDamage(8.0, 0.9f, true, 1.25), 1e-6);

        // Falling with cooldown < 0.9 (0.85) -> NO crit multiplier
        double expectedNoCrit = 8.0 * (0.2 + 0.85 * 0.85 * 0.8) * 1.0 * 0.75;
        assertEquals(expectedNoCrit, BossHitboxBridgeListener.computeMeleeDamage(8.0, 0.85f, true, 0.75), 1e-6);

        // Arrow scaling: base=2.0, speed=3.0 -> ceil(6.0)=6.0; crit -> 7.5; Void Worm head 1.25 -> 9.375
        assertEquals(9.375, BossHitboxBridgeListener.computeArrowDamage(2.0, 3.0, true, 1.25), 1e-6);
        // Trident flat scaling: base=8.0, body 0.75 -> 6.0
        assertEquals(6.0, BossHitboxBridgeListener.computeTridentDamage(8.0, 0.75), 1e-6);
    }

    @Test
    void enforcesPerPlayerPerBoss250msAttackIcdGuard() {
        BossHitboxBridgeListener listener = new BossHitboxBridgeListener(null);
        UUID playerA = UUID.randomUUID();
        UUID playerB = UUID.randomUUID();
        UUID boss1 = UUID.randomUUID();
        UUID boss2 = UUID.randomUUID();

        // First swing succeeds
        assertTrue(listener.tryAcquireAttackIcd(playerA, boss1, 1000L));
        // Double-hit within 250ms (e.g. 0ms, 100ms, 249ms) is blocked
        assertFalse(listener.tryAcquireAttackIcd(playerA, boss1, 1000L));
        assertFalse(listener.tryAcquireAttackIcd(playerA, boss1, 1100L));
        assertFalse(listener.tryAcquireAttackIcd(playerA, boss1, 1249L));

        // Independent player or independent boss core is NOT blocked
        assertTrue(listener.tryAcquireAttackIcd(playerB, boss1, 1050L));
        assertTrue(listener.tryAcquireAttackIcd(playerA, boss2, 1050L));

        // Exactly at 250ms boundary succeeds again and resets ICD window
        assertTrue(listener.tryAcquireAttackIcd(playerA, boss1, 1250L));
        assertFalse(listener.tryAcquireAttackIcd(playerA, boss1, 1400L));
        assertTrue(listener.tryAcquireAttackIcd(playerA, boss1, 1500L));

        // Null guard
        assertFalse(listener.tryAcquireAttackIcd(null, boss1, 2000L));
        assertFalse(listener.tryAcquireAttackIcd(playerA, null, 2000L));
    }
}
