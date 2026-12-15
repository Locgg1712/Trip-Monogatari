package com.tripmonogatari.testsuite;

import com.tripmonogatari.testsuite.command.TmTestCommand;
import com.tripmonogatari.testsuite.logging.SessionReportWriter;
import com.tripmonogatari.testsuite.model.ScenarioDefinition;
import com.tripmonogatari.testsuite.privacy.PrivacyRedactor;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog;
import com.tripmonogatari.testsuite.registry.DynamicRegistryScanner;
import com.tripmonogatari.testsuite.scenario.ScenarioActionRegistry;
import com.tripmonogatari.testsuite.scenario.ScenarioRunner;
import com.tripmonogatari.testsuite.service.BossLocatorService;
import com.tripmonogatari.testsuite.session.SessionManager;
import com.tripmonogatari.testsuite.ui.TestGuiManager;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.World;
import org.bukkit.configuration.ConfigurationSection;
import org.bukkit.configuration.file.YamlConfiguration;
import org.bukkit.plugin.java.JavaPlugin;

import java.io.File;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.stream.Stream;

/**
 * TripMonogatariTestSuite — Developer/QA Testing & AI-Readable Structured Logging Plugin.
 * Implements TRIP_MONOGATARI_TEST_SUITE_GUIDE_V1.md for Paper 26.3 / Java 25 LTS.
 * Never alters gameplay mechanics or production data of TripMonogatariCore/Datapack.
 */
public final class TripMonogatariTestSuitePlugin extends JavaPlugin {

    private static final List<String> BUNDLED_SCENARIOS = List.of(
        "SERVER_SMOKE_TEST.yml",
        "BOSS_TREMORZILLA_FULL.yml",
        "BOSS_PROTOTYPE_3_SMOKE.yml",
        "DATAPACK_CORE_VERIFICATION.yml"
    );

    private PrivacyRedactor privacyRedactor;
    private DynamicRegistryScanner registryScanner;
    private SessionReportWriter reportWriter;
    private SessionManager sessionManager;
    private ScenarioActionRegistry actionRegistry;
    private ScenarioRunner scenarioRunner;
    private BossLocatorService bossLocatorService;
    private TestGuiManager guiManager;
    private Path reportsRoot;

    private final Map<String, ScenarioDefinition> scenarios = new LinkedHashMap<>();
    private final Map<String, Location> savedLocations = new ConcurrentHashMap<>();

    @Override
    public void onEnable() {
        saveDefaultConfig();
        ensureResourceFile("locations.yml");
        for (String scFile : BUNDLED_SCENARIOS) {
            ensureResourceFile("scenarios/" + scFile);
        }

        // Enforce local-only AI policy even if misconfigured
        if (getConfig().getBoolean("ai.auto_upload", false)) {
            getLogger().warning("[Security] ai.auto_upload is forbidden by Guide V1 §7 — forcing local-only mode.");
        }

        this.privacyRedactor = new PrivacyRedactor(
            getConfig().getBoolean("logging.privacy.redact_player_names", true),
            getConfig().getBoolean("logging.privacy.redact_secrets", true),
            getConfig().getBoolean("logging.privacy.redact_chat", true)
        );
        this.reportsRoot = getDataFolder().toPath().resolve("reports");
        this.reportWriter = new SessionReportWriter(
            reportsRoot,
            privacyRedactor,
            getConfig().getInt("ai.max_stack_trace_frames_in_ai_bundle", 25)
        );

        Path pluginsDir = getDataFolder().toPath().getParent();
        if (pluginsDir == null) pluginsDir = Path.of("plugins");
        this.registryScanner = new DynamicRegistryScanner(pluginsDir);

        String configRaw = "";
        try {
            Path cfgPath = getDataFolder().toPath().resolve("config.yml");
            if (Files.exists(cfgPath)) {
                configRaw = Files.readString(cfgPath, StandardCharsets.UTF_8);
            }
        } catch (IOException ignored) {}

        this.sessionManager = new SessionManager(
            this,
            reportWriter,
            registryScanner,
            getConfig().getInt("logging.metrics_interval_seconds", 5),
            getConfig().getBoolean("logging.include_metrics", true),
            getConfig().getBoolean("ai.generate_analysis_bundle", true),
            getConfig().getBoolean("logging.privacy.export_requires_confirmation", true),
            getConfig().getInt("safety.destructive_confirmation_ttl_seconds", 60),
            getConfig().getString("safety.resource_pack_build", "UNKNOWN"),
            configRaw
        );

        this.actionRegistry = new ScenarioActionRegistry();
        loadLocations();
        loadScenarios();
        this.scenarioRunner = new ScenarioRunner(this, actionRegistry, sessionManager, registryScanner, savedLocations);
        this.sessionManager.setBeforeCloseHook(() ->
            scenarioRunner.cancel(sessionManager.getActiveSession().orElse(null), "SESSION_CLOSE")
        );
        this.bossLocatorService = new BossLocatorService(this);
        this.guiManager = new TestGuiManager(this);

        getServer().getPluginManager().registerEvents(guiManager, this);
        TmTestCommand.register(this);

        // Apply configured report retention policy safely on startup
        int retentionDays = getConfig().getInt("logging.retention.days", 30);
        int maxSessions = getConfig().getInt("logging.retention.max_sessions", 500);
        try {
            List<String> pruned = PrivacyRedactor.pruneOldReports(reportsRoot, retentionDays, maxSessions);
            if (!pruned.isEmpty()) {
                getLogger().info("[Retention] Pruned " + pruned.size() + " expired report sessions: " + pruned);
            }
        } catch (IOException ex) {
            getLogger().warning("[Retention] Failed to prune old reports: " + ex.getMessage());
        }

        var snap = registryScanner.scanLiveServer();
        getLogger().info("TripMonogatariTestSuite v" + getPluginMeta().getVersion() + " enabled (local-only AI logs, auto_upload=false).");
        getLogger().info("Dynamic registry: " + snap.bossIds().size() + " bosses (" + BossLocationCatalog.all().size()
            + " cataloged sanctuaries/structures), " + snap.mobIds().size() + " mobs, "
            + snap.skillIds().size() + " skills, " + snap.modelIds().size() + " .bbmodels, " + scenarios.size() + " validated scenarios.");
    }

