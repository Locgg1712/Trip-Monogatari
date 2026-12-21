package com.tripmonogatari.core.boss;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.boss.BossMechanicsEngine.FatigueRewardScale;
import com.tripmonogatari.core.boss.BossMechanicsEngine.PhaseGateResult;
import com.tripmonogatari.core.boss.BossScalingCalculator.BossTier;
import com.tripmonogatari.core.db.DatabaseManager;
import io.papermc.paper.datacomponent.DataComponentTypes;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import net.kyori.adventure.text.serializer.plain.PlainTextComponentSerializer;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.Particle;
import org.bukkit.Sound;
import org.bukkit.attribute.Attribute;
import org.bukkit.configuration.ConfigurationSection;
import org.bukkit.configuration.file.YamlConfiguration;
import org.bukkit.entity.Entity;
import org.bukkit.entity.EntityType;
import org.bukkit.entity.IronGolem;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Mob;
import org.bukkit.entity.Player;
import org.bukkit.entity.Projectile;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.block.BlockBreakEvent;
import org.bukkit.event.entity.EntityDamageByEntityEvent;
import org.bukkit.event.entity.EntityDamageEvent;
import org.bukkit.event.entity.EntityDeathEvent;
import org.bukkit.event.player.PlayerItemConsumeEvent;
import org.bukkit.event.player.PlayerMoveEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.potion.PotionEffect;
import org.bukkit.potion.PotionEffectType;

import java.io.File;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.text.Normalizer;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ConcurrentLinkedDeque;

/**
 * Runtime integration for Boss Combat Redesign V3 (Wave 1):
 * - Phase Gate HP floor + transition invulnerability (EntityDamageEvent)
 * - Recovery / Stagger Window bonus damage (MythicMobs trigger -> /trip admin recover)
 * - World Boss Solo Damage Factor (0.85x when N=1)
 * - Boss Fatigue 24h SQLite tracking & feedback
 * - Altar Rank I-III upgrades via Boss Trophies (/trip rank)
 * - TRIP_DUMMY live 5s DPS & TTK meter (/trip dummy)
 */
public final class BossMechanicsListener implements Listener {

    private static final long DUMMY_WINDOW_MS = 5000L;

    private record DamageSample(long atMs, double damage) {}
    private record MarkedDuelist(UUID playerUuid, long untilMs) {}

    private static final long DUELIST_MARK_DURATION_MS = 20_000L;

    private final TripMonogatariPlugin plugin;
    private final DatabaseManager db;
    private final BossCombatListener bossCombat;
    private final BossMechanicsEngine engine = new BossMechanicsEngine();
    private final NamespacedKey altarRankKey;
    private final NamespacedKey altarSourcesKey;

    private final Map<UUID, Deque<DamageSample>> dummyHistory = new ConcurrentHashMap<>();
    private final Map<UUID, MarkedDuelist> markedDuelists = new ConcurrentHashMap<>();
    private final Map<UUID, Long> lastMoveCheckMs = new ConcurrentHashMap<>();

    private volatile boolean phaseGateEnabled = true;
    private volatile long transitionMs = 2500L;
    private volatile double[] bossThresholds = BossMechanicsEngine.DEFAULT_BOSS_THRESHOLDS;
    private volatile double[] miniThresholds = BossMechanicsEngine.DEFAULT_MINI_THRESHOLDS;

    public BossMechanicsListener(TripMonogatariPlugin plugin, DatabaseManager db, BossCombatListener bossCombat) {
        this.plugin = plugin;
        this.db = db;
        this.bossCombat = bossCombat;
        this.altarRankKey = new NamespacedKey(plugin, "altar_rank");
        this.altarSourcesKey = new NamespacedKey(plugin, "altar_rank_sources");
        reloadMechanicsConfig();
    }

    public void reloadMechanicsConfig() {
        File file = new File(plugin.getDataFolder(), "boss-mechanics.yml");
        if (!file.exists()) {
            return;
        }
        YamlConfiguration cfg = YamlConfiguration.loadConfiguration(file);
        ConfigurationSection pg = cfg.getConfigurationSection("defaults.phase_gate");
        if (pg != null) {
            this.phaseGateEnabled = pg.getBoolean("enabled", true);
            long ticks = Math.max(10L, pg.getLong("min_transition_ticks", 50L));
            this.transitionMs = ticks * 50L;
            List<Double> bList = pg.getDoubleList("thresholds");
            if (!bList.isEmpty()) {
                this.bossThresholds = bList.stream().mapToDouble(Double::doubleValue).toArray();
            }
            List<Double> mList = pg.getDoubleList("mini_boss_thresholds");
            if (!mList.isEmpty()) {
                this.miniThresholds = mList.stream().mapToDouble(Double::doubleValue).toArray();
            }
        }
    }

    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onCombatInteractions(EntityDamageByEntityEvent event) {
        // 1. Altar Rank I-III bonus damage + TRIP_DUMMY DPS probe (Player attacking)
        Player attacker = resolvePlayerAttacker(event.getDamager());
        if (attacker != null && event.getEntity() instanceof LivingEntity target) {
            ItemStack mainHand = attacker.getInventory().getItemInMainHand();
            int rank = getAltarRank(mainHand);
            if (rank > 0 && plugin.getConfig().getBoolean("boss-system.altar-rank.enabled", true)) {
                int maxRank = plugin.getConfig().getInt("boss-system.altar-rank.max-rank", 3);
                double perRank = plugin.getConfig().getDouble("boss-system.altar-rank.dmg-bonus-per-rank", 0.04);
                double mult = BossMechanicsEngine.altarDamageMultiplier(rank, maxRank, perRank);
                event.setDamage(event.getDamage() * mult);
            }

            if (isTrainingDummy(target)) {
                if (!plugin.getConfig().getBoolean("boss-system.datapack-owned.companion", true)) {
                    handleDummyHit(attacker, target, event);
                }
                return;
            }

            if (BossCombatListener.detectTripBossTier(target) != null) {
                applyWave2BossDefense(event, attacker, target, System.currentTimeMillis());
                if (event.isCancelled()) {
                    return;
                }
            }
        }

        // 2. World Boss Solo Damage Factor (0.85x when N=1 on WORLD_BOSS) + Blighted Marrow Plague Stacks
        if (event.getEntity() instanceof Player victim && event.getDamager() instanceof LivingEntity attackerMob) {
            var tags = attackerMob.getScoreboardTags();
            if (tags.contains("tm.v4.casting") && (tags.contains("tm.bid.luxtructosaurus")
                    || (tags.contains("tm.bid.blazing_devil") && !tags.contains("tm.v4.nodes0")))) {
                victim.setFireTicks(Math.max(80, victim.getFireTicks()));
            }
            BossTier tier = BossCombatListener.detectTripBossTier(attackerMob);
            if (tier == BossTier.WORLD_BOSS
                && plugin.getConfig().getBoolean("boss-system.solo-factor.enabled", true)
                && bossCombat.getPeakParticipants(attackerMob.getUniqueId()) <= 1) {
                double soloDmg = plugin.getConfig().getDouble("boss-system.solo-factor.world-boss-dmg-mult", 0.85);
                event.setDamage(BossScalingCalculator.scaledDamage(event.getDamage(), 1, 0.0, 0, soloDmg));
            }
            if (!plugin.getConfig().getBoolean("boss-system.datapack-owned.companion", true)
                && tier != null && normalizedBossName(attackerMob).contains("blighted marrow")) {
                long now = System.currentTimeMillis();
                int stacks = engine.addPlagueStack(victim.getUniqueId(), now);
                if (stacks <= 2) {
                    victim.addPotionEffect(new PotionEffect(PotionEffectType.POISON, 80, 0, false, true));
                } else if (stacks <= 4) {
                    victim.addPotionEffect(new PotionEffect(PotionEffectType.POISON, 100, 1, false, true));
                } else {
                    victim.addPotionEffect(new PotionEffect(PotionEffectType.WEAKNESS, 100, 0, false, true));
                    victim.addPotionEffect(new PotionEffect(PotionEffectType.WITHER, 60, 0, false, true));
                }
                victim.sendActionBar(Component.text(
                    "☣ Ôn Dịch: " + stacks + "/5 (Uống Sữa hoặc đứng vào Vùng Thanh Tẩy để xóa!)",
                    stacks >= 5 ? NamedTextColor.RED : NamedTextColor.GREEN
                ));
            }
        }
    }

