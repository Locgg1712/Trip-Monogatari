package com.tripmonogatari.core.survival;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.db.DatabaseManager;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.Material;
import org.bukkit.Sound;
import org.bukkit.World;
import org.bukkit.block.Block;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.player.PlayerInteractEvent;

import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Lightweight Waystones system using vanilla Lodestones + SQLite persistence.
 * Shift+Right-Click any Lodestone to bind a Waystone; use `/trip waystone [name]` to teleport.
 */
public final class WaystoneManager implements Listener {

    private final TripMonogatariPlugin plugin;
    private final DatabaseManager db;
    private final Map<UUID, Long> cooldowns = new ConcurrentHashMap<>();

    public WaystoneManager(TripMonogatariPlugin plugin, DatabaseManager db) {
        this.plugin = plugin;
        this.db = db;
    }

    @EventHandler(ignoreCancelled = true)
    public void onLodestoneBind(PlayerInteractEvent event) {
        if (event.getAction() != Action.RIGHT_CLICK_BLOCK || !event.getPlayer().isSneaking()) {
            return;
        }
        Block block = event.getClickedBlock();
        if (block == null || block.getType() != Material.LODESTONE) {
            return;
        }
        Player p = event.getPlayer();
        Location loc = block.getLocation().add(0.5, 1.0, 0.5);
        String wsName = "ws_" + block.getX() + "_" + block.getZ();
        int maxWs = plugin.getConfig().getInt("survival.waystones.max-waystones-per-player", 16);

        db.runAsync(conn -> {
            int count = 0;
            try (PreparedStatement c = conn.prepareStatement("SELECT COUNT(*) FROM waystones WHERE player_uuid = ?")) {
                c.setString(1, p.getUniqueId().toString());
                try (ResultSet rs = c.executeQuery()) {
                    if (rs.next()) count = rs.getInt(1);
                }
            }
            if (count >= maxWs) {
                Bukkit.getScheduler().runTask(plugin, () ->
                    p.sendMessage(Component.text("[Waystones] ", NamedTextColor.RED)
                        .append(Component.text("Đã đạt giới hạn " + maxWs + " Waystone!", NamedTextColor.GRAY))));
                return;
            }
            try (PreparedStatement ps = conn.prepareStatement(
                "INSERT OR REPLACE INTO waystones(player_uuid, name, world, x, y, z) VALUES(?, ?, ?, ?, ?, ?)")) {
                ps.setString(1, p.getUniqueId().toString());
                ps.setString(2, wsName);
                ps.setString(3, loc.getWorld().getName());
                ps.setDouble(4, loc.getX());
                ps.setDouble(5, loc.getY());
                ps.setDouble(6, loc.getZ());
                ps.executeUpdate();
            }
            Bukkit.getScheduler().runTask(plugin, () -> {
                p.playSound(p.getLocation(), Sound.BLOCK_BEACON_ACTIVATE, 0.9f, 1.3f);
                p.sendMessage(Component.text("✦ [Waystone] ", NamedTextColor.AQUA)
                    .append(Component.text("Đã lưu Waystone '" + wsName + "'! Dùng /trip waystone " + wsName + " để dịch chuyển.", NamedTextColor.GREEN)));
            });
        });
    }

    public void listOrTeleport(Player player, String targetName) {
        if (targetName == null || targetName.isBlank()) {
            db.queryAsync(conn -> {
                List<String> list = new ArrayList<>();
                try (PreparedStatement ps = conn.prepareStatement("SELECT name, world, x, y, z FROM waystones WHERE player_uuid = ?")) {
                    ps.setString(1, player.getUniqueId().toString());
                    try (ResultSet rs = ps.executeQuery()) {
                        while (rs.next()) {
                            list.add(String.format("%s (%s: %.0f, %.0f, %.0f)",
                                rs.getString("name"), rs.getString("world"),
                                rs.getDouble("x"), rs.getDouble("y"), rs.getDouble("z")));
                        }
                    }
                } catch (Exception ignored) {}
                return list;
            }).thenAccept(list -> Bukkit.getScheduler().runTask(plugin, () -> {
                player.sendMessage(Component.text("=== WAYSTONES CỦA BẠN (Shift+Chuột phải Lodestone để lưu) ===", NamedTextColor.AQUA));
                if (list == null || list.isEmpty()) {
                    player.sendMessage(Component.text(" (Chưa có Waystone nào)", NamedTextColor.GRAY));
                } else {
                    for (String row : list) {
                        player.sendMessage(Component.text(" • " + row, NamedTextColor.YELLOW));
                    }
                }
            }));
            return;
        }

        long cdMs = plugin.getConfig().getLong("survival.waystones.teleport-cooldown-seconds", 45L) * 1000L;
        long now = System.currentTimeMillis();
        long last = cooldowns.getOrDefault(player.getUniqueId(), 0L);
        if (now - last < cdMs) {
            long rem = (cdMs - (now - last)) / 1000L;
            player.sendMessage(Component.text("[Waystone] Đang hồi chiêu (" + rem + "s).", NamedTextColor.RED));
            return;
        }

        db.queryAsync(conn -> {
            try (PreparedStatement ps = conn.prepareStatement("SELECT world, x, y, z FROM waystones WHERE player_uuid = ? AND name = ?")) {
                ps.setString(1, player.getUniqueId().toString());
                ps.setString(2, targetName);
                try (ResultSet rs = ps.executeQuery()) {
                    if (rs.next()) {
                        return new Object[]{rs.getString("world"), rs.getDouble("x"), rs.getDouble("y"), rs.getDouble("z")};
                    }
                }
            } catch (Exception ignored) {}
            return null;
        }).thenAccept(row -> Bukkit.getScheduler().runTask(plugin, () -> {
            if (row == null) {
                player.sendMessage(Component.text("[Waystone] Không tìm thấy '" + targetName + "'.", NamedTextColor.RED));
                return;
            }
            World w = Bukkit.getWorld((String) row[0]);
            if (w == null) {
                player.sendMessage(Component.text("[Waystone] Thế giới đích chưa được tải.", NamedTextColor.RED));
                return;
            }
            cooldowns.put(player.getUniqueId(), System.currentTimeMillis());
            Location dest = new Location(w, (Double) row[1], (Double) row[2], (Double) row[3]);
            player.teleportAsync(dest).thenAccept(ok -> {
                if (ok) {
                    player.playSound(dest, Sound.ENTITY_ENDERMAN_TELEPORT, 1.0f, 1.1f);
                    player.sendMessage(Component.text("✦ Đã dịch chuyển tới Waystone '" + targetName + "'!", NamedTextColor.GREEN));
                }
            });
        }));
    }
}
