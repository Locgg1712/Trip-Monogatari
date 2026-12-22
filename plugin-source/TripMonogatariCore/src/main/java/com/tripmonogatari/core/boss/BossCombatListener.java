package com.tripmonogatari.core.boss;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.boss.BossContributionTracker.ContributionSummary;
import com.tripmonogatari.core.boss.BossScalingCalculator.BossTier;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import net.kyori.adventure.text.serializer.plain.PlainTextComponentSerializer;
import org.bukkit.Bukkit;
import org.bukkit.GameMode;
import org.bukkit.attribute.Attribute;
import org.bukkit.entity.Boss;
import org.bukkit.entity.ElderGuardian;
import org.bukkit.entity.Entity;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.entity.Projectile;
import org.bukkit.entity.Warden;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityDamageByEntityEvent;
import org.bukkit.event.entity.EntityDamageEvent;
import org.bukkit.event.entity.EntityDamageEvent.DamageCause;
import org.bukkit.event.entity.EntityDeathEvent;
import org.bukkit.event.entity.EntityRegainHealthEvent;

import java.util.LinkedHashSet;
import java.util.Locale;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Tracks combat for Trip Monogatari MythicMobs Bosses (Gameplay Rework V1):
 * - Diminishing-return HP/Damage scaling based on high-water active participants (no abrupt drops on disconnect/death)
 * - Multi-role anti-abuse contribution (Effective Damage, Missing-HP Healing, Mitigation/Shielding)
 * - Broadcasts Top-3 Contribution Leaderboard on death & awards fair instanced co-op bonus loot
 */
public final class BossCombatListener implements Listener {

    private final TripMonogatariPlugin plugin;
    private final Map<UUID, Double> baseHpCache = new ConcurrentHashMap<>();
    private final Map<UUID, BossContributionTracker> trackers = new ConcurrentHashMap<>();
    private final Map<UUID, Integer> peakParticipants = new ConcurrentHashMap<>();
    private final Map<UUID, Long> lastScaleTime = new ConcurrentHashMap<>();

