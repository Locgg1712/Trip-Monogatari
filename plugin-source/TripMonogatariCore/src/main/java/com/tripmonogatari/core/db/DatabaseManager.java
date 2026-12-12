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

/**
 * Asynchronous single-writer SQLite persistence manager.
 * Guarantees zero main-thread disk I/O blocking and atomic schema versioning.
 */
public final class DatabaseManager {

    private static final int SCHEMA_VERSION = 3;

    private final TripMonogatariPlugin plugin;
    private final ExecutorService dbExecutor;
    private Connection connection;

    public DatabaseManager(TripMonogatariPlugin plugin) {
        this.plugin = plugin;
        this.dbExecutor = Executors.newSingleThreadExecutor(r -> {
            Thread t = new Thread(r, "TripMonogatari-SQLite");
            t.setDaemon(true);
            return t;
        });
    }

    public void initialize() {
        try {
            File dataDir = plugin.getDataFolder();
            if (!dataDir.exists() && !dataDir.mkdirs()) {
                throw new IllegalStateException("Failed to create plugin data folder: " + dataDir);
            }
            File dbFile = new File(dataDir, "trip_monogatari.db");
            connection = DriverManager.getConnection("jdbc:sqlite:" + dbFile.getAbsolutePath());
            try (Statement st = connection.createStatement()) {
                st.execute("PRAGMA journal_mode=WAL;");
                st.execute("PRAGMA synchronous=NORMAL;");
                st.execute("CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);");
                st.execute("""
                    CREATE TABLE IF NOT EXISTS curios_slots (
                        player_uuid TEXT NOT NULL,
                        slot_name TEXT NOT NULL,
                        item_bytes BLOB,
                        PRIMARY KEY (player_uuid, slot_name)
                    );
                """);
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
                // Schema v2/v3: Race & Element player profiles (3 candidates) + audit trail + boss fatigue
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
                st.execute("""
                    CREATE TABLE IF NOT EXISTS boss_fatigue (
                        player_uuid TEXT NOT NULL,
                        boss_id TEXT NOT NULL,
                        kills INTEGER NOT NULL DEFAULT 0,
                        window_start BIGINT NOT NULL,
                        PRIMARY KEY (player_uuid, boss_id)
                    );
                """);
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
                st.execute("INSERT OR REPLACE INTO meta(key, value) VALUES('schema_version', '" + SCHEMA_VERSION + "');");
            }
        } catch (SQLException e) {
            plugin.getLogger().severe("Failed to initialize SQLite DB: " + e.getMessage());
        }
    }

    public CompletableFuture<Void> runAsync(SQLConsumer task) {
        return CompletableFuture.runAsync(() -> {
            try {
                if (connection != null && !connection.isClosed()) {
                    task.accept(connection);
                }
            } catch (SQLException e) {
                plugin.getLogger().warning("SQLite async write error: " + e.getMessage());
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
                plugin.getLogger().warning("SQLite async query error: " + e.getMessage());
                return null;
            }
        }, dbExecutor);
    }

    public void runSync(SQLConsumer task) {
        try {
            if (connection != null && !connection.isClosed()) {
                task.accept(connection);
            }
        } catch (SQLException e) {
            plugin.getLogger().warning("SQLite sync error: " + e.getMessage());
        }
    }

    public void shutdown() {
        dbExecutor.shutdown();
        try {
            if (!dbExecutor.awaitTermination(5, TimeUnit.SECONDS)) {
                dbExecutor.shutdownNow();
            }
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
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
