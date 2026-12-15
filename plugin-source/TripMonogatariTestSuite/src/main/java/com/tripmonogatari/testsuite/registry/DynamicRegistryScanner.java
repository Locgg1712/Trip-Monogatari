package com.tripmonogatari.testsuite.registry;

import com.tripmonogatari.testsuite.model.TestRecords;
import com.tripmonogatari.testsuite.model.TestRecords.EnvironmentManifest;
import org.bukkit.Bukkit;
import org.bukkit.plugin.Plugin;
import org.yaml.snakeyaml.Yaml;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.MessageDigest;
import java.time.Instant;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HexFormat;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;
import java.util.stream.Stream;

/**
 * Dynamically discovers Boss IDs, Mob IDs, MythicMobs Skill IDs, BetterModel .bbmodel IDs,
 * enabled Plugins, and Datapacks at runtime — zero hardcoded counts (Guide V1 §2.1 & §4.6).
 */
public final class DynamicRegistryScanner {

    public record RegistrySnapshot(
        List<String> bossIds,
        List<String> mobIds,
        List<String> skillIds,
        List<String> modelIds,
        Map<String, String> pluginVersions
    ) {}

    private static final long CACHE_TTL_MS = 5_000L;
    private final Path pluginsDir;
    private volatile RegistrySnapshot cachedSnapshot;
    private volatile long cachedAtMs = 0L;

    public DynamicRegistryScanner(Path pluginsDir) {
        this.pluginsDir = pluginsDir;
    }

    public void invalidateCache() {
        this.cachedAtMs = 0L;
    }

    /**
     * Pure filesystem scan (100% unit-testable without Bukkit Server).
     */
    public RegistrySnapshot scanDirectories(Map<String, String> livePlugins) {
        TreeSet<String> bosses = new TreeSet<>();
        TreeSet<String> mobs = new TreeSet<>();
        TreeSet<String> skills = new TreeSet<>();
        TreeSet<String> models = new TreeSet<>();

        Path mmMobsDir = pluginsDir.resolve("MythicMobs").resolve("Mobs");
        for (String key : scanTopLevelYamlKeys(mmMobsDir)) {
            mobs.add(key);
            if (key.toUpperCase().startsWith("TRIP_BOSS_") || key.toUpperCase().contains("BOSS")) {
                bosses.add(key);
            }
        }

        Path mmSkillsDir = pluginsDir.resolve("MythicMobs").resolve("Skills");
        skills.addAll(scanTopLevelYamlKeys(mmSkillsDir));

        Path bmModelsDir = pluginsDir.resolve("BetterModel").resolve("models");
        if (Files.isDirectory(bmModelsDir)) {
            try (Stream<Path> walk = Files.walk(bmModelsDir, 3)) {
                walk.filter(Files::isRegularFile)
                    .filter(p -> p.getFileName().toString().toLowerCase().endsWith(".bbmodel"))
                    .forEach(p -> {
                        String fn = p.getFileName().toString();
                        models.add(fn.substring(0, fn.length() - ".bbmodel".length()));
                    });
            } catch (IOException ignored) {
                // Report partial/empty gracefully
            }
        }

        return new RegistrySnapshot(
            List.copyOf(bosses),
            List.copyOf(mobs),
            List.copyOf(skills),
            List.copyOf(models),
            livePlugins == null ? Map.of() : Collections.unmodifiableMap(new LinkedHashMap<>(livePlugins))
        );
    }

    /**
     * Returns a cached snapshot (5s TTL) so tab-completion never walks the filesystem on every keystroke.
     */
    public RegistrySnapshot scanLiveServer() {
        long now = System.currentTimeMillis();
        RegistrySnapshot snap = this.cachedSnapshot;
        if (snap != null && (now - cachedAtMs) < CACHE_TTL_MS) {
            return snap;
        }
        return scanLiveServerFresh();
    }

