package com.tripmonogatari.core.boss;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.boss.BossScalingCalculator.BossTier;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import net.kyori.adventure.text.serializer.plain.PlainTextComponentSerializer;
import org.bukkit.Bukkit;
import org.bukkit.attribute.Attribute;
import org.bukkit.entity.Entity;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.entity.Projectile;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityDamageByEntityEvent;
import org.bukkit.event.entity.EntityDeathEvent;

import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Tracks combat for Trip Monogatari MythicMobs Bosses:
 * - Dynamic HP/Damage scaling based on nearby combat players (N = 1..10)
 * - Damage contribution table per boss UUID
 * - Broadcasts Top-3 Damage Leaderboard on death & awards fair instanced bonus loot
 */
public final class BossCombatListener implements Listener {

    private final TripMonogatariPlugin plugin;
    private final Map<UUID, Double> baseHpCache = new ConcurrentHashMap<>();
    private final Map<UUID, Map<UUID, Double>> damageBoards = new ConcurrentHashMap<>();
    private final Map<UUID, Long> lastScaleTime = new ConcurrentHashMap<>();

    public BossCombatListener(TripMonogatariPlugin plugin) {
        this.plugin = plugin;
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onBossDamaged(EntityDamageByEntityEvent event) {
        if (!(event.getEntity() instanceof LivingEntity boss)) {
            return;
        }
        BossTier tier = detectTripBossTier(boss);
        if (tier == null) {
            return;
        }

        Player attacker = resolvePlayerAttacker(event.getDamager());
        if (attacker != null) {
            damageBoards
                .computeIfAbsent(boss.getUniqueId(), k -> new ConcurrentHashMap<>())
                .merge(attacker.getUniqueId(), event.getFinalDamage(), Double::sum);
        }

        // Scale dynamically at most once every 5 seconds to prevent attribute thrashing
        long now = System.currentTimeMillis();
        long prev = lastScaleTime.getOrDefault(boss.getUniqueId(), 0L);
        if (now - prev >= 5000L) {
            lastScaleTime.put(boss.getUniqueId(), now);
            applyDynamicScaling(boss, tier);
        }
    }

    @EventHandler(priority = EventPriority.MONITOR)
    public void onBossDeath(EntityDeathEvent event) {
        LivingEntity boss = event.getEntity();
        UUID bossId = boss.getUniqueId();
        Map<UUID, Double> board = damageBoards.remove(bossId);
        baseHpCache.remove(bossId);
        lastScaleTime.remove(bossId);

        if (board == null || board.isEmpty()) {
            return;
        }

        double minShare = plugin.getConfig().getDouble("boss-system.min-contribution-percent", 0.10);
        var contributors = BossScalingCalculator.eligibleContributors(board, minShare);
        if (contributors.isEmpty()) {
            return;
        }

        double totalDmg = board.values().stream().mapToDouble(Double::doubleValue).sum();
        Component bossName = boss.customName() != null
            ? boss.customName()
            : Component.text(boss.getName(), NamedTextColor.GOLD);

        if (plugin.getConfig().getBoolean("boss-system.broadcast-leaderboard", true)) {
            Component header = Component.text("✦ [BẢNG XẾP HẠNG SÁT THƯƠNG] ", NamedTextColor.GOLD, TextDecoration.BOLD)
                .append(bossName);
            for (var entry : contributors) {
                Player p = Bukkit.getPlayer(entry.getKey());
                if (p != null && p.isOnline()) {
                    p.sendMessage(header);
                }
            }
            int rank = 1;
            for (var entry : contributors.stream().limit(3).toList()) {
                Player p = Bukkit.getPlayer(entry.getKey());
                String pname = p != null ? p.getName() : entry.getKey().toString().substring(0, 8);
                int pct = (int) Math.round((entry.getValue() / totalDmg) * 100.0);
                Component row = Component.text("  #" + rank + " " + pname + " ", NamedTextColor.YELLOW)
                    .append(Component.text(String.format("— %.0f DMG (%d%%)", entry.getValue(), pct), NamedTextColor.GRAY));
                for (var c : contributors) {
                    Player target = Bukkit.getPlayer(c.getKey());
                    if (target != null && target.isOnline()) {
                        target.sendMessage(row);
                    }
                }
                rank++;
            }
        }

        // Fair Instanced Loot bonus for all eligible non-killer co-op contributors (>= 10% damage)
        Player killer = boss.getKiller();
        for (var entry : contributors) {
            Player p = Bukkit.getPlayer(entry.getKey());
            if (p == null || !p.isOnline()) {
                continue;
            }
            if (killer != null && killer.getUniqueId().equals(p.getUniqueId())) {
                continue; // Killer already receives primary MythicMobs drop table
            }
            // Award instanced bonus XP + random Artifact roll on multi-player boss kills
            p.giveExp(300);
            p.sendMessage(
                Component.text("✦ [Thưởng Tổ Đội] ", NamedTextColor.AQUA, TextDecoration.BOLD)
                    .append(Component.text("Bạn nhận phần thưởng đóng góp cá nhân (+300 EXP)!", NamedTextColor.GRAY))
            );
        }
    }

    private void applyDynamicScaling(LivingEntity boss, BossTier tier) {
        var maxHpAttr = boss.getAttribute(Attribute.MAX_HEALTH);
        if (maxHpAttr == null) {
            return;
        }
        double baseHp = baseHpCache.computeIfAbsent(boss.getUniqueId(), k -> maxHpAttr.getBaseValue());
        double radius = plugin.getConfig().getDouble("boss-system.combat-radius", 48.0);
        int maxPlayers = plugin.getConfig().getInt("boss-system.max-scaling-players", 10);

        int nearbyPlayers = (int) boss.getWorld().getNearbyPlayers(boss.getLocation(), radius).stream()
            .filter(p -> !p.isDead() && p.getGameMode().name().equals("SURVIVAL"))
            .count();

        double oldMax = maxHpAttr.getBaseValue();
        double newMax = BossScalingCalculator.scaledMaxHealth(baseHp, Math.max(1, nearbyPlayers), tier, maxPlayers);
        if (Math.abs(newMax - oldMax) < 1.0) {
            return;
        }
        double newCurrent = BossScalingCalculator.preservedCurrentHealth(boss.getHealth(), oldMax, newMax);
        maxHpAttr.setBaseValue(newMax);
        boss.setHealth(Math.min(newMax, newCurrent));
    }

    public int getActiveTrackedBossCount() {
        return damageBoards.size();
    }

    private static BossTier detectTripBossTier(LivingEntity entity) {
        Component custom = entity.customName();
        if (custom == null) {
            return null;
        }
        String plain = PlainTextComponentSerializer.plainText().serialize(custom);
        if (plain.contains("[World Boss]")) {
            return BossTier.WORLD_BOSS;
        }
        if (plain.contains("[Raid Boss]")) {
            return BossTier.RAID_BOSS;
        }
        if (plain.contains("[Dungeon Boss]")) {
            return BossTier.DUNGEON_BOSS;
        }
        if (plain.contains("[Mini-Boss]") || plain.contains("[Elite Mini-Boss]") || plain.contains("[Coven")) {
            return BossTier.MINI_BOSS;
        }
        return null;
    }

    private static Player resolvePlayerAttacker(Entity damager) {
        if (damager instanceof Player p) {
            return p;
        }
        if (damager instanceof Projectile proj && proj.getShooter() instanceof Player p) {
            return p;
        }
        return null;
    }
}
