package com.tripmonogatari.core.character;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.db.DatabaseManager;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ConcurrentHashMap;
import java.util.stream.Collectors;

/**
 * SQLite-backed persistence & in-memory cache for player Race/Element profiles.
 * Keyed strictly by UUID. Never rerolls Elements on login.
 */
public final class ProfileStorage {

    private final TripMonogatariPlugin plugin;
    private final DatabaseManager db;
    private final Map<UUID, PlayerProfile> cache = new ConcurrentHashMap<>();

    public ProfileStorage(TripMonogatariPlugin plugin, DatabaseManager db) {
        this.plugin = plugin;
        this.db = db;
    }

    public PlayerProfile getCached(UUID uuid) {
        return cache.get(uuid);
    }

    public PlayerProfile getOrCreateCached(UUID uuid) {
        return cache.computeIfAbsent(uuid, PlayerProfile::new);
    }

    public CompletableFuture<PlayerProfile> loadOrCreateAsync(UUID uuid) {
        return db.queryAsync(conn -> {
            try {
                return loadFromConn(conn, uuid);
            } catch (SQLException ex) {
                plugin.getLogger().warning("Failed to load player profile " + uuid + ": " + ex.getMessage());
                return null;
            }
        }).thenApply(loaded -> {
            PlayerProfile result = loaded != null ? loaded : new PlayerProfile(uuid);
            cache.put(uuid, result);
            return result;
        });
    }

    public void evictAndSaveAsync(UUID uuid) {
        PlayerProfile profile = cache.remove(uuid);
        if (profile != null) {
            saveAsync(profile);
        }
    }

    public CompletableFuture<Void> saveAsync(PlayerProfile profile) {
        if (profile == null) {
            return CompletableFuture.completedFuture(null);
        }
        return db.runAsync(conn -> upsertProfile(conn, profile));
    }

    public void saveSync(PlayerProfile profile) {
        if (profile == null) {
            return;
        }
        db.runSync(conn -> upsertProfile(conn, profile));
    }

    public void saveAllOnlineSync() {
        for (PlayerProfile profile : cache.values()) {
            db.runSync(conn -> upsertProfile(conn, profile));
        }
    }

    public void logAuditAsync(UUID targetUuid, String actor, String action, String oldValue, String newValue) {
        long now = System.currentTimeMillis();
        db.runAsync(conn -> {
            try (PreparedStatement ps = conn.prepareStatement("""
                INSERT INTO profile_audit_log(player_uuid, actor, action, old_value, new_value, created_at)
                VALUES(?, ?, ?, ?, ?, ?)
                """)) {
                ps.setString(1, targetUuid.toString());
                ps.setString(2, actor != null ? actor : "SYSTEM");
                ps.setString(3, action);
                ps.setString(4, oldValue);
                ps.setString(5, newValue);
                ps.setLong(6, now);
                ps.executeUpdate();
            }
        });
    }

    private PlayerProfile loadFromConn(Connection conn, UUID uuid) throws SQLException {
        try (PreparedStatement ps = conn.prepareStatement("""
            SELECT race, element, element_candidates, race_selected_at, element_awakened_at, element_cooldown_until, profile_version
            FROM player_profiles WHERE player_uuid = ?
            """)) {
            ps.setString(1, uuid.toString());
            try (ResultSet rs = ps.executeQuery()) {
                if (!rs.next()) {
                    return null;
                }
                RaceType race = RaceType.fromId(rs.getString("race"));
                ElementType element = ElementType.fromId(rs.getString("element"));
                List<ElementType> candidates = parseCandidates(rs.getString("element_candidates"));
                return new PlayerProfile(
                    uuid,
                    race,
                    element,
                    candidates,
                    rs.getLong("race_selected_at"),
                    rs.getLong("element_awakened_at"),
                    rs.getLong("element_cooldown_until"),
                    rs.getInt("profile_version")
                );
            }
        }
    }

    private static void upsertProfile(Connection conn, PlayerProfile p) throws SQLException {
        try (PreparedStatement ps = conn.prepareStatement("""
            INSERT INTO player_profiles(
                player_uuid, race, element, element_candidates, race_selected_at, element_awakened_at, element_cooldown_until, profile_version
            ) VALUES(?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(player_uuid) DO UPDATE SET
                race = excluded.race,
                element = excluded.element,
                element_candidates = excluded.element_candidates,
                race_selected_at = excluded.race_selected_at,
                element_awakened_at = excluded.element_awakened_at,
                element_cooldown_until = excluded.element_cooldown_until,
                profile_version = excluded.profile_version
            """)) {
            ps.setString(1, p.getUuid().toString());
            ps.setString(2, p.getRace() != null ? p.getRace().id : null);
            ps.setString(3, p.getElement() != null ? p.getElement().id : null);
            ps.setString(4, encodeCandidates(p.getElementCandidates()));
            ps.setLong(5, p.getRaceSelectedAt());
            ps.setLong(6, p.getElementAwakenedAt());
            ps.setLong(7, p.getElementCooldownUntil());
            ps.setInt(8, p.getProfileVersion());
            ps.executeUpdate();
        }
    }

    private static List<ElementType> parseCandidates(String raw) {
        if (raw == null || raw.isBlank()) {
            return List.of();
        }
        List<ElementType> out = new ArrayList<>();
        for (String part : raw.split(",")) {
            ElementType el = ElementType.fromId(part.trim());
            if (el != null && !out.contains(el)) {
                out.add(el);
            }
        }
        return out;
    }

    private static String encodeCandidates(List<ElementType> candidates) {
        if (candidates == null || candidates.isEmpty()) {
            return null;
        }
        return candidates.stream().map(e -> e.id).collect(Collectors.joining(","));
    }
}