    @EventHandler(priority = EventPriority.HIGHEST, ignoreCancelled = true)
    public void onBossPhaseGateAndRecovery(EntityDamageEvent event) {
        if (!(event.getEntity() instanceof LivingEntity boss) || isTrainingDummy(boss)) {
            return;
        }
        BossTier tier = BossCombatListener.detectTripBossTier(boss);
        if (tier == null) {
            return;
        }

        long now = System.currentTimeMillis();
        double incoming = event.getDamage();
        if (incoming <= 0.0) {
            return;
        }

        // Apply active Recovery / Stagger Window multiplier first
        double recMult = engine.getRecoveryMultiplier(boss.getUniqueId(), now);
        // The V4 clock runs in server ticks. Never stack recovery multipliers.
        if (boss.getScoreboardTags().contains("tm.v4.recovery")) {
            recMult = Math.max(recMult, 1.25);
        }
        if (recMult > 1.001) {
            incoming *= recMult;
            event.setDamage(incoming);
        }

        var maxAttr = boss.getAttribute(Attribute.MAX_HEALTH);
        double maxHp = maxAttr != null ? maxAttr.getValue() : boss.getHealth();

        // The Immortal Phylactery check (<20% HP & alive Soul Lanterns -> revive +35% HP once)
        if (normalizedBossName(boss).contains("the immortal") && maxHp > 0.0) {
            double postRatio = Math.max(0.0, (boss.getHealth() - incoming) / maxHp);
            if (postRatio <= 0.20) {
                int lanterns = BossMechanicsEngine.linkedObjects(boss.getScoreboardTags(),
                        () -> countNearbyTagged(boss.getLocation(), "trip_soul_lantern", "den linh hon", 32.0, null));
                if (engine.tryTriggerPhylacteryRevive(boss.getUniqueId(), postRatio, lanterns)) {
                    event.setCancelled(true);
                    boss.setHealth(Math.min(maxHp, boss.getHealth() + maxHp * 0.35));
                    Location loc = boss.getLocation().add(0, 1.5, 0);
                    boss.getWorld().playSound(loc, Sound.ITEM_TOTEM_USE, 1.2f, 0.9f);
                    boss.getWorld().spawnParticle(Particle.TOTEM_OF_UNDYING, loc, 36, 1.0, 1.0, 1.0, 0.12);
                    Component reviveMsg = Component.text("☠ [PHYLACTERY] Đèn Linh Hồn chưa bị phá — The Immortal hồi 35% HP!", NamedTextColor.GREEN, TextDecoration.BOLD);
                    for (Player p : boss.getWorld().getNearbyPlayers(loc, 48.0)) {
                        p.sendActionBar(reviveMsg);
                    }
                    return;
                }
            }
        }

        // Apply Phase Gate floor & minimum transition lock
        if (!phaseGateEnabled) {
            return;
        }
        boolean isMini = (tier == BossTier.MINI_BOSS);
        double[] thresholds = isMini ? miniThresholds : bossThresholds;

        PhaseGateResult res = engine.evaluateDamage(
            boss.getUniqueId(),
            boss.getHealth(),
            maxHp,
            incoming,
            now,
            isMini,
            thresholds,
            transitionMs
        );

        if (res.cancelled()) {
            event.setCancelled(true);
            return;
        }
        if (res.triggeredPhaseGate()) {
            event.setDamage(res.clampedDamage());
            Location loc = boss.getLocation().add(0, 1.5, 0);
            boss.getWorld().playSound(loc, Sound.BLOCK_ANVIL_LAND, 1.1f, 0.75f);
            boss.getWorld().spawnParticle(Particle.END_ROD, loc, 28, 0.9, 0.9, 0.9, 0.08);
            int pct = (int) Math.round(res.crossedThreshold() * 100.0);
            Component alert = Component.text(
                String.format("✦ [PHASE GATE %d%%] Boss chuyển giai đoạn (%.1fs miễn thương)!", pct, transitionMs / 1000.0),
                NamedTextColor.GOLD,
                TextDecoration.BOLD
            );
            for (Player p : boss.getWorld().getNearbyPlayers(loc, 48.0)) {
                p.sendActionBar(alert);
            }
        }
    }

