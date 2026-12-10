package com.tripmonogatari.core.curios;

import com.tripmonogatari.core.TripMonogatariPlugin;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.Particle;
import org.bukkit.Sound;
import org.bukkit.damage.DamageSource;
import org.bukkit.damage.DamageType;
import org.bukkit.entity.ArmorStand;
import org.bukkit.entity.Entity;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.entity.Projectile;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityDamageByEntityEvent;
import org.bukkit.event.entity.EntityDamageEvent.DamageCause;
import org.bukkit.event.entity.PlayerDeathEvent;
import org.bukkit.event.player.PlayerChangedWorldEvent;
import org.bukkit.event.player.PlayerQuitEvent;
import org.bukkit.util.Vector;

import java.util.Comparator;
import java.util.EnumSet;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Combat listener for Bao Tay Thiết Kỵ (`ironclad_counter_gauntlets`, Curios slot HANDS).
 * Charges 1 stack of Chấn Lực on valid enemy hits (max 3, 10s decay, 1.5s per-attacker ICD)
 * and unleashes Phản Chấn Thiết Kỵ on the next melee strike (10s CD, anti-recursion guarded).
 */
public final class IroncladCounterListener implements Listener {

    private static final String GAUNTLET_KEY = "ironclad_counter_gauntlets";

    private static final EnumSet<DamageCause> IGNORED_CAUSES = EnumSet.of(
        DamageCause.FIRE,
        DamageCause.FIRE_TICK,
        DamageCause.LAVA,
        DamageCause.HOT_FLOOR,
        DamageCause.POISON,
        DamageCause.WITHER,
        DamageCause.FALL,
        DamageCause.DROWNING,
        DamageCause.SUFFOCATION,
        DamageCause.CRAMMING,
        DamageCause.STARVATION,
        DamageCause.VOID,
        DamageCause.FREEZE,
        DamageCause.THORNS,
        DamageCause.CUSTOM
    );

    private final TripMonogatariPlugin plugin;
    private final CuriosGuiManager curios;
    private final Map<UUID, IroncladCounterState> states = new ConcurrentHashMap<>();
    private final Set<UUID> discharging = new HashSet<>();

    public IroncladCounterListener(TripMonogatariPlugin plugin, CuriosGuiManager curios) {
        this.plugin = plugin;
        this.curios = curios;
    }