    public RegistrySnapshot scanLiveServerFresh() {
        Map<String, String> pluginMap = new LinkedHashMap<>();
        for (Plugin p : Bukkit.getPluginManager().getPlugins()) {
            String ver = p.getPluginMeta().getVersion();
            pluginMap.put(p.getName(), (p.isEnabled() ? "ENABLED:" : "DISABLED:") + (ver == null ? "UNKNOWN" : ver));
        }
        RegistrySnapshot fresh = scanDirectories(pluginMap);
        this.cachedSnapshot = fresh;
        this.cachedAtMs = System.currentTimeMillis();
        return fresh;
    }

    public EnvironmentManifest captureEnvironment(
        String testSuiteVersion,
        String scenarioId,
        Integer scenarioVersion,
        String resourcePackBuild,
        String configRawText
    ) {
        Map<String, Map<String, Object>> plugins = new LinkedHashMap<>();
        for (Plugin p : Bukkit.getPluginManager().getPlugins()) {
            Map<String, Object> info = new LinkedHashMap<>();
            info.put("version", p.getPluginMeta().getVersion());
            info.put("enabled", p.isEnabled());
            plugins.put(p.getName(), info);
        }

        List<Map<String, Object>> datapacks = new ArrayList<>();
        try {
            for (var pack : Bukkit.getDatapackManager().getPacks()) {
                Map<String, Object> dp = new LinkedHashMap<>();
                dp.put("name", pack.getName());
                dp.put("enabled", pack.isEnabled());
                dp.put("compatibility", String.valueOf(pack.getCompatibility()));
                datapacks.add(dp);
            }
        } catch (Throwable t) {
            Map<String, Object> unknown = new LinkedHashMap<>();
            unknown.put("name", "UNKNOWN");
            unknown.put("error", t.getClass().getSimpleName());
            datapacks.add(unknown);
        }

        return new EnvironmentManifest(
            TestRecords.SCHEMA_VERSION,
            Instant.now().toString(),
            safeOrUnknown(Bukkit.getMinecraftVersion()),
            safeOrUnknown(Bukkit.getVersion()),
            safeOrUnknown(System.getProperty("java.version")),
            safeOrUnknown(System.getProperty("os.name")),
            safeOrUnknown(System.getProperty("os.version")),
            safeOrUnknown(testSuiteVersion),
            scenarioId,
            scenarioVersion,
            (resourcePackBuild == null || resourcePackBuild.isBlank()) ? "UNKNOWN" : resourcePackBuild,
            sha256Short(configRawText),
            plugins,
            datapacks
        );
    }

    public static List<String> scanTopLevelYamlKeys(Path dir) {
        if (dir == null || !Files.isDirectory(dir)) {
            return List.of();
        }
        List<String> keys = new ArrayList<>();
        Yaml yaml = new Yaml();
        try (Stream<Path> walk = Files.walk(dir, 3)) {
            List<Path> files = walk.filter(Files::isRegularFile)
                .filter(p -> {
                    String n = p.getFileName().toString().toLowerCase();
                    return n.endsWith(".yml") || n.endsWith(".yaml");
                })
                .sorted()
                .toList();
            for (Path f : files) {
                try {
                    String raw = Files.readString(f, StandardCharsets.UTF_8);
                    Object loaded = yaml.load(raw);
                    if (loaded instanceof Map<?, ?> map) {
                        for (Object k : map.keySet()) {
                            if (k != null && !String.valueOf(k).isBlank()) {
                                keys.add(String.valueOf(k));
                            }
                        }
                    }
                } catch (Exception ignored) {
                    // Never crash TestSuite if a third-party YAML has syntax issues
                }
            }
        } catch (IOException ignored) {
            // Directory unreadable
        }
        return keys;
    }

    public static String sha256Short(String text) {
        if (text == null || text.isBlank()) return "UNKNOWN";
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            byte[] digest = md.digest(text.getBytes(StandardCharsets.UTF_8));
            return HexFormat.of().formatHex(digest).substring(0, 16);
        } catch (Exception e) {
            return "UNKNOWN";
        }
    }

    private static String safeOrUnknown(String val) {
        return (val == null || val.isBlank()) ? "UNKNOWN" : val;
    }
}
