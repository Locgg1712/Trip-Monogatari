package com.tripmonogatari.core.equipment;

import com.tripmonogatari.core.TripMonogatariPlugin;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.Particle;
import org.bukkit.Sound;
import org.bukkit.World;
import org.bukkit.entity.Arrow;
import org.bukkit.entity.Entity;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Monster;
import org.bukkit.entity.Player;
import org.bukkit.entity.Projectile;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.block.BlockBreakEvent;
import org.bukkit.event.entity.EntityDamageByEntityEvent;
import org.bukkit.event.entity.EntityDamageEvent;
import org.bukkit.event.entity.EntityDeathEvent;
import org.bukkit.event.entity.EntityPotionEffectEvent;
import org.bukkit.event.entity.EntityRegainHealthEvent;
import org.bukkit.event.entity.EntityShootBowEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.potion.PotionEffect;
import org.bukkit.potion.PotionEffectType;
import org.bukkit.scheduler.BukkitRunnable;

import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ThreadLocalRandom;

/**
 * Runtime mechanics for the 3 Netherite Upgrade Branches (Warden / Hell / Quartz):
 * - Strict 4/4 full-set bonus activation (never triggers on 3+1 or 2+2).
 * - Preserves Stellarity's 4 sets untouched (no full Wither immunity on Hell, no dodge-clone on Quartz).
 * - All skills enforce strict cooldowns, caps, and reduced boss CC/DoT scaling.
 */
public final class EquipmentSetBonusListener implements Listener {

    private final TripMonogatariPlugin plugin;
    private final NamespacedKey whqSetKey;
    private final NamespacedKey whqWeaponKey;

    private final Map<UUID, Long> lastDamagedMs = new ConcurrentHashMap<>();
    private final Map<UUID, Long> resonantTargetCd = new ConcurrentHashMap<>();
    private final Map<UUID, Long> disruptionTargetCd = new ConcurrentHashMap<>();
    private final Map<UUID, Long> soulDecayTargetCd = new ConcurrentHashMap<>();
    private final Map<UUID, Long> soulDecayActiveUntil = new ConcurrentHashMap<>();
    private final Map<UUID, Long> soulMarkUntil = new ConcurrentHashMap<>();
    private final Map<UUID, Integer> echoStacks = new ConcurrentHashMap<>();
    private final Map<UUID, Long> echoPulseCd = new ConcurrentHashMap<>();
    private final Map<UUID, Long> sonicHammerCd = new ConcurrentHashMap<>();
    private final Map<UUID, Long> witherbladeCd = new ConcurrentHashMap<>();
    private final Map<UUID, Integer> soulFragments = new ConcurrentHashMap<>();
    private final Map<UUID, Long> soulReaperCd = new ConcurrentHashMap<>();
    private final Map<UUID, Long> infernalAxeCd = new ConcurrentHashMap<>();
    private final Map<UUID, Integer> crystalCharges = new ConcurrentHashMap<>();
    private final Map<UUID, Long> crystalChargeExpiry = new ConcurrentHashMap<>();
    private final Map<UUID, Long> prismaticPulseCd = new ConcurrentHashMap<>();
    private final Map<UUID, Long> precisionMarkedUntil = new ConcurrentHashMap<>();
    private final Map<UUID, Integer> prismaticSwordHits = new ConcurrentHashMap<>();
    private final Map<UUID, Long> prismaticSwordCd = new ConcurrentHashMap<>();
    private final Map<UUID, Long> pickaxeProcCd = new ConcurrentHashMap<>();
    private final Map<UUID, Long> geodeTemplateCd = new ConcurrentHashMap<>();
    private final java.util.Set<UUID> applyingReducedEffect = ConcurrentHashMap.newKeySet();

    public EquipmentSetBonusListener(TripMonogatariPlugin plugin) {
        this.plugin = plugin;
        this.whqSetKey = new NamespacedKey(plugin, "whq_set");
        this.whqWeaponKey = new NamespacedKey(plugin, "whq_weapon");
    }

    private boolean isDatapackOwned() {
        return plugin.getConfig().getBoolean("equipment.datapack-owned", true);
    }

