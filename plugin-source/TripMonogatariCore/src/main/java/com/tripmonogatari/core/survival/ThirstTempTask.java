package com.tripmonogatari.core.survival;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.character.CooldownManager;
import com.tripmonogatari.core.character.PlayerProfile;
import com.tripmonogatari.core.character.ProfileStorage;
import com.tripmonogatari.core.character.RaceManager;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.GameMode;
import org.bukkit.Material;
import org.bukkit.World;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.player.PlayerItemConsumeEvent;
import org.bukkit.event.player.PlayerQuitEvent;
import org.bukkit.event.player.PlayerRespawnEvent;
import org.bukkit.potion.PotionEffect;
import org.bukkit.potion.PotionEffectType;
import org.bukkit.scheduler.BukkitRunnable;

import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Lightweight Thirst & Biome Temperature HUD (runs once every 2 seconds = 0 packet spam).
 * Integrates Demon Nether-heat resilience and compact Element Skill cooldown indicator.
 */
public final class ThirstTempTask extends BukkitRunnable implements Listener {

    private static final int MAX_THIRST = 20;

    private final TripMonogatariPlugin plugin;
    private final Map<UUID, Integer> thirst = new ConcurrentHashMap<>();
    private RaceManager raceManager;
    private ProfileStorage profileStorage;
    private CooldownManager cooldownManager;
    private long cycleCount = 0;

    public ThirstTempTask(TripMonogatariPlugin plugin) {
        this.plugin = plugin;
    }

    public void attachCharacterSystems(RaceManager raceManager, ProfileStorage profileStorage, CooldownManager cooldownManager) {
        this.raceManager = raceManager;
        this.profileStorage = profileStorage;
        this.cooldownManager = cooldownManager;
    }

    @Override
    public void run() {
        cycleCount++;
        long drainCycles = Math.max(5L, plugin.getConfig().getLong("survival.thirst-temp.thirst-drain-seconds", 45L) / 2L);
        boolean showHud = plugin.getConfig().getBoolean("survival.thirst-temp.show-actionbar", true);
        long now = System.currentTimeMillis();

        for (Player p : Bukkit.getOnlinePlayers()) {
            if (p.getGameMode() != GameMode.SURVIVAL && p.getGameMode() != GameMode.ADVENTURE) {
                continue;
            }
            int curThirst = thirst.computeIfAbsent(p.getUniqueId(), k -> MAX_THIRST);
            int tempC = estimateTemperatureC(p);

            if (cycleCount % drainCycles == 0) {
                int drain = tempC >= 38 ? 2 : 1;
                curThirst = Math.max(0, curThirst - drain);
                thirst.put(p.getUniqueId(), curThirst);
            }

            if (curThirst <= 3) {
                p.addPotionEffect(new PotionEffect(PotionEffectType.SLOWNESS, 60, 0, true, false));
            }
            boolean demonResistant = raceManager != null && raceManager.isDemonHeatResistant(p);
            if (tempC >= 46 && !demonResistant && !p.hasPotionEffect(PotionEffectType.FIRE_RESISTANCE)) {
                p.addPotionEffect(new PotionEffect(PotionEffectType.WEAKNESS, 60, 0, true, false));
            } else if (tempC <= -8) {
                p.setFreezeTicks(Math.min(140, p.getFreezeTicks() + 20));
            }

            if (showHud) {
                NamedTextColor tCol = tempC >= 38 ? NamedTextColor.RED : (tempC <= 4 ? NamedTextColor.AQUA : NamedTextColor.GREEN);
                NamedTextColor wCol = curThirst <= 5 ? NamedTextColor.RED : NamedTextColor.AQUA;
                Component bar = Component.text("☀ " + tempC + "°C", tCol)
                    .append(Component.text("  |  ", NamedTextColor.DARK_GRAY))
                    .append(Component.text("💧 " + curThirst + "/" + MAX_THIRST, wCol));

                if (profileStorage != null && cooldownManager != null) {
                    PlayerProfile profile = profileStorage.getCached(p.getUniqueId());
                    Component skillComp = cooldownManager.formatActionBarComponent(profile, now);
                    if (skillComp != null) {
                        bar = bar.append(Component.text("  |  ", NamedTextColor.DARK_GRAY)).append(skillComp);
                    }
                }
                p.sendActionBar(bar);
            }
        }
    }

    @EventHandler(ignoreCancelled = true)
    public void onDrink(PlayerItemConsumeEvent event) {
        Material m = event.getItem().getType();
        int restore = switch (m) {
            case POTION, MILK_BUCKET, HONEY_BOTTLE -> 8;
            case MELON_SLICE, SWEET_BERRIES, GLOW_BERRIES, APPLE -> 2;
            default -> 0;
        };
        if (restore > 0) {
            thirst.merge(event.getPlayer().getUniqueId(), restore, (a, b) -> Math.min(MAX_THIRST, a + b));
        }
    }

    @EventHandler
    public void onRespawn(PlayerRespawnEvent event) {
        thirst.put(event.getPlayer().getUniqueId(), MAX_THIRST);
    }

    @EventHandler
    public void onQuit(PlayerQuitEvent event) {
        thirst.remove(event.getPlayer().getUniqueId());
    }

    private static int estimateTemperatureC(Player p) {
        World.Environment env = p.getWorld().getEnvironment();
        if (env == World.Environment.NETHER) {
            return 48;
        }
        if (env == World.Environment.THE_END) {
            return 2;
        }
        double biomeTemp = p.getLocation().getBlock().getTemperature(); // Vanilla ~ -0.7..2.0
        int base = (int) Math.round(biomeTemp * 22.0 + 4.0);
        if (p.isInWater()) base -= 8;
        if (p.getWorld().isThundering() || p.getWorld().hasStorm()) base -= 4;
        return Math.max(-18, Math.min(52, base));
    }
}
