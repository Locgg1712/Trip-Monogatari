package com.tripmonogatari.core.survival;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.db.DatabaseManager;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.Sound;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.PlayerDeathEvent;
import org.bukkit.inventory.ItemStack;

import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.util.ArrayList;
import java.util.List;

/**
 * Corpse / Death Grave manager: safely archives dropped items & XP into SQLite on death
 * and allows the owner to atomically reclaim them when returning within 5 blocks of their grave
 * (prevents item despawn & death-quit duplication!).
 */
public final class CorpseGraveManager implements Listener {

    private final TripMonogatariPlugin plugin;
    private final DatabaseManager db;

    public CorpseGraveManager(TripMonogatariPlugin plugin, DatabaseManager db) {
        this.plugin = plugin;
        this.db = db;
    }

    @EventHandler(priority = EventPriority.HIGHEST, ignoreCancelled = true)
    public void onPlayerDeath(PlayerDeathEvent event) {
        if (event.getKeepInventory() || event.getDrops().isEmpty()) {
            return;
        }
        Player player = event.getEntity();
        Location loc = player.getLocation();
        List<ItemStack> snapshot = new ArrayList<>();
        for (ItemStack item : event.getDrops()) {
            if (item != null && !item.getType().isAir()) {
                snapshot.add(item.clone());
            }
        }
        if (snapshot.isEmpty()) {
            return;
        }

        double keepXpPct = plugin.getConfig().getDouble("survival.corpse-graves.keep-xp-percent", 0.75);
        int savedXp = (int) Math.round(event.getDroppedExp() * keepXpPct);

        byte[] blob = serializeItems(snapshot);
        event.getDrops().clear();
        event.setDroppedExp(0);

        int bx = loc.getBlockX(), by = loc.getBlockY(), bz = loc.getBlockZ();
        String worldName = loc.getWorld().getName();
        long now = System.currentTimeMillis();

        db.runAsync(conn -> {
            try (PreparedStatement ps = conn.prepareStatement(
                "INSERT INTO graves(player_uuid, world, x, y, z, xp, items_blob, created_at, claimed) VALUES(?, ?, ?, ?, ?, ?, ?, ?, 0)")) {
                ps.setString(1, player.getUniqueId().toString());
                ps.setString(2, worldName);
                ps.setInt(3, bx);
                ps.setInt(4, by);
                ps.setInt(5, bz);
                ps.setInt(6, savedXp);
                ps.setBytes(7, blob);
                ps.setLong(8, now);
                ps.executeUpdate();
            }
            Bukkit.getScheduler().runTask(plugin, () ->
                player.sendMessage(
                    Component.text("✝ [Mộ Giữ Đồ] ", NamedTextColor.GOLD)
                        .append(Component.text(
                            "Đồ của bạn đã được cất an toàn tại " + worldName + " (" + bx + ", " + by + ", " + bz
                                + ")! Quay lại gần mộ và gõ /trip grave để nhận lại.",
                            NamedTextColor.YELLOW
                        ))
                )
            );
        });
    }

    public void reclaimNearestGrave(Player player) {
        Location ploc = player.getLocation();
        db.queryAsync(conn -> {
            try (PreparedStatement ps = conn.prepareStatement(
                "SELECT grave_id, world, x, y, z, xp, items_blob FROM graves WHERE player_uuid = ? AND claimed = 0 ORDER BY created_at DESC LIMIT 1")) {
                ps.setString(1, player.getUniqueId().toString());
                try (ResultSet rs = ps.executeQuery()) {
                    if (!rs.next()) return null;
                    int gid = rs.getInt("grave_id");
                    String w = rs.getString("world");
                    int gx = rs.getInt("x"), gy = rs.getInt("y"), gz = rs.getInt("z");
                    int xp = rs.getInt("xp");
                    byte[] blob = rs.getBytes("items_blob");
                    if (!ploc.getWorld().getName().equals(w) || ploc.distanceSquared(new Location(ploc.getWorld(), gx, gy, gz)) > 36.0) {
                        return new Object[]{"FAR", w, gx, gy, gz};
                    }
                    // Atomically mark claimed BEFORE handing items to prevent double-claim dupe!
                    try (PreparedStatement upd = conn.prepareStatement("UPDATE graves SET claimed = 1 WHERE grave_id = ? AND claimed = 0")) {
                        upd.setInt(1, gid);
                        if (upd.executeUpdate() != 1) return null;
                    }
                    return new Object[]{"OK", xp, blob};
                }
            } catch (Exception e) {
                plugin.getLogger().warning("Grave reclaim error: " + e.getMessage());
                return null;
            }
        }).thenAccept(res -> Bukkit.getScheduler().runTask(plugin, () -> {
            if (res == null) {
                player.sendMessage(Component.text("[Mộ Giữ Đồ] Bạn không có ngôi mộ nào chưa nhận.", NamedTextColor.GRAY));
                return;
            }
            if ("FAR".equals(res[0])) {
                player.sendMessage(Component.text("[Mộ Giữ Đồ] ", NamedTextColor.YELLOW)
                    .append(Component.text("Mộ gần nhất ở " + res[1] + " (" + res[2] + ", " + res[3] + ", " + res[4] + ") — hãy lại gần trong vòng 6 block!", NamedTextColor.GRAY)));
                return;
            }
            int xp = (Integer) res[1];
            List<ItemStack> items = deserializeItems((byte[]) res[2]);
            for (ItemStack item : items) {
                var overflow = player.getInventory().addItem(item);
                for (ItemStack drop : overflow.values()) {
                    player.getWorld().dropItemNaturally(player.getLocation(), drop);
                }
            }
            if (xp > 0) player.giveExp(xp);
            player.playSound(player.getLocation(), Sound.ENTITY_PLAYER_LEVELUP, 1.0f, 1.2f);
            player.sendMessage(Component.text("✦ [Mộ Giữ Đồ] Đã nhận lại toàn bộ vật phẩm & EXP!", NamedTextColor.GREEN));
        }));
    }

    private static byte[] serializeItems(List<ItemStack> items) {
        try (ByteArrayOutputStream baos = new ByteArrayOutputStream();
             DataOutputStream dos = new DataOutputStream(baos)) {
            dos.writeInt(items.size());
            for (ItemStack item : items) {
                byte[] b = item.serializeAsBytes();
                dos.writeInt(b.length);
                dos.write(b);
            }
            return baos.toByteArray();
        } catch (Exception e) {
            return new byte[0];
        }
    }

    private static List<ItemStack> deserializeItems(byte[] data) {
        List<ItemStack> out = new ArrayList<>();
        if (data == null || data.length == 0) return out;
        try (DataInputStream dis = new DataInputStream(new ByteArrayInputStream(data))) {
            int count = dis.readInt();
            for (int i = 0; i < count; i++) {
                int len = dis.readInt();
                byte[] b = new byte[len];
                dis.readFully(b);
                out.add(ItemStack.deserializeBytes(b));
            }
        } catch (Exception ignored) {
        }
        return out;
    }
}