    public void startPeriodicTask() {
        // Lightweight 1-second check for Hell Boots (Nether speed) & Quartz Boots (out-of-combat speed) + Warden Resonant Sense
        Bukkit.getScheduler().runTaskTimer(plugin, () -> {
            long now = System.currentTimeMillis();
            for (Player p : Bukkit.getOnlinePlayers()) {
                if (p.isDead()) continue;
                String bootsSet = SmithingEquipmentListener.detectWhqSet(p.getInventory().getBoots(), whqSetKey);
                if (SmithingEquipmentListener.BRANCH_HELL.equals(bootsSet)
                    && p.getWorld().getEnvironment() == World.Environment.NETHER) {
                    p.addPotionEffect(new PotionEffect(PotionEffectType.SPEED, 35, 0, true, false, false));
                } else if (SmithingEquipmentListener.BRANCH_QUARTZ.equals(bootsSet)) {
                    long lastHit = lastDamagedMs.getOrDefault(p.getUniqueId(), 0L);
                    if (now - lastHit >= 4_000L) {
                        p.addPotionEffect(new PotionEffect(PotionEffectType.SPEED, 35, 0, true, false, false));
                    }
                }
                if (SmithingEquipmentListener.BRANCH_WARDEN.equals(getActiveFullSet(p))) {
                    pulseResonantSense(p, now);
                }
            }
        }, 40L, 20L);
    }

    // =========================================================================
    // 1. STRICT 4/4 FULL-SET DETECTION
    // =========================================================================
    public String getActiveFullSet(Player player) {
        var inv = player.getInventory();
        return resolveFullSet(
            SmithingEquipmentListener.detectWhqSet(inv.getHelmet(), whqSetKey),
            SmithingEquipmentListener.detectWhqSet(inv.getChestplate(), whqSetKey),
            SmithingEquipmentListener.detectWhqSet(inv.getLeggings(), whqSetKey),
            SmithingEquipmentListener.detectWhqSet(inv.getBoots(), whqSetKey)
        );
    }

    public static String resolveFullSet(String head, String chest, String legs, String feet) {
        if (head == null || head.isEmpty()) return null;
        if (head.equals(chest) && head.equals(legs) && head.equals(feet)) {
            return head;
        }
        return null;
    }

    // =========================================================================
    // 2. WARDEN RESONANT SENSE (12b + 1.5b Helmet, 8s per-target CD, NO wallhack)
    // =========================================================================
    private void pulseResonantSense(Player player, long now) {
        double radius = 13.5;
        LivingEntity nearest = null;
        double bestDistSq = Double.MAX_VALUE;
        for (Entity e : player.getNearbyEntities(radius, radius, radius)) {
            if (!(e instanceof Monster mob) || mob.isDead()) continue;
            // Only triggers on active vibration (moving or targeting)
            if (mob.getVelocity().lengthSquared() < 0.002 && mob.getTarget() == null) continue;
            long cdUntil = resonantTargetCd.getOrDefault(mob.getUniqueId(), 0L);
            if (now < cdUntil) continue;
            double dSq = mob.getLocation().distanceSquared(player.getLocation());
            if (dSq < bestDistSq) {
                bestDistSq = dSq;
                nearest = mob;
            }
        }
        if (nearest != null) {
            resonantTargetCd.put(nearest.getUniqueId(), now + 8_000L);
            boolean isBoss = isBossLike(nearest);
            int pulses = isBoss ? 2 : 3;
            LivingEntity target = nearest;
            new BukkitRunnable() {
                int step = 0;
                @Override
                public void run() {
                    if (step >= pulses || target.isDead() || !player.isOnline()) {
                        cancel();
                        return;
                    }
                    player.spawnParticle(Particle.SCULK_SOUL, target.getLocation().add(0, 1.1, 0), 4, 0.25, 0.35, 0.25, 0.01);
                    step++;
                }
            }.runTaskTimer(plugin, 0L, 16L);

            double dist = Math.sqrt(bestDistSq);
            String dir = cardinalDirection(player.getLocation().getX(), player.getLocation().getZ(),
                target.getLocation().getX(), target.getLocation().getZ());
            player.sendActionBar(Component.text(
                "✦ [Cộng Hưởng] Rung động hướng " + dir + " (" + String.format("%.0f", dist) + "b)",
                NamedTextColor.AQUA
            ));
        }
    }

