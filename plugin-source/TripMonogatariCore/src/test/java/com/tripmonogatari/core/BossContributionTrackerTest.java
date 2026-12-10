package com.tripmonogatari.core;

import com.tripmonogatari.core.boss.BossContributionTracker;
import org.junit.jupiter.api.Test;

import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

class BossContributionTrackerTest {

    @Test
    void antiOverhealCapsAtMissingHp() {
        BossContributionTracker tracker = new BossContributionTracker(1000.0);
        UUID healer = UUID.randomUUID();
        UUID tank = UUID.randomUUID();

        // Target is missing only 6 HP even though a 20 HP heal effect fired
        tracker.recordHealing(healer, tank, 20.0, 6.0, 10_000L);
        tracker.recordHealing(healer, tank, 20.0, 0.0, 11_000L);

        assertEquals(6.0 * 0.65, tracker.totalScore(healer), 0.001);
    }

    @Test
    void selfDamageFollowedBySelfHealIsRejectedDuringLockout() {
        BossContributionTracker tracker = new BossContributionTracker(1000.0);
        UUID abuser = UUID.randomUUID();

        tracker.recordSelfDamage(abuser, 10_000L);
        tracker.recordHealing(abuser, abuser, 15.0, 15.0, 11_500L); // within 4000ms lockout
        assertEquals(0.0, tracker.totalScore(abuser), 0.001);

        // After lockout passes cleanly, legitimate healing counts
        tracker.recordHealing(abuser, abuser, 15.0, 15.0, 15_000L);
        assertEquals(15.0 * 0.65, tracker.totalScore(abuser), 0.001);
    }

    @Test
    void multiRoleTankAndSupportQualifyAlongsideDpsWhileLeecherExcluded() {
        BossContributionTracker tracker = new BossContributionTracker(1000.0);
        UUID dps = UUID.randomUUID();
        UUID tank = UUID.randomUUID();
        UUID leech = UUID.randomUUID();

        tracker.recordDamage(dps, 500.0);
        tracker.recordDamage(tank, 60.0);
        tracker.recordDamagePrevented(tank, 220.0); // Tank mitigation contributes meaningfully
        tracker.recordDamage(leech, 10.0); // Below min score 25.0 and <10%

        var list = tracker.eligibleContributors(0.10, 25.0);
        assertEquals(2, list.size());
        assertEquals(dps, list.get(0).playerId());
        assertEquals(tank, list.get(1).playerId());
    }
}
