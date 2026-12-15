package com.tripmonogatari.core.character;

import com.destroystokyo.paper.event.player.PlayerArmorChangeEvent;
import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.boss.BossCombatListener;
import io.papermc.paper.advancement.AdvancementDisplay;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.NamespacedKey;
import org.bukkit.attribute.Attribute;
import org.bukkit.attribute.AttributeModifier;
import org.bukkit.enchantments.Enchantment;
import org.bukkit.entity.Entity;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.entity.Projectile;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityCombustEvent;
import org.bukkit.event.entity.EntityDamageByEntityEvent;
import org.bukkit.event.entity.EntityDamageEvent;
import org.bukkit.event.entity.EntityDamageEvent.DamageCause;
import org.bukkit.event.entity.EntityPotionEffectEvent;
import org.bukkit.event.player.PlayerAdvancementDoneEvent;
import org.bukkit.event.player.PlayerJoinEvent;
import org.bukkit.event.player.PlayerQuitEvent;
import org.bukkit.event.player.PlayerRespawnEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.potion.PotionEffect;
import org.bukkit.potion.PotionEffectType;

import java.util.HashSet;
import java.util.Set;
import java.util.UUID;

/**
 * Event-driven Race passive & utility lifecycle manager (Race & Element System V0.2).
 * Applies attribute modifiers with dedicated NamespacedKeys, cleans up old modifiers on change,
 * enforces non-stacking rules, and avoids per-tick polling.
 */
public final class RaceManager implements Listener {

    private static final String KEY_STEP = "race_step_height";
    private static final String KEY_MINING = "race_mining_speed";
    private static final String KEY_SWIM = "race_swim_speed";
    private static final String KEY_BEAST_SPEED = "race_beastkin_unarmored_speed";

    private static final int DEFAULT_MAX_AIR_TICKS = 300;
    private static final int MERFOLK_MAX_AIR_TICKS = 345; // +15% underwater air

    private final TripMonogatariPlugin plugin;
    private final ProfileStorage storage;
    private final CooldownManager cooldowns;
    private final Set<UUID> rewritingPotion = new HashSet<>();

    public RaceManager(TripMonogatariPlugin plugin, ProfileStorage storage, CooldownManager cooldowns) {
        this.plugin = plugin;
        this.storage = storage;
        this.cooldowns = cooldowns;
    }

    public void selectRace(Player player, RaceType newRace, String actor) {
        if (player == null || newRace == null) {
            return;
        }
        PlayerProfile profile = storage.getOrCreateCached(player.getUniqueId());
        RaceType oldRace = profile.getRace();

        removeRaceAttributes(player);
        profile.setRace(newRace, System.currentTimeMillis());
        applyRaceAttributes(player, newRace);

        storage.saveAsync(profile);
        storage.logAuditAsync(
            player.getUniqueId(),
            actor,
            "SELECT_RACE",
            oldRace != null ? oldRace.id : "NONE",
            newRace.id
        );
    }

    public boolean isDemonHeatResistant(Player player) {
        if (player == null) {
            return false;
        }
        PlayerProfile p = storage.getCached(player.getUniqueId());
        return p != null && p.getRace() == RaceType.DEMON;
    }

    public void removeRaceAttributes(Player player) {
        removeModifier(player, Attribute.STEP_HEIGHT, KEY_STEP);
        removeModifier(player, Attribute.BLOCK_BREAK_SPEED, KEY_MINING);
        removeModifier(player, Attribute.WATER_MOVEMENT_EFFICIENCY, KEY_SWIM);
        removeModifier(player, Attribute.MOVEMENT_SPEED, KEY_BEAST_SPEED);
        player.setMaximumAir(DEFAULT_MAX_AIR_TICKS);
    }

