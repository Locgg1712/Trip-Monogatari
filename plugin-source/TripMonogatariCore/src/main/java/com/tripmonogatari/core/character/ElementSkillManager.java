package com.tripmonogatari.core.character;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.boss.BossCombatListener;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.FluidCollisionMode;
import org.bukkit.GameMode;
import org.bukkit.Location;
import org.bukkit.Particle;
import org.bukkit.Sound;
import org.bukkit.World;
import org.bukkit.block.Block;
import org.bukkit.damage.DamageSource;
import org.bukkit.damage.DamageType;
import org.bukkit.entity.ArmorStand;
import org.bukkit.entity.Entity;
import org.bukkit.entity.EntityType;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityDamageEvent;
import org.bukkit.event.entity.EntityDamageEvent.DamageCause;
import org.bukkit.event.entity.PlayerDeathEvent;
import org.bukkit.event.player.PlayerQuitEvent;
import org.bukkit.event.player.PlayerSwapHandItemsEvent;
import org.bukkit.potion.PotionEffect;
import org.bukkit.potion.PotionEffectType;
import org.bukkit.util.RayTraceResult;
import org.bukkit.util.Vector;

import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Executes the single active signature skill per Element (Race & Element System V0.2).
 * Enforces:
 *  - Cooldown persistence + anti-spam rate limiting + anti-reentrancy
 *  - Failed activation does NOT consume cooldown
 *  - Boss safeguards (pull immune, knockback immune/reduced, no prolonged stun, arena/wall raycast bounds)
 *  - PvP safeguards (reduced coefficients & CC, wall/safezone checks)
 */
public final class ElementSkillManager implements Listener {

    private static final class StoneShield {
        long expiresAtMs;
        double remainingAbsorb;

        StoneShield(long expiresAtMs, double remainingAbsorb) {
            this.expiresAtMs = expiresAtMs;
            this.remainingAbsorb = remainingAbsorb;
        }
    }

    private final TripMonogatariPlugin plugin;
    private final ProfileStorage storage;
    private final CooldownManager cooldowns;
    private final BossCombatListener bossCombat;
    private final Map<UUID, StoneShield> stoneShields = new ConcurrentHashMap<>();
    private final Set<UUID> casting = new HashSet<>();

    public ElementSkillManager(
        TripMonogatariPlugin plugin,
        ProfileStorage storage,
        CooldownManager cooldowns,
        BossCombatListener bossCombat
    ) {
        this.plugin = plugin;
        this.storage = storage;
        this.cooldowns = cooldowns;
        this.bossCombat = bossCombat;
    }

    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onSneakSwapHands(PlayerSwapHandItemsEvent event) {
        if (!plugin.getConfig().getBoolean("race-element.enable-sneak-swap-cast", true)) {
            return;
        }
        Player player = event.getPlayer();
        if (!player.isSneaking()) {
            return;
        }
        PlayerProfile profile = storage.getCached(player.getUniqueId());
        if (profile == null || !profile.hasElement()) {
            return;
        }
        event.setCancelled(true);
        activateSkill(player);
    }

    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onPlayerDamagedWithStoneGuard(EntityDamageEvent event) {
        if (!(event.getEntity() instanceof Player player) || event.getDamage() <= 0.0) {
            return;
        }
        DamageCause cause = event.getCause();
        if (cause == DamageCause.VOID || cause == DamageCause.STARVATION
            || cause == DamageCause.SUFFOCATION || cause == DamageCause.DROWNING) {
            return;
        }
        StoneShield shield = stoneShields.get(player.getUniqueId());
        if (shield == null) {
            return;
        }
        long now = System.currentTimeMillis();
        if (now >= shield.expiresAtMs || shield.remainingAbsorb <= 0.0) {
            stoneShields.remove(player.getUniqueId());
            return;
        }
        double absorb = Math.min(shield.remainingAbsorb, event.getDamage());
        if (absorb <= 0.0) {
            return;
        }
        shield.remainingAbsorb -= absorb;
        event.setDamage(Math.max(0.0, event.getDamage() - absorb));
        if (bossCombat != null) {
            bossCombat.recordMitigationNearActiveBoss(player, absorb);
        }
        player.getWorld().spawnParticle(Particle.BLOCK, player.getLocation().add(0, 1.0, 0), 8, 0.3, 0.4, 0.3, org.bukkit.Material.STONE.createBlockData());
        if (shield.remainingAbsorb <= 0.05) {
            stoneShields.remove(player.getUniqueId());
            player.sendActionBar(Component.text("⛨ Stone Guard đã vỡ sau khi hấp thụ đòn!", NamedTextColor.GOLD));
        }
    }

