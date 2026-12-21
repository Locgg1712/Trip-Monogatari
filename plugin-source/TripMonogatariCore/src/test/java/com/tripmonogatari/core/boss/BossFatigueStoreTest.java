package com.tripmonogatari.core.boss;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import java.nio.file.Path;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.Executors;
import java.util.concurrent.CountDownLatch;
import static org.junit.jupiter.api.Assertions.*;

class BossFatigueStoreTest {
    @TempDir Path folder;
    static final long DAY = 86_400_000L;
    final UUID a = UUID.randomUUID(), b = UUID.randomUUID();

    Connection open() throws SQLException {
        var conn = DriverManager.getConnection("jdbc:sqlite:" + folder.resolve("fatigue.db"));
        try (var st = conn.createStatement()) {
            st.execute("CREATE TABLE IF NOT EXISTS boss_fatigue(player_uuid TEXT, boss_id TEXT, "
                + "kills INTEGER, window_start BIGINT, PRIMARY KEY(player_uuid,boss_id))");
        }
        return conn;
    }

    @Test void restartAndBoundary() throws Exception {
        try (var conn = open()) {
            for (int i = 0; i < 5; i++) {
                int count = BossFatigueStore.record(conn, Set.of(a), "shogun", 100 + i, DAY).get(a);
                assertEquals(i + 1, count);
                assertEquals(i < 2 ? "full" : i < 4 ? "half" : "quarter", BossFatigueStore.partyTier(count));
            }
            assertEquals(1, BossFatigueStore.record(conn, Set.of(a), "mimic", 1000, DAY).get(a));
        }
        try (var conn = open()) {
            assertEquals(Map.of(a, 6, b, 1), BossFatigueStore.record(conn, Set.of(a,b), "shogun", 99 + DAY, DAY));
            assertEquals(Map.of(a, 1, b, 2), BossFatigueStore.record(conn, Set.of(a,b), "shogun", 100 + DAY, DAY));
            assertEquals(2, BossFatigueStore.record(conn, Set.of(a), "mimic", 100 + DAY, DAY).get(a));
        }
    }

    @Test void failedPartyUpdateDoesNotChargeOtherMembers() throws Exception {
        try (var conn = open(); var st = conn.createStatement()) {
            st.execute("CREATE TRIGGER fail_member BEFORE INSERT ON boss_fatigue WHEN NEW.player_uuid = '"
                + b + "' BEGIN SELECT RAISE(ABORT, 'test'); END");
            var party = new java.util.LinkedHashSet<>(java.util.List.of(a, b));
            assertThrows(SQLException.class, () -> BossFatigueStore.record(conn, party, "mimic", 1, DAY));
            assertEquals(1, BossFatigueStore.record(conn, Set.of(a), "mimic", 2, DAY).get(a));
        }
    }

    @Test void concurrentWritersDoNotLoseIncrements() throws Exception {
        try (var c1 = open(); var c2 = open(); var pool = Executors.newFixedThreadPool(2)) {
            var start = new CountDownLatch(1);
            var one = pool.submit(() -> { start.await(); return BossFatigueStore.record(c1, Set.of(a), "mimic", 1, DAY).get(a); });
            var two = pool.submit(() -> { start.await(); return BossFatigueStore.record(c2, Set.of(a), "mimic", 1, DAY).get(a); });
            start.countDown();
            assertEquals(Set.of(1, 2), Set.of(one.get(), two.get()));
        }
    }
}
