package com.tripmonogatari.core.spirit;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.db.DatabaseManager;
import org.bukkit.Bukkit;
import org.bukkit.entity.Player;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.PlayerInventory;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.Collections;
import java.util.EnumSet;
import java.util.LinkedHashMap;
import java.util.Locale;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;
import java.util.OptionalInt;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.locks.ReentrantLock;
import java.util.function.BooleanSupplier;
import java.util.logging.Logger;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Authoritative SQLite manager for Four Elements & Spirit Awakening (Spec Sections 5, 9, 13).
 * Owns 9->4 non-destructive legacy migration, atomic per-UUID Spirit Soul binding,
 * Datapack scoreboard/loot sync, and audit logging.
 */
public final class SpiritProfileManager {

    public static final String TRIAL_DONE_TAG_PREFIX = "tm.spirit_trial_done.";
    public static final String SENTINEL_CONFIRMED_TAG_PREFIX = "tm.spirit_sentinel_confirmed.";
    public static final String SOUL_GRANTED_TAG_PREFIX = "tm.spirit_soul_granted.";
    public static final String PEDESTAL_TAG_PREFIX = "tm.spirit_pedestal.";
    public static final String ELEM_ID_OBJECTIVE = "tm.elem_id";

    private static final String CUSTOM_DATA_PREFIX = "minecraft:custom_data=";
    private static final String MIGRATION_META_KEY = "spirit_legacy_migration_v1";
    private static final String MIGRATION_SNAPSHOT_KEY = "spirit_legacy_migration_snapshot_v1";

    private static final Pattern SAFE_PLAYER_NAME = Pattern.compile("^[A-Za-z0-9_.]{1,32}$");
    private static final Pattern SPIRIT_SOUL_PATTERN = Pattern.compile(
        "(?:[{,]\\s*)[\"']?trip_monogatari:spirit_soul[\"']?\\s*:\\s*[\"']([A-Za-z_]+)[\"'](?=\\s*[,}])"
    );
    private static final Pattern BENDING_SKILL_PATTERN = Pattern.compile(
        "(?:[{,]\\s*)[\"']?trip_monogatari:bending_skill[\"']?\\s*:\\s*(?:[\"']([A-Za-z0-9_:-]+)[\"']|(1b?|true))(?=\\s*[,}])"
    );
    private static final Pattern ELEMENT_FOCUS_PATTERN = Pattern.compile(
        "(?:[{,]\\s*)[\"']?trip_monogatari:item[\"']?\\s*:\\s*[\"']element_focus[\"'](?=\\s*[,}])"
    );

    public enum BindOutcome {
        SUCCESS,
        INVALID_SOUL_ITEM,
        ALREADY_BOUND_SAME,
        ALREADY_BOUND_OTHER,
        TRIAL_NOT_COMPLETED,
        BUSY_CONCURRENT_BIND,
        SOUL_CONSUME_FAILED_ROLLED_BACK,
        DB_ERROR
    }

    public record BindResult(BindOutcome outcome, SpiritProfile profile) {
        public boolean isSuccess() {
            return outcome == BindOutcome.SUCCESS;
        }
    }

    public record MigrationReport(
        int totalScanned,
        int mappedCount,
        int unmappedCount,
        int skippedCount,
        Map<String, Integer> legacyCounts,
        boolean alreadyCompleted
    ) {
    }

    private final DatabaseManager db;
    private final Logger logger;
    private final Map<UUID, SpiritProfile> cache = new ConcurrentHashMap<>();
    private final Map<UUID, ReentrantLock> bindingLocks = new ConcurrentHashMap<>();

    public SpiritProfileManager(TripMonogatariPlugin plugin, DatabaseManager db) {
        this(db, plugin.getLogger());
    }

    public SpiritProfileManager(DatabaseManager db, Logger logger) {
        this.db = Objects.requireNonNull(db, "db");
        this.logger = logger != null ? logger : Logger.getLogger("TripMonogatari-Spirit");
    }

    // =========================================================================
    // Scoped custom_data component matchers (immune to Anvil renames / books)
    // =========================================================================

    static String extractCustomDataBlock(String raw) {
        if (raw == null || raw.isEmpty()) {
            return null;
        }
        int idx = raw.indexOf(CUSTOM_DATA_PREFIX);
        if (idx < 0) {
            return null;
        }
        int pos = idx + CUSTOM_DATA_PREFIX.length();
        while (pos < raw.length() && Character.isWhitespace(raw.charAt(pos))) {
            pos++;
        }
        if (pos >= raw.length() || raw.charAt(pos) != '{') {
            return null;
        }
        int start = pos;
        int depth = 0;
        char quoteChar = 0;
        for (int i = start; i < raw.length(); i++) {
            char c = raw.charAt(i);
            if (quoteChar != 0) {
                if (c == '\\' && i + 1 < raw.length()) {
                    i++;
                } else if (c == quoteChar) {
                    quoteChar = 0;
                }
            } else {
                if (c == '"' || c == '\'') {
                    quoteChar = c;
                } else if (c == '{') {
                    depth++;
                } else if (c == '}') {
                    depth--;
                    if (depth == 0) {
                        return raw.substring(start, i + 1);
                    }
                }
            }
        }
        return null;
    }