    // =========================================================================
    // 3. OFFENSIVE HIT HANDLER (Set Bonuses + 11 Weapons)
    // =========================================================================
    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onPlayerAttack(EntityDamageByEntityEvent event) {
        if (isDatapackOwned()) return;
        if (!(event.getEntity() instanceof LivingEntity target)) return;
        Player attacker = null;
        boolean viaArrow = false;
        if (event.getDamager() instanceof Player p) {
            attacker = p;
        } else if (event.getDamager() instanceof Projectile proj && proj.getShooter() instanceof Player p) {
            attacker = p;
            viaArrow = true;
        }
        if (attacker == null) return;

        long now = System.currentTimeMillis();
        boolean isBoss = isBossLike(target);
        String fullSet = getActiveFullSet(attacker);
        String weaponId = SmithingEquipmentListener.detectWhqWeapon(attacker.getInventory().getItemInMainHand(), whqWeaponKey);

        // Soul Mark (+5% damage taken) & Precision (+5% once)
        if (now < soulMarkUntil.getOrDefault(target.getUniqueId(), 0L)) {
            event.setDamage(event.getDamage() * 1.05);
        }
        if (SmithingEquipmentListener.BRANCH_QUARTZ.equals(fullSet)
            && now < precisionMarkedUntil.getOrDefault(target.getUniqueId(), 0L)) {
            precisionMarkedUntil.remove(target.getUniqueId());
            event.setDamage(event.getDamage() * 1.05);
        }

        // Quartz Bow (+5% max precision arrow damage)
        if (viaArrow && event.getDamager() instanceof Arrow arr && arr.getScoreboardTags().contains("tm_quartz_arrow")) {
            event.setDamage(event.getDamage() * 1.05);
            target.getWorld().spawnParticle(Particle.END_ROD, target.getLocation().add(0, 1.0, 0), 6, 0.25, 0.25, 0.25, 0.02);
        }

        if (viaArrow) return;

        // --- WARDEN FULL SET: 15% Echo Disruption (8s per-target CD) ---
        if (SmithingEquipmentListener.BRANCH_WARDEN.equals(fullSet)
            && now >= disruptionTargetCd.getOrDefault(target.getUniqueId(), 0L)
            && ThreadLocalRandom.current().nextInt(100) < 15) {
            disruptionTargetCd.put(target.getUniqueId(), now + 8_000L);
            int ticks = isBoss ? 20 : ("sonic_hammer".equals(weaponId) ? 40 : 30);
            target.addPotionEffect(new PotionEffect(PotionEffectType.SLOWNESS, ticks, 0, true, true));
            target.getWorld().spawnParticle(Particle.SCULK_SOUL, target.getLocation().add(0, 1.0, 0), 8, 0.3, 0.3, 0.3, 0.02);
        }

        // --- HELL FULL SET: 20% Soul Decay (0.5 dmg/s x4s; Boss 0.25 dmg/s x3s; 8s CD) ---
        if (SmithingEquipmentListener.BRANCH_HELL.equals(fullSet)
            && now >= soulDecayTargetCd.getOrDefault(target.getUniqueId(), 0L)
            && ThreadLocalRandom.current().nextInt(100) < 20) {
            soulDecayTargetCd.put(target.getUniqueId(), now + 8_000L);
            int secs = isBoss ? 3 : ("witherblade".equals(weaponId) ? 5 : 4);
            double tickDmg = isBoss ? 0.25 : 0.5;
            soulDecayActiveUntil.put(target.getUniqueId(), now + secs * 1_000L);
            new BukkitRunnable() {
                int left = secs;
                @Override
                public void run() {
                    if (left <= 0 || target.isDead() || !target.isValid()) {
                        cancel();
                        return;
                    }
                    double nextHp = Math.max(1.0, target.getHealth() - tickDmg);
                    target.setHealth(nextHp);
                    target.getWorld().spawnParticle(Particle.SOUL_FIRE_FLAME, target.getLocation().add(0, 1.0, 0), 4, 0.25, 0.3, 0.25, 0.01);
                    left--;
                }
            }.runTaskTimer(plugin, 20L, 20L);
        }

        // --- QUARTZ FULL SET: Prismatic Pulse at 3 Crystal Charges (12s CD) ---
        if (SmithingEquipmentListener.BRANCH_QUARTZ.equals(fullSet)
            && now >= prismaticPulseCd.getOrDefault(attacker.getUniqueId(), 0L)
            && getActiveCrystalCharges(attacker.getUniqueId(), now) >= 3) {
            crystalCharges.put(attacker.getUniqueId(), 0);
            prismaticPulseCd.put(attacker.getUniqueId(), now + 12_000L);
            target.getWorld().spawnParticle(Particle.END_ROD, target.getLocation().add(0, 1.0, 0), 18, 0.8, 0.4, 0.8, 0.04);
            target.getWorld().playSound(target.getLocation(), Sound.BLOCK_AMETHYST_BLOCK_CHIME, 1.0f, 1.35f);
            for (Entity near : target.getNearbyEntities(2.5, 2.5, 2.5)) {
                if (near instanceof LivingEntity le && !(near instanceof Player) && !le.isDead()) {
                    double pulseDmg = isBossLike(le) ? 1.0 : 2.0;
                    le.damage(pulseDmg);
                    precisionMarkedUntil.put(le.getUniqueId(), now + 5_000L);
                    if (!isBossLike(le)) {
                        le.addPotionEffect(new PotionEffect(PotionEffectType.SLOWNESS, 30, 0, true, false));
                    }
                }
            }
            precisionMarkedUntil.put(target.getUniqueId(), now + 5_000L);
        }

        // --- BRANCH WEAPONS (Standalone + Mild Set Synergy) ---
        if ("echo_greatsword".equals(weaponId)) {
            int maxStack = SmithingEquipmentListener.BRANCH_WARDEN.equals(fullSet) ? 2 : 3;
            int stacks = echoStacks.getOrDefault(attacker.getUniqueId(), 0) + 1;
            if (stacks > maxStack && now >= echoPulseCd.getOrDefault(attacker.getUniqueId(), 0L)) {
                echoStacks.put(attacker.getUniqueId(), 0);
                echoPulseCd.put(attacker.getUniqueId(), now + 7_000L);
                event.setDamage(event.getDamage() + 2.5);
                target.getWorld().spawnParticle(Particle.SONIC_BOOM, target.getLocation().add(0, 1.0, 0), 1);
                target.getWorld().playSound(target.getLocation(), Sound.BLOCK_SCULK_SHRIEKER_SHRIEK, 0.55f, 1.5f);
            } else {
                echoStacks.put(attacker.getUniqueId(), Math.min(stacks, maxStack + 1));
            }
        } else if ("sonic_hammer".equals(weaponId)) {
            if (!isBoss && now >= sonicHammerCd.getOrDefault(attacker.getUniqueId(), 0L)
                && ThreadLocalRandom.current().nextInt(100) < 20) {
                sonicHammerCd.put(attacker.getUniqueId(), now + 6_000L);
                target.addPotionEffect(new PotionEffect(PotionEffectType.SLOWNESS, 40, 1, true, true));
                target.addPotionEffect(new PotionEffect(PotionEffectType.WEAKNESS, 40, 0, true, true));
                target.getWorld().playSound(target.getLocation(), Sound.BLOCK_ANVIL_LAND, 0.5f, 0.75f);
            }
        } else if ("witherblade".equals(weaponId)) {
            if (now >= witherbladeCd.getOrDefault(attacker.getUniqueId(), 0L)
                && ThreadLocalRandom.current().nextInt(100) < 15) {
                witherbladeCd.put(attacker.getUniqueId(), now + 8_000L);
                soulMarkUntil.put(target.getUniqueId(), now + 3_000L);
                target.getWorld().spawnParticle(Particle.SMOKE, target.getLocation().add(0, 1.0, 0), 8, 0.3, 0.3, 0.3, 0.02);
            }
        } else if ("soul_reaper".equals(weaponId)) {
            int frags = soulFragments.getOrDefault(attacker.getUniqueId(), 0);
            if (frags > 0) {
                soulFragments.put(attacker.getUniqueId(), frags - 1);
                event.setDamage(event.getDamage() + 1.5);
                target.getWorld().spawnParticle(Particle.SOUL, target.getLocation().add(0, 1.0, 0), 6, 0.3, 0.3, 0.3, 0.02);
            }
        } else if ("infernal_axe".equals(weaponId)) {
            if (now >= infernalAxeCd.getOrDefault(attacker.getUniqueId(), 0L)
                && ThreadLocalRandom.current().nextInt(100) < 15) {
                infernalAxeCd.put(attacker.getUniqueId(), now + 7_000L);
                target.setFireTicks(Math.max(target.getFireTicks(), 60));
                target.getWorld().spawnParticle(Particle.FLAME, target.getLocation().add(0, 1.0, 0), 10, 0.3, 0.3, 0.3, 0.03);
            }
        } else if ("prismatic_sword".equals(weaponId)) {
            long cdMs = SmithingEquipmentListener.BRANCH_QUARTZ.equals(fullSet) ? 5_400L : 6_000L;
            int hits = prismaticSwordHits.getOrDefault(attacker.getUniqueId(), 0) + 1;
            if (hits >= 3 && now >= prismaticSwordCd.getOrDefault(attacker.getUniqueId(), 0L)) {
                prismaticSwordHits.put(attacker.getUniqueId(), 0);
                prismaticSwordCd.put(attacker.getUniqueId(), now + cdMs);
                event.setDamage(event.getDamage() + 2.0);
                target.getWorld().spawnParticle(Particle.END_ROD, target.getLocation().add(0, 1.0, 0), 10, 0.35, 0.35, 0.35, 0.03);
                target.getWorld().playSound(target.getLocation(), Sound.BLOCK_AMETHYST_CLUSTER_BREAK, 0.7f, 1.5f);
            } else {
                prismaticSwordHits.put(attacker.getUniqueId(), hits);
            }
        } else if ("crystal_rapier".equals(weaponId) && SmithingEquipmentListener.BRANCH_QUARTZ.equals(fullSet)) {
            precisionMarkedUntil.put(target.getUniqueId(), now + 3_000L);
        }
    }