    @EventHandler
    public void onDeath(PlayerDeathEvent event) {
        stoneShields.remove(event.getEntity().getUniqueId());
    }

    @EventHandler
    public void onQuit(PlayerQuitEvent event) {
        stoneShields.remove(event.getPlayer().getUniqueId());
    }

    public boolean activateSkill(Player player) {
        if (player == null || !player.isOnline()) {
            return false;
        }
        if (player.isDead() || player.getGameMode() == GameMode.SPECTATOR) {
            return false;
        }
        UUID uuid = player.getUniqueId();
        long now = System.currentTimeMillis();
        if (!cooldowns.allowActivationAttempt(uuid, now)) {
            return false;
        }
        PlayerProfile profile = storage.getCached(uuid);
        if (profile == null || !profile.hasElement()) {
            player.sendMessage(Component.text("✦ Bạn chưa thức tỉnh Nguyên Tố! Mở /trip character để thức tỉnh.", NamedTextColor.YELLOW));
            return false;
        }
        if (cooldowns.isOnCooldown(profile, now)) {
            player.sendActionBar(cooldowns.formatActionBarComponent(profile, now));
            return false;
        }
        if (!casting.add(uuid)) {
            return false;
        }
        boolean executed = false;
        try {
            ElementType el = profile.getElement();
            executed = switch (el) {
                case FIRE -> castFlameBurst(player);
                case WATER -> castWaterPulse(player);
                case WIND -> castGaleDash(player);
                case EARTH -> castStoneGuard(player, now);
                case LIGHTNING -> castThunderStrike(player);
                case ICE -> castFrostLance(player);
                case LIGHT -> castHolyRay(player);
                case SHADOW -> castShadowStep(player);
                case VOID -> castRiftPull(player);
            };
            if (executed) {
                cooldowns.startCooldown(profile, now);
                Component bar = cooldowns.formatActionBarComponent(profile, now);
                if (bar != null) {
                    player.sendActionBar(bar);
                }
            }
        } finally {
            casting.remove(uuid);
        }
        return executed;
    }

    private boolean castFlameBurst(Player caster) {
        double radius = plugin.getConfig().getDouble("race-element.skills.fire.radius", 3.5);
        double baseDmg = plugin.getConfig().getDouble("race-element.skills.fire.damage", 7.0);
        int burnTicks = plugin.getConfig().getInt("race-element.skills.fire.burn-ticks", 60);

        Location center = caster.getLocation().add(0, 0.9, 0);
        World w = caster.getWorld();
        w.spawnParticle(Particle.FLAME, center, 36, 1.4, 0.5, 1.4, 0.08);
        w.spawnParticle(Particle.SMOKE, center, 12, 1.0, 0.4, 1.0, 0.04);
        w.playSound(center, Sound.ENTITY_BLAZE_SHOOT, 0.9f, 1.1f);

        DamageSource src = magicSource(caster);
        for (LivingEntity target : w.getNearbyLivingEntities(center, radius)) {
            if (!canAffectEntity(caster, target) || !hasLineOfSight(caster, target)) {
                continue;
            }
            boolean isBoss = BossCombatListener.isBossOrMiniboss(target);
            boolean isPvp = target instanceof Player;
            double dmg = scaledDamage(baseDmg, isBoss, isPvp);
            if (dmg > 0.0) {
                target.damage(dmg, src);
            }
            if (!isBoss) {
                int ticks = RaceBalanceRules.scaleControlDurationTicks(burnTicks, false, isPvp, pvpCcMult(), true);
                if (ticks > 0) {
                    target.setFireTicks(Math.max(target.getFireTicks(), ticks));
                }
            }
        }
        return true;
    }