    @Override
    public void onDisable() {
        if (scenarioRunner != null) {
            scenarioRunner.cancel(sessionManager != null ? sessionManager.getActiveSession().orElse(null) : null, "SERVER_SHUTDOWN");
        }
        if (sessionManager != null) {
            sessionManager.shutdownSafely();
        }
    }

    public PrivacyRedactor getPrivacyRedactor() { return privacyRedactor; }
    public DynamicRegistryScanner getRegistryScanner() { return registryScanner; }
    public SessionManager getSessionManager() { return sessionManager; }
    public ScenarioActionRegistry getActionRegistry() { return actionRegistry; }
    public ScenarioRunner getScenarioRunner() { return scenarioRunner; }
    public BossLocatorService getBossLocatorService() { return bossLocatorService; }
    public TestGuiManager getGuiManager() { return guiManager; }
    public Path getReportsRoot() { return reportsRoot; }
    public Map<String, ScenarioDefinition> getScenarios() { return Collections.unmodifiableMap(scenarios); }
    public Map<String, Location> getSavedLocations() { return Collections.unmodifiableMap(savedLocations); }

    public void saveLocation(String name, Location loc) {
        if (name == null || !ScenarioDefinition.SAFE_WAYPOINT.matcher(name).matches() || loc == null || loc.getWorld() == null) {
            throw new IllegalArgumentException("Invalid waypoint name or location: " + name);
        }
        savedLocations.put(name, loc.clone());
        File file = new File(getDataFolder(), "locations.yml");
        YamlConfiguration yml = YamlConfiguration.loadConfiguration(file);
        String base = "locations." + name + ".";
        yml.set(base + "world", loc.getWorld().getName());
        yml.set(base + "x", loc.getX());
        yml.set(base + "y", loc.getY());
        yml.set(base + "z", loc.getZ());
        yml.set(base + "yaw", loc.getYaw());
        yml.set(base + "pitch", loc.getPitch());
        try {
            yml.save(file);
        } catch (IOException ex) {
            getLogger().warning("Failed to save locations.yml: " + ex.getMessage());
        }
    }

    private void loadLocations() {
        savedLocations.clear();
        File file = new File(getDataFolder(), "locations.yml");
        if (!file.exists()) return;
        YamlConfiguration yml = YamlConfiguration.loadConfiguration(file);
        ConfigurationSection sec = yml.getConfigurationSection("locations");
        if (sec == null) return;
        for (String key : sec.getKeys(false)) {
            String wName = sec.getString(key + ".world");
            World w = wName != null ? Bukkit.getWorld(wName) : null;
            if (w == null) continue;
            Location loc = new Location(
                w,
                sec.getDouble(key + ".x"),
                sec.getDouble(key + ".y"),
                sec.getDouble(key + ".z"),
                (float) sec.getDouble(key + ".yaw"),
                (float) sec.getDouble(key + ".pitch")
            );
            savedLocations.put(key, loc);
        }
    }

    private void loadScenarios() {
        scenarios.clear();
        Path scDir = getDataFolder().toPath().resolve("scenarios");
        if (!Files.isDirectory(scDir)) return;
        try (Stream<Path> walk = Files.list(scDir)) {
            List<Path> files = walk.filter(Files::isRegularFile)
                .filter(p -> p.getFileName().toString().toLowerCase().endsWith(".yml"))
                .sorted()
                .toList();
            for (Path f : files) {
                try {
                    ScenarioDefinition def = ScenarioDefinition.parseYaml(Files.readString(f, StandardCharsets.UTF_8));
                    List<String> errs = def.validateAgainstRegistry(actionRegistry.registeredActionNames());
                    if (!errs.isEmpty()) {
                        getLogger().warning("[Scenario] Rejected invalid scenario " + f.getFileName() + ": " + errs);
                        continue;
                    }
                    scenarios.put(def.id(), def);
                } catch (Exception ex) {
                    getLogger().warning("[Scenario] Failed to parse " + f.getFileName() + ": " + ex.getMessage());
                }
            }
        } catch (IOException ex) {
            getLogger().warning("[Scenario] Failed to scan scenarios directory: " + ex.getMessage());
        }
    }

    private void ensureResourceFile(String relativePath) {
        File out = new File(getDataFolder(), relativePath);
        if (!out.exists()) {
            saveResource(relativePath, false);
        }
    }
}
