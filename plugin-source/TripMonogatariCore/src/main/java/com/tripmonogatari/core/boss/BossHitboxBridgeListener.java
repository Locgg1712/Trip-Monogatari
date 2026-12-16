package com.tripmonogatari.core.boss;

import com.tripmonogatari.core.TripMonogatariPlugin;
import io.papermc.paper.event.player.PrePlayerAttackEntityEvent;
import org.bukkit.Bukkit;
import org.bukkit.GameMode;
import org.bukkit.Location;
import org.bukkit.Particle;
import org.bukkit.Sound;
import org.bukkit.attribute.Attribute;
import org.bukkit.enchantments.Enchantment;
import org.bukkit.entity.AbstractArrow;
import org.bukkit.entity.Entity;
import org.bukkit.entity.Fireball;
import org.bukkit.entity.Interaction;
import org.bukkit.entity.LargeFireball;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.entity.Projectile;
import org.bukkit.entity.SmallFireball;
import org.bukkit.entity.Snowball;
import org.bukkit.entity.Egg;
import org.bukkit.entity.Trident;
import org.bukkit.entity.WitherSkull;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityDamageByEntityEvent;
import org.bukkit.event.entity.EntityDeathEvent;
import org.bukkit.event.entity.ProjectileHitEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.potion.PotionEffectType;
import org.bukkit.projectiles.ProjectileSource;
import org.bukkit.scoreboard.Objective;
import org.bukkit.scoreboard.Score;
import org.bukkit.scoreboard.Scoreboard;

import java.util.ArrayList;
import java.util.Collection;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Minimal-Kernel Wave B Hitbox Bridge for 100% Datapack Boss Engine (`dp_boss`).
 *
 * Giant Datapack bosses (Tremorzilla, Void Worm, Luxtructosaurus, Hullbreaker, etc.) attach
 * 1–3 sized `minecraft:interaction` hitbox entities tagged `"tm.dp_hitbox"` (plus optional
 * zone tags `tm.hitbox_head`/`tm.hitbox_body`/`tm.hitbox_tail`, boss ID tag `tm.bid.<boss_id>`,
 * and scoreboard `tm.boss_uid`).
 *
 * Vanilla `Interaction` entities do not natively take melee or projectile damage, so this bridge
 * forwards melee swings (`PrePlayerAttackEntityEvent` + `EntityDamageByEntityEvent`) and projectile
 * hits (`ProjectileHitEvent`) directly into `core.damage(finalDamage, attacker)`, letting
 * `BossMechanicsListener` Phase Gates, `BossCombatListener` contribution tracking, knockback,
 * hurt flash, and death drops execute natively on the owning Boss Core.
 */
public final class BossHitboxBridgeListener implements Listener {

    public static final String HITBOX_TAG = "tm.dp_hitbox";
    public static final String BOSS_CORE_TAG = "tm.dp_boss_core";
    public static final String HITBOX_HEAD_TAG = "tm.hitbox_head";
    public static final String HITBOX_BODY_TAG = "tm.hitbox_body";
    public static final String HITBOX_TAIL_TAG = "tm.hitbox_tail";
    public static final String BOSS_ID_TAG_PREFIX = "tm.bid.";
    public static final String BOSS_UID_OBJECTIVE = "tm.boss_uid";

    public static final double UID_SEARCH_RADIUS = 28.0;
    public static final double FALLBACK_BID_SEARCH_RADIUS = 16.0;
    public static final long ATTACK_ICD_MS = 250L;

    public static final double VOID_WORM_HEAD_MULTIPLIER = 1.25;
    public static final double VOID_WORM_BODY_TAIL_MULTIPLIER = 0.75;
    public static final double DEFAULT_ZONE_MULTIPLIER = 1.0;

    public static final float CRIT_MIN_COOLDOWN = 0.9f;
    public static final double CRIT_MULTIPLIER = 1.5;

    private static final int ICD_PRUNE_THRESHOLD = 512;

    public record CoreCandidate<T>(
        T core,
        Integer bossUid,
        Collection<String> tags,
        double distanceSquared
    ) {}

    private record AttackKey(UUID playerId, UUID bossCoreId) {}

    @SuppressWarnings("unused")
    private final TripMonogatariPlugin plugin;
    private final Map<AttackKey, Long> lastAttackMs = new ConcurrentHashMap<>();

    public BossHitboxBridgeListener(TripMonogatariPlugin plugin) {
        this.plugin = plugin;
    }