    private boolean castWaterPulse(Player caster) {
        double range = plugin.getConfig().getDouble("race-element.skills.water.range", 6.5);
        double baseDmg = plugin.getConfig().getDouble("race-element.skills.water.damage", 5.5);
        double halfCos = Math.cos(Math.toRadians(plugin.getConfig().getDouble("race-element.skills.water.cone-half-angle-deg", 55.0)));
        double kbStrength = plugin.getConfig().getDouble("race-element.skills.water.knockback", 0.65);
        int slowTicks = plugin.getConfig().getInt("race-element.skills.water.slow-ticks", 50);

        Location eye = caster.getEyeLocation();
        Vector dir = eye.getDirection().normalize();
        World w = caster.getWorld();
        for (double d = 1.0; d <= range; d += 1.0) {
            Location pt = eye.clone().add(dir.clone().multiply(d)).subtract(0, 0.35, 0);
            if (pt.getBlock().getType().isSolid()) {
                break;
            }
            w.spawnParticle(Particle.SPLASH, pt, 10, 0.45, 0.35, 0.45, 0.05);
        }
        w.playSound(eye, Sound.ENTITY_PLAYER_SPLASH_HIGH_SPEED, 0.9f, 1.15f);

        DamageSource src = magicSource(caster);
        for (LivingEntity target : w.getNearbyLivingEntities(caster.getLocation(), range)) {
            if (!canAffectEntity(caster, target) || !hasLineOfSight(caster, target)) {
                continue;
            }
            Vector toTarget = target.getLocation().toVector().subtract(caster.getLocation().toVector());
            if (toTarget.lengthSquared() < 1e-4) {
                continue;
            }
            if (toTarget.clone().normalize().dot(dir) < halfCos) {
                continue;
            }
            boolean isBoss = BossCombatListener.isBossOrMiniboss(target);
            boolean isPvp = target instanceof Player;
            target.damage(scaledDamage(baseDmg, isBoss, isPvp), src);

            // Boss knockback is disabled; ordinary mobs get push + slow
            if (!isBoss) {
                double pushFactor = isPvp ? kbStrength * pvpCcMult() : kbStrength;
                Vector kb = toTarget.clone().setY(0);
                if (kb.lengthSquared() > 1e-4) {
                    kb.normalize().multiply(pushFactor).setY(0.18);
                    target.setVelocity(target.getVelocity().add(kb));
                }
                int ticks = RaceBalanceRules.scaleControlDurationTicks(slowTicks, false, isPvp, pvpCcMult(), true);
                if (ticks > 0) {
                    target.addPotionEffect(new PotionEffect(PotionEffectType.SLOWNESS, ticks, 0));
                }
            }
        }
        return true;
    }

    private boolean castGaleDash(Player caster) {
        double maxDist = plugin.getConfig().getDouble("race-element.skills.wind.dash-distance", 5.5);
        double passDmg = plugin.getConfig().getDouble("race-element.skills.wind.pass-damage", 2.5);

        Location start = caster.getLocation();
        Vector look = start.getDirection().setY(0);
        if (look.lengthSquared() < 1e-4) {
            return false;
        }
        look.normalize();

        double allowedDist = maxBlockedDistance(caster.getEyeLocation(), look, maxDist, 0.85);
        if (allowedDist < 0.75) {
            caster.sendActionBar(Component.text("✦ Không thể lướt xuyên tường!", NamedTextColor.RED));
            return false;
        }

        double speedScale = Math.min(1.45, 0.55 + allowedDist * 0.14);
        Vector vel = look.clone().multiply(speedScale).setY(0.24);
        caster.setVelocity(vel);

        World w = caster.getWorld();
        w.spawnParticle(Particle.CLOUD, start.clone().add(0, 0.5, 0), 18, 0.4, 0.25, 0.4, 0.06);
        w.playSound(start, Sound.ENTITY_WIND_CHARGE_WIND_BURST, 0.9f, 1.2f);

        DamageSource src = magicSource(caster);
        for (LivingEntity target : w.getNearbyLivingEntities(start, 2.8)) {
            if (!canAffectEntity(caster, target) || BossCombatListener.isBossOrMiniboss(target)) {
                continue;
            }
            if (passDmg > 0.0) {
                target.damage(scaledDamage(passDmg, false, target instanceof Player), src);
            }
        }
        return true;
    }

