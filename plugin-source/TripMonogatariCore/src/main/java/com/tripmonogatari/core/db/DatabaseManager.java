package com.tripmonogatari.core.db;

import com.tripmonogatari.core.TripMonogatariPlugin;

import java.io.File;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;
import java.util.function.Function;
import java.util.logging.Logger;

/**
 * Asynchronous single-writer SQLite persistence manager.
 * Guarantees zero main-thread disk I/O blocking and atomic schema versioning.
 */
public final class DatabaseManager {

    public static final int SCHEMA_VERSION = 5;

    private final TripMonogatariPlugin plugin;
    private final Logger logger;
    private final File overrideDbFile;
    private final ExecutorService dbExecutor;
    private Connection connection;

    public DatabaseManager(TripMonogatariPlugin plugin) {
        this(plugin, plugin.getLogger(), null);
    }

    private DatabaseManager(TripMonogatariPlugin plugin, Logger logger, File overrideDbFile) {
        this.plugin = plugin;
        this.logger = logger != null ? logger : Logger.getLogger("TripMonogatari-SQLite");
        this.overrideDbFile = overrideDbFile;
        this.dbExecutor = Executors.newSingleThreadExecutor(r -> {
            Thread t = new Thread(r, "TripMonogatari-SQLite");
            t.setDaemon(true);
            return t;
        });
    }

    public static DatabaseManager createStandalone(File dbFile, Logger logger) {
        DatabaseManager manager = new DatabaseManager(null, logger, dbFile);
        manager.initialize();
        return manager;
    }

    public static java.util.Set<String> resolveRequiredTables(
        boolean backpacksEnabled,
        boolean bossFatigueEnabled,
        boolean curiosEnabled,
        boolean waystonesEnabled,
        boolean gravesEnabled,
        boolean raceElementEnabled
    ) {
        java.util.Set<String> tables = new java.util.LinkedHashSet<>();
        tables.add("meta");
        tables.add("spirit_profiles");
        tables.add("profile_audit_log");
        if (backpacksEnabled) tables.add("handheld_backpacks");
        if (bossFatigueEnabled) tables.add("boss_fatigue");
        if (curiosEnabled) tables.add("curios_slots");
        if (waystonesEnabled) tables.add("waystones");
        if (gravesEnabled) tables.add("graves");
        if (raceElementEnabled) {
            tables.add("player_profiles");
        }
        return java.util.Collections.unmodifiableSet(tables);
    }