    public static Optional<SpiritElement> extractSpiritSoulElement(String componentString) {
        String customData = extractCustomDataBlock(componentString);
        if (customData == null) {
            return Optional.empty();
        }
        Matcher matcher = SPIRIT_SOUL_PATTERN.matcher(customData);
        if (!matcher.find()) {
            return Optional.empty();
        }
        return SpiritElement.fromName(matcher.group(1));
    }

    public static boolean isValidSpiritSoulComponentString(String componentString) {
        return extractSpiritSoulElement(componentString).isPresent();
    }

    public static boolean isValidSpiritSoulComponentString(String componentString, SpiritElement expectedElement) {
        if (expectedElement == null) {
            return false;
        }
        return extractSpiritSoulElement(componentString)
            .map(found -> found == expectedElement)
            .orElse(false);
    }

    public static boolean isBendingGemComponentString(String componentString) {
        String customData = extractCustomDataBlock(componentString);
        if (customData == null) {
            return false;
        }
        Matcher matcher = BENDING_SKILL_PATTERN.matcher(customData);
        if (!matcher.find()) {
            return false;
        }
        String strVal = matcher.group(1);
        if (strVal != null) {
            return !strVal.isBlank() && !"false".equalsIgnoreCase(strVal) && !"0".equals(strVal);
        }
        return matcher.group(2) != null;
    }

    public static OptionalInt extractBendingSkillSlot(String componentString, SpiritElement element) {
        if (element == null) {
            return OptionalInt.empty();
        }
        String customData = extractCustomDataBlock(componentString);
        if (customData == null) {
            return OptionalInt.empty();
        }
        Matcher matcher = BENDING_SKILL_PATTERN.matcher(customData);
        if (!matcher.find()) {
            return OptionalInt.empty();
        }
        String value = matcher.group(1);
        if (value == null) {
            return OptionalInt.empty();
        }
        String norm = value.trim().toLowerCase(Locale.ROOT);
        String prefix = element.key + "_";
        if (!norm.startsWith(prefix)) {
            return OptionalInt.empty();
        }
        String suffix = norm.substring(prefix.length());
        return switch (suffix) {
            case "1", "01" -> OptionalInt.of(1);
            case "2", "02" -> OptionalInt.of(2);
            case "3", "03" -> OptionalInt.of(3);
            default -> OptionalInt.empty();
        };
    }

    public static Set<SpiritElement> extractCompletedTrialElements(Set<String> tags) {
        if (tags == null || tags.isEmpty()) {
            return Set.of();
        }
        EnumSet<SpiritElement> completed = EnumSet.noneOf(SpiritElement.class);
        for (String tag : tags) {
            if (tag != null && tag.length() > TRIAL_DONE_TAG_PREFIX.length()
                && tag.regionMatches(true, 0, TRIAL_DONE_TAG_PREFIX, 0, TRIAL_DONE_TAG_PREFIX.length())) {
                String elemPart = tag.substring(TRIAL_DONE_TAG_PREFIX.length());
                SpiritElement.fromName(elemPart).ifPresent(completed::add);
            }
        }
        return completed;
    }

    public static Optional<SpiritElement> extractPedestalElement(Set<String> tags) {
        if (tags == null || tags.isEmpty()) {
            return Optional.empty();
        }
        for (String tag : tags) {
            if (tag != null && tag.length() > PEDESTAL_TAG_PREFIX.length()
                && tag.regionMatches(true, 0, PEDESTAL_TAG_PREFIX, 0, PEDESTAL_TAG_PREFIX.length())) {
                Optional<SpiritElement> parsed = SpiritElement.fromName(tag.substring(PEDESTAL_TAG_PREFIX.length()));
                if (parsed.isPresent()) {
                    return parsed;
                }
            }
        }
        return Optional.empty();
    }

    public static Optional<SpiritElement> getSpiritSoulElement(ItemStack item) {
        if (item == null || item.getType().isAir() || !item.hasItemMeta()) {
            return Optional.empty();
        }
        return extractSpiritSoulElement(item.getItemMeta().getAsComponentString());
    }

    public static boolean isSpiritSoul(ItemStack item) {
        return getSpiritSoulElement(item).isPresent();
    }

    public static boolean isSpiritSoul(ItemStack item, SpiritElement expected) {
        return expected != null && getSpiritSoulElement(item).map(e -> e == expected).orElse(false);
    }