    private boolean castStoneGuard(Player caster, long nowMs) {
        long durationMs = plugin.getConfig().getLong("race-element.skills.earth.duration-ms", 6000L);
        double maxAbsorb = plugin.getConfig().getDouble("race-element.skills.earth.max-absorb", 8.0);
        // Never stacks shields beyond maxAbsorb or grants invulnerability
        stoneShields.put(caster.getUniqueId(), new StoneShield(nowMs + durationMs, maxAbsorb));

        Location loc = caster.getLocation().add(0, 1.0, 0);
        caster.getWorld().spawnParticle(Particle.BLOCK, loc, 24, 0.5, 0.6, 0.5, org.bukkit.Material.DEEPSLATE.createBlockData());
        caster.getWorld().playSound(loc, Sound.BLOCK_BASALT_BREAK, 1.0f, 0.8f);
        return true;
    }

    private boolean castThunderStrike(Player caster) {
        double range = plugin.getConfig().getDouble("race-element.skills.lightning.range", 14.0);
        double baseDmg = plugin.getConfig().getDouble("race-element.skills.lightning.damage", 8.5);
        int microSlow = plugin.getConfig().getInt("race-element.skills.lightning.micro-slow-ticks", 12);

        LivingEntity target = rayTraceLivingTarget(caster, range);
        if (target == null) {
            caster.sendActionBar(Component.text("✦ Thunder Strike cần mục tiêu trong tầm nhìn!", NamedTextColor.YELLOW));
            return false; // Failed activation does NOT consume cooldown
        }

        World w = caster.getWorld();
        w.strikeLightningEffect(target.getLocation());
        w.spawnParticle(Particle.ELECTRIC_SPARK, target.getLocation().add(0, 1.0, 0), 22, 0.4, 0.6, 0.4, 0.1);

        boolean isBoss = BossCombatListener.isBossOrMiniboss(target);
        boolean isPvp = target instanceof Player;
        target.damage(scaledDamage(baseDmg, isBoss, isPvp), magicSource(caster));

        // Never stun Bosses; brief slow on ordinary mobs only
        if (!isBoss) {
            int ticks = RaceBalanceRules.scaleControlDurationTicks(microSlow, false, isPvp, pvpCcMult(), true);
            if (ticks > 0) {
                target.addPotionEffect(new PotionEffect(PotionEffectType.SLOWNESS, ticks, 2));
            }
        }
        return true;
    }

    private boolean castFrostLance(Player caster) {
        double range = plugin.getConfig().getDouble("race-element.skills.ice.range", 16.0);
        double baseDmg = plugin.getConfig().getDouble("race-element.skills.ice.damage", 7.5);
        int slowTicks = plugin.getConfig().getInt("race-element.skills.ice.slow-ticks", 60);
        int freezeTicks = plugin.getConfig().getInt("race-element.skills.ice.freeze-ticks", 60);

        Location eye = caster.getEyeLocation();
        Vector dir = eye.getDirection().normalize();
        double wallDist = maxBlockedDistance(eye, dir, range, 0.15);

        World w = caster.getWorld();
        for (double d = 1.0; d <= wallDist; d += 0.8) {
            Location pt = eye.clone().add(dir.clone().multiply(d));
            w.spawnParticle(Particle.SNOWFLAKE, pt, 3, 0.08, 0.08, 0.08, 0.01);
        }
        w.playSound(eye, Sound.BLOCK_GLASS_BREAK, 0.9f, 1.35f);

        LivingEntity target = rayTraceLivingTarget(caster, wallDist);
        if (target != null) {
            boolean isBoss = BossCombatListener.isBossOrMiniboss(target);
            boolean isPvp = target instanceof Player;
            target.damage(scaledDamage(baseDmg, isBoss, isPvp), magicSource(caster));
            int sTicks = RaceBalanceRules.scaleControlDurationTicks(slowTicks, isBoss, isPvp, bossCcMult(), pvpCcMult(), false);
            if (sTicks > 0) {
                target.addPotionEffect(new PotionEffect(PotionEffectType.SLOWNESS, sTicks, isBoss ? 0 : 1));
            }
            if (!isBoss) {
                target.setFreezeTicks(Math.min(140, target.getFreezeTicks() + freezeTicks));
            }
            w.spawnParticle(Particle.ITEM_SNOWBALL, target.getLocation().add(0, 1.0, 0), 16, 0.35, 0.45, 0.35, 0.05);
        }
        return true;
    }