    public void initialize() {
        try {
            File dbFile;
            java.util.Set<String> activeTables;
            if (overrideDbFile != null) {
                File parent = overrideDbFile.getParentFile();
                if (parent != null && !parent.exists() && !parent.mkdirs()) {
                    throw new IllegalStateException("Failed to create DB parent folder: " + parent);
                }
                dbFile = overrideDbFile;
                activeTables = resolveRequiredTables(false, false, false, false, false, false);
            } else {
                File dataDir = plugin.getDataFolder();
                if (!dataDir.exists() && !dataDir.mkdirs()) {
                    throw new IllegalStateException("Failed to create plugin data folder: " + dataDir);
                }
                var cfg = plugin.getConfig();
                activeTables = resolveRequiredTables(
                    cfg.getBoolean("survival.backpacks.enabled", true),
                    cfg.getBoolean("boss-system.enabled", true) && cfg.getBoolean("boss-system.fatigue.enabled", true),
                    cfg.getBoolean("curios.enabled", true),
                    cfg.getBoolean("survival.waystones.enabled", false),
                    cfg.getBoolean("survival.corpse-graves.enabled", false),
                    cfg.getBoolean("race-element.enabled", false)
                );
                dbFile = new File(dataDir, "trip_monogatari.db");
            }
            connection = DriverManager.getConnection("jdbc:sqlite:" + dbFile.getAbsolutePath());
            try (Statement st = connection.createStatement()) {
                st.execute("PRAGMA journal_mode=WAL;");
                st.execute("PRAGMA synchronous=NORMAL;");
                st.execute("CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);");
                // Existing legacy tables in older DBs are NEVER dropped (rollback-safe); only required tables are provisioned on fresh DBs.
                if (activeTables.contains("curios_slots")) {
                    st.execute("""
                        CREATE TABLE IF NOT EXISTS curios_slots (
                            player_uuid TEXT NOT NULL,
                            slot_name TEXT NOT NULL,
                            item_bytes BLOB,
                            PRIMARY KEY (player_uuid, slot_name)
                        );
                    """);
                }
                if (activeTables.contains("waystones")) {
                    st.execute("""
                        CREATE TABLE IF NOT EXISTS waystones (
                            player_uuid TEXT NOT NULL,
                            name TEXT NOT NULL,
                            world TEXT NOT NULL,
                            x DOUBLE NOT NULL,
                            y DOUBLE NOT NULL,
                            z DOUBLE NOT NULL,
                            PRIMARY KEY (player_uuid, name)
                        );
                    """);
                }
                if (activeTables.contains("graves")) {
                    st.execute("""
                        CREATE TABLE IF NOT EXISTS graves (
                            grave_id INTEGER PRIMARY KEY AUTOINCREMENT,
                            player_uuid TEXT NOT NULL,
                            world TEXT NOT NULL,
                            x INTEGER NOT NULL,
                            y INTEGER NOT NULL,
                            z INTEGER NOT NULL,
                            xp INTEGER NOT NULL,
                            items_blob BLOB NOT NULL,
                            created_at BIGINT NOT NULL,
                            claimed INTEGER NOT NULL DEFAULT 0
                        );
                    """);
                }
                if (activeTables.contains("player_profiles")) {
                    st.execute("""
                        CREATE TABLE IF NOT EXISTS player_profiles (
                            player_uuid TEXT PRIMARY KEY,
                            race TEXT,
                            element TEXT,
                            element_candidates TEXT,
                            race_selected_at BIGINT NOT NULL DEFAULT 0,
                            element_awakened_at BIGINT NOT NULL DEFAULT 0,
                            element_cooldown_until BIGINT NOT NULL DEFAULT 0,
                            profile_version INTEGER NOT NULL DEFAULT 1
                        );
                    """);
                    ensureColumnExists(st, "player_profiles", "element_candidates", "TEXT");
                }
                if (activeTables.contains("boss_fatigue")) {
                    st.execute("""
                        CREATE TABLE IF NOT EXISTS boss_fatigue (
                            player_uuid TEXT NOT NULL,
                            boss_id TEXT NOT NULL,
                            kills INTEGER NOT NULL DEFAULT 0,
                            window_start BIGINT NOT NULL,
                            PRIMARY KEY (player_uuid, boss_id)
                        );
                    """);
                }
                if (activeTables.contains("spirit_profiles")) {
                    st.execute("""
                        CREATE TABLE IF NOT EXISTS spirit_profiles (
                            player_uuid TEXT PRIMARY KEY,
                            element TEXT,
                            legacy_element TEXT,
                            element_source TEXT,
                            spirit_soul_claimed TEXT,
                            trial_fire TEXT NOT NULL DEFAULT 'NOT_STARTED',
                            trial_water TEXT NOT NULL DEFAULT 'NOT_STARTED',
                            trial_air TEXT NOT NULL DEFAULT 'NOT_STARTED',
                            trial_earth TEXT NOT NULL DEFAULT 'NOT_STARTED',
                            awakened_at BIGINT NOT NULL DEFAULT 0,
                            needs_migration INTEGER NOT NULL DEFAULT 0,
                            profile_version INTEGER NOT NULL DEFAULT 2
                        );
                    """);
                }
                if (activeTables.contains("profile_audit_log")) {
                    st.execute("""
                        CREATE TABLE IF NOT EXISTS profile_audit_log (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            player_uuid TEXT NOT NULL,
                            actor TEXT NOT NULL,
                            action TEXT NOT NULL,
                            old_value TEXT,
                            new_value TEXT,
                            created_at BIGINT NOT NULL
                        );
                    """);
                }
                if (activeTables.contains("handheld_backpacks")) {
                    st.execute("""
                        CREATE TABLE IF NOT EXISTS handheld_backpacks (
                            player_uuid TEXT NOT NULL,
                            backpack_key TEXT NOT NULL,
                            items_blob BLOB NOT NULL,
                            capacity_slots INTEGER NOT NULL DEFAULT 9,
                            skin_id TEXT NOT NULL DEFAULT 'explorer_default',
                            unlocked_skins TEXT NOT NULL DEFAULT '',
                            updated_at BIGINT NOT NULL,
                            PRIMARY KEY (player_uuid, backpack_key)
                        );
                    """);
                    ensureColumnExists(st, "handheld_backpacks", "capacity_slots", "INTEGER NOT NULL DEFAULT 9");
                    ensureColumnExists(st, "handheld_backpacks", "skin_id", "TEXT NOT NULL DEFAULT 'explorer_default'");
                    ensureColumnExists(st, "handheld_backpacks", "unlocked_skins", "TEXT NOT NULL DEFAULT ''");
                }
                st.execute("INSERT OR REPLACE INTO meta(key, value) VALUES('schema_version', '" + SCHEMA_VERSION + "');");
            }
        } catch (SQLException e) {
            logger.severe("Failed to initialize SQLite DB: " + e.getMessage());
        }
    }