    public static boolean isBendingSkillGem(ItemStack item) {
        if (item == null || item.getType().isAir() || !item.hasItemMeta()) {
            return false;
        }
        return isBendingGemComponentString(item.getItemMeta().getAsComponentString());
    }

    public static boolean isElementFocusComponentString(String componentString) {
        String customData = extractCustomDataBlock(componentString);
        return customData != null && ELEMENT_FOCUS_PATTERN.matcher(customData).find();
    }

    public static boolean isElementFocus(ItemStack item) {
        if (item == null || item.getType().isAir() || !item.hasItemMeta()) {
            return false;
        }
        return isElementFocusComponentString(item.getItemMeta().getAsComponentString());
    }

    public static boolean isProtectedSpiritItem(ItemStack item) {
        return isSpiritSoul(item) || isBendingSkillGem(item) || isElementFocus(item);
    }

    // =========================================================================
    // Controlled Non-Destructive 9 -> 4 Legacy Migration (Spec Section 9.3)
    // =========================================================================

    public MigrationReport migrateLegacyProfilesIfNeeded() {
        MigrationReport report = db.callSync(conn -> {
            String done = DatabaseManager.readMeta(conn, MIGRATION_META_KEY);
            if ("completed".equalsIgnoreCase(done)) {
                return new MigrationReport(0, 0, 0, 0, Map.of(), true);
            }
            if (!tableExists(conn, "player_profiles")) {
                writeMeta(conn, MIGRATION_META_KEY, "completed");
                writeMeta(conn, MIGRATION_SNAPSHOT_KEY, "ts=" + System.currentTimeMillis() + ";no_legacy_table");
                return new MigrationReport(0, 0, 0, 0, Map.of(), false);
            }

            boolean prevAutoCommit = conn.getAutoCommit();
            conn.setAutoCommit(false);
            try {
                Map<String, Integer> legacyCounts = new LinkedHashMap<>();
                int totalScanned = 0;
                int mappedCount = 0;
                int unmappedCount = 0;
                int skippedCount = 0;
                long now = System.currentTimeMillis();

                try (PreparedStatement select = conn.prepareStatement(
                    "SELECT player_uuid, element, element_awakened_at FROM player_profiles"
                ); ResultSet rs = select.executeQuery()) {
                    while (rs.next()) {
                        totalScanned++;
                        String rawUuid = rs.getString("player_uuid");
                        String rawElem = rs.getString("element");
                        long awakenedAt = rs.getLong("element_awakened_at");
                        if (rawUuid == null || rawUuid.isBlank()) {
                            skippedCount++;
                            continue;
                        }
                        UUID uuid;
                        try {
                            uuid = UUID.fromString(rawUuid.trim());
                        } catch (IllegalArgumentException ex) {
                            skippedCount++;
                            continue;
                        }
                        if (rawElem == null || rawElem.isBlank()) {
                            skippedCount++;
                            continue;
                        }
                        String normLegacy = rawElem.trim().toUpperCase(Locale.ROOT);
                        legacyCounts.merge(normLegacy, 1, Integer::sum);

                        // Never overwrite an already-present spirit_profiles row
                        if (loadFromConn(conn, uuid) != null) {
                            skippedCount++;
                            continue;
                        }

                        Optional<SpiritElement> mapped = SpiritElement.mapLegacyElement(normLegacy);
                        if (mapped.isPresent()) {
                            SpiritElement target = mapped.get();
                            SpiritProfile migrated = new SpiritProfile(
                                uuid,
                                target,
                                null,
                                SpiritProfile.ElementSource.LEGACY_MIGRATION,
                                null,
                                SpiritProfile.TrialState.NOT_STARTED,
                                SpiritProfile.TrialState.NOT_STARTED,
                                SpiritProfile.TrialState.NOT_STARTED,
                                SpiritProfile.TrialState.NOT_STARTED,
                                awakenedAt > 0 ? awakenedAt : now,
                                false
                            );
                            upsertProfile(conn, migrated);
                            insertAudit(conn, uuid, "SYSTEM:MIGRATION_9_TO_4", "LEGACY_MIGRATION_MAPPED", normLegacy, target.name(), now);
                            mappedCount++;
                        } else {
                            SpiritProfile unmapped = new SpiritProfile(
                                uuid,
                                null,
                                normLegacy,
                                null,
                                null,
                                SpiritProfile.TrialState.NOT_STARTED,
                                SpiritProfile.TrialState.NOT_STARTED,
                                SpiritProfile.TrialState.NOT_STARTED,
                                SpiritProfile.TrialState.NOT_STARTED,
                                0L,
                                true
                            );
                            upsertProfile(conn, unmapped);
                            insertAudit(conn, uuid, "SYSTEM:MIGRATION_9_TO_4", "LEGACY_MIGRATION_UNMAPPED", normLegacy, SpiritElement.LEGACY_UNMAPPED, now);
                            unmappedCount++;
                        }
                    }
                }

                String snapshot = "ts=" + now
                    + ";scanned=" + totalScanned
                    + ";mapped=" + mappedCount
                    + ";unmapped=" + unmappedCount
                    + ";skipped=" + skippedCount
                    + ";counts=" + legacyCounts;
                writeMeta(conn, MIGRATION_SNAPSHOT_KEY, snapshot);
                writeMeta(conn, MIGRATION_META_KEY, "completed");
                conn.commit();
                return new MigrationReport(
                    totalScanned,
                    mappedCount,
                    unmappedCount,
                    skippedCount,
                    Collections.unmodifiableMap(legacyCounts),
                    false
                );
            } catch (SQLException ex) {
                try {
                    conn.rollback();
                } catch (SQLException suppressed) {
                    ex.addSuppressed(suppressed);
                }
                throw ex;
            } finally {
                conn.setAutoCommit(prevAutoCommit);
            }
        });

        if (!report.alreadyCompleted()) {
            logger.info("[SpiritMigration 9->4] Completed cleanly (player_profiles preserved): scanned="
                + report.totalScanned()
                + ", mapped=" + report.mappedCount()
                + ", unmapped=" + report.unmappedCount()
                + ", skipped=" + report.skippedCount()
                + ", counts=" + report.legacyCounts());
        }
        return report;
    }