    // =========================================================================
    // 4. DEFENSIVE DAMAGE, HEALING, POTION DURATION & BOW/MINING HANDLERS
    // =========================================================================
    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onPlayerDamaged(EntityDamageEvent event) {
        if (isDatapackOwned()) return;
        if (!(event.getEntity() instanceof Player player)) return;
        long now = System.currentTimeMillis();
        lastDamagedMs.put(player.getUniqueId(), now);

        var inv = player.getInventory();
        String head = SmithingEquipmentListener.detectWhqSet(inv.getHelmet(), whqSetKey);
        String chest = SmithingEquipmentListener.detectWhqSet(inv.getChestplate(), whqSetKey);
        String fullSet = getActiveFullSet(player);

        // Hell piece partial resistances (never full immunity!)
        if (SmithingEquipmentListener.BRANCH_HELL.equals(head) && event.getCause() == EntityDamageEvent.DamageCause.WITHER) {
            event.setDamage(event.getDamage() * 0.90);
        }
        if (SmithingEquipmentListener.BRANCH_HELL.equals(chest)
            && (event.getCause() == EntityDamageEvent.DamageCause.FIRE
                || event.getCause() == EntityDamageEvent.DamageCause.FIRE_TICK
                || event.getCause() == EntityDamageEvent.DamageCause.LAVA
                || event.getCause() == EntityDamageEvent.DamageCause.HOT_FLOOR)) {
            event.setDamage(event.getDamage() * 0.95);
        }

        // Quartz piece resistances & Crystal Charge accumulation
        if (SmithingEquipmentListener.BRANCH_QUARTZ.equals(head) && event.getCause() == EntityDamageEvent.DamageCause.PROJECTILE) {
            event.setDamage(event.getDamage() * 0.98);
        }
        if (SmithingEquipmentListener.BRANCH_QUARTZ.equals(chest) && getActiveCrystalCharges(player.getUniqueId(), now) > 0) {
            event.setDamage(event.getDamage() * 0.97);
        }
        if (SmithingEquipmentListener.BRANCH_QUARTZ.equals(fullSet) && event.getFinalDamage() >= 0.5) {
            int cur = getActiveCrystalCharges(player.getUniqueId(), now);
            int next = Math.min(3, cur + 1);
            crystalCharges.put(player.getUniqueId(), next);
            crystalChargeExpiry.put(player.getUniqueId(), now + 6_000L);
            if (next == 3) {
                player.sendActionBar(Component.text("✦ [Lăng Kính 3/3] Đòn đánh tiếp theo kích hoạt Prismatic Pulse!", NamedTextColor.LIGHT_PURPLE));
                player.playSound(player.getLocation(), Sound.BLOCK_AMETHYST_BLOCK_RESONATE, 0.7f, 1.4f);
            }
        }
    }

    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onHealWhileSoulDecayed(EntityRegainHealthEvent event) {
        // [PLUGIN_REQUIRED] Vanilla has no EntityRegainHealthEvent heal-multiplier; reads Datapack tag tm.whq.soul_decay
        if (event.getEntity().getScoreboardTags().contains("tm.whq.soul_decay")
            || System.currentTimeMillis() < soulDecayActiveUntil.getOrDefault(event.getEntity().getUniqueId(), 0L)) {
            event.setAmount(event.getAmount() * 0.90);
        }
    }

    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onPotionEffect(EntityPotionEffectEvent event) {
        if (isDatapackOwned()) return;
        if (!(event.getEntity() instanceof Player player)) return;
        if (event.getAction() != EntityPotionEffectEvent.Action.ADDED && event.getAction() != EntityPotionEffectEvent.Action.CHANGED) {
            return;
        }
        PotionEffect eff = event.getNewEffect();
        if (eff == null || eff.getDuration() <= 20 || eff.getDuration() == PotionEffect.INFINITE_DURATION) return;

        double mult = 1.0;
        String fullSet = getActiveFullSet(player);
        String legs = SmithingEquipmentListener.detectWhqSet(player.getInventory().getLeggings(), whqSetKey);
        String boots = SmithingEquipmentListener.detectWhqSet(player.getInventory().getBoots(), whqSetKey);

        if (eff.getType().equals(PotionEffectType.SLOWNESS) && SmithingEquipmentListener.BRANCH_WARDEN.equals(boots)) {
            mult = 0.90;
        } else if (eff.getType().equals(PotionEffectType.WITHER) && SmithingEquipmentListener.BRANCH_HELL.equals(fullSet)) {
            mult = 0.80;
        } else if (eff.getType().equals(PotionEffectType.POISON)) {
            if (SmithingEquipmentListener.BRANCH_HELL.equals(fullSet)) mult = 0.80;
            else if (SmithingEquipmentListener.BRANCH_HELL.equals(legs)) mult = 0.95;
        }

        if (mult < 0.999) {
            if (!applyingReducedEffect.add(player.getUniqueId())) {
                return;
            }
            try {
                event.setCancelled(true);
                int reduced = Math.max(10, (int) Math.round(eff.getDuration() * mult));
                player.addPotionEffect(new PotionEffect(eff.getType(), reduced, eff.getAmplifier(), eff.isAmbient(), eff.hasParticles(), eff.hasIcon()));
            } finally {
                applyingReducedEffect.remove(player.getUniqueId());
            }
        }
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onMobDeathSoulReaper(EntityDeathEvent event) {
        if (isDatapackOwned()) return;
        Player killer = event.getEntity().getKiller();
        if (killer == null) return;
        String wid = SmithingEquipmentListener.detectWhqWeapon(killer.getInventory().getItemInMainHand(), whqWeaponKey);
        if (!"soul_reaper".equals(wid)) return;

        long now = System.currentTimeMillis();
        if (now < soulReaperCd.getOrDefault(killer.getUniqueId(), 0L)) return;
        soulReaperCd.put(killer.getUniqueId(), now + 5_000L);

        int bonus = 1;
        if (SmithingEquipmentListener.BRANCH_HELL.equals(getActiveFullSet(killer))
            && now < soulDecayActiveUntil.getOrDefault(event.getEntity().getUniqueId(), 0L)) {
            bonus = 2;
        }
        int next = Math.min(3, soulFragments.getOrDefault(killer.getUniqueId(), 0) + bonus);
        soulFragments.put(killer.getUniqueId(), next);
        killer.sendActionBar(Component.text("✦ [Soul Reaper] Mảnh Linh Hồn: " + next + "/3", NamedTextColor.GOLD));
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onQuartzBowShoot(EntityShootBowEvent event) {
        if (isDatapackOwned()) return;
        if (!(event.getEntity() instanceof Player)) return;
        String wid = SmithingEquipmentListener.detectWhqWeapon(event.getBow(), whqWeaponKey);
        if ("quartz_bow".equals(wid) && event.getProjectile() instanceof Arrow arr) {
            arr.addScoreboardTag("tm_quartz_arrow");
        }
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onBlockBreakToolsAndGeode(BlockBreakEvent event) {
        if (isDatapackOwned()) return;
        Player player = event.getPlayer();
        Material type = event.getBlock().getType();
        long now = System.currentTimeMillis();

        // Amethyst Geode rare discovery for Prismatic Smithing Template (1.5%, 30s CD)
        if ((type == Material.AMETHYST_CLUSTER || type == Material.BUDDING_AMETHYST)
            && now >= geodeTemplateCd.getOrDefault(player.getUniqueId(), 0L)
            && ThreadLocalRandom.current().nextInt(1000) < 15) {
            geodeTemplateCd.put(player.getUniqueId(), now + 30_000L);
            Bukkit.dispatchCommand(Bukkit.getConsoleSender(), "loot give " + player.getName() + " loot trip_monogatari:item/whq/prismatic_smithing_template");
            player.sendMessage(Component.text("✦ Bạn phát hiện Prismatic Smithing Template ẩn trong hang tinh thể Amethyst!", NamedTextColor.LIGHT_PURPLE, net.kyori.adventure.text.format.TextDecoration.BOLD));
        }

        String wid = SmithingEquipmentListener.detectWhqWeapon(player.getInventory().getItemInMainHand(), whqWeaponKey);
        if (wid == null) return;

        if ("sculk_pickaxe".equals(wid)
            && (type.name().contains("SCULK") || type.name().contains("DEEPSLATE"))
            && now >= pickaxeProcCd.getOrDefault(player.getUniqueId(), 0L)
            && ThreadLocalRandom.current().nextInt(100) < 10) {
            pickaxeProcCd.put(player.getUniqueId(), now + 10_000L);
            event.getBlock().getWorld().dropItemNaturally(event.getBlock().getLocation(), new ItemStack(Material.ECHO_SHARD, 1));
            player.playSound(player.getLocation(), Sound.BLOCK_SCULK_BREAK, 0.8f, 1.3f);
        } else if ("hell_pickaxe".equals(wid)
            && (type == Material.ANCIENT_DEBRIS || type.name().contains("BLACKSTONE"))) {
            player.playSound(player.getLocation(), Sound.BLOCK_ANVIL_PLACE, 0.35f, 1.4f);
        } else if ("prism_pickaxe".equals(wid)
            && (type == Material.NETHER_QUARTZ_ORE || type.name().contains("AMETHYST"))
            && now >= pickaxeProcCd.getOrDefault(player.getUniqueId(), 0L)
            && ThreadLocalRandom.current().nextInt(100) < 15) {
            pickaxeProcCd.put(player.getUniqueId(), now + 10_000L);
            Material drop = type == Material.NETHER_QUARTZ_ORE ? Material.QUARTZ : Material.AMETHYST_SHARD;
            event.getBlock().getWorld().dropItemNaturally(event.getBlock().getLocation(), new ItemStack(drop, 1));
            player.playSound(player.getLocation(), Sound.BLOCK_AMETHYST_BLOCK_CHIME, 0.8f, 1.5f);
        }
    }

    private int getActiveCrystalCharges(UUID uuid, long now) {
        if (now > crystalChargeExpiry.getOrDefault(uuid, 0L)) {
            crystalCharges.put(uuid, 0);
            return 0;
        }
        return crystalCharges.getOrDefault(uuid, 0);
    }

    private static boolean isBossLike(LivingEntity entity) {
        if (entity.getType().name().equals("ENDER_DRAGON") || entity.getType().name().equals("WITHER") || entity.getType().name().equals("WARDEN")) {
            return true;
        }
        var attr = entity.getAttribute(org.bukkit.attribute.Attribute.MAX_HEALTH);
        return attr != null && attr.getValue() >= 150.0;
    }

    private static String cardinalDirection(double px, double pz, double tx, double tz) {
        double dx = tx - px;
        double dz = tz - pz;
        double angle = Math.toDegrees(Math.atan2(dz, dx));
        if (angle < 0) angle += 360.0;
        if (angle < 22.5 || angle >= 337.5) return "Đông";
        if (angle < 67.5) return "Đông-Nam";
        if (angle < 112.5) return "Nam";
        if (angle < 157.5) return "Tây-Nam";
        if (angle < 202.5) return "Tây";
        if (angle < 247.5) return "Tây-Bắc";
        if (angle < 292.5) return "Bắc";
        return "Đông-Bắc";
    }
}