    public BossCombatListener(TripMonogatariPlugin plugin) {
        this.plugin = plugin;
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onCombatDamage(EntityDamageByEntityEvent event) {
        Entity victimEntity = event.getEntity();
        Entity rawDamager = event.getDamager();

        // 1. Track self-damage (thorns/arrow/pearl/custom) for anti-abuse healing lockout
        if (victimEntity instanceof Player victim) {
            Player damagerPlayer = resolvePlayerAttacker(rawDamager);
            if (damagerPlayer != null && damagerPlayer.getUniqueId().equals(victim.getUniqueId())) {
                long now = System.currentTimeMillis();
                for (BossContributionTracker t : trackers.values()) {
                    t.recordSelfDamage(victim.getUniqueId(), now);
                }
            }
        }

        // 2. Player hitting a Boss -> record effective damage & apply diminishing-return HP scaling
        if (victimEntity instanceof LivingEntity boss) {
            BossTier tier = detectTripBossTier(boss);
            if (tier != null) {
                BossContributionTracker tracker = getOrCreateTracker(boss);
                Player attacker = resolvePlayerAttacker(rawDamager);
                if (attacker != null && event.getFinalDamage() > 0.0) {
                    tracker.recordDamage(attacker.getUniqueId(), event.getFinalDamage());
                }

                long now = System.currentTimeMillis();
                long prev = lastScaleTime.getOrDefault(boss.getUniqueId(), 0L);
                if (now - prev >= 5000L) {
                    lastScaleTime.put(boss.getUniqueId(), now);
                    if (plugin.getConfig().getBoolean("boss-system.datapack-owned.scaling", true)) {
                        updatePeakParticipantsOnly(boss);
                    } else {
                        applyDynamicScaling(boss, tier);
                    }
                }
                return;
            }
        }

        // 3. Boss hitting a Player -> record shield / blocking / armor mitigation contribution
        if (victimEntity instanceof Player defender && rawDamager instanceof LivingEntity attackerMob) {
            BossTier bossTier = detectTripBossTier(attackerMob);
            if (bossTier != null) {
                double blocked = Math.max(0.0, -event.getDamage(EntityDamageEvent.DamageModifier.BLOCKING));
                double absorbed = Math.max(0.0, -event.getDamage(EntityDamageEvent.DamageModifier.ABSORPTION));
                double prevented = blocked + absorbed;
                if (prevented > 0.0) {
                    getOrCreateTracker(attackerMob).recordDamagePrevented(defender.getUniqueId(), prevented);
                }
            }
        }
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onSelfEnvironmentalDamage(EntityDamageEvent event) {
        if (!(event.getEntity() instanceof Player player)) {
            return;
        }
        DamageCause cause = event.getCause();
        if (cause == DamageCause.FALL || cause == DamageCause.FIRE || cause == DamageCause.FIRE_TICK
            || cause == DamageCause.LAVA || cause == DamageCause.DROWNING || cause == DamageCause.SUFFOCATION) {
            long now = System.currentTimeMillis();
            for (BossContributionTracker t : trackers.values()) {
                t.recordSelfDamage(player.getUniqueId(), now);
            }
        }
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onPlayerRegainHealth(EntityRegainHealthEvent event) {
        if (!(event.getEntity() instanceof Player healed) || event.getAmount() <= 0.0) {
            return;
        }
        var maxHpAttr = healed.getAttribute(Attribute.MAX_HEALTH);
        if (maxHpAttr == null) {
            return;
        }
        double missingHp = Math.max(0.0, maxHpAttr.getValue() - healed.getHealth());
        if (missingHp <= 0.0) {
            return;
        }
        // Only credit healing while engaged near an active tracked Boss encounter
        if (trackers.isEmpty()) {
            return;
        }
        double radius = plugin.getConfig().getDouble("boss-system.combat-radius", 48.0);
        double maxDistSq = radius * radius;
        long now = System.currentTimeMillis();
        for (var entry : trackers.entrySet()) {
            Entity bossEntity = Bukkit.getEntity(entry.getKey());
            if (bossEntity == null || !bossEntity.getWorld().equals(healed.getWorld())) {
                continue;
            }
            if (bossEntity.getLocation().distanceSquared(healed.getLocation()) <= maxDistSq) {
                entry.getValue().recordHealing(healed.getUniqueId(), healed.getUniqueId(), event.getAmount(), missingHp, now);
            }
        }
    }

    /**
     * Allows external combat systems (e.g. Element Stone Guard or Holy Seal) to credit mitigated damage
     * to any nearby active Boss encounter tracker.
     */
    public void recordMitigationNearActiveBoss(Player player, double preventedAmount) {
        if (player == null || preventedAmount <= 0.0 || trackers.isEmpty()) {
            return;
        }
        double radius = plugin.getConfig().getDouble("boss-system.combat-radius", 48.0);
        double maxDistSq = radius * radius;
        for (var entry : trackers.entrySet()) {
            Entity bossEntity = Bukkit.getEntity(entry.getKey());
            if (bossEntity != null && bossEntity.getWorld().equals(player.getWorld())
                && bossEntity.getLocation().distanceSquared(player.getLocation()) <= maxDistSq) {
                entry.getValue().recordDamagePrevented(player.getUniqueId(), preventedAmount);
            }
        }
    }

    static boolean terrainHazard(DamageCause cause) {
        return switch (cause) {
            case SUFFOCATION, DROWNING, FALL, FIRE, FIRE_TICK, LAVA, HOT_FLOOR,
                 CONTACT, FREEZE, CRAMMING, DRYOUT -> true;
            default -> false;
        };
    }

    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onCoreTerrainDamage(EntityDamageEvent event) {
        if (terrainHazard(event.getCause()) && event.getEntity().getScoreboardTags().contains("tm.dp_boss_core")
                && event.getDamageSource().getCausingEntity() == null) {
            event.setCancelled(true);
        }
    }

    // The marker watchdog cannot distinguish a chunk unload from a real kill.
    // Record only a player-caused death. The datapack consumes this receipt once.
    private boolean confirmCoreKill(EntityDeathEvent event) {
        LivingEntity core = event.getEntity();
        if (!core.getScoreboardTags().contains("tm.dp_boss_core")) return true;
        event.getDrops().clear();
        event.setDroppedExp(0);
        if (!(event.getDamageSource().getCausingEntity() instanceof Player player)
                || player.getGameMode() != GameMode.SURVIVAL) {
            plugin.getLogger().info("Boss removed without reward " + core.getScoreboardTags()
                + " at " + core.getLocation() + " source " + event.getDamageSource().getDamageType());
            return false;
        }
        var objective = Bukkit.getScoreboardManager().getMainScoreboard().getObjective("tm.boss_uid");
        if (objective == null) return false;
        var uid = objective.getScoreFor(core);
        if (!uid.isScoreSet() || uid.getScore() <= 0) return false;
        objective.getScore("#won." + uid.getScore()).setScore(1);
        return true;
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onBossDeath(EntityDeathEvent event) {
        LivingEntity boss = event.getEntity();
        UUID bossId = boss.getUniqueId();
        BossContributionTracker tracker = trackers.remove(bossId);
        baseHpCache.remove(bossId);
        peakParticipants.remove(bossId);
        lastScaleTime.remove(bossId);

        if (!confirmCoreKill(event)) return;
        if (tracker == null && detectTripBossTier(boss) == null) {
            return;
        }

        double minShare = plugin.getConfig().getDouble("boss-system.contribution.min-contribution-percent", 0.10);
        double minScore = plugin.getConfig().getDouble("boss-system.contribution.min-effective-score", 25.0);
        List<ContributionSummary> contributors = tracker == null ? List.of()
            : tracker.eligibleContributors(minShare, minScore);
        settleEncounter(boss, contributors);
        if (contributors.isEmpty()) {
            return;
        }

        Component bossName = boss.customName() != null
            ? boss.customName()
            : Component.text(boss.getName(), NamedTextColor.GOLD);

        if (plugin.getConfig().getBoolean("boss-system.broadcast-leaderboard", true)) {
            Component header = Component.text("✦ [BẢNG ĐÓNG GÓP TỔ ĐỘI] ", NamedTextColor.GOLD, TextDecoration.BOLD)
                .append(bossName);
            for (var entry : contributors) {
                Player p = Bukkit.getPlayer(entry.playerId());
                if (p != null && p.isOnline()) {
                    p.sendMessage(header);
                }
            }
            int rank = 1;
            for (var entry : contributors.stream().limit(3).toList()) {
                Player p = Bukkit.getPlayer(entry.playerId());
                String pname = p != null ? p.getName() : entry.playerId().toString().substring(0, 8);
                int pct = (int) Math.round(entry.shareRatio() * 100.0);
                Component row = Component.text("  #" + rank + " " + pname + " ", NamedTextColor.YELLOW)
                    .append(Component.text(
                        String.format("— %.0fđ (%d%% · DMG %.0f / Heal %.0f / Tank %.0f)",
                            entry.totalScore(), pct, entry.effectiveDamage(), entry.effectiveHealing(), entry.damagePrevented()),
                        NamedTextColor.GRAY
                    ));
                for (var c : contributors) {
                    Player target = Bukkit.getPlayer(c.playerId());
                    if (target != null && target.isOnline()) {
                        target.sendMessage(row);
                    }
                }
                rank++;
            }
        }

    }

    private static String extractBossKey(LivingEntity boss) {
        Component custom = boss.customName();
        if (custom == null) return boss.getType().name();
        String plain = PlainTextComponentSerializer.plainText().serialize(custom);
        int dash = plain.indexOf("—");
        String head = dash > 0 ? plain.substring(0, dash).trim() : plain.trim();
        return head.toLowerCase(Locale.ROOT).replaceAll("[^a-z0-9]+", "_");
    }

    private void settleEncounter(LivingEntity boss, List<ContributionSummary> contributors) {
        Player killer = boss.getKiller();
        UUID primary = killer == null ? null : killer.getUniqueId();
        var participants = new LinkedHashSet<UUID>();
        if (primary != null) participants.add(primary);
        for (var entry : contributors) participants.add(entry.playerId());
        participants.removeIf(id -> {
            Player p = Bukkit.getPlayer(id);
            return p == null || !p.isOnline() || p.getGameMode() == GameMode.SPECTATOR
                || p.getGameMode() == GameMode.CREATIVE;
        });
        if (participants.isEmpty()) return;

        Map<UUID, Integer> counts = Map.of();
        if (plugin.getConfig().getBoolean("boss-system.fatigue.enabled", true)) {
            long hours = Math.max(1L, plugin.getConfig().getLong("boss-system.fatigue.window-hours", 24L));
            long now = System.currentTimeMillis();
            String key = extractBossKey(boss);
            try {
                // One serialized DB task for the party. Deliver before players can log out.
                counts = plugin.getDatabase().callSync(conn ->
                    BossFatigueStore.record(conn, participants, key, now, hours * 3_600_000L));
            } catch (IllegalStateException ex) {
                plugin.getLogger().warning("Could not record fatigue for " + key
                    + ", using full party rewards: " + ex.getMessage());
            }
        }
        for (UUID id : participants) {
            if (id.equals(primary)) continue; // Primary loot belongs to the boss datapack.
            String tier = BossFatigueStore.partyTier(counts.getOrDefault(id, 1));
            Bukkit.dispatchCommand(Bukkit.getConsoleSender(),
                "minecraft:execute as " + id + " run function trip_monogatari:boss_system/party/" + tier);
        }
    }

    private BossContributionTracker getOrCreateTracker(LivingEntity boss) {
        return trackers.computeIfAbsent(boss.getUniqueId(), id -> {
            var maxHpAttr = boss.getAttribute(Attribute.MAX_HEALTH);
            double baseHp = baseHpCache.computeIfAbsent(
                id,
                k -> maxHpAttr != null ? maxHpAttr.getBaseValue() : Math.max(100.0, boss.getHealth())
            );
            var cfg = plugin.getConfig();
            return new BossContributionTracker(
                baseHp,
                cfg.getDouble("boss-system.contribution.damage-weight", 1.0),
                cfg.getDouble("boss-system.contribution.heal-weight", 0.65),
                cfg.getDouble("boss-system.contribution.heal-max-share-of-base", 0.35),
                cfg.getDouble("boss-system.contribution.mitigation-weight", 0.55),
                cfg.getDouble("boss-system.contribution.mitigation-max-share-of-base", 0.30),
                cfg.getLong("boss-system.contribution.self-damage-heal-lockout-ms", 4000L)
            );
        });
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
            .filter(p -> !p.isDead() && p.getGameMode() == GameMode.SURVIVAL)
            .count();

        // High-water mark participant count prevents abrupt HP drops when someone dies or disconnects mid-fight
        int effectiveCount = peakParticipants.merge(boss.getUniqueId(), Math.max(1, nearbyPlayers), Math::max);

        String tierKey = switch (tier) {
            case MINI_BOSS -> "mini-boss";
            case DUNGEON_BOSS -> "dungeon-boss";
            case RAID_BOSS -> "raid-boss";
            case WORLD_BOSS -> "world-boss";
        };
        double a = plugin.getConfig().getDouble("boss-system.scaling." + tierKey + ".a", tier.hpCoeffA);
        double b = plugin.getConfig().getDouble("boss-system.scaling." + tierKey + ".b", tier.hpExponentB);

        double oldMax = maxHpAttr.getBaseValue();
        double soloHpFactor = 1.0;
        if (effectiveCount <= 1
            && tier == BossTier.WORLD_BOSS
            && plugin.getConfig().getBoolean("boss-system.solo-factor.enabled", true)) {
            soloHpFactor = plugin.getConfig().getDouble("boss-system.solo-factor.world-boss-hp-mult", 0.75);
        }
        double newMax = BossScalingCalculator.scaledMaxHealth(baseHp, effectiveCount, a, b, maxPlayers, soloHpFactor);
        if (Math.abs(newMax - oldMax) < 1.0) {
            return;
        }
        double newCurrent = BossScalingCalculator.preservedCurrentHealth(boss.getHealth(), oldMax, newMax);
        maxHpAttr.setBaseValue(newMax);
        boss.setHealth(Math.min(newMax, newCurrent));
    }

    private void updatePeakParticipantsOnly(LivingEntity boss) {
        double radius = plugin.getConfig().getDouble("boss-system.combat-radius", 48.0);
        int nearbyPlayers = (int) boss.getWorld().getNearbyPlayers(boss.getLocation(), radius).stream()
            .filter(p -> !p.isDead() && p.getGameMode() == GameMode.SURVIVAL)
            .count();
        peakParticipants.merge(boss.getUniqueId(), Math.max(1, nearbyPlayers), Math::max);
    }

    public int getPeakParticipants(UUID bossId) {
        return bossId == null ? 1 : peakParticipants.getOrDefault(bossId, 1);
    }

    public int getActiveTrackedBossCount() {
        return trackers.size();
    }

    /**
     * Canonical Trip Monogatari Boss / Mini-Boss detector shared with RaceManager & ElementSkillManager.
     */
    public static BossTier detectTripBossTier(LivingEntity entity) {
        if (entity == null) {
            return null;
        }
        Component custom = entity.customName();
        if (custom != null) {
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
        }
        return null;
    }

    public static boolean isBossOrMiniboss(LivingEntity entity) {
        if (entity == null) {
            return false;
        }
        if (detectTripBossTier(entity) != null) {
            return true;
        }
        if (entity instanceof Boss || entity instanceof Warden || entity instanceof ElderGuardian) {
            return true;
        }
        return entity.getScoreboardTags().contains("trip_boss") || entity.getScoreboardTags().contains("trip_pull_immune");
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
