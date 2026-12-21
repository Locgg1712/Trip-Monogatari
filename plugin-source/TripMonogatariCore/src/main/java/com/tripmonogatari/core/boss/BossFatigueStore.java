package com.tripmonogatari.core.boss;

import java.sql.Connection;
import java.sql.SQLException;
import java.util.Collections;
import java.util.HashMap;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

/** One fixed window from the first credited kill, independently per player and boss. */
final class BossFatigueStore {
    private BossFatigueStore() {}

    static String partyTier(int kills) {
        double scale = BossMechanicsEngine.recordFatigueTier(kills).expMultiplier();
        return scale == 1.0 ? "full" : scale == 0.5 ? "half" : "quarter";
    }

    static Map<UUID, Integer> record(Connection conn, Set<UUID> participants, String boss,
                                     long now, long windowMs) throws SQLException {
        if (participants.isEmpty()) return Map.of();
        // A party is credited by a single SQLite statement, even on a partial failure.
        String values = String.join(",", Collections.nCopies(participants.size(), "(?, ?, 1, ?)"));
        Map<UUID, Integer> counts = new HashMap<>();
        try (var statement = conn.prepareStatement("""
            INSERT INTO boss_fatigue(player_uuid, boss_id, kills, window_start)
            VALUES %s
            ON CONFLICT(player_uuid, boss_id) DO UPDATE SET
                kills = CASE WHEN excluded.window_start - window_start >= ? THEN 1 ELSE kills + 1 END,
                window_start = CASE WHEN excluded.window_start - window_start >= ?
                    THEN excluded.window_start ELSE window_start END
            RETURNING player_uuid, kills
            """.formatted(values))) {
            int index = 1;
            for (UUID id : participants) {
                statement.setString(index++, id.toString());
                statement.setString(index++, boss);
                statement.setLong(index++, now);
            }
            statement.setLong(index++, windowMs);
            statement.setLong(index, windowMs);
            try (var rows = statement.executeQuery()) {
                while (rows.next()) counts.put(UUID.fromString(rows.getString(1)), rows.getInt(2));
            }
        }
        return counts;
    }
}