    public void handleCuriosChanged(Player player) {
        if (!curios.hasEquippedCurio(player, CuriosGuiManager.CurioSlot.HANDS, GAUNTLET_KEY)) {
            IroncladCounterState st = states.get(player.getUniqueId());
            if (st != null) {
                st.onUnequip();
            }
        }
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onPlayerDamaged(EntityDamageByEntityEvent event) {
        if (!(event.getEntity() instanceof Player victim) || event.getFinalDamage() <= 0.0) {
            return;
        }
        if (IGNORED_CAUSES.contains(event.getCause())) {
            return;
        }
        if (!curios.hasEquippedCurio(victim, CuriosGuiManager.CurioSlot.HANDS, GAUNTLET_KEY)) {
            return;
        }
        LivingEntity attacker = resolveEnemyAttacker(event.getDamager());
        if (attacker == null) {
            return;
        }

        IroncladCounterState state = states.computeIfAbsent(victim.getUniqueId(), k -> new IroncladCounterState());
        int gained = state.onValidDamageTaken(attacker.getUniqueId(), System.currentTimeMillis());
        if (gained > 0) {
            Location loc = victim.getLocation().add(0, 1.0, 0);
            victim.getWorld().spawnParticle(Particle.ELECTRIC_SPARK, loc, 4 + gained * 3, 0.35, 0.35, 0.35, 0.04);
            float pitch = gained >= IroncladCounterState.MAX_STACKS ? 1.55f : (0.95f + gained * 0.2f);
            victim.playSound(loc, Sound.BLOCK_ANVIL_LAND, 0.25f, pitch);
            if (gained == IroncladCounterState.MAX_STACKS) {
                victim.sendActionBar(Component.text("⚡ Thiết Kỵ Tích Chấn [3/3] — Sẵn sàng Phản Công!", NamedTextColor.AQUA));
            } else {
                victim.sendActionBar(Component.text("◈ Thiết Kỵ Chấn Lực [" + gained + "/3]", NamedTextColor.BLUE));
            }
        }
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onPlayerMeleeAttack(EntityDamageByEntityEvent event) {
        if (!(event.getDamager() instanceof Player attacker)) {
            return;
        }
        DamageCause cause = event.getCause();
        if (cause != DamageCause.ENTITY_ATTACK && cause != DamageCause.ENTITY_SWEEP_ATTACK) {
            return;
        }
        UUID uuid = attacker.getUniqueId();
        if (discharging.contains(uuid)) {
            return;
        }
        if (!(event.getEntity() instanceof LivingEntity primary) || primary instanceof ArmorStand) {
            return;
        }
        if (!curios.hasEquippedCurio(attacker, CuriosGuiManager.CurioSlot.HANDS, GAUNTLET_KEY)) {
            return;
        }

        IroncladCounterState state = states.get(uuid);
        if (state == null || !state.tryConsumeForCounter(System.currentTimeMillis())) {
            return;
        }

        DamageSource magicSrc = DamageSource.builder(DamageType.MAGIC)
            .withCausingEntity(attacker)
            .withDirectEntity(attacker)
            .build();

        discharging.add(uuid);
        try {
            primary.damage(IroncladCounterState.PRIMARY_MAGIC_DAMAGE, magicSrc);

            Location center = primary.getLocation();
            List<LivingEntity> secondaries = primary.getWorld()
                .getNearbyLivingEntities(center, IroncladCounterState.SHOCKWAVE_RADIUS)
                .stream()
                .filter(e -> e != primary && e != attacker && !(e instanceof Player) && !(e instanceof ArmorStand) && !e.isDead())
                .sorted(Comparator.comparingDouble(e -> e.getLocation().distanceSquared(center)))
                .limit(IroncladCounterState.MAX_SECONDARY_TARGETS)
                .toList();

            for (LivingEntity sec : secondaries) {
                sec.damage(IroncladCounterState.SECONDARY_MAGIC_DAMAGE, magicSrc);
                Vector push = sec.getLocation().toVector().subtract(center.toVector());
                push.setY(0);
                if (push.lengthSquared() < 1e-4) {
                    push = attacker.getLocation().getDirection().setY(0);
                }
                if (push.lengthSquared() > 1e-4) {
                    push.normalize().multiply(0.35);
                }
                push.setY(0.12);
                sec.setVelocity(sec.getVelocity().add(push));
            }

            Location fxLoc = center.clone().add(0, 0.8, 0);
            primary.getWorld().spawnParticle(Particle.ELECTRIC_SPARK, fxLoc, 28, 1.4, 0.45, 1.4, 0.08);
            primary.getWorld().spawnParticle(Particle.SONIC_BOOM, fxLoc, 1, 0, 0, 0, 0);
            primary.getWorld().playSound(fxLoc, Sound.ENTITY_WARDEN_SONIC_BOOM, 0.45f, 1.6f);
            attacker.sendActionBar(Component.text("⚡ PHẢN CHẤN THIẾT KỴ! (Hồi chiêu 10s)", NamedTextColor.AQUA));
        } finally {
            discharging.remove(uuid);
        }
    }

    @EventHandler
    public void onPlayerDeath(PlayerDeathEvent event) {
        IroncladCounterState st = states.remove(event.getEntity().getUniqueId());
        if (st != null) st.resetAll();
    }

    @EventHandler
    public void onPlayerQuit(PlayerQuitEvent event) {
        IroncladCounterState st = states.remove(event.getPlayer().getUniqueId());
        if (st != null) st.resetAll();
    }

    @EventHandler
    public void onPlayerChangedWorld(PlayerChangedWorldEvent event) {
        IroncladCounterState st = states.remove(event.getPlayer().getUniqueId());
        if (st != null) st.resetAll();
    }

    private static LivingEntity resolveEnemyAttacker(Entity rawDamager) {
        Entity resolved = rawDamager;
        if (rawDamager instanceof Projectile proj && proj.getShooter() instanceof Entity shooter) {
            resolved = shooter;
        }
        if (resolved instanceof LivingEntity le && !(le instanceof Player) && !(le instanceof ArmorStand)) {
            return le;
        }
        return null;
    }
}