    // =========================================================================
    // Cache & SQLite Persistence
    // =========================================================================

    public SpiritProfile getCached(UUID uuid) {
        return cache.get(uuid);
    }

    public void evictFromCache(UUID uuid) {
        cache.remove(uuid);
    }

    public CompletableFuture<SpiritProfile> loadOrCreateAsync(UUID uuid) {
        return db.queryAsync(conn -> {
            try {
                return loadFromConn(conn, uuid);
            } catch (SQLException ex) {
                logger.warning("Failed to load spirit profile " + uuid + ": " + ex.getMessage());
                return null;
            }
        }).thenApply(loaded -> {
            SpiritProfile result = loaded != null ? loaded : SpiritProfile.empty(uuid);
            cache.put(uuid, result);
            return result;
        });
    }

    public SpiritProfile getOrLoadSync(UUID uuid) {
        SpiritProfile loaded = db.callSync(conn -> {
            SpiritProfile found = loadFromConn(conn, uuid);
            return found != null ? found : SpiritProfile.empty(uuid);
        });
        cache.put(uuid, loaded);
        return loaded;
    }

    public SpiritProfile recordTrialCompleted(UUID uuid, SpiritElement element, String actor) {
        Objects.requireNonNull(uuid, "uuid");
        Objects.requireNonNull(element, "element");
        ReentrantLock lock = bindingLocks.computeIfAbsent(uuid, k -> new ReentrantLock());
        lock.lock();
        try {
            SpiritProfile updated = db.callSync(conn -> {
                SpiritProfile current = loadFromConn(conn, uuid);
                if (current == null) {
                    current = SpiritProfile.empty(uuid);
                }
                if (current.trialProgress(element) == SpiritProfile.TrialState.COMPLETED) {
                    return current;
                }
                SpiritProfile next = current.withTrialProgress(element, SpiritProfile.TrialState.COMPLETED);
                boolean prevAutoCommit = conn.getAutoCommit();
                conn.setAutoCommit(false);
                try {
                    upsertProfile(conn, next);
                    insertAudit(
                        conn,
                        uuid,
                        actor != null ? actor : "DATAPACK:TRIAL",
                        "SPIRIT_TRIAL_COMPLETED",
                        current.trialProgress(element).name(),
                        element.name() + ":COMPLETED",
                        System.currentTimeMillis()
                    );
                    conn.commit();
                    return next;
                } catch (SQLException ex) {
                    conn.rollback();
                    throw ex;
                } finally {
                    conn.setAutoCommit(prevAutoCommit);
                }
            });
            cache.put(uuid, updated);
            return updated;
        } finally {
            lock.unlock();
        }
    }

    // =========================================================================
    // Atomic Spirit Soul Binding (Spec Section 5.2)
    // =========================================================================

    public BindResult bindElementAtomically(Player player, SpiritElement targetElement, ItemStack heldSoul) {
        Objects.requireNonNull(player, "player");
        Objects.requireNonNull(targetElement, "targetElement");

        String heldComponentString = (heldSoul != null && !heldSoul.getType().isAir() && heldSoul.hasItemMeta())
            ? heldSoul.getItemMeta().getAsComponentString()
            : null;
        boolean hasDatapackTrialTag = extractCompletedTrialElements(player.getScoreboardTags()).contains(targetElement);

        return bindElementAtomically(
            player.getUniqueId(),
            player.getName(),
            targetElement,
            heldComponentString,
            hasDatapackTrialTag,
            () -> consumeOneMatchingSpiritSoul(player, targetElement),
            () -> {
                syncElementScoreboard(player, targetElement);
                grantBendingSkillGems(player, targetElement);
            }
        );
    }