    private boolean castHolyRay(Player caster) {
        double range = plugin.getConfig().getDouble("race-element.skills.light.range", 14.0);
        double baseDmg = plugin.getConfig().getDouble("race-element.skills.light.damage", 7.0);
        double undeadBonus = plugin.getConfig().getDouble("race-element.skills.light.undead-bonus", 0.20);

        Location eye = caster.getEyeLocation();
        Vector dir = eye.getDirection().normalize();
        double beamDist = maxBlockedDistance(eye, dir, range, 0.15);
        World w = caster.getWorld();

        Set<UUID> hit = new HashSet<>();
        DamageSource src = magicSource(caster);
        for (double d = 1.0; d <= beamDist; d += 0.65) {
            Location pt = eye.clone().add(dir.clone().multiply(d));
            w.spawnParticle(Particle.END_ROD, pt, 2, 0.05, 0.05, 0.05, 0.0);
            for (LivingEntity cand : w.getNearbyLivingEntities(pt, 0.85)) {
                if (!hit.add(cand.getUniqueId()) || !canAffectEntity(caster, cand)) {
                    continue;
                }
                boolean isBoss = BossCombatListener.isBossOrMiniboss(cand);
                boolean isPvp = cand instanceof Player;
                double dmg = scaledDamage(baseDmg, isBoss, isPvp);
                if (!isBoss && isUndead(cand.getType())) {
                    dmg *= (1.0 + Math.max(0.0, undeadBonus));
                }
                cand.damage(dmg, src);
            }
        }
        w.playSound(eye, Sound.BLOCK_AMETHYST_BLOCK_CHIME, 1.0f, 1.4f);
        return true;
    }

    private boolean castShadowStep(Player caster) {
        double maxDist = plugin.getConfig().getDouble("race-element.skills.shadow.blink-distance", 7.0);
        Location eye = caster.getEyeLocation();
        Vector dir = eye.getDirection().normalize();

        double safeDist = maxBlockedDistance(eye, dir, maxDist, 1.0);
        if (safeDist < 1.2) {
            caster.sendActionBar(Component.text("✦ Đường trước bị tường/rào chắn!", NamedTextColor.RED));
            return false;
        }

        Location dest = caster.getLocation().clone().add(dir.clone().multiply(safeDist));
        dest.setYaw(caster.getLocation().getYaw());
        dest.setPitch(caster.getLocation().getPitch());

        if (!isSafeStandDestination(dest) || !caster.getWorld().getWorldBorder().isInside(dest)) {
            caster.sendActionBar(Component.text("✦ Điểm đến Shadow Step không an toàn!", NamedTextColor.RED));
            return false;
        }

        World w = caster.getWorld();
        w.spawnParticle(Particle.SMOKE, caster.getLocation().add(0, 1.0, 0), 20, 0.3, 0.6, 0.3, 0.04);
        w.playSound(caster.getLocation(), Sound.ENTITY_ENDERMAN_TELEPORT, 0.85f, 1.25f);
        caster.teleport(dest);
        w.spawnParticle(Particle.PORTAL, dest.clone().add(0, 1.0, 0), 22, 0.35, 0.6, 0.35, 0.15);
        return true;
    }

    private boolean castRiftPull(Player caster) {
        double castRange = plugin.getConfig().getDouble("race-element.skills.void.cast-range", 10.0);
        double pullRadius = plugin.getConfig().getDouble("race-element.skills.void.pull-radius", 5.0);
        double baseDmg = plugin.getConfig().getDouble("race-element.skills.void.damage", 3.5);

        Location eye = caster.getEyeLocation();
        Vector dir = eye.getDirection().normalize();
        double anchorDist = maxBlockedDistance(eye, dir, Math.min(castRange, 7.5), 0.9);
        Location anchor = eye.clone().add(dir.clone().multiply(anchorDist));

        World w = caster.getWorld();
        w.spawnParticle(Particle.REVERSE_PORTAL, anchor, 38, 1.2, 0.8, 1.2, 0.08);
        w.playSound(anchor, Sound.ENTITY_ENDERMAN_STARE, 0.6f, 0.7f);

        DamageSource src = magicSource(caster);
        for (LivingEntity target : w.getNearbyLivingEntities(anchor, pullRadius)) {
            if (!canAffectEntity(caster, target)) {
                continue;
            }
            // Mandatory constraint: Rift Pull NEVER pulls Bosses, Mini-Bosses, or immune entities
            if (BossCombatListener.isBossOrMiniboss(target)) {
                continue;
            }
            boolean isPvp = target instanceof Player;
            if (isPvp) {
                continue; // Avoid disruptive forced displacement on players in initial release
            }
            if (!hasLineOfSightPoint(anchor, target.getEyeLocation())) {
                continue;
            }
            Vector pull = anchor.toVector().subtract(target.getLocation().toVector());
            double len = pull.length();
            if (len > 0.6) {
                pull.normalize().multiply(Math.min(1.05, len * 0.25)).setY(0.18);
                target.setVelocity(target.getVelocity().add(pull));
            }
            if (baseDmg > 0.0) {
                target.damage(baseDmg, src);
            }
        }
        return true;
    }