    public CompletableFuture<Void> runAsync(SQLConsumer task) {
        return CompletableFuture.runAsync(() -> {
            try {
                if (connection != null && !connection.isClosed()) {
                    task.accept(connection);
                }
            } catch (SQLException e) {
                logger.warning("SQLite async write error: " + e.getMessage());
            }
        }, dbExecutor);
    }

    public <T> CompletableFuture<T> queryAsync(Function<Connection, T> query) {
        return CompletableFuture.supplyAsync(() -> {
            try {
                if (connection == null || connection.isClosed()) {
                    return null;
                }
                return query.apply(connection);
            } catch (SQLException e) {
                logger.warning("SQLite async query error: " + e.getMessage());
                return null;
            }
        }, dbExecutor);
    }

    public <T> T callSync(SQLFunction<T> task) {
        if (!dbExecutor.isShutdown()) {
            try {
                return CompletableFuture.supplyAsync(() -> {
                    try {
                        if (connection == null || connection.isClosed()) {
                            throw new IllegalStateException("SQLite connection is closed");
                        }
                        return task.apply(connection);
                    } catch (SQLException e) {
                        throw new IllegalStateException("SQLite sync call error: " + e.getMessage(), e);
                    }
                }, dbExecutor).get(5, TimeUnit.SECONDS);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                throw new IllegalStateException("SQLite sync call interrupted", e);
            } catch (Exception e) {
                throw new IllegalStateException("SQLite sync call failed: " + e.getMessage(), e);
            }
        }
        try {
            if (connection == null || connection.isClosed()) {
                throw new IllegalStateException("SQLite connection is closed");
            }
            return task.apply(connection);
        } catch (SQLException e) {
            throw new IllegalStateException("SQLite sync error: " + e.getMessage(), e);
        }
    }

    public void runSync(SQLConsumer task) {
        // Serialize through the single-threaded SQLite executor so shutdown flushes strictly follow queued async writes
        if (!dbExecutor.isShutdown()) {
            try {
                runAsync(task).get(5, TimeUnit.SECONDS);
                return;
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                logger.warning("SQLite sync-awaited write interrupted: " + e);
                return;
            } catch (Exception e) {
                logger.warning("SQLite sync-awaited write error: " + e);
                return;
            }
        }
        try {
            if (connection != null && !connection.isClosed()) {
                task.accept(connection);
            }
        } catch (SQLException e) {
            logger.warning("SQLite sync error: " + e.getMessage());
        }
    }

    public void shutdown() {
        dbExecutor.shutdown();
        try {
            if (!dbExecutor.awaitTermination(5, TimeUnit.SECONDS)) {
                dbExecutor.shutdownNow();
                dbExecutor.awaitTermination(2, TimeUnit.SECONDS);
            }
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            dbExecutor.shutdownNow();
        }
        if (connection != null) {
            try {
                connection.close();
            } catch (SQLException ignored) {
            }
        }
    }

    @FunctionalInterface
    public interface SQLConsumer {
        void accept(Connection conn) throws SQLException;
    }

    @FunctionalInterface
    public interface SQLFunction<T> {
        T apply(Connection conn) throws SQLException;
    }

    private static void ensureColumnExists(Statement st, String table, String colName, String colDef) throws SQLException {
        boolean exists = false;
        try (ResultSet rs = st.executeQuery("PRAGMA table_info(" + table + ");")) {
            while (rs.next()) {
                if (colName.equalsIgnoreCase(rs.getString("name"))) {
                    exists = true;
                    break;
                }
            }
        }
        if (!exists) {
            st.execute("ALTER TABLE " + table + " ADD COLUMN " + colName + " " + colDef + ";");
        }
    }

    public static String readMeta(Connection conn, String key) throws SQLException {
        try (PreparedStatement ps = conn.prepareStatement("SELECT value FROM meta WHERE key = ?")) {
            ps.setString(1, key);
            try (ResultSet rs = ps.executeQuery()) {
                return rs.next() ? rs.getString(1) : null;
            }
        }
    }
}