    @EventHandler(priority = EventPriority.HIGH)
    public void onBossDeathFatigue(EntityDeathEvent event) {
        LivingEntity boss = event.getEntity();
        if (isRedstonePylon(boss)) {
            handleRedstonePylonDeath(boss);
            return;
        }
        if (hasTagOrName(boss, "trip_blood_sac", "tui huyet")) {
            handleBloodSacDeath(boss);
            return;
        }
        if (hasTagOrName(boss, "trip_lux_meteor", "thien thach")) {
            handleLuxMeteorDeath(boss);
            return;
        }
        UUID bossUuid = boss.getUniqueId();
        markedDuelists.remove(bossUuid);
        BossTier tier = BossCombatListener.detectTripBossTier(boss);
        if (tier == null || !plugin.getConfig().getBoolean("boss-system.fatigue.enabled", true)) {
            engine.clearBoss(bossUuid);
            return;
        }

        String bossKey = extractBossKey(boss);
        long windowMs = Math.max(1L, plugin.getConfig().getLong("boss-system.fatigue.window-hours", 24L)) * 3_600_000L;
        long now = System.currentTimeMillis();

        List<Player> creditPlayers = new ArrayList<>();
        Player killer = boss.getKiller();
        if (killer != null) {
            creditPlayers.add(killer);
        }
        for (Player nearby : boss.getWorld().getNearbyPlayers(boss.getLocation(), 40.0)) {
            if (!creditPlayers.contains(nearby) && !nearby.isDead()) {
                creditPlayers.add(nearby);
            }
        }

        for (Player p : creditPlayers) {
            UUID pid = p.getUniqueId();
            db.queryAsync(conn -> incrementFatigueSync(conn, pid, bossKey, now, windowMs)).thenAccept(kills -> {
                if (kills == null || kills <= 2) {
                    return;
                }
                FatigueRewardScale scale = BossMechanicsEngine.recordFatigueTier(kills);
                Bukkit.getScheduler().runTask(plugin, () -> {
                    if (!p.isOnline()) return;
                    p.sendMessage(
                        Component.text("⏳ [Boss Fatigue] ", NamedTextColor.YELLOW, TextDecoration.BOLD)
                            .append(Component.text(
                                String.format("Bạn đã hạ boss này %d lần trong 24h → EXP ×%.2f, Tỉ lệ Trophy ×%.2f.",
                                    kills, scale.expMultiplier(), scale.trophyChanceMultiplier()),
                                NamedTextColor.GRAY
                            ))
                    );
                });
            });
        }
        engine.clearBoss(bossUuid);
    }

    private static Integer incrementFatigueSync(
        java.sql.Connection conn,
        UUID playerUuid,
        String bossKey,
        long nowMs,
        long windowMs
    ) {
        try {
            int kills = 0;
            long windowStart = nowMs;
            try (PreparedStatement sel = conn.prepareStatement(
                "SELECT kills, window_start FROM boss_fatigue WHERE player_uuid = ? AND boss_id = ?"
            )) {
                sel.setString(1, playerUuid.toString());
                sel.setString(2, bossKey);
                try (ResultSet rs = sel.executeQuery()) {
                    if (rs.next()) {
                        long prevStart = rs.getLong("window_start");
                        if (nowMs - prevStart < windowMs) {
                            kills = rs.getInt("kills");
                            windowStart = prevStart;
                        }
                    }
                }
            }
            int nextKills = kills + 1;
            try (PreparedStatement up = conn.prepareStatement("""
                INSERT INTO boss_fatigue(player_uuid, boss_id, kills, window_start)
                VALUES(?, ?, ?, ?)
                ON CONFLICT(player_uuid, boss_id) DO UPDATE SET
                    kills = excluded.kills,
                    window_start = excluded.window_start
                """)) {
                up.setString(1, playerUuid.toString());
                up.setString(2, bossKey);
                up.setInt(3, nextKills);
                up.setLong(4, windowStart);
                up.executeUpdate();
            }
            return nextKills;
        } catch (Exception e) {
            return null;
        }
    }

    private void handleDummyHit(Player attacker, LivingEntity dummy, EntityDamageByEntityEvent event) {
        double finalDmg = event.getFinalDamage();
        long now = System.currentTimeMillis();
        Deque<DamageSample> samples = dummyHistory.computeIfAbsent(attacker.getUniqueId(), k -> new ConcurrentLinkedDeque<>());
        samples.addLast(new DamageSample(now, finalDmg));
        while (!samples.isEmpty() && (now - samples.peekFirst().atMs()) > DUMMY_WINDOW_MS) {
            samples.pollFirst();
        }
        double sum5s = 0.0;
        long oldest = now;
        for (DamageSample s : samples) {
            sum5s += s.damage();
            if (s.atMs() < oldest) {
                oldest = s.atMs();
            }
        }
        double elapsedSec = Math.max(1.0, (now - oldest) / 1000.0);
        double dps = sum5s / Math.min(5.0, Math.max(1.0, elapsedSec));
        double estTtkT4 = dps > 0.1 ? (2500.0 / dps) : 999.0;

        attacker.sendActionBar(Component.text(
            String.format("⚔ [TRIP_DUMMY] Hit: %.1f | DPS (5s): %.1f/s | Ước tính TTK T4 (2500 HP): %.0fs",
                finalDmg, dps, estTtkT4),
            NamedTextColor.AQUA
        ));

        Bukkit.getScheduler().runTask(plugin, () -> {
            if (!dummy.isDead() && dummy.isValid()) {
                var attr = dummy.getAttribute(Attribute.MAX_HEALTH);
                if (attr != null) {
                    dummy.setHealth(attr.getValue());
                }
            }
        });
    }

    public boolean triggerRecoveryWindow(UUID bossId, long ticks, double mult) {
        if (bossId == null || ticks <= 0L) {
            return false;
        }
        engine.openRecoveryWindow(bossId, ticks * 50L, mult, System.currentTimeMillis());
        return true;
    }

    public boolean triggerParryWindow(UUID bossId, long ticks) {
        if (bossId == null || ticks <= 0L) {
            return false;
        }
        engine.openParryWindow(bossId, System.currentTimeMillis(), ticks * 50L);
        return true;
    }