    public void applyRaceAttributes(Player player, RaceType race) {
        removeRaceAttributes(player);
        if (race == null) {
            return;
        }
        switch (race) {
            case ELF -> setModifier(
                player,
                Attribute.STEP_HEIGHT,
                KEY_STEP,
                0.5,
                AttributeModifier.Operation.ADD_NUMBER
            );
            case DWARF -> setModifier(
                player,
                Attribute.BLOCK_BREAK_SPEED,
                KEY_MINING,
                0.10,
                AttributeModifier.Operation.ADD_SCALAR
            );
            case MERFOLK -> {
                setModifier(
                    player,
                    Attribute.WATER_MOVEMENT_EFFICIENCY,
                    KEY_SWIM,
                    0.20,
                    AttributeModifier.Operation.ADD_NUMBER
                );
                player.setMaximumAir(MERFOLK_MAX_AIR_TICKS);
            }
            case BEASTKIN -> updateBeastkinUnarmoredSpeed(player, true);
            default -> {
                // Human, Demon, Celestial, Dragonkin passives are event-driven.
            }
        }
    }

    public void updateBeastkinUnarmoredSpeed(Player player, boolean isBeastkin) {
        if (!isBeastkin || !isUnarmoredVanilla(player)) {
            removeModifier(player, Attribute.MOVEMENT_SPEED, KEY_BEAST_SPEED);
            return;
        }
        setModifier(
            player,
            Attribute.MOVEMENT_SPEED,
            KEY_BEAST_SPEED,
            0.10,
            AttributeModifier.Operation.ADD_SCALAR
        );
    }

    /**
     * Unambiguous unarmored rule: all 4 vanilla armor equipment slots are empty.
     * Cosmetic/Curios GUI slots stored in SQLite do not count as vanilla armor.
     */
    public static boolean isUnarmoredVanilla(Player player) {
        for (ItemStack armor : player.getInventory().getArmorContents()) {
            if (armor != null && !armor.getType().isAir()) {
                return false;
            }
        }
        return true;
    }

    @EventHandler
    public void onJoin(PlayerJoinEvent event) {
        Player player = event.getPlayer();
        UUID uuid = player.getUniqueId();
        storage.loadOrCreateAsync(uuid).thenAccept(profile ->
            Bukkit.getScheduler().runTask(plugin, () -> {
                if (player.isOnline()) {
                    applyRaceAttributes(player, profile.getRace());
                }
            })
        );
    }

    @EventHandler
    public void onRespawn(PlayerRespawnEvent event) {
        Player player = event.getPlayer();
        PlayerProfile profile = storage.getCached(player.getUniqueId());
        if (profile != null) {
            Bukkit.getScheduler().runTaskLater(plugin, () -> {
                if (player.isOnline()) {
                    applyRaceAttributes(player, profile.getRace());
                }
            }, 2L);
        }
    }

    @EventHandler
    public void onQuit(PlayerQuitEvent event) {
        UUID uuid = event.getPlayer().getUniqueId();
        cooldowns.clearRateLimit(uuid);
        storage.evictAndSaveAsync(uuid);
    }

    @EventHandler
    public void onArmorChange(PlayerArmorChangeEvent event) {
        Player player = event.getPlayer();
        PlayerProfile profile = storage.getCached(player.getUniqueId());
        if (profile != null && profile.getRace() == RaceType.BEASTKIN) {
            // Schedule 1 tick later so getArmorContents() already reflects the updated armor state
            Bukkit.getScheduler().runTask(plugin, () -> {
                if (player.isOnline()) {
                    PlayerProfile latest = storage.getCached(player.getUniqueId());
                    updateBeastkinUnarmoredSpeed(player, latest != null && latest.getRace() == RaceType.BEASTKIN);
                }
            });
        }
    }