    private boolean canAffectEntity(Player caster, LivingEntity target) {
        if (target == null || target.equals(caster) || target.isDead() || target instanceof ArmorStand) {
            return false;
        }
        if (target instanceof Player other) {
            if (!caster.getWorld().getPVP() || !plugin.getConfig().getBoolean("race-element.allow-pvp-skills", true)) {
                return false;
            }
            return other.getGameMode() == GameMode.SURVIVAL || other.getGameMode() == GameMode.ADVENTURE;
        }
        return true;
    }

    private LivingEntity rayTraceLivingTarget(Player caster, double range) {
        Location eye = caster.getEyeLocation();
        Vector dir = eye.getDirection().normalize();
        double wallDist = maxBlockedDistance(eye, dir, range, 0.0);
        RayTraceResult hit = caster.getWorld().rayTraceEntities(
            eye,
            dir,
            wallDist,
            0.65,
            e -> e instanceof LivingEntity le && canAffectEntity(caster, le)
        );
        return hit != null && hit.getHitEntity() instanceof LivingEntity le ? le : null;
    }

    private static double maxBlockedDistance(Location origin, Vector dir, double maxDist, double safetyMargin) {
        RayTraceResult blockHit = origin.getWorld().rayTraceBlocks(origin, dir, maxDist, FluidCollisionMode.NEVER, true);
        if (blockHit == null) {
            return maxDist;
        }
        double hitDist = blockHit.getHitPosition().distance(origin.toVector());
        return Math.max(0.0, hitDist - safetyMargin);
    }

    private static boolean hasLineOfSight(Player caster, LivingEntity target) {
        return hasLineOfSightPoint(caster.getEyeLocation(), target.getEyeLocation());
    }

    private static boolean hasLineOfSightPoint(Location from, Location to) {
        Vector delta = to.toVector().subtract(from.toVector());
        double dist = delta.length();
        if (dist < 0.2) {
            return true;
        }
        RayTraceResult res = from.getWorld().rayTraceBlocks(from, delta.normalize(), dist, FluidCollisionMode.NEVER, true);
        return res == null;
    }

    private static boolean isSafeStandDestination(Location loc) {
        Block feet = loc.getBlock();
        Block head = loc.clone().add(0, 1, 0).getBlock();
        return feet.isPassable() && head.isPassable();
    }

    private double scaledDamage(double baseDmg, boolean isBoss, boolean isPvp) {
        double bossMult = plugin.getConfig().getDouble("race-element.boss-damage-multiplier", 0.50);
        double pvpMult = plugin.getConfig().getDouble("race-element.pvp-damage-multiplier", 0.50);
        return RaceBalanceRules.scaleSkillDamage(baseDmg, isBoss, isPvp, bossMult, pvpMult);
    }

    private double bossCcMult() {
        return plugin.getConfig().getDouble("race-element.boss-cc-multiplier", 0.50);
    }

    private double pvpCcMult() {
        return plugin.getConfig().getDouble("race-element.pvp-cc-multiplier", 0.50);
    }

    private static DamageSource magicSource(Player caster) {
        return DamageSource.builder(DamageType.MAGIC)
            .withCausingEntity(caster)
            .withDirectEntity(caster)
            .build();
    }

    private static boolean isUndead(EntityType type) {
        return switch (type) {
            case ZOMBIE, ZOMBIE_VILLAGER, HUSK, DROWNED,
                 SKELETON, STRAY, BOGGED, WITHER_SKELETON,
                 PHANTOM, ZOGLIN, ZOMBIFIED_PIGLIN,
                 SKELETON_HORSE, ZOMBIE_HORSE -> true;
            default -> false;
        };
    }
}