    public boolean triggerInterruptWindow(UUID bossId, long ticks) {
        if (bossId == null || ticks <= 0L) {
            return false;
        }
        engine.openInterruptWindow(bossId, System.currentTimeMillis(), ticks * 50L);
        return true;
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onPlayerConsumeMilk(PlayerItemConsumeEvent event) {
        if (plugin.getConfig().getBoolean("boss-system.datapack-owned.companion", true)) return;
        if (event.getItem().getType() == Material.MILK_BUCKET) {
            Player player = event.getPlayer();
            if (engine.getPlagueStacks(player.getUniqueId(), System.currentTimeMillis()) > 0) {
                engine.clearPlagueStacks(player.getUniqueId());
                player.sendActionBar(Component.text("🥛 Đã giải sạch toàn bộ stack Ôn Dịch!", NamedTextColor.WHITE));
            }
        }
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onPlayerStepMechanics(PlayerMoveEvent event) {
        Location from = event.getFrom();
        Location to = event.getTo();
        if (from.getBlockX() == to.getBlockX() && from.getBlockZ() == to.getBlockZ()) {
            return;
        }
        Player player = event.getPlayer();
        long now = System.currentTimeMillis();
        Long last = lastMoveCheckMs.get(player.getUniqueId());
        if (last != null && now - last < 500L) {
            return;
        }
        lastMoveCheckMs.put(player.getUniqueId(), now);

        // 1. Blighted Marrow Purify Zone cleanse (delegated to Datapack when companion=true)
        if (!plugin.getConfig().getBoolean("boss-system.datapack-owned.companion", true)
            && engine.getPlagueStacks(player.getUniqueId(), now) > 0
            && countNearbyTagged(to, "trip_purify_beacon", "vung thanh tay", 3.5, null) > 0) {
            engine.clearPlagueStacks(player.getUniqueId());
            player.removePotionEffect(PotionEffectType.POISON);
            player.removePotionEffect(PotionEffectType.WITHER);
            player.removePotionEffect(PotionEffectType.WEAKNESS);
            player.playSound(to, Sound.BLOCK_BEACON_ACTIVATE, 0.9f, 1.5f);
            player.sendActionBar(Component.text("✨ Vùng Thanh Tẩy đã xóa toàn bộ stack Ôn Dịch!", NamedTextColor.AQUA));
        }

        // 2. The Forsaken Acoustic Stealth (sprint/jump louder, sneak quieter)
        Mob forsaken = findNearestBossByKey(to, "forsaken", 28.0);
        if (forsaken != null) {
            double delta = 0.0;
            if (player.isSprinting()) delta += 15.0;
            if (!player.isOnGround()) delta += 10.0;
            if (player.isSneaking()) delta -= 10.0;
            if (delta != 0.0) {
                double noise = engine.addPlayerNoise(player.getUniqueId(), delta, now);
                if (noise >= 20.0 && isLoudestPlayerNear(forsaken.getLocation(), player, noise, now)) {
                    forsaken.setTarget(player);
                    player.sendActionBar(Component.text("👁 [THÍNH GIÁC] The Forsaken nghe thấy tiếng bước chân của bạn!", NamedTextColor.DARK_AQUA));
                }
            }
        }
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onPlayerBreakBlockNoise(BlockBreakEvent event) {
        Player player = event.getPlayer();
        Mob forsaken = findNearestBossByKey(player.getLocation(), "forsaken", 28.0);
        if (forsaken != null) {
            long now = System.currentTimeMillis();
            double noise = engine.addPlayerNoise(player.getUniqueId(), 25.0, now);
            if (noise >= 20.0 && isLoudestPlayerNear(forsaken.getLocation(), player, noise, now)) {
                forsaken.setTarget(player);
                player.sendActionBar(Component.text("👁 [THÍNH GIÁC] Tiếng đập block thu hút The Forsaken!", NamedTextColor.DARK_AQUA));
            }
        }
    }

    private void applyWave2BossDefense(EntityDamageByEntityEvent event, Player attacker, LivingEntity boss, long nowMs) {
        String key = normalizedBossName(boss);
        UUID bossUuid = boss.getUniqueId();
        Location bossLoc = boss.getLocation();
        Location dmgLoc = event.getDamager().getLocation();
        double toAttackerX = dmgLoc.getX() - bossLoc.getX();
        double toAttackerZ = dmgLoc.getZ() - bossLoc.getZ();
        var look = bossLoc.getDirection();

        // 1. Royal Guard: frontal 120° shield blocks 80% damage when not staggered/recovering
        if (key.contains("royal guard") || key.contains("can ve hoang gia")) {
            if (!boss.getScoreboardTags().contains("tm.v4.open")
                && engine.getRecoveryMultiplier(bossUuid, nowMs) <= 1.001
                && BossMechanicsEngine.isFrontalAttack(look.getX(), look.getZ(), toAttackerX, toAttackerZ, 60.0)) {
                event.setDamage(event.getDamage() * 0.20);
                boss.getWorld().playSound(bossLoc, Sound.ITEM_SHIELD_BLOCK, 0.9f, 0.85f);
                boss.getWorld().spawnParticle(Particle.CRIT, bossLoc.clone().add(0, 1.3, 0), 8, 0.35, 0.35, 0.35, 0.05);
                attacker.sendActionBar(Component.text("🛡 Khiên Hoàng Gia chặn 80% chính diện — vòng ra sau lưng!", NamedTextColor.YELLOW));
            }
            return;
        }

        // 2. Witch Sisters: -35% damage while >= 2 living sisters are within 8 blocks
        if (key.contains("kaidaia") || key.contains("malificaia") || key.contains("sylvanaia")) {
            int sisters = 1;
            for (Entity near : boss.getWorld().getNearbyEntities(bossLoc, 8.0, 8.0, 8.0)) {
                if (near instanceof LivingEntity le && !le.isDead() && !le.getUniqueId().equals(bossUuid)) {
                    String nKey = normalizedBossName(le);
                    if (nKey.contains("kaidaia") || nKey.contains("malificaia") || nKey.contains("sylvanaia")) {
                        sisters++;
                    }
                }
            }
            if (boss.getScoreboardTags().contains("tm.v4.winding") && event.getDamage() >= 6.0) {
                boss.addScoreboardTag("tm.v4.interrupt");
            }
            double linkMult = boss.getScoreboardTags().contains("tm.v4.open") ? 1.0
                    : BossMechanicsEngine.witchLinkMultiplier(sisters);
            if (linkMult < 0.99) {
                event.setDamage(event.getDamage() * linkMult);
                boss.getWorld().spawnParticle(Particle.WITCH, bossLoc.clone().add(0, 1.4, 0), 8, 0.4, 0.4, 0.4, 0.03);
            }
            return;
        }

        // 3. Fair Challenger: Duelist MARK rotation (20s) + Shield Parry Stagger (1.5s x1.35)
        if (key.contains("fair challenger") || key.contains("ke thach dau")) {
            MarkedDuelist mark = markedDuelists.get(bossUuid);
            if (mark == null || nowMs >= mark.untilMs()) {
                mark = new MarkedDuelist(attacker.getUniqueId(), nowMs + DUELIST_MARK_DURATION_MS);
                markedDuelists.put(bossUuid, mark);
                Component msg = Component.text("⚔ [MARK ĐẤU TAY ĐÔI] ", NamedTextColor.GOLD, TextDecoration.BOLD)
                    .append(Component.text(attacker.getName() + " được chọn đấu tay đôi 20s!", NamedTextColor.WHITE));
                for (Player p : boss.getWorld().getNearbyPlayers(bossLoc, 40.0)) {
                    p.sendActionBar(msg);
                }
            }
            double duelistMult = BossMechanicsEngine.duelistMarkMultiplier(attacker.getUniqueId(), mark.playerUuid());
            if (duelistMult < 0.99) {
                event.setDamage(event.getDamage() * duelistMult);
                attacker.sendActionBar(Component.text("⚔ Không có Mark Đấu Tay Đôi (-60% DMG)!", NamedTextColor.RED));
            }
            if (boss.getScoreboardTags().contains("tm.v4.winding") || engine.isParryActive(bossUuid, nowMs)) {
                boolean frontal = BossMechanicsEngine.isFrontalAttack(look.getX(), look.getZ(), toAttackerX, toAttackerZ, 70.0);
                if (!frontal || event.getDamage() >= 14.0) {
                    engine.clearParryWindow(bossUuid);
                    if (boss.getScoreboardTags().contains("tm.v4.winding")) boss.addScoreboardTag("tm.v4.interrupt");
                    engine.openRecoveryWindow(bossUuid, 1500L, 1.35, nowMs);
                    boss.getWorld().playSound(bossLoc, Sound.BLOCK_ANVIL_BREAK, 1.0f, 1.15f);
                    boss.getWorld().spawnParticle(Particle.CRIT, bossLoc.clone().add(0, 1.2, 0), 18, 0.5, 0.5, 0.5, 0.1);
                    attacker.sendActionBar(Component.text("💥 Phá thế đỡ! Fair Challenger choáng 1.5s (×1.35 DMG)!", NamedTextColor.AQUA, TextDecoration.BOLD));
                } else {
                    event.setDamage(event.getDamage() * 0.25);
                    boss.getWorld().playSound(bossLoc, Sound.ITEM_SHIELD_BLOCK, 1.0f, 1.0f);
                    attacker.damage(4.0, boss);
                }
            }
            return;
        }

        // 4. Redstone Golem: -12% incoming DMG per alive pylon within 32 blocks
        if (key.contains("redstone golem")) {
            int alivePylons = BossMechanicsEngine.linkedObjects(boss.getScoreboardTags(),
                        () -> countNearbyAlivePylons(bossLoc, null));
            double pylonMult = BossMechanicsEngine.redstonePylonMultiplier(alivePylons);
            if (pylonMult < 0.99) {
                event.setDamage(event.getDamage() * pylonMult);
                boss.getWorld().spawnParticle(Particle.DUST_PLUME, bossLoc.clone().add(0, 1.8, 0), 6, 0.5, 0.4, 0.5, 0.02);
            }
            return;
        }

        // V4 consumes one frontal parry. The legacy timer retains its original damage.
        if (key.contains("shogun") || key.contains("tuong quan") || key.contains("kiem than") || key.contains("master samurai")) {
            boolean guarding = boss.getScoreboardTags().contains("tm.v4.guard");
            if (guarding || engine.isParryActive(bossUuid, nowMs)) {
                boolean frontal = BossMechanicsEngine.isFrontalAttack(look.getX(), look.getZ(), toAttackerX, toAttackerZ, 75.0);
                if (frontal) {
                    event.setDamage(event.getDamage() * 0.15);
                    boss.getWorld().playSound(bossLoc, Sound.ITEM_SHIELD_BLOCK, 1.1f, 1.3f);
                    boss.getWorld().spawnParticle(Particle.SWEEP_ATTACK, bossLoc.clone().add(0, 1.4, 0), 4, 0.4, 0.2, 0.4, 0.0);
                    if (guarding) {
                        if (bossLoc.distanceSquared(attacker.getLocation()) > 25 || !boss.hasLineOfSight(attacker)) return;
                        boss.removeScoreboardTag("tm.v4.guard");
                        boss.addScoreboardTag("tm.v4.counter");
                        engine.clearParryWindow(bossUuid);
                        attacker.damage(18.0, boss);
                    } else {
                        attacker.damage(6.0, boss);
                    }
                    attacker.sendActionBar(Component.text("⚔ Shogun phản đòn chính diện! Hãy đánh sau lưng để phá thế!", NamedTextColor.RED));
                } else {
                    if (guarding) {
                        boss.removeScoreboardTag("tm.v4.guard");
                        boss.addScoreboardTag("tm.v4.broken");
                    }
                    engine.clearParryWindow(bossUuid);
                    engine.openRecoveryWindow(bossUuid, 2000L, 1.40, nowMs);
                    boss.getWorld().playSound(bossLoc, Sound.BLOCK_ANVIL_BREAK, 1.1f, 0.9f);
                    boss.getWorld().spawnParticle(Particle.END_ROD, bossLoc.clone().add(0, 1.4, 0), 22, 0.6, 0.6, 0.6, 0.08);
                    attacker.sendActionBar(Component.text("💥 Đánh lén thành công! Shogun mất thế 2.0s (×1.40 DMG)!", NamedTextColor.GOLD, TextDecoration.BOLD));
                }
            }
            return;
        }

        // 6. Morbex: -18% DMG per alive Soul Orb within 28b
        if (key.contains("morbex")) {
            int orbs = BossMechanicsEngine.linkedObjects(boss.getScoreboardTags(),
                        () -> countNearbyTagged(bossLoc, "trip_morbex_orb", "cau linh hon", 28.0, null));
            double orbMult = BossMechanicsEngine.morbexOrbMultiplier(orbs);
            if (orbMult < 0.99) {
                event.setDamage(event.getDamage() * orbMult);
                boss.getWorld().spawnParticle(Particle.WITCH, bossLoc.clone().add(0, 1.4, 0), 6, 0.4, 0.4, 0.4, 0.03);
            }
            return;
        }

        // 7. Warped Mosco: -10% DMG per alive Blood Sac within 32b
        if (key.contains("warped mosco") || key.contains("mosco")) {
            int sacs = BossMechanicsEngine.linkedObjects(boss.getScoreboardTags(),
                        () -> countNearbyTagged(bossLoc, "trip_blood_sac", "tui huyet", 32.0, null));
            double sacMult = BossMechanicsEngine.bloodSacMultiplier(sacs);
            if (sacMult < 0.99) {
                event.setDamage(event.getDamage() * sacMult);
            }
            return;
        }

        // 8. Void Worm: Headshot (55° front cone -> x1.25 DMG), Body (x0.75 DMG)
        if (key.contains("void worm")) {
            boolean frontalHead = BossMechanicsEngine.isFrontalAttack(look.getX(), look.getZ(), toAttackerX, toAttackerZ, 55.0);
            event.setDamage(event.getDamage() * BossMechanicsEngine.voidWormHitboxMultiplier(frontalHead));
            if (frontalHead) {
                boss.getWorld().spawnParticle(Particle.CRIT, bossLoc.clone().add(0, 1.8, 0), 6, 0.3, 0.3, 0.3, 0.05);
            }
            return;
        }

        // 9. Hullbreaker: Interrupt Lure during Abyssal Lunge glow (>=6 DMG -> 2.5s x1.35 stagger)
        if (key.contains("hullbreaker")) {
            boolean winding = boss.getScoreboardTags().contains("tm.v4.winding");
            if ((winding || engine.isInterruptActive(bossUuid, nowMs)) && event.getDamage() >= 6.0) {
                if (winding) boss.addScoreboardTag("tm.v4.interrupt");
                engine.clearInterruptWindow(bossUuid);
                engine.openRecoveryWindow(bossUuid, 2500L, 1.35, nowMs);
                boss.getWorld().playSound(bossLoc, Sound.BLOCK_ANVIL_BREAK, 1.1f, 1.0f);
                boss.getWorld().spawnParticle(Particle.CRIT, bossLoc.clone().add(0, 1.8, 0), 22, 0.6, 0.6, 0.6, 0.1);
                Component msg = Component.text("💡 Phá Đèn Dụ! Hullbreaker choáng 2.5s (×1.35 DMG)!", NamedTextColor.AQUA, TextDecoration.BOLD);
                for (Player p : boss.getWorld().getNearbyPlayers(bossLoc, 48.0)) {
                    p.sendActionBar(msg);
                }
            }
            return;
        }

        // 10. Grimgar: Damage-fed Rage Bar (100 -> 6.0s Enrage -> 2.5s x1.30 Exhaustion)
        if (key.contains("grimgar")) {
            BossMechanicsEngine.RageResult rageRes = engine.recordGrimgarDamage(bossUuid, event.getDamage(), nowMs);
            if (rageRes.triggeredEnrage()) {
                boss.addPotionEffect(new PotionEffect(PotionEffectType.SPEED, 120, 1, false, true));
                boss.addPotionEffect(new PotionEffect(PotionEffectType.STRENGTH, 120, 0, false, true));
                boss.getWorld().playSound(bossLoc, Sound.ENTITY_RAVAGER_ROAR, 1.5f, 0.7f);
                Component enrageMsg = Component.text("🪓 [CUỒNG NỘ 100%] Grimgar nổi điên 6.0s — chờ kiệt sức để phản công!", NamedTextColor.GOLD, TextDecoration.BOLD);
                for (Player p : boss.getWorld().getNearbyPlayers(bossLoc, 40.0)) {
                    p.sendActionBar(enrageMsg);
                }
                Bukkit.getScheduler().runTaskLater(plugin, () -> {
                    if (!boss.isDead() && boss.isValid()) {
                        engine.openRecoveryWindow(bossUuid, 2500L, 1.30, System.currentTimeMillis());
                        boss.getWorld().playSound(boss.getLocation(), Sound.BLOCK_ANVIL_LAND, 1.0f, 0.6f);
                        Component exhMsg = Component.text("✦ [KIỆT SỨC] Grimgar hụt hơi — +30% sát thương trong 2.5s!", NamedTextColor.GREEN, TextDecoration.BOLD);
                        for (Player p : boss.getWorld().getNearbyPlayers(boss.getLocation(), 40.0)) {
                            p.sendActionBar(exhMsg);
                        }
                    }
                }, 120L);
            }
        }
    }

    private void handleBloodSacDeath(LivingEntity deadSac) {
        Location loc = deadSac.getLocation();
        if (countNearbyTagged(loc, "trip_blood_sac", "tui huyet", 32.0, deadSac.getUniqueId()) > 0) {
            return;
        }
        long now = System.currentTimeMillis();
        for (Entity near : deadSac.getWorld().getNearbyEntities(loc, 32.0, 32.0, 32.0)) {
            if (near instanceof LivingEntity le && !le.isDead()) {
                String k = normalizedBossName(le);
                if (k.contains("warped mosco") || k.contains("mosco")) {
                    engine.openRecoveryWindow(le.getUniqueId(), 2500L, 1.35, now);
                    le.getWorld().playSound(le.getLocation(), Sound.ENTITY_RAVAGER_STUNNED, 1.2f, 0.8f);
                    Component msg = Component.text("🩸 Đã phá sạch Túi Huyết! Warped Mosco choáng 2.5s (×1.35 DMG)!", NamedTextColor.GOLD, TextDecoration.BOLD);
                    for (Player p : le.getWorld().getNearbyPlayers(le.getLocation(), 48.0)) {
                        p.sendActionBar(msg);
                    }
                }
            }
        }
    }

    private void handleLuxMeteorDeath(LivingEntity deadMeteor) {
        if (deadMeteor.getKiller() == null) {
            return;
        }
        Location loc = deadMeteor.getLocation();
        long now = System.currentTimeMillis();
        for (Entity near : deadMeteor.getWorld().getNearbyEntities(loc, 40.0, 40.0, 40.0)) {
            if (near instanceof LivingEntity le && !le.isDead() && normalizedBossName(le).contains("luxtructosaurus")) {
                if (engine.recordLuxMeteorBreak(le.getUniqueId(), now)) {
                    engine.openRecoveryWindow(le.getUniqueId(), 8000L, 1.20, now);
                    le.getWorld().playSound(le.getLocation(), Sound.BLOCK_ANVIL_BREAK, 1.3f, 0.7f);
                    le.getWorld().spawnParticle(Particle.EXPLOSION, le.getLocation().add(0, 2.0, 0), 4, 0.8, 0.8, 0.8, 0.0);
                    Component msg = Component.text("☄ Phá >=2 Thiên Thạch! Giáp Luxtructosaurus nứt vỡ 8.0s (×1.20 DMG)!", NamedTextColor.GOLD, TextDecoration.BOLD);
                    for (Player p : le.getWorld().getNearbyPlayers(le.getLocation(), 56.0)) {
                        p.sendActionBar(msg);
                    }
                }
            }
        }
    }

    private Mob findNearestBossByKey(Location center, String needle, double radius) {
        Mob best = null;
        double bestDistSq = radius * radius;
        for (Entity near : center.getWorld().getNearbyEntities(center, radius, radius, radius)) {
            if (near instanceof Mob mob && !mob.isDead() && normalizedBossName(mob).contains(needle)) {
                double d = mob.getLocation().distanceSquared(center);
                if (d < bestDistSq) {
                    bestDistSq = d;
                    best = mob;
                }
            }
        }
        return best;
    }

    private boolean isLoudestPlayerNear(Location center, Player candidate, double candidateNoise, long nowMs) {
        for (Player p : center.getWorld().getNearbyPlayers(center, 28.0)) {
            if (!p.getUniqueId().equals(candidate.getUniqueId()) && !p.isDead()) {
                if (engine.getPlayerNoise(p.getUniqueId(), nowMs) > candidateNoise) {
                    return false;
                }
            }
        }
        return true;
    }

    private static int countNearbyTagged(Location center, String tag, String nameNeedle, double radius, UUID excludeUuid) {
        int count = 0;
        for (Entity near : center.getWorld().getNearbyEntities(center, radius, radius, radius)) {
            if (near instanceof LivingEntity le && !le.isDead() && (excludeUuid == null || !le.getUniqueId().equals(excludeUuid))) {
                if (hasTagOrName(le, tag, nameNeedle)) {
                    count++;
                }
            }
        }
        return count;
    }

    private static boolean hasTagOrName(LivingEntity entity, String tag, String nameNeedle) {
        if (entity.getScoreboardTags().contains(tag)) {
            return true;
        }
        return normalizedBossName(entity).contains(nameNeedle);
    }

    private void handleRedstonePylonDeath(LivingEntity deadPylon) {
        Location loc = deadPylon.getLocation();
        int remaining = countNearbyAlivePylons(loc, deadPylon.getUniqueId());
        if (remaining > 0) {
            return;
        }
        long now = System.currentTimeMillis();
        for (Entity near : deadPylon.getWorld().getNearbyEntities(loc, 32.0, 32.0, 32.0)) {
            if (near instanceof LivingEntity le && !le.isDead() && normalizedBossName(le).contains("redstone golem")) {
                engine.openRecoveryWindow(le.getUniqueId(), 4000L, 1.35, now);
                le.getWorld().playSound(le.getLocation(), Sound.BLOCK_BEACON_DEACTIVATE, 1.2f, 0.7f);
                le.getWorld().spawnParticle(Particle.EXPLOSION, le.getLocation().add(0, 1.5, 0), 4, 0.6, 0.6, 0.6, 0.0);
                Component msg = Component.text("⚡ Toàn bộ Pylon bị phá! Redstone Golem quá tải 4.0s (×1.35 DMG)!", NamedTextColor.GOLD, TextDecoration.BOLD);
                for (Player p : le.getWorld().getNearbyPlayers(le.getLocation(), 40.0)) {
                    p.sendActionBar(msg);
                }
            }
        }
    }

    private static int countNearbyAlivePylons(Location center, UUID excludeUuid) {
        int count = 0;
        for (Entity near : center.getWorld().getNearbyEntities(center, 32.0, 32.0, 32.0)) {
            if (near instanceof LivingEntity le && !le.isDead() && (excludeUuid == null || !le.getUniqueId().equals(excludeUuid))) {
                if (isRedstonePylon(le)) {
                    count++;
                }
            }
        }
        return count;
    }

    private static boolean isRedstonePylon(LivingEntity entity) {
        if (entity.getScoreboardTags().contains("trip_redstone_pylon")) {
            return true;
        }
        return normalizedBossName(entity).contains("pylon redstone");
    }

    private static String normalizedBossName(LivingEntity entity) {
        Component custom = entity.customName();
        if (custom == null) {
            return "";
        }
        String plain = PlainTextComponentSerializer.plainText().serialize(custom);
        String nfd = Normalizer.normalize(plain, Normalizer.Form.NFD);
        return nfd.replaceAll("\\p{M}+", "")
            .replace('đ', 'd')
            .replace('Đ', 'D')
            .toLowerCase(Locale.ROOT);
    }

    public void spawnOrClearDummy(Player player, boolean clearNearby) {
        if (clearNearby) {
            int removed = 0;
            for (Entity e : player.getWorld().getNearbyEntities(player.getLocation(), 16.0, 16.0, 16.0)) {
                if (e instanceof LivingEntity le && isTrainingDummy(le)) {
                    le.remove();
                    removed++;
                }
            }
            player.sendMessage(Component.text("✦ Đã dọn " + removed + " Hình Nhân TRIP_DUMMY gần bạn.", NamedTextColor.YELLOW));
            return;
        }
        IronGolem dummy = (IronGolem) player.getWorld().spawnEntity(player.getLocation(), EntityType.IRON_GOLEM);
        dummy.customName(Component.text("[TRIP_DUMMY] Hình Nhân Đo DPS", NamedTextColor.AQUA, TextDecoration.BOLD));
        dummy.setCustomNameVisible(true);
        dummy.setAI(false);
        dummy.setSilent(true);
        dummy.setRemoveWhenFarAway(false);
        dummy.addScoreboardTag("trip_dummy");
        var maxHp = dummy.getAttribute(Attribute.MAX_HEALTH);
        if (maxHp != null) {
            maxHp.setBaseValue(100_000.0);
            dummy.setHealth(100_000.0);
        }
        player.sendMessage(Component.text("⚔ Đã triệu hồi Hình Nhân [TRIP_DUMMY] (100.000 HP). Đánh để đo DPS & TTK, gõ /trip dummy clear để xóa!", NamedTextColor.GREEN));
    }

    /**
     * /trip rank — Upgrades a Trip Boss Weapon/Focus/Relic in mainhand (up to Rank III)
     * by consuming a Boss Trophy held in offhand (V3 Sec 7.1). Excludes the 16 Artifacts.
     */
    public void upgradeHeldItemRank(Player player) {
        if (!plugin.getConfig().getBoolean("boss-system.altar-rank.enabled", true)) {
            player.sendMessage(Component.text("Hệ thống Rank Bàn Tế hiện đang tắt.", NamedTextColor.RED));
            return;
        }
        ItemStack main = player.getInventory().getItemInMainHand();
        ItemStack off = player.getInventory().getItemInOffHand();

        if (!isEligibleBossReward(main)) {
            player.sendMessage(Component.text("✦ Hãy cầm Vũ Khí / Pháp Khí / Di Vật Boss ở Tay Chính (không áp dụng cho 16 Cổ Vật)!", NamedTextColor.YELLOW));
            return;
        }
        String trophyBossId = extractTrophyBossId(off);
        if (trophyBossId == null) {
            player.sendMessage(Component.text("✦ Hãy cầm Chiến Lợi Phẩm Boss (Trophy) ở Tay Phụ để rèn Rank Bàn Tế!", NamedTextColor.YELLOW));
            return;
        }

        int maxRank = plugin.getConfig().getInt("boss-system.altar-rank.max-rank", 3);
        int currentRank = getAltarRank(main);
        if (currentRank >= maxRank) {
            player.sendMessage(Component.text("✦ Trang bị này đã đạt tối đa Rank " + romanRank(maxRank) + "!", NamedTextColor.GOLD));
            return;
        }

        ItemMeta meta = main.getItemMeta();
        if (meta == null) return;
        String prevSources = meta.getPersistentDataContainer().getOrDefault(altarSourcesKey, PersistentDataType.STRING, "");
        int nextRank = currentRank + 1;
        if (nextRank >= 3 && !prevSources.isEmpty() && prevSources.contains(trophyBossId)) {
            player.sendMessage(Component.text("✦ Lên Rank III yêu cầu Trophy từ Boss khác loại với các lần rèn trước (" + prevSources + ")!", NamedTextColor.RED));
            return;
        }

        // Consume 1 Trophy from offhand
        if (off.getAmount() <= 1) {
            player.getInventory().setItemInOffHand(null);
        } else {
            off.setAmount(off.getAmount() - 1);
        }

        meta.getPersistentDataContainer().set(altarRankKey, PersistentDataType.INTEGER, nextRank);
        String newSources = prevSources.isEmpty() ? trophyBossId : prevSources + "," + trophyBossId;
        meta.getPersistentDataContainer().set(altarSourcesKey, PersistentDataType.STRING, newSources);

        List<Component> lore = meta.lore() != null ? new ArrayList<>(meta.lore()) : new ArrayList<>();
        lore.removeIf(c -> PlainTextComponentSerializer.plainText().serialize(c).contains("Rank Bàn Tế:"));
        lore.add(Component.text(
            String.format("✦ Rank Bàn Tế: %s (+%d%% DMG)", romanRank(nextRank), nextRank * 4),
            NamedTextColor.GOLD,
            TextDecoration.BOLD
        ));
        meta.lore(lore);
        main.setItemMeta(meta);

        player.playSound(player.getLocation(), Sound.BLOCK_SMITHING_TABLE_USE, 1.0f, 1.15f);
        player.getWorld().spawnParticle(Particle.FLAME, player.getLocation().add(0, 1.0, 0), 20, 0.4, 0.5, 0.4, 0.04);
        player.sendMessage(Component.text("⚒ Rèn thành công lên Rank " + romanRank(nextRank) + " (+4% DMG)!", NamedTextColor.GREEN, TextDecoration.BOLD));
    }

    public int getAltarRank(ItemStack item) {
        if (item == null || item.getType().isAir() || !item.hasItemMeta()) {
            return 0;
        }
        return item.getItemMeta().getPersistentDataContainer().getOrDefault(altarRankKey, PersistentDataType.INTEGER, 0);
    }

    public static boolean isTrainingDummy(LivingEntity entity) {
        if (entity == null) return false;
        if (entity.getScoreboardTags().contains("trip_dummy")) return true;
        Component custom = entity.customName();
        if (custom == null) return false;
        return PlainTextComponentSerializer.plainText().serialize(custom).contains("[TRIP_DUMMY]");
    }

    private static boolean isEligibleBossReward(ItemStack item) {
        if (item == null || item.getType().isAir()) {
            return false;
        }
        String rawCustom = item.hasItemMeta() ? item.getItemMeta().getAsComponentString() : "";
        if (rawCustom.contains("trip_monogatari:is_artifact")) {
            return false;
        }
        if (rawCustom.contains("trip_monogatari:is_boss_weapon")) {
            return true;
        }
        var model = item.getData(DataComponentTypes.ITEM_MODEL);
        if (model != null && "trip_monogatari".equals(model.namespace())) {
            String p = model.value();
            return p.startsWith("weapon/") || p.startsWith("ranged/") || p.startsWith("shield/") || p.startsWith("focus/") || p.startsWith("relic/");
        }
        return false;
    }

    private static String extractTrophyBossId(ItemStack item) {
        if (item == null || item.getType().isAir()) {
            return null;
        }
        String raw = item.hasItemMeta() ? item.getItemMeta().getAsComponentString() : "";
        if (!raw.contains("trip_monogatari:boss_trophy")) {
            return null;
        }
        int idx = raw.indexOf("trip_monogatari:boss_id");
        if (idx == -1) return "generic";
        int startSearch = idx + "trip_monogatari:boss_id".length();
        int q1 = raw.indexOf('"', startSearch);
        int q2 = q1 >= 0 ? raw.indexOf('"', q1 + 1) : -1;
        if (q1 >= 0 && q2 > q1) {
            return raw.substring(q1 + 1, q2);
        }
        return raw.replaceAll("[^a-zA-Z0-9_]", "_");
    }

    private static String extractBossKey(LivingEntity boss) {
        Component custom = boss.customName();
        if (custom == null) return boss.getType().name();
        String plain = PlainTextComponentSerializer.plainText().serialize(custom);
        int dash = plain.indexOf("—");
        String head = dash > 0 ? plain.substring(0, dash).trim() : plain.trim();
        return head.toLowerCase(Locale.ROOT).replaceAll("[^a-z0-9]+", "_");
    }

    private static String romanRank(int rank) {
        return switch (rank) {
            case 1 -> "I";
            case 2 -> "II";
            case 3 -> "III";
            default -> String.valueOf(rank);
        };
    }

    private static Player resolvePlayerAttacker(Entity damager) {
        if (damager instanceof Player p) return p;
        if (damager instanceof Projectile proj && proj.getShooter() instanceof Player p) return p;
        return null;
    }
}