    /**
     * Core atomic binding transaction with per-UUID lock, SQLite-first persistence,
     * post-DB soul consumption, and synchronous rollback if item removal fails.
     */
    public BindResult bindElementAtomically(
        UUID uuid,
        String playerName,
        SpiritElement targetElement,
        String heldSoulComponentString,
        boolean hasDatapackTrialDoneTag,
        BooleanSupplier consumeOneSoul,
        Runnable postBindSync
    ) {
        Objects.requireNonNull(uuid, "uuid");
        Objects.requireNonNull(targetElement, "targetElement");
        Objects.requireNonNull(consumeOneSoul, "consumeOneSoul");

        ReentrantLock lock = bindingLocks.computeIfAbsent(uuid, k -> new ReentrantLock());
        if (!lock.tryLock()) {
            return new BindResult(BindOutcome.BUSY_CONCURRENT_BIND, cache.getOrDefault(uuid, SpiritProfile.empty(uuid)));
        }
        try {
            if (!isValidSpiritSoulComponentString(heldSoulComponentString, targetElement)) {
                return new BindResult(BindOutcome.INVALID_SOUL_ITEM, getOrLoadSync(uuid));
            }

            SpiritProfile previous = getOrLoadSync(uuid);
            if (previous.element() != null) {
                BindOutcome outcome = previous.element() == targetElement
                    ? BindOutcome.ALREADY_BOUND_SAME
                    : BindOutcome.ALREADY_BOUND_OTHER;
                return new BindResult(outcome, previous);
            }

            boolean trialDone = previous.trialProgress(targetElement) == SpiritProfile.TrialState.COMPLETED
                || hasDatapackTrialDoneTag;
            if (!trialDone) {
                return new BindResult(BindOutcome.TRIAL_NOT_COMPLETED, previous);
            }

            long now = System.currentTimeMillis();
            SpiritProfile bound = previous.withBoundElement(
                targetElement,
                SpiritProfile.ElementSource.SPIRIT_TRIAL,
                targetElement,
                now
            );
            String actor = "SPIRIT_RITUAL:" + (playerName != null ? playerName : uuid);
            String oldVal = previous.legacyElement() != null ? "LEGACY:" + previous.legacyElement() : "NONE";

            // Step 1: Persist to SQLite synchronously inside a transaction FIRST
            boolean persisted;
            try {
                persisted = db.callSync(conn -> {
                    boolean prevAutoCommit = conn.getAutoCommit();
                    conn.setAutoCommit(false);
                    try {
                        SpiritProfile latest = loadFromConn(conn, uuid);
                        if (latest != null && latest.element() != null) {
                            conn.rollback();
                            return false;
                        }
                        upsertProfile(conn, bound);
                        insertAudit(conn, uuid, actor, "BIND_SPIRIT_SOUL", oldVal, targetElement.name(), now);
                        conn.commit();
                        return true;
                    } catch (SQLException ex) {
                        conn.rollback();
                        throw ex;
                    } finally {
                        conn.setAutoCommit(prevAutoCommit);
                    }
                });
            } catch (RuntimeException ex) {
                logger.severe("SQLite failure during Spirit Soul binding for " + uuid + ": " + ex.getMessage());
                return new BindResult(BindOutcome.DB_ERROR, previous);
            }

            if (!persisted) {
                SpiritProfile refreshed = getOrLoadSync(uuid);
                BindOutcome outcome = refreshed.element() == targetElement
                    ? BindOutcome.ALREADY_BOUND_SAME
                    : BindOutcome.ALREADY_BOUND_OTHER;
                return new BindResult(outcome, refreshed);
            }

            // Step 2: Remove exactly 1 Spirit Soul; roll back SQLite cleanly if removal fails
            boolean consumed;
            try {
                consumed = consumeOneSoul.getAsBoolean();
            } catch (RuntimeException ex) {
                logger.warning("Exception consuming Spirit Soul for " + uuid + ": " + ex.getMessage());
                consumed = false;
            }

            if (!consumed) {
                rollbackBinding(uuid, previous, actor, targetElement);
                cache.put(uuid, previous);
                return new BindResult(BindOutcome.SOUL_CONSUME_FAILED_ROLLED_BACK, previous);
            }

            // Step 3: Commit in-memory cache & sync Datapack scoreboard + 3 Hotbar Bending Skill Gems
            cache.put(uuid, bound);
            if (postBindSync != null) {
                postBindSync.run();
            }
            return new BindResult(BindOutcome.SUCCESS, bound);
        } finally {
            lock.unlock();
        }
    }