    /**
     * Handles Race environmental damage reductions with global strongest-only non-stacking rule:
     * - Elf: -20% fall damage
     * - Dwarf: -15% explosion damage
     * - Dragonkin: -15% fire damage / -10% lava damage
     */
    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onEnvironmentalDamage(EntityDamageEvent event) {
        if (!(event.getEntity() instanceof Player player)) {
            return;
        }
        PlayerProfile profile = storage.getCached(player.getUniqueId());
        if (profile == null || profile.getRace() == null) {
            return;
        }
        RaceType race = profile.getRace();
        DamageCause cause = event.getCause();

        double reduction = 0.0;
        if (race == RaceType.ELF && cause == DamageCause.FALL) {
            double armorRed = Math.min(0.48, getArmorEnchantLevel(player, Enchantment.FEATHER_FALLING) * 0.12);
            reduction = RaceBalanceRules.strongestOnlyReduction(0.20, armorRed);
            if (armorRed >= 0.20) {
                return; // Armor already grants stronger reduction; do not double-stack
            }
            reduction = 0.20 * (1.0 - armorRed); // Only reduce proportionally if armor has less
            // Enforce strict non-stacking: cap net effective reduction at strongest single source
            double raw = event.getDamage();
            event.setDamage(RaceBalanceRules.applyDamageReduction(raw, 0.20));
            return;
        }
        if (race == RaceType.DWARF && (cause == DamageCause.BLOCK_EXPLOSION || cause == DamageCause.ENTITY_EXPLOSION)) {
            int blastLvl = getArmorEnchantLevel(player, Enchantment.BLAST_PROTECTION);
            if (blastLvl * 0.08 >= 0.15) {
                return;
            }
            event.setDamage(RaceBalanceRules.applyDamageReduction(event.getDamage(), 0.15));
            return;
        }
        if (race == RaceType.DRAGONKIN) {
            int fireProt = getArmorEnchantLevel(player, Enchantment.FIRE_PROTECTION);
            if (cause == DamageCause.FIRE || cause == DamageCause.FIRE_TICK || cause == DamageCause.HOT_FLOOR) {
                if (fireProt * 0.08 >= 0.15 || player.hasPotionEffect(PotionEffectType.FIRE_RESISTANCE)) {
                    return;
                }
                event.setDamage(RaceBalanceRules.applyDamageReduction(event.getDamage(), 0.15));
            } else if (cause == DamageCause.LAVA) {
                if (fireProt * 0.08 >= 0.10 || player.hasPotionEffect(PotionEffectType.FIRE_RESISTANCE)) {
                    return;
                }
                event.setDamage(RaceBalanceRules.applyDamageReduction(event.getDamage(), 0.10));
            }
        }
    }

    /**
     * Demon Race passive: -25% Burning duration (no full fire/lava immunity).
     */
    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onPlayerCombust(EntityCombustEvent event) {
        if (!(event.getEntity() instanceof Player player)) {
            return;
        }
        PlayerProfile profile = storage.getCached(player.getUniqueId());
        if (profile != null && profile.getRace() == RaceType.DEMON && event.getDuration() > 0.0f) {
            float newSeconds = Math.min(event.getDuration(), Math.max(0.25f, event.getDuration() * 0.75f));
            event.setDuration(newSeconds);
        }
    }

    /**
     * Celestial Race passives: -15% Wither duration & -20% Curse durations (Darkness/Blindness/Poison).
     */
    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onPotionEffect(EntityPotionEffectEvent event) {
        if (!(event.getEntity() instanceof Player player)) {
            return;
        }
        UUID uuid = player.getUniqueId();
        if (rewritingPotion.contains(uuid)) {
            return;
        }
        if (event.getAction() != EntityPotionEffectEvent.Action.ADDED
            && event.getAction() != EntityPotionEffectEvent.Action.CHANGED) {
            return;
        }
        PotionEffect next = event.getNewEffect();
        if (next == null || next.getDuration() <= 0 || next.isInfinite()) {
            return;
        }
        PlayerProfile profile = storage.getCached(uuid);
        if (profile == null || profile.getRace() != RaceType.CELESTIAL) {
            return;
        }

        PotionEffectType type = next.getType();
        double reduction = 0.0;
        if (type == PotionEffectType.WITHER) {
            reduction = 0.15;
        } else if (type == PotionEffectType.DARKNESS || type == PotionEffectType.BLINDNESS || type == PotionEffectType.POISON) {
            reduction = 0.20;
        }
        if (reduction <= 0.0) {
            return;
        }

        int shortenedTicks = RaceBalanceRules.reduceDurationTicks(next.getDuration(), reduction);
        if (shortenedTicks >= next.getDuration()) {
            return;
        }
        PotionEffect shortened = new PotionEffect(
            type,
            shortenedTicks,
            next.getAmplifier(),
            next.isAmbient(),
            next.hasParticles(),
            next.hasIcon()
        );
        event.setCancelled(true);
        rewritingPotion.add(uuid);
        try {
            player.addPotionEffect(shortened);
        } finally {
            rewritingPotion.remove(uuid);
        }
    }

