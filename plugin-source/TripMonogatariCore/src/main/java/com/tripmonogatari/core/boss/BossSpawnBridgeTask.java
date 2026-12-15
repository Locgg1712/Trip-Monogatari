package com.tripmonogatari.core.boss;

import com.tripmonogatari.core.TripMonogatariPlugin;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.World;
import org.bukkit.entity.Marker;
import org.bukkit.scheduler.BukkitRunnable;

import java.util.Collection;
import java.util.Locale;
import java.util.Optional;
import java.util.regex.Pattern;

/**
 * Main-thread bridge task (every 5 ticks) allowing Vanilla 26.3 Datapack `.mcfunction` files
 * to spawn MythicMobs bosses without calling plugin commands (`mm mobs spawn`) directly.
 *
 * Datapack contract:
 *   summon minecraft:marker ~ ~ ~ {Tags:["tm.spawn_boss","tm.spawn.<MYTHIC_ID>"]}
 *
 * Security:
 *   <MYTHIC_ID> is strictly validated against ^[A-Z0-9_]{3,64}$ before dispatching console command.
 *   Marker is removed BEFORE dispatch to guarantee no duplicate spawns if MythicMobs throws.
 */
public final class BossSpawnBridgeTask extends BukkitRunnable {

    public static final String TRIGGER_TAG = "tm.spawn_boss";
    public static final String ID_TAG_PREFIX = "tm.spawn.";
    public static final Pattern MYTHIC_ID_PATTERN = Pattern.compile("^[A-Z0-9_]{3,64}$");

    private final TripMonogatariPlugin plugin;

    public BossSpawnBridgeTask(TripMonogatariPlugin plugin) {
        this.plugin = plugin;
    }

    @Override
    public void run() {
        for (World world : Bukkit.getWorlds()) {
            for (Marker marker : world.getEntitiesByClass(Marker.class)) {
                Collection<String> tags = marker.getScoreboardTags();
                if (!tags.contains(TRIGGER_TAG)) {
                    continue;
                }

                Location loc = marker.getLocation();
                // Remove marker BEFORE dispatching spawn to prevent duplicate spawns if MythicMobs throws
                marker.remove();

                Optional<String> bossIdOpt = extractValidBossId(tags);
                if (bossIdOpt.isEmpty()) {
                    plugin.getLogger().warning(
                        "Ignored boss spawn marker at " + world.getName() + " ("
                            + String.format(Locale.ROOT, "%.2f, %.2f, %.2f", loc.getX(), loc.getY(), loc.getZ())
                            + "): missing or invalid tm.spawn.<MYTHIC_ID> tag."
                    );
                    continue;
                }

                String bossId = bossIdOpt.get();
                if (!Bukkit.getPluginManager().isPluginEnabled("MythicMobs")) {
                    plugin.getLogger().warning(
                        "Cannot spawn boss '" + bossId + "' at " + world.getName()
                            + ": MythicMobs plugin is not enabled."
                    );
                    continue;
                }

                String command = buildSpawnCommand(bossId, world.getName(), loc.getX(), loc.getY(), loc.getZ());
                boolean ok = Bukkit.dispatchCommand(Bukkit.getConsoleSender(), command);
                if (!ok) {
                    plugin.getLogger().warning("Boss spawn bridge command returned false: " + command);
                } else {
                    plugin.getLogger().info("Spawned boss via Datapack marker bridge: " + command);
                }
            }
        }
    }

    public static boolean isValidMythicId(String rawId) {
        return rawId != null && MYTHIC_ID_PATTERN.matcher(rawId).matches();
    }

    /**
     * Extracts and validates the `tm.spawn.<MYTHIC_ID>` tag from a marker's scoreboard tags.
     * Fails closed (returns empty) if missing or if any `tm.spawn.*` tag violates `^[A-Z0-9_]{3,64}$`.
     */
    public static Optional<String> extractValidBossId(Collection<String> tags) {
        if (tags == null || tags.isEmpty()) {
            return Optional.empty();
        }
        for (String tag : tags) {
            if (tag != null && tag.startsWith(ID_TAG_PREFIX)) {
                String candidate = tag.substring(ID_TAG_PREFIX.length());
                if (isValidMythicId(candidate)) {
                    return Optional.of(candidate);
                }
                return Optional.empty();
            }
        }
        return Optional.empty();
    }

    /**
     * Builds the console MythicMobs spawn command using Locale.ROOT `%.2f` coordinates.
     */
    public static String buildSpawnCommand(String mythicId, String worldName, double x, double y, double z) {
        if (!isValidMythicId(mythicId)) {
            throw new IllegalArgumentException("Invalid MythicMobs ID: " + mythicId);
        }
        if (worldName == null || worldName.isBlank()
            || worldName.indexOf(' ') >= 0
            || worldName.indexOf(';') >= 0
            || worldName.indexOf('\n') >= 0
            || worldName.indexOf('\r') >= 0) {
            throw new IllegalArgumentException("Invalid world name: " + worldName);
        }
        return String.format(Locale.ROOT, "mm mobs spawn %s 1 %s,%.2f,%.2f,%.2f", mythicId, worldName, x, y, z);
    }
}