    private void rollbackBinding(UUID uuid, SpiritProfile previous, String actor, SpiritElement attempted) {
        try {
            db.callSync(conn -> {
                boolean prevAutoCommit = conn.getAutoCommit();
                conn.setAutoCommit(false);
                try {
                    upsertProfile(conn, previous);
                    insertAudit(
                        conn,
                        uuid,
                        actor,
                        "BIND_SPIRIT_SOUL_ROLLBACK",
                        attempted.name(),
                        previous.element() != null ? previous.element().name() : "NONE",
                        System.currentTimeMillis()
                    );
                    conn.commit();
                    return null;
                } catch (SQLException ex) {
                    conn.rollback();
                    throw ex;
                } finally {
                    conn.setAutoCommit(prevAutoCommit);
                }
            });
        } catch (RuntimeException ex) {
            logger.severe("CRITICAL: Failed to roll back Spirit Soul binding for " + uuid + ": " + ex.getMessage());
        }
    }

    private static boolean consumeOneMatchingSpiritSoul(Player player, SpiritElement targetElement) {
        if (player == null || !player.isOnline()) {
            return false;
        }
        PlayerInventory inv = player.getInventory();
        ItemStack main = inv.getItemInMainHand();
        if (isSpiritSoul(main, targetElement) && main.getAmount() >= 1) {
            if (main.getAmount() == 1) {
                inv.setItemInMainHand(null);
            } else {
                ItemStack updated = main.clone();
                updated.setAmount(main.getAmount() - 1);
                inv.setItemInMainHand(updated);
            }
            return true;
        }
        ItemStack off = inv.getItemInOffHand();
        if (isSpiritSoul(off, targetElement) && off.getAmount() >= 1) {
            if (off.getAmount() == 1) {
                inv.setItemInOffHand(null);
            } else {
                ItemStack updated = off.clone();
                updated.setAmount(off.getAmount() - 1);
                inv.setItemInOffHand(updated);
            }
            return true;
        }
        return false;
    }

    // =========================================================================
    // Admin Operations (Audited)
    // =========================================================================

    public SpiritProfile adminSetElement(UUID uuid, SpiritElement element, String actor) {
        Objects.requireNonNull(uuid, "uuid");
        Objects.requireNonNull(element, "element");
        ReentrantLock lock = bindingLocks.computeIfAbsent(uuid, k -> new ReentrantLock());
        lock.lock();
        try {
            SpiritProfile updated = db.callSync(conn -> {
                SpiritProfile current = loadFromConn(conn, uuid);
                if (current == null) {
                    current = SpiritProfile.empty(uuid);
                }
                long now = System.currentTimeMillis();
                SpiritProfile next = current.withBoundElement(
                    element,
                    SpiritProfile.ElementSource.ADMIN_OVERRIDE,
                    current.spiritSoulClaimed(),
                    now
                );
                String oldVal = current.element() != null ? current.element().name() : "NONE";
                boolean prevAutoCommit = conn.getAutoCommit();
                conn.setAutoCommit(false);
                try {
                    upsertProfile(conn, next);
                    insertAudit(conn, uuid, actor != null ? actor : "ADMIN", "ADMIN_SET_ELEMENT", oldVal, element.name(), now);
                    conn.commit();
                    return next;
                } catch (SQLException ex) {
                    conn.rollback();
                    throw ex;
                } finally {
                    conn.setAutoCommit(prevAutoCommit);
                }
            });
            cache.put(uuid, updated);
            return updated;
        } finally {
            lock.unlock();
        }
    }

    public SpiritProfile adminResetElement(UUID uuid, String actor) {
        Objects.requireNonNull(uuid, "uuid");
        ReentrantLock lock = bindingLocks.computeIfAbsent(uuid, k -> new ReentrantLock());
        lock.lock();
        try {
            SpiritProfile updated = db.callSync(conn -> {
                SpiritProfile current = loadFromConn(conn, uuid);
                if (current == null) {
                    current = SpiritProfile.empty(uuid);
                }
                long now = System.currentTimeMillis();
                SpiritProfile next = current.withResetElement();
                String oldVal = current.element() != null ? current.element().name() : "NONE";
                boolean prevAutoCommit = conn.getAutoCommit();
                conn.setAutoCommit(false);
                try {
                    upsertProfile(conn, next);
                    insertAudit(conn, uuid, actor != null ? actor : "ADMIN", "ADMIN_RESET_ELEMENT", oldVal, "NONE", now);
                    conn.commit();
                    return next;
                } catch (SQLException ex) {
                    conn.rollback();
                    throw ex;
                } finally {
                    conn.setAutoCommit(prevAutoCommit);
                }
            });
            cache.put(uuid, updated);
            return updated;
        } finally {
            lock.unlock();
        }
    }