    /**
     * Beastkin Race passive: +12% opening damage ONLY against ordinary mobs above 80% max HP.
     * Bosses, Mini-Bosses, and PvP players never trigger this bonus.
     */
    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onBeastkinAttack(EntityDamageByEntityEvent event) {
        Player attacker = resolvePlayerAttacker(event.getDamager());
        if (attacker == null || !(event.getEntity() instanceof LivingEntity target)) {
            return;
        }
        if (target instanceof Player || BossCombatListener.isBossOrMiniboss(target)) {
            return;
        }
        PlayerProfile profile = storage.getCached(attacker.getUniqueId());
        if (profile == null || profile.getRace() != RaceType.BEASTKIN) {
            return;
        }
        var maxAttr = target.getAttribute(Attribute.MAX_HEALTH);
        if (maxAttr == null) {
            return;
        }
        double bonus = plugin.getConfig().getDouble("race-element.beastkin-opening-damage-bonus", 0.12);
        double threshold = plugin.getConfig().getDouble("race-element.beastkin-opening-hp-threshold", 0.80);
        double mult = RaceBalanceRules.beastkinOpeningMultiplier(
            RaceType.BEASTKIN,
            true,
            target.getHealth(),
            maxAttr.getValue(),
            bonus,
            threshold
        );
        if (mult > 1.0) {
            event.setDamage(event.getDamage() * mult);
        }
    }

    /**
     * Human Race utility: +15% EXP strictly on Trip Monogatari quest/advancement milestones.
     */
    @EventHandler
    public void onTripQuestAdvancement(PlayerAdvancementDoneEvent event) {
        NamespacedKey key = event.getAdvancement().getKey();
        if (!"trip_monogatari".equals(key.getNamespace())) {
            return;
        }
        if (key.getKey().endsWith("/root") || key.getKey().startsWith("event/")) {
            return;
        }
        Player player = event.getPlayer();
        PlayerProfile profile = storage.getCached(player.getUniqueId());
        if (profile == null || profile.getRace() != RaceType.HUMAN) {
            return;
        }
        AdvancementDisplay display = event.getAdvancement().getDisplay();
        int baselineXp = 150;
        if (display != null) {
            baselineXp = switch (display.frame()) {
                case TASK -> 160;
                case GOAL -> 340;
                case CHALLENGE -> 800;
            };
        }
        double bonusRatio = plugin.getConfig().getDouble("race-element.human-quest-exp-bonus", 0.15);
        int bonusXp = RaceBalanceRules.computeHumanQuestExpBonus(baselineXp, RaceType.HUMAN, bonusRatio);
        if (bonusXp > 0) {
            player.giveExp(bonusXp);
            player.sendMessage(
                Component.text("✦ [Nhân Tộc] ", NamedTextColor.YELLOW)
                    .append(Component.text("Linh hoạt thích nghi: +" + bonusXp + " EXP nhiệm vụ Trip!", NamedTextColor.GRAY))
            );
        }
    }

    private void setModifier(
        Player player,
        Attribute attr,
        String keyName,
        double amount,
        AttributeModifier.Operation op
    ) {
        var inst = player.getAttribute(attr);
        if (inst == null) {
            return;
        }
        NamespacedKey key = new NamespacedKey(plugin, keyName);
        inst.removeModifier(key);
        if (Math.abs(amount) > 1e-4) {
            inst.addModifier(new AttributeModifier(key, amount, op));
        }
    }

    private void removeModifier(Player player, Attribute attr, String keyName) {
        var inst = player.getAttribute(attr);
        if (inst != null) {
            inst.removeModifier(new NamespacedKey(plugin, keyName));
        }
    }

    private static int getArmorEnchantLevel(Player player, Enchantment enchantment) {
        int total = 0;
        for (ItemStack item : player.getInventory().getArmorContents()) {
            if (item != null && !item.getType().isAir()) {
                total += item.getEnchantmentLevel(enchantment);
            }
        }
        return total;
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