    /**
     * Primary melee entry point for Paper 26.3: `PrePlayerAttackEntityEvent` fires even when
     * `willAttack()` is false (which Paper sets for non-attackable entities like `Interaction`,
     * marking `isCancelled() == true` by default — hence `ignoreCancelled = false`).
     */
    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = false)
    public void onPrePlayerAttackHitbox(PrePlayerAttackEntityEvent event) {
        if (!(event.getAttacked() instanceof Interaction hitbox)) {
            return;
        }
        if (!hitbox.getScoreboardTags().contains(HITBOX_TAG)) {
            return;
        }
        // Respect protection plugins cancelling an otherwise attackable target.
        if (event.willAttack() && event.isCancelled()) {
            return;
        }
        Player player = event.getPlayer();
        if (player.isDead() || player.getGameMode() == GameMode.SPECTATOR) {
            return;
        }

        LivingEntity core = resolveOwningBossCore(hitbox);
        if (core == null) {
            return;
        }

        forwardPlayerMeleeHit(player, hitbox, core);
        if (event.willAttack()) {
            event.setCancelled(true);
        }
    }

    /**
     * Fallback melee entry point (e.g. if another plugin or synthetic attack fires
     * `EntityDamageByEntityEvent` directly on a `tm.dp_hitbox` Interaction).
     * Shared 250ms per-player-per-boss ICD prevents double-hit spam.
     */
    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onEntityDamageHitbox(EntityDamageByEntityEvent event) {
        if (!(event.getEntity() instanceof Interaction hitbox)) {
            return;
        }
        if (!hitbox.getScoreboardTags().contains(HITBOX_TAG)) {
            return;
        }

        LivingEntity core = resolveOwningBossCore(hitbox);
        if (core == null) {
            return;
        }

        Entity damager = event.getDamager();
        if (damager instanceof Player player) {
            if (!player.isDead() && player.getGameMode() != GameMode.SPECTATOR) {
                forwardPlayerMeleeHit(player, hitbox, core);
            }
            event.setCancelled(true);
            return;
        }

        if (!(damager instanceof Projectile) && !damager.getUniqueId().equals(core.getUniqueId())) {
            double zoneMult = computeZoneMultiplier(hitbox.getScoreboardTags());
            double dmg = Math.max(0.0, event.getDamage()) * zoneMult;
            if (dmg > 0.0) {
                core.damage(dmg, damager);
                triggerHitFeedback(core, hitbox.getLocation(), false, true);
            }
            event.setCancelled(true);
        }
    }

    /**
     * Projectile hit forwarding (Arrow, SpectralArrow, Trident, Fireball, etc.) into the owning Boss Core.
     */
    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onProjectileHitHitbox(ProjectileHitEvent event) {
        if (!(event.getHitEntity() instanceof Interaction hitbox)) {
            return;
        }
        if (!hitbox.getScoreboardTags().contains(HITBOX_TAG)) {
            return;
        }

        LivingEntity core = resolveOwningBossCore(hitbox);
        if (core == null) {
            return;
        }

        Projectile projectile = event.getEntity();
        ProjectileSource shooter = projectile.getShooter();
        if (shooter instanceof Entity shooterEntity && shooterEntity.getUniqueId().equals(core.getUniqueId())) {
            return; // Never let a boss self-damage on its own hitbox
        }

        double zoneMult = computeZoneMultiplier(hitbox.getScoreboardTags());
        double finalDamage;
        if (projectile instanceof Trident trident) {
            double base = trident.getDamage() > 0.0 ? trident.getDamage() : 8.0;
            finalDamage = computeTridentDamage(base, zoneMult);
        } else if (projectile instanceof AbstractArrow arrow) {
            double base = arrow.getDamage() > 0.0 ? arrow.getDamage() : 2.0;
            double speed = arrow.getVelocity().length();
            finalDamage = computeArrowDamage(base, speed, arrow.isCritical(), zoneMult);
        } else {
            finalDamage = computeGenericProjectileDamage(projectile, zoneMult);
        }

        if (finalDamage > 0.0) {
            if (shooter instanceof Entity shooterEntity) {
                core.damage(finalDamage, shooterEntity);
            } else {
                core.damage(finalDamage);
            }
            triggerHitFeedback(core, hitbox.getLocation(), false, true);
        }

        if (shooter instanceof Player shooterPlayer && shooterPlayer.isOnline()) {
            shooterPlayer.playSound(shooterPlayer.getLocation(), Sound.ENTITY_ARROW_HIT_PLAYER, 0.8f, 1.0f);
        }

        event.setCancelled(true);
        if (projectile instanceof Trident trident && trident.getLoyaltyLevel() > 0) {
            trident.setHasDealtDamage(true);
        } else {
            projectile.remove();
        }
    }

    @EventHandler(priority = EventPriority.MONITOR)
    public void onBossCoreDeath(EntityDeathEvent event) {
        UUID deadId = event.getEntity().getUniqueId();
        lastAttackMs.keySet().removeIf(k -> k.bossCoreId().equals(deadId));
    }

    private void forwardPlayerMeleeHit(Player player, Interaction hitbox, LivingEntity core) {
        long now = System.currentTimeMillis();
        if (!tryAcquireAttackIcd(player.getUniqueId(), core.getUniqueId(), now)) {
            return;
        }

        var attackAttr = player.getAttribute(Attribute.ATTACK_DAMAGE);
        double baseAttack = attackAttr != null ? attackAttr.getValue() : 1.0;
        float cooldown = player.getAttackCooldown();
        boolean fallingCrit = isFallingCritEligible(player);
        boolean appliedCrit = fallingCrit && cooldown >= CRIT_MIN_COOLDOWN;
        double zoneMult = computeZoneMultiplier(hitbox.getScoreboardTags());

        double finalDamage = computeMeleeDamage(baseAttack, cooldown, fallingCrit, zoneMult);

        // Include vanilla Sharpness enchantment bonus scaled by attack cooldown & zone multiplier
        ItemStack mainHand = player.getInventory().getItemInMainHand();
        if (mainHand != null && !mainHand.getType().isAir()) {
            int sharpness = mainHand.getEnchantmentLevel(Enchantment.SHARPNESS);
            if (sharpness > 0) {
                finalDamage += (0.5 * sharpness + 0.5) * cooldownScale(cooldown) * zoneMult;
            }
        }

        player.resetCooldown();
        if (finalDamage <= 0.0) {
            return;
        }

        core.damage(finalDamage, player);
        triggerHitFeedback(core, hitbox.getLocation(), appliedCrit, cooldown >= CRIT_MIN_COOLDOWN);
    }

    private void triggerHitFeedback(LivingEntity core, Location hitboxLoc, boolean crit, boolean strongSwing) {
        if (!core.isValid() || core.isDead()) {
            return;
        }
        core.playHurtAnimation(0.0f);
        Sound hurtSound = core.getHurtSound();
        if (hurtSound != null) {
            core.getWorld().playSound(hitboxLoc, hurtSound, 1.0f, 1.0f);
        }
        if (crit) {
            hitboxLoc.getWorld().playSound(hitboxLoc, Sound.ENTITY_PLAYER_ATTACK_CRIT, 1.0f, 1.0f);
            hitboxLoc.getWorld().spawnParticle(Particle.CRIT, hitboxLoc.clone().add(0, 0.8, 0), 12, 0.45, 0.45, 0.45, 0.15);
        } else if (strongSwing) {
            hitboxLoc.getWorld().playSound(hitboxLoc, Sound.ENTITY_PLAYER_ATTACK_STRONG, 0.9f, 1.0f);
        } else {
            hitboxLoc.getWorld().playSound(hitboxLoc, Sound.ENTITY_PLAYER_ATTACK_WEAK, 0.8f, 1.0f);
        }
    }

    private LivingEntity resolveOwningBossCore(Interaction hitbox) {
        Scoreboard sb = Bukkit.getScoreboardManager().getMainScoreboard();
        Objective uidObj = sb.getObjective(BOSS_UID_OBJECTIVE);

        Integer hitboxUid = readBossUid(uidObj, hitbox);
        String hitboxBossId = extractBossId(hitbox.getScoreboardTags()).orElse(null);

        Location origin = hitbox.getLocation();
        List<CoreCandidate<LivingEntity>> candidates = new ArrayList<>();
        for (Entity nearby : hitbox.getNearbyEntities(UID_SEARCH_RADIUS, UID_SEARCH_RADIUS, UID_SEARCH_RADIUS)) {
            if (!(nearby instanceof LivingEntity living) || !living.isValid() || living.isDead()) {
                continue;
            }
            Collection<String> tags = living.getScoreboardTags();
            if (!tags.contains(BOSS_CORE_TAG)) {
                continue;
            }
            double distSq = living.getLocation().distanceSquared(origin);
            Integer coreUid = readBossUid(uidObj, living);
            candidates.add(new CoreCandidate<>(living, coreUid, tags, distSq));
        }

        return resolveOwningCore(hitboxUid, hitboxBossId, candidates).orElse(null);
    }

    private static Integer readBossUid(Objective uidObj, Entity entity) {
        if (uidObj == null || entity == null) {
            return null;
        }
        try {
            Score score = uidObj.getScoreFor(entity);
            return score.isScoreSet() ? score.getScore() : null;
        } catch (IllegalArgumentException | IllegalStateException ignored) {
            return null;
        }
    }

    private static boolean isFallingCritEligible(Player player) {
        return !player.isOnGround()
            && player.getFallDistance() > 0.0f
            && !player.isClimbing()
            && !player.isInWater()
            && !player.isInsideVehicle()
            && !player.isSprinting()
            && !player.hasPotionEffect(PotionEffectType.BLINDNESS);
    }

    private static double computeGenericProjectileDamage(Projectile projectile, double zoneMultiplier) {
        double base;
        if (projectile instanceof WitherSkull) {
            base = 8.0;
        } else if (projectile instanceof LargeFireball) {
            base = 6.0;
        } else if (projectile instanceof SmallFireball || projectile instanceof Fireball) {
            base = 5.0;
        } else if (projectile instanceof Snowball || projectile instanceof Egg) {
            base = 0.0;
        } else {
            base = 4.0;
        }
        return base * Math.max(0.0, zoneMultiplier);
    }

    // =========================================================================
    // PURE / UNIT-TESTABLE RESOLUTION, ZONE, DAMAGE & ICD HELPERS
    // =========================================================================

    /**
     * Enforces per-player-per-boss 250ms attack ICD to prevent double-hit spam.
     */
    public boolean tryAcquireAttackIcd(UUID playerId, UUID bossCoreId, long nowMs) {
        if (playerId == null || bossCoreId == null) {
            return false;
        }
        if (lastAttackMs.size() > ICD_PRUNE_THRESHOLD) {
            long staleCutoff = nowMs - (ATTACK_ICD_MS * 4L);
            lastAttackMs.entrySet().removeIf(e -> e.getValue() < staleCutoff);
        }
        AttackKey key = new AttackKey(playerId, bossCoreId);
        Long prev = lastAttackMs.get(key);
        if (prev != null && (nowMs - prev) < ATTACK_ICD_MS) {
            return false;
        }
        lastAttackMs.put(key, nowMs);
        return true;
    }

    /**
     * Extracts the boss ID from a `tm.bid.<boss_id>` scoreboard tag (lowercased).
     */
    public static Optional<String> extractBossId(Collection<String> tags) {
        if (tags == null || tags.isEmpty()) {
            return Optional.empty();
        }
        for (String tag : tags) {
            if (tag != null && tag.startsWith(BOSS_ID_TAG_PREFIX)) {
                String id = tag.substring(BOSS_ID_TAG_PREFIX.length()).trim().toLowerCase(Locale.ROOT);
                if (!id.isEmpty()) {
                    return Optional.of(id);
                }
            }
        }
        return Optional.empty();
    }

    /**
     * Resolves the owning Boss Core from candidate cores:
     *  1. Primary: nearest `tm.dp_boss_core` within 28 blocks with matching `tm.boss_uid` score.
     *  2. Fallback: nearest `tm.dp_boss_core` within 16 blocks with matching `tm.bid.<boss_id>` tag.
     */
    public static <T> Optional<T> resolveOwningCore(
        Integer hitboxUid,
        String hitboxBossId,
        Collection<CoreCandidate<T>> candidates
    ) {
        if (candidates == null || candidates.isEmpty()) {
            return Optional.empty();
        }

        double maxUidDistSq = UID_SEARCH_RADIUS * UID_SEARCH_RADIUS;
        if (hitboxUid != null) {
            T bestUidCore = null;
            double bestDistSq = Double.POSITIVE_INFINITY;
            for (CoreCandidate<T> cand : candidates) {
                if (cand == null || cand.core() == null || cand.tags() == null) continue;
                if (!cand.tags().contains(BOSS_CORE_TAG)) continue;
                if (cand.distanceSquared() > maxUidDistSq) continue;
                if (hitboxUid.equals(cand.bossUid()) && cand.distanceSquared() < bestDistSq) {
                    bestDistSq = cand.distanceSquared();
                    bestUidCore = cand.core();
                }
            }
            if (bestUidCore != null) {
                return Optional.of(bestUidCore);
            }
        }

        String normBid = hitboxBossId != null ? hitboxBossId.trim().toLowerCase(Locale.ROOT) : "";
        if (!normBid.isEmpty()) {
            double maxFallbackDistSq = FALLBACK_BID_SEARCH_RADIUS * FALLBACK_BID_SEARCH_RADIUS;
            T bestBidCore = null;
            double bestDistSq = Double.POSITIVE_INFINITY;
            for (CoreCandidate<T> cand : candidates) {
                if (cand == null || cand.core() == null || cand.tags() == null) continue;
                if (!cand.tags().contains(BOSS_CORE_TAG)) continue;
                if (cand.distanceSquared() > maxFallbackDistSq) continue;
                Optional<String> candBid = extractBossId(cand.tags());
                if (candBid.isPresent() && normBid.equals(candBid.get()) && cand.distanceSquared() < bestDistSq) {
                    bestDistSq = cand.distanceSquared();
                    bestBidCore = cand.core();
                }
            }
            if (bestBidCore != null) {
                return Optional.of(bestBidCore);
            }
        }

        return Optional.empty();
    }

    /**
     * Zone damage multiplier for multi-part hitboxes:
     * - Void Worm (`tm.bid.void_worm`): `tm.hitbox_head` -> 1.25x, `tm.hitbox_body`/`tm.hitbox_tail` -> 0.75x.
     * - All other bosses -> 1.0x.
     */
    public static double computeZoneMultiplier(Collection<String> hitboxTags) {
        if (hitboxTags == null || hitboxTags.isEmpty()) {
            return DEFAULT_ZONE_MULTIPLIER;
        }
        Optional<String> bossId = extractBossId(hitboxTags);
        if (bossId.isPresent() && "void_worm".equals(bossId.get())) {
            if (hitboxTags.contains(HITBOX_HEAD_TAG)) {
                return VOID_WORM_HEAD_MULTIPLIER;
            }
            if (hitboxTags.contains(HITBOX_BODY_TAG) || hitboxTags.contains(HITBOX_TAIL_TAG)) {
                return VOID_WORM_BODY_TAIL_MULTIPLIER;
            }
        }
        return DEFAULT_ZONE_MULTIPLIER;
    }

    /**
     * Vanilla 1.9+ attack cooldown multiplier: `0.2 + cd^2 * 0.8` with `cd` clamped to [0, 1].
     */
    public static double cooldownScale(float attackCooldown) {
        double cd = Math.max(0.0, Math.min(1.0, attackCooldown));
        return 0.2 + (cd * cd * 0.8);
    }

    /**
     * Computes melee damage respecting weapon base damage, attack cooldown scaling,
     * falling critical hit (1.5x when falling & cooldown >= 0.9), and hitbox zone multiplier.
     */
    public static double computeMeleeDamage(
        double baseAttackDamage,
        float attackCooldown,
        boolean fallingCritEligible,
        double zoneMultiplier
    ) {
        double safeBase = Math.max(0.0, baseAttackDamage);
        double safeZone = Math.max(0.0, zoneMultiplier);
        double cd = Math.max(0.0, Math.min(1.0, attackCooldown));
        double scale = 0.2 + (cd * cd * 0.8);
        double critMult = (fallingCritEligible && cd >= CRIT_MIN_COOLDOWN) ? CRIT_MULTIPLIER : 1.0;
        return safeBase * scale * critMult * safeZone;
    }

    /**
     * Computes arrow/spectral-arrow damage scaling with projectile velocity, crit bonus, and zone multiplier.
     */
    public static double computeArrowDamage(
        double baseDamage,
        double velocitySpeed,
        boolean critical,
        double zoneMultiplier
    ) {
        double safeBase = Math.max(0.0, baseDamage);
        double safeSpeed = Math.max(0.1, velocitySpeed);
        double safeZone = Math.max(0.0, zoneMultiplier);
        double scaled = Math.ceil(safeBase * safeSpeed);
        if (critical) {
            scaled *= 1.25;
        }
        return scaled * safeZone;
    }

    /**
     * Computes thrown trident damage (flat base damage * zone multiplier, matching vanilla trident behavior).
     */
    public static double computeTridentDamage(double baseDamage, double zoneMultiplier) {
        return Math.max(0.0, baseDamage) * Math.max(0.0, zoneMultiplier);
    }
}