    public boolean adminGrantSpiritSoul(Player target, SpiritElement element, String actor) {
        Objects.requireNonNull(target, "target");
        Objects.requireNonNull(element, "element");
        if (!SAFE_PLAYER_NAME.matcher(target.getName()).matches()) {
            return false;
        }
        String lootCmd = "loot give " + target.getName() + " loot trip_monogatari:item/spirit/" + element.soulItemId;
        boolean ok = Bukkit.dispatchCommand(Bukkit.getConsoleSender(), lootCmd);
        if (!ok) {
            // Fallback when Datapack loot table is not yet loaded: give valid scoped flint item
            String giveCmd = "give " + target.getName()
                + " minecraft:flint[minecraft:item_model=\"trip_monogatari:" + element.soulItemId + "\","
                + "minecraft:custom_data={\"trip_monogatari:spirit_soul\":\"" + element.name() + "\","
                + "\"trip_monogatari:item\":\"" + element.soulItemId + "\"},"
                + "minecraft:custom_name={\"text\":\"" + element.soulDisplayTitle + "\",\"italic\":false}] 1";
            ok = Bukkit.dispatchCommand(Bukkit.getConsoleSender(), giveCmd);
        }
        if (ok) {
            logAuditAsync(target.getUniqueId(), actor != null ? actor : "ADMIN", "ADMIN_GRANT_SPIRIT_SOUL", null, element.soulItemId);
        }
        return ok;
    }

    public void logAuditAsync(UUID uuid, String actor, String action, String oldValue, String newValue) {
        long now = System.currentTimeMillis();
        db.runAsync(conn -> insertAudit(conn, uuid, actor != null ? actor : "SYSTEM", action, oldValue, newValue, now));
    }

    // =========================================================================
    // Datapack Sync & Skill Gem Grant / Recovery
    // =========================================================================

    public void syncElementScoreboard(Player player, SpiritElement element) {
        if (player == null || !player.isOnline()) {
            return;
        }
        int elemId = element != null ? element.id : 0;
        var scoreboardManager = Bukkit.getScoreboardManager();
        if (scoreboardManager != null) {
            var objective = scoreboardManager.getMainScoreboard().getObjective(ELEM_ID_OBJECTIVE);
            if (objective != null) {
                objective.getScore(player.getName()).setScore(elemId);
                return;
            }
        }
        if (SAFE_PLAYER_NAME.matcher(player.getName()).matches()) {
            Bukkit.dispatchCommand(
                Bukkit.getConsoleSender(),
                "scoreboard players set " + player.getName() + " " + ELEM_ID_OBJECTIVE + " " + elemId
            );
        }
    }

    public void grantBendingSkillGems(Player player, SpiritElement element) {
        recoverMissingBendingSkillGems(player, element);
    }

    private static boolean[] gemSlots(Player player, SpiritElement element) {
        boolean[] present = new boolean[4];
        for (ItemStack item : player.getInventory().getContents()) {
            if (item == null || item.getType().isAir() || !item.hasItemMeta()) {
                continue;
            }
            OptionalInt slot = extractBendingSkillSlot(item.getItemMeta().getAsComponentString(), element);
            if (slot.isPresent()) {
                present[slot.getAsInt()] = true;
            }
        }
        return present;
    }

    static int missingGems(Player player, SpiritElement element) {
        boolean[] present = gemSlots(player, element);
        int missing = 0;
        for (int slot = 1; slot <= 3; slot++) {
            if (!present[slot]) missing++;
        }
        return missing;
    }

    public int recoverMissingBendingSkillGems(Player player, SpiritElement element) {
        if (player == null || !player.isOnline() || element == null
                || !SAFE_PLAYER_NAME.matcher(player.getName()).matches()) {
            return 0;
        }
        boolean[] present = gemSlots(player, element);
        int recovered = 0;
        for (int slot = 1; slot <= 3; slot++) {
            if (present[slot] || player.getInventory().firstEmpty() < 0) continue;
            Bukkit.dispatchCommand(Bukkit.getConsoleSender(),
                "loot give " + player.getName() + " loot trip_monogatari:item/bending/" + element.key + "_" + slot);
            // A recognized command does not guarantee a stack entered the inventory.
            if (gemSlots(player, element)[slot]) recovered++;
        }
        return recovered;
    }

    public SpiritProfile syncTrialTagsFromPlayer(Player player) {
        if (player == null) {
            return null;
        }
        Set<SpiritElement> completedTags = extractCompletedTrialElements(player.getScoreboardTags());
        SpiritProfile profile = cache.get(player.getUniqueId());
        if (completedTags.isEmpty()) {
            return profile;
        }
        for (SpiritElement elem : completedTags) {
            if (profile == null || profile.trialProgress(elem) != SpiritProfile.TrialState.COMPLETED) {
                profile = recordTrialCompleted(player.getUniqueId(), elem, "DATAPACK:TAG_SYNC");
            }
        }
        return profile;
    }

    // =========================================================================
    // SQL Helpers
    // =========================================================================

    private static boolean tableExists(Connection conn, String tableName) throws SQLException {
        try (PreparedStatement ps = conn.prepareStatement(
            "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ?"
        )) {
            ps.setString(1, tableName);
            try (ResultSet rs = ps.executeQuery()) {
                return rs.next();
            }
        }
    }

    private static void writeMeta(Connection conn, String key, String value) throws SQLException {
        try (PreparedStatement ps = conn.prepareStatement(
            "INSERT OR REPLACE INTO meta(key, value) VALUES(?, ?)"
        )) {
            ps.setString(1, key);
            ps.setString(2, value);
            ps.executeUpdate();
        }
    }

    private static SpiritProfile loadFromConn(Connection conn, UUID uuid) throws SQLException {
        try (PreparedStatement ps = conn.prepareStatement("""
            SELECT element, legacy_element, element_source, spirit_soul_claimed,
                   trial_fire, trial_water, trial_air, trial_earth,
                   awakened_at, needs_migration
            FROM spirit_profiles WHERE player_uuid = ?
            """)) {
            ps.setString(1, uuid.toString());
            try (ResultSet rs = ps.executeQuery()) {
                if (!rs.next()) {
                    return null;
                }
                return new SpiritProfile(
                    uuid,
                    SpiritElement.fromName(rs.getString("element")).orElse(null),
                    rs.getString("legacy_element"),
                    SpiritProfile.ElementSource.fromString(rs.getString("element_source")),
                    SpiritElement.fromName(rs.getString("spirit_soul_claimed")).orElse(null),
                    SpiritProfile.TrialState.fromString(rs.getString("trial_fire")),
                    SpiritProfile.TrialState.fromString(rs.getString("trial_water")),
                    SpiritProfile.TrialState.fromString(rs.getString("trial_air")),
                    SpiritProfile.TrialState.fromString(rs.getString("trial_earth")),
                    rs.getLong("awakened_at"),
                    rs.getInt("needs_migration") != 0
                );
            }
        }
    }

    private static void upsertProfile(Connection conn, SpiritProfile p) throws SQLException {
        try (PreparedStatement ps = conn.prepareStatement("""
            INSERT INTO spirit_profiles(
                player_uuid, element, legacy_element, element_source, spirit_soul_claimed,
                trial_fire, trial_water, trial_air, trial_earth,
                awakened_at, needs_migration, profile_version
            ) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 2)
            ON CONFLICT(player_uuid) DO UPDATE SET
                element = excluded.element,
                legacy_element = excluded.legacy_element,
                element_source = excluded.element_source,
                spirit_soul_claimed = excluded.spirit_soul_claimed,
                trial_fire = excluded.trial_fire,
                trial_water = excluded.trial_water,
                trial_air = excluded.trial_air,
                trial_earth = excluded.trial_earth,
                awakened_at = excluded.awakened_at,
                needs_migration = excluded.needs_migration,
                profile_version = excluded.profile_version
            """)) {
            ps.setString(1, p.uuid().toString());
            ps.setString(2, p.element() != null ? p.element().name() : null);
            ps.setString(3, p.legacyElement());
            ps.setString(4, p.elementSource() != null ? p.elementSource().name() : null);
            ps.setString(5, p.spiritSoulClaimed() != null ? p.spiritSoulClaimed().name() : null);
            ps.setString(6, p.trialFire().name());
            ps.setString(7, p.trialWater().name());
            ps.setString(8, p.trialAir().name());
            ps.setString(9, p.trialEarth().name());
            ps.setLong(10, p.awakenedAtEpochMs());
            ps.setInt(11, p.needsMigration() ? 1 : 0);
            ps.executeUpdate();
        }
    }

    private static void insertAudit(
        Connection conn,
        UUID uuid,
        String actor,
        String action,
        String oldValue,
        String newValue,
        long createdAt
    ) throws SQLException {
        try (PreparedStatement ps = conn.prepareStatement("""
            INSERT INTO profile_audit_log(player_uuid, actor, action, old_value, new_value, created_at)
            VALUES(?, ?, ?, ?, ?, ?)
            """)) {
            ps.setString(1, uuid.toString());
            ps.setString(2, actor);
            ps.setString(3, action);
            ps.setString(4, oldValue);
            ps.setString(5, newValue);
            ps.setLong(6, createdAt);
            ps.executeUpdate();
        }
    }
}
