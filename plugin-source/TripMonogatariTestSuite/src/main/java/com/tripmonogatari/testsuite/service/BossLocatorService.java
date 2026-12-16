package com.tripmonogatari.testsuite.service;

import com.tripmonogatari.testsuite.TripMonogatariTestSuitePlugin;
import com.tripmonogatari.testsuite.model.ScenarioDefinition;
import com.tripmonogatari.testsuite.model.TestEnums.AssertionStatus;
import com.tripmonogatari.testsuite.model.TestEnums.Severity;
import com.tripmonogatari.testsuite.model.TestRecords.AssertionRecord;
import com.tripmonogatari.testsuite.model.TestRecords.EventRecord;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog.BossEntry;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog.SpawnMode;
import com.tripmonogatari.testsuite.scenario.ScenarioActionRegistry;
import com.tripmonogatari.testsuite.session.TestSession;
import com.tripmonogatari.testsuite.session.TestSession.EntityAnchor;
import io.papermc.paper.registry.RegistryAccess;
import io.papermc.paper.registry.RegistryKey;
import io.papermc.paper.registry.tag.TagKey;
import net.kyori.adventure.key.Key;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.event.ClickEvent;
import net.kyori.adventure.text.event.HoverEvent;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.Registry;
import org.bukkit.World;
import org.bukkit.World.Environment;
import org.bukkit.block.Block;
import org.bukkit.enchantments.Enchantment;
import org.bukkit.entity.Entity;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.entity.Tameable;
import org.bukkit.entity.Villager;
import org.bukkit.generator.structure.Structure;
import org.bukkit.inventory.ItemStack;
import org.bukkit.potion.PotionEffect;
import org.bukkit.potion.PotionEffectType;
import org.bukkit.scoreboard.Objective;
import org.bukkit.scoreboard.Score;
import org.bukkit.scoreboard.Scoreboard;
import org.bukkit.util.StructureSearchResult;

import java.util.ArrayList;
import java.util.Collection;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

/**
 * Locates REAL worldgen Boss Sanctuaries & Structure Guardian locations across Overworld/Nether/End,
 * computes safe landing coordinates (Nether lava/roof-safe, End void-safe), delivers Summon Relics
 * & Sanctuary Maps, runs Boss VFX previews, and hands out QA combat kits.
 */
public final class BossLocatorService {

    private static final int DEFAULT_SEARCH_RADIUS_CHUNKS = 100;
    private static final int END_SEARCH_RADIUS_CHUNKS = 120;

    public static final String CFG_OBJECTIVE = "tm.cfg";
    public static final String BOSS_BACKEND_ENTRY = "#boss_backend";
    public static final String DP_BOSS_DESPAWN_ALL_CMD = "function trip_monogatari:dp_boss/despawn_all";

    private static final Set<String> DP_AUX_TAGS = Set.of("tm.dp_boss_core", "tm.dp_hitbox", "tm.dp_rig", "trip_boss");

    private final TripMonogatariTestSuitePlugin plugin;

    public BossLocatorService(TripMonogatariTestSuitePlugin plugin) {
        this.plugin = plugin;
    }

    /**
     * Resolves the target dimension, locates the real nearest structure in `#trip_monogatari:boss_loc/<bossId>`,
     * loads its chunk asynchronously, finds a safe landing spot, teleports the tester, and sends clickable QA actions.
     */
    public void locateAndTeleport(Player player, BossEntry boss) {
        World targetWorld = resolveTargetWorld(boss);
        if (targetWorld == null) {
            player.sendMessage(Component.text(
                "✖ Không tìm thấy thế giới '" + boss.worldName() + "' cho Boss " + boss.displayName() + ".",
                NamedTextColor.RED
            ));
            return;
        }

        player.sendMessage(Component.text(
            "✦ Đang dò tìm công trình thật cho " + boss.displayName() + " trong " + boss.worldDisplayName()
                + " (" + boss.structureTag() + ")...",
            NamedTextColor.AQUA
        ));

        Location searchOrigin = resolveSearchOrigin(player, targetWorld);
        int radiusChunks = targetWorld.getEnvironment() == Environment.THE_END
            ? END_SEARCH_RADIUS_CHUNKS
            : DEFAULT_SEARCH_RADIUS_CHUNKS;

        // Run search on next tick so progress message flushes to the client immediately.
        Bukkit.getScheduler().runTask(plugin, () -> {
            if (!player.isOnline()) return;

            StructureSearchResult best = findNearestMatchingStructure(targetWorld, searchOrigin, boss, radiusChunks);
            if (best == null) {
                handleStructureNotFound(player, targetWorld, searchOrigin, boss, radiusChunks);
                return;
            }

            Location rawLoc = best.getLocation();
            String matchedStructId = resolveStructureKeyString(best.getStructure());
            int chunkX = rawLoc.getBlockX() >> 4;
            int chunkZ = rawLoc.getBlockZ() >> 4;

            targetWorld.getChunkAtAsync(chunkX, chunkZ, true).thenAccept(chunk ->
                Bukkit.getScheduler().runTask(plugin, () -> {
                    if (!player.isOnline()) return;

                    boolean underwaterBoss = "hullbreaker".equals(boss.bossId());
                    Location safeLoc = findSafeLandingLocation(targetWorld, rawLoc.getBlockX(), rawLoc.getBlockZ(), rawLoc.getBlockY(), underwaterBoss);
                    player.teleport(safeLoc);

                    if (underwaterBoss) {
                        player.addPotionEffect(new PotionEffect(PotionEffectType.WATER_BREATHING, 20 * 180, 0, false, false));
                        player.addPotionEffect(new PotionEffect(PotionEffectType.NIGHT_VISION, 20 * 180, 0, false, false));
                    }

                    recordTeleportTelemetry(player, boss, matchedStructId, safeLoc, true);
                    sendPostTeleportGuidance(player, boss, matchedStructId, safeLoc);
                })
            );
        });
    }

    /**
     * Previews Phase 2 + Cast Signature + Phase 3 VFX right in front of the tester.
     * Uses `trip_monogatari:boss_engine/vfx_showcase` if installed; otherwise sequences
     * `vfx/<vfxId>/phase_2`, `cast_signature`, and `phase_3` cleanly via scheduler.
     */
    public void previewBossVfx(Player player, BossEntry boss, String explicitVfxId) {
        String vfxId = (explicitVfxId != null && !explicitVfxId.isBlank()) ? explicitVfxId : boss.vfxBossId();
        Location anchor = ScenarioActionRegistry.computeSafeSpawnAnchor(player);
        String dimKey = worldDimensionKey(anchor.getWorld());
        float yaw = anchor.getYaw();

        player.sendMessage(Component.text(
            "✦ Đang trình chiếu VFX cho " + boss.displayName() + " (vfxId=" + vfxId + ") tại 6 block phía trước...",
            NamedTextColor.LIGHT_PURPLE
        ));

        String showcaseCmd = String.format(
            Locale.ROOT,
            "execute in %s positioned %.2f %.2f %.2f rotated %.1f 0 run function trip_monogatari:boss_engine/vfx_showcase {boss:\"%s\"}",
            dimKey, anchor.getX(), anchor.getY(), anchor.getZ(), yaw, vfxId
        );
        boolean showcaseOk = Bukkit.dispatchCommand(Bukkit.getConsoleSender(), showcaseCmd);
        if (!showcaseOk) {
            // Clean fallback: sequence all 3 signature VFX functions directly
            dispatchVfxFunction(player, dimKey, anchor, yaw, vfxId, "phase_2", "▶ [1/3] Phase 2 Transition VFX");
            Bukkit.getScheduler().runTaskLater(plugin, () -> {
                if (player.isOnline()) {
                    dispatchVfxFunction(player, dimKey, anchor, yaw, vfxId, "cast_signature", "▶ [2/3] Cast Signature VFX");
                }
            }, 30L);
            Bukkit.getScheduler().runTaskLater(plugin, () -> {
                if (player.isOnline()) {
                    dispatchVfxFunction(player, dimKey, anchor, yaw, vfxId, "phase_3", "▶ [3/3] Phase 3 Enrage VFX");
                }
            }, 60L);
        }

        if ("witch_sister".equals(boss.bossId())) {
            player.sendMessage(Component.text("• Xem thêm VFX các chị em: ", NamedTextColor.GRAY)
                .append(chatBtn("[Kaidaia]", "/tmtest vfx witch_kaidaia", "VFX Witch Kaidaia", NamedTextColor.LIGHT_PURPLE))
                .append(Component.text(" "))
                .append(chatBtn("[Malificaia]", "/tmtest vfx witch_malificaia", "VFX Witch Malificaia", NamedTextColor.DARK_PURPLE))
                .append(Component.text(" "))
                .append(chatBtn("[Sylvanaia]", "/tmtest vfx witch_sylvanaia", "VFX Witch Sylvanaia", NamedTextColor.GREEN)));
        }

        plugin.getSessionManager().getActiveSession().ifPresent(s ->
            s.recordEvent("INFO", "VFX", "BOSS_VFX_PREVIEWED", player.getUniqueId().toString(),
                anchor.getWorld().getName(), "Previewed Boss VFX " + vfxId,
                Map.of("boss_id", boss.bossId(), "vfx_id", vfxId, "used_showcase_fn", showcaseOk))
        );
    }

    /**
     * Gives a complete Boss QA testing kit: Netherite gear, Shield, Bow, Golden Apples, Milk,
     * a custom datapack weapon, and all 6 Sanctuary Summon Relics.
     */
    public void giveTestKit(Player player) {
        ItemStack helm = enchant(new ItemStack(Material.NETHERITE_HELMET), Map.of(Enchantment.PROTECTION, 4, Enchantment.UNBREAKING, 3));
        ItemStack chest = enchant(new ItemStack(Material.NETHERITE_CHESTPLATE), Map.of(Enchantment.PROTECTION, 4, Enchantment.UNBREAKING, 3));
        ItemStack legs = enchant(new ItemStack(Material.NETHERITE_LEGGINGS), Map.of(Enchantment.PROTECTION, 4, Enchantment.UNBREAKING, 3));
        ItemStack boots = enchant(new ItemStack(Material.NETHERITE_BOOTS), Map.of(Enchantment.PROTECTION, 4, Enchantment.UNBREAKING, 3));
        ItemStack sword = enchant(new ItemStack(Material.NETHERITE_SWORD), Map.of(Enchantment.SHARPNESS, 5, Enchantment.UNBREAKING, 3));
        ItemStack shield = enchant(new ItemStack(Material.SHIELD), Map.of(Enchantment.UNBREAKING, 3));
        ItemStack bow = enchant(new ItemStack(Material.BOW), Map.of(Enchantment.POWER, 5, Enchantment.INFINITY, 1, Enchantment.UNBREAKING, 3));

        player.getInventory().addItem(
            helm, chest, legs, boots, sword, shield, bow,
            new ItemStack(Material.ARROW, 1),
            new ItemStack(Material.GOLDEN_APPLE, 16),
            new ItemStack(Material.COOKED_BEEF, 32),
            new ItemStack(Material.MILK_BUCKET, 1)
        );

        // Give custom boss weapon + all 6 Summon Relics via verified datapack loot tables
        Bukkit.dispatchCommand(Bukkit.getConsoleSender(),
            "loot give " + player.getName() + " loot trip_monogatari:item/weapon/tremor_creation_splitter");
        for (BossEntry altar : BossLocationCatalog.sanctuaryAltars()) {
            if (altar.summonRelicLoot() != null) {
                Bukkit.dispatchCommand(Bukkit.getConsoleSender(),
                    "loot give " + player.getName() + " loot " + altar.summonRelicLoot());
            }
        }

        player.sendMessage(Component.text("✔ Đã phát Bộ Kit Test Boss (Giáp/Kiếm Netherite + Cung + Táo Vàng + Sữa + Vũ Khí Custom + 6 Vật Triệu Hồi)!", NamedTextColor.GREEN));
    }

    /**
     * Places a Sanctuary Summon Altar at the player's current location via datapack function.
     */
    public void placeSanctuaryAltar(Player player, BossEntry boss) {
        String fn = boss.altarPlaceFunction();
        if (fn == null) {
            player.sendMessage(Component.text("✖ Boss '" + boss.bossId() + "' là Thủ Hộ Công Trình, không dùng Bàn Tế Triệu Hồi. Dùng /tmtest guardian " + boss.bossId(), NamedTextColor.RED));
            return;
        }
        String cmd = "execute as " + player.getName() + " at @s run function " + fn;
        Bukkit.dispatchCommand(Bukkit.getConsoleSender(), cmd);
        player.sendMessage(Component.text("✔ Đã đặt Bàn Tế Triệu Hồi cho " + boss.displayName() + " ngay trước mặt bạn! Hãy ném (Q) Vật Triệu Hồi lên bàn tế.", NamedTextColor.GREEN));
    }

    /**
     * Triggers a Structure Guardian boss spawn at the player's current location via datapack function.
     */
    public void triggerStructureGuardian(Player player, BossEntry boss) {
        String fn = boss.structureExecFunction();
        if (fn == null) {
            player.sendMessage(Component.text("✖ Boss '" + boss.bossId() + "' dùng Bàn Tế Triệu Hồi. Dùng /tmtest altar " + boss.bossId(), NamedTextColor.RED));
            return;
        }
        String cmd = "execute as " + player.getName() + " at @s run function " + fn;
        Bukkit.dispatchCommand(Bukkit.getConsoleSender(), cmd);
        player.sendMessage(Component.text("✔ Đã kích hoạt Thủ Hộ Công Trình: " + boss.displayName() + " tại vị trí của bạn!", NamedTextColor.GREEN));
    }

    // =========================================================================
    // WAVE B DUAL-BACKEND SUPPORT (DATAPACK BOSS ENGINE vs LEGACY MYTHICMOBS)
    // =========================================================================

    /**
     * Evaluates `#boss_backend` score semantics: unset or non-zero => Datapack Boss Engine (`1`),
     * explicit `0` => Legacy MythicMobs/BetterModel rollback.
     */
    public static boolean isDatapackBackendScore(boolean scoreSet, int scoreValue) {
        return !scoreSet || scoreValue != 0;
    }

    /**
     * Returns true when `#boss_backend` in scoreboard `tm.cfg` selects the Datapack Boss Engine.
     */
    public boolean isDatapackBossBackend() {
        Scoreboard sb = Bukkit.getScoreboardManager().getMainScoreboard();
        Objective cfg = sb.getObjective(CFG_OBJECTIVE);
        if (cfg == null) {
            return true;
        }
        Score score = cfg.getScore(BOSS_BACKEND_ENTRY);
        return isDatapackBackendScore(score.isScoreSet(), score.getScore());
    }

    /**
     * Switches `#boss_backend` in `tm.cfg` between Datapack Boss Engine (`1`) and MythicMobs rollback (`0`).
     */
    public boolean setBossBackend(boolean datapack) {
        Scoreboard sb = Bukkit.getScoreboardManager().getMainScoreboard();
        if (sb.getObjective(CFG_OBJECTIVE) == null) {
            Bukkit.dispatchCommand(Bukkit.getConsoleSender(), "scoreboard objectives add " + CFG_OBJECTIVE + " dummy");
        }
        return Bukkit.dispatchCommand(Bukkit.getConsoleSender(), buildBackendToggleCommand(datapack));
    }

    /**
     * Dispatches `function trip_monogatari:dp_boss/despawn_all` to clean up Datapack boss cores, rigs, and hitboxes.
     */
    public boolean despawnAllDatapackBosses() {
        return Bukkit.dispatchCommand(Bukkit.getConsoleSender(), DP_BOSS_DESPAWN_ALL_CMD);
    }

    /**
     * Spawns a cataloged Boss via the 100% Datapack Boss Engine (`trip_monogatari:dp_boss/spawn/<bossId>`)
     * at a safe anchor in front of the tester, and registers spawned cores/rigs/hitboxes with the TestSession.
     */
    public AssertionRecord spawnDatapackBoss(TestSession session, Player actor, BossEntry boss) {
        long t0 = System.currentTimeMillis();
        String actorUuid = actor != null ? actor.getUniqueId().toString() : "CONSOLE";
        Location anchor = ScenarioActionRegistry.computeSafeSpawnAnchor(actor);
        String dimKey = worldDimensionKey(anchor.getWorld());

        Set<UUID> before = new HashSet<>();
        for (Entity e : anchor.getWorld().getNearbyEntities(anchor, 12, 12, 12)) {
            before.add(e.getUniqueId());
        }

        String cmd = buildDatapackSpawnCommand(dimKey, anchor.getX(), anchor.getY(), anchor.getZ(), boss.bossId());
        boolean dispatched = Bukkit.dispatchCommand(Bukkit.getConsoleSender(), cmd);

        List<LivingEntity> newlySpawnedLiving = new ArrayList<>();
        int auxTracked = 0;
        for (Entity e : anchor.getWorld().getNearbyEntities(anchor, 12, 12, 12)) {
            if (before.contains(e.getUniqueId())) continue;
            if (e instanceof Player || e instanceof Villager) continue;
            if (e instanceof Tameable t && t.isTamed()) continue;

            Location l = e.getLocation();
            EntityAnchor ea = new EntityAnchor(l.getWorld().getName(), l.getBlockX() >> 4, l.getBlockZ() >> 4);
            if (e instanceof LivingEntity le) {
                newlySpawnedLiving.add(le);
                session.registerOwnedEntity(le.getUniqueId(), ea);
            } else if (hasAnyTag(e.getScoreboardTags(), DP_AUX_TAGS)) {
                session.registerOwnedMarker(e.getUniqueId());
                auxTracked++;
            }
        }

        if (!dispatched || newlySpawnedLiving.isEmpty()) {
            Map<String, Object> actual = new LinkedHashMap<>();
            actual.put("backend", "datapack");
            actual.put("boss_id", boss.bossId());
            actual.put("command_dispatched", dispatched);
            actual.put("spawned", false);
            actual.put("aux_entities", auxTracked);
            EventRecord ev = session.recordEvent(
                "WARN", "BOSS", "DP_BOSS_SPAWN_UNVERIFIED",
                actorUuid, anchor.getWorld().getName(),
                "Dispatched Datapack boss spawn (" + boss.bossId() + ") but no eligible LivingEntity core found",
                actual
            );
            return session.recordAssertion(
                session.getScenarioId(), "manual", "boss-dp-spawn",
                Map.of("boss_id", boss.bossId(), "backend", "datapack", "spawned", true),
                actual,
                AssertionStatus.FAIL,
                List.of(ev.eventId()),
                System.currentTimeMillis() - t0,
                Severity.HIGH
            );
        }

        LivingEntity primary = newlySpawnedLiving.get(0);
        for (LivingEntity cand : newlySpawnedLiving) {
            if (cand.getScoreboardTags().contains("tm.dp_boss_core")) {
                primary = cand;
                break;
            }
            if (cand.getScoreboardTags().contains("trip_boss")) {
                primary = cand;
            }
        }

        Location pl = primary.getLocation();
        session.setActiveBoss(primary.getUniqueId(), boss.bossId(), new EntityAnchor(pl.getWorld().getName(), pl.getBlockX() >> 4, pl.getBlockZ() >> 4));

        Map<String, Object> actual = new LinkedHashMap<>();
        actual.put("backend", "datapack");
        actual.put("boss_id", boss.bossId());
        actual.put("spawned", true);
        actual.put("entity_uuid", primary.getUniqueId().toString());
        actual.put("living_count", newlySpawnedLiving.size());
        actual.put("aux_entities", auxTracked);
        EventRecord ev = session.recordEvent(
            "INFO", "BOSS", "DP_BOSS_SPAWNED",
            actorUuid, anchor.getWorld().getName(),
            "Spawned Datapack Boss " + boss.bossId() + " (living=" + newlySpawnedLiving.size() + ", aux=" + auxTracked + ")",
            actual
        );
        return session.recordAssertion(
            session.getScenarioId(), "manual", "boss-dp-spawn",
            Map.of("boss_id", boss.bossId(), "backend", "datapack", "spawned", true),
            actual,
            AssertionStatus.PASS,
            List.of(ev.eventId()),
            System.currentTimeMillis() - t0,
            Severity.INFO
        );
    }

    /**
     * Builds the Datapack Boss Engine spawn command using Locale.ROOT coordinates.
     */
    public static String buildDatapackSpawnCommand(String dimensionKey, double x, double y, double z, String bossId) {
        if (bossId == null || !ScenarioDefinition.SAFE_IDENTIFIER.matcher(bossId).matches()) {
            throw new IllegalArgumentException("Invalid bossId for Datapack spawn: " + bossId);
        }
        if (dimensionKey == null || dimensionKey.isBlank()
            || dimensionKey.indexOf(' ') >= 0
            || dimensionKey.indexOf(';') >= 0
            || dimensionKey.indexOf('\n') >= 0
            || dimensionKey.indexOf('\r') >= 0) {
            throw new IllegalArgumentException("Invalid dimension key: " + dimensionKey);
        }
        return String.format(
            Locale.ROOT,
            "execute in %s positioned %.2f %.2f %.2f run function trip_monogatari:dp_boss/spawn/%s",
            dimensionKey, x, y, z, bossId
        );
    }

    /**
     * Builds the scoreboard toggle command for `#boss_backend` in `tm.cfg` (`1` = Datapack, `0` = MythicMobs).
     */
    public static String buildBackendToggleCommand(boolean datapack) {
        return "scoreboard players set " + BOSS_BACKEND_ENTRY + " " + CFG_OBJECTIVE + " " + (datapack ? "1" : "0");
    }

    private static boolean hasAnyTag(Collection<String> entityTags, Set<String> wanted) {
        for (String tag : entityTags) {
            if (wanted.contains(tag)) return true;
        }
        return false;
    }

    // =========================================================================
    // INTERNAL STRUCTURE LOCATING & SAFE LANDING LOGIC
    // =========================================================================

    private World resolveTargetWorld(BossEntry boss) {
        World direct = Bukkit.getWorld(boss.worldName());
        if (direct != null) return direct;

        Environment wantedEnv = switch (boss.worldName()) {
            case BossLocationCatalog.WORLD_NETHER -> Environment.NETHER;
            case BossLocationCatalog.WORLD_END -> Environment.THE_END;
            default -> Environment.NORMAL;
        };
        for (World w : Bukkit.getWorlds()) {
            if (w.getEnvironment() == wantedEnv) {
                return w;
            }
        }
        return null;
    }

    private Location resolveSearchOrigin(Player player, World targetWorld) {
        if (player.getWorld().equals(targetWorld)) {
            return player.getLocation();
        }
        if (targetWorld.getEnvironment() == Environment.THE_END) {
            return new Location(targetWorld, 0.5, 80.0, 0.5);
        }
        return targetWorld.getSpawnLocation();
    }

    private StructureSearchResult findNearestMatchingStructure(World world, Location origin, BossEntry boss, int radiusChunks) {
        Registry<Structure> reg = RegistryAccess.registryAccess().getRegistry(RegistryKey.STRUCTURE);
        Set<Structure> candidates = new LinkedHashSet<>();

        // Primary: resolve real datapack tag #trip_monogatari:boss_loc/<bossId>
        TagKey<Structure> tagKey = TagKey.create(RegistryKey.STRUCTURE, Key.key(BossLocationCatalog.NAMESPACE, boss.structureTagKeyPath()));
        try {
            if (reg.hasTag(tagKey)) {
                Collection<Structure> tagged = reg.getTagValues(tagKey);
                if (tagged != null) {
                    candidates.addAll(tagged);
                }
            }
        } catch (Throwable ignored) {
            // Fall through to explicit candidate key lookup
        }

        // Secondary: look up explicit structure IDs from catalog if tag yielded nothing
        if (candidates.isEmpty()) {
            for (String structId : boss.candidateStructures()) {
                try {
                    Structure s = reg.get(Key.key(structId));
                    if (s != null) {
                        candidates.add(s);
                    }
                } catch (Throwable ignored) {}
            }
        }

        StructureSearchResult best = null;
        double bestDistSq = Double.MAX_VALUE;
        for (Structure struct : candidates) {
            try {
                StructureSearchResult res = world.locateNearestStructure(origin, struct, radiusChunks, false);
                if (res != null && res.getLocation() != null) {
                    double dx = res.getLocation().getX() - origin.getX();
                    double dz = res.getLocation().getZ() - origin.getZ();
                    double d2 = dx * dx + dz * dz;
                    if (d2 < bestDistSq) {
                        bestDistSq = d2;
                        best = res;
                    }
                }
            } catch (Throwable ignored) {
                // Skip structures invalid for this world generator
            }
        }
        return best;
    }

    private void handleStructureNotFound(Player player, World targetWorld, Location origin, BossEntry boss, int radiusChunks) {
        player.sendMessage(Component.text(
            "⚠ Không tìm thấy công trình nào trong " + boss.structureTag()
                + " trong bán kính " + radiusChunks + " chunk tại " + targetWorld.getName() + ".",
            NamedTextColor.YELLOW
        ));

        // Teleport safely to target dimension origin if player was in a different world
        if (!player.getWorld().equals(targetWorld)) {
            Location safeOrigin = findSafeLandingLocation(targetWorld, origin.getBlockX(), origin.getBlockZ(), origin.getBlockY(), false);
            player.teleport(safeOrigin);
            player.sendMessage(Component.text(
                "• Đã đưa bạn sang " + targetWorld.getName() + " (" + safeOrigin.getBlockX() + ", " + safeOrigin.getBlockY() + ", " + safeOrigin.getBlockZ() + ").",
                NamedTextColor.GRAY
            ));
        }

        // Fallback: invoke Vanilla locate command if player can execute it so server reports any distant match
        if (player.isOp() || player.hasPermission("minecraft.command.locate")) {
            String fallbackLocate = String.format(
                Locale.ROOT,
                "execute in %s positioned %d 100 %d run locate structure %s",
                boss.dimensionKey(), origin.getBlockX(), origin.getBlockZ(), boss.structureTag()
            );
            Bukkit.dispatchCommand(player, fallbackLocate);
        }

        // Still hand out Summon Relic + Map for Altar bosses so QA isn't blocked!
        if (boss.spawnMode() == SpawnMode.SANCTUARY_ALTAR) {
            giveSanctuaryLoot(player, boss);
        }

        recordTeleportTelemetry(player, boss, "NOT_FOUND", player.getLocation(), false);
        sendActionBarButtons(player, boss);
    }

    private void sendPostTeleportGuidance(Player player, BossEntry boss, String matchedStructId, Location loc) {
        player.sendMessage(Component.text("════════════════════════════════════", NamedTextColor.DARK_GRAY));
        player.sendMessage(Component.text("✦ ĐÃ DỊCH CHUYỂN TỚI NƠI TRIỆU HỒI THẬT", NamedTextColor.GREEN, TextDecoration.BOLD));
        player.sendMessage(Component.text("• Boss: ", NamedTextColor.GRAY)
            .append(Component.text(boss.displayName() + " [" + boss.categoryLabel() + "]", NamedTextColor.GOLD, TextDecoration.BOLD)));
        player.sendMessage(Component.text("• Công trình: ", NamedTextColor.GRAY)
            .append(Component.text(matchedStructId, NamedTextColor.AQUA))
            .append(Component.text(" (" + loc.getWorld().getName() + " @ " + loc.getBlockX() + ", " + loc.getBlockY() + ", " + loc.getBlockZ() + ")", NamedTextColor.DARK_GRAY)));

        if (boss.spawnMode() == SpawnMode.SANCTUARY_ALTAR) {
            giveSanctuaryLoot(player, boss);
            player.sendMessage(Component.text("• Đã phát ", NamedTextColor.GRAY)
                .append(Component.text("Vật Triệu Hồi + Bản Đồ Đền Triệu Hồi", NamedTextColor.LIGHT_PURPLE, TextDecoration.BOLD))
                .append(Component.text(". Ném (Q) Vật Triệu Hồi lên Bàn Tế để triệu hồi Boss!", NamedTextColor.GRAY)));
        } else {
            player.sendMessage(Component.text("• Bạn đã đến đúng công trình của Thủ Hộ: ", NamedTextColor.GRAY)
                .append(Component.text(boss.sanctuaryLabel(), NamedTextColor.YELLOW)));
            player.sendMessage(Component.text("  Tiến vào công trình để kích hoạt tự nhiên, hoặc bấm nút bên dưới để gọi ngay.", NamedTextColor.DARK_GRAY));
        }

        sendActionBarButtons(player, boss);
        player.sendMessage(Component.text("════════════════════════════════════", NamedTextColor.DARK_GRAY));
    }

    private void giveSanctuaryLoot(Player player, BossEntry boss) {
        if (boss.summonRelicLoot() != null) {
            Bukkit.dispatchCommand(Bukkit.getConsoleSender(),
                "loot give " + player.getName() + " loot " + boss.summonRelicLoot());
        }
        if (boss.sanctuaryMapLoot() != null) {
            Bukkit.dispatchCommand(Bukkit.getConsoleSender(),
                "loot give " + player.getName() + " loot " + boss.sanctuaryMapLoot());
        }
    }

    private void sendActionBarButtons(Player player, BossEntry boss) {
        var row = Component.text();
        if (boss.spawnMode() == SpawnMode.SANCTUARY_ALTAR) {
            row.append(chatBtn(
                "[Đặt Bàn Tế Ngay Đây]",
                "/tmtest altar " + boss.bossId(),
                "Chạy function " + boss.altarPlaceFunction() + " tại vị trí của bạn",
                NamedTextColor.GREEN
            )).append(Component.text(" "));
        } else {
            row.append(chatBtn(
                "[Kích Hoạt Thủ Hộ Tại Đây]",
                "/tmtest guardian " + boss.bossId(),
                "Chạy function " + boss.structureExecFunction() + " tại vị trí của bạn",
                NamedTextColor.GREEN
            )).append(Component.text(" "));
        }
        row.append(chatBtn(
            "[Triệu Hồi Trực Tiếp]",
            "/tmtest spawn " + boss.bossId(),
            "Triệu hồi nhanh Boss " + boss.bossId() + " ngay trước mặt (Datapack Engine / hoặc dùng legacy)",
            NamedTextColor.GOLD
        )).append(Component.text(" "));
        row.append(chatBtn(
            "[Xem Hiệu Ứng VFX]",
            "/tmtest vfx " + boss.bossId(),
            "Xem Phase 2 + Cast Signature + Phase 3 VFX (" + boss.vfxBossId() + ")",
            NamedTextColor.LIGHT_PURPLE
        ));
        player.sendMessage(row.build());
    }

    /**
     * Computes a safe landing location across Overworld, Nether (never lava or bedrock roof y>=125),
     * and The End (builds a small 3x3 temporary obsidian safety pad if over the void).
     */
    static Location findSafeLandingLocation(World world, int x, int z, int hintY, boolean allowWaterSurface) {
        Environment env = world.getEnvironment();
        if (env == Environment.NETHER) {
            return findSafeNetherLocation(world, x, z, hintY);
        }
        if (env == Environment.THE_END) {
            return findSafeEndLocation(world, x, z, hintY);
        }
        return findSafeOverworldLocation(world, x, z, hintY, allowWaterSurface);
    }

    private static Location findSafeNetherLocation(World world, int cx, int cz, int hintY) {
        int clampedHint = Math.max(34, Math.min(114, hintY > 0 ? hintY : 70));
        // Spiral horizontally within +-4 blocks to find an existing safe cavity below bedrock roof (y <= 118)
        int[] offsets = {0, 2, -2, 4, -4};
        for (int dx : offsets) {
            for (int dz : offsets) {
                int x = cx + dx;
                int z = cz + dz;
                // Search near hint first, then full Nether interior 118 down to 32
                for (int y = clampedHint; y >= 32; y--) {
                    if (isSafeStandingSpot(world, x, y, z, false)) {
                        return new Location(world, x + 0.5, y, z + 0.5);
                    }
                }
                for (int y = clampedHint + 1; y <= 118; y++) {
                    if (isSafeStandingSpot(world, x, y, z, false)) {
                        return new Location(world, x + 0.5, y, z + 0.5);
                    }
                }
            }
        }
        // Fallback: safe pocket below roof with temporary netherrack/obsidian pad if over lava
        int safeY = 80;
        ensureSafetyPad(world, cx, safeY - 1, cz, true);
        return new Location(world, cx + 0.5, safeY, cz + 0.5);
    }

    private static Location findSafeEndLocation(World world, int cx, int cz, int hintY) {
        int[] offsets = {0, 2, -2, 4, -4};
        for (int dx : offsets) {
            for (int dz : offsets) {
                int x = cx + dx;
                int z = cz + dz;
                int topY = world.getHighestBlockYAt(x, z);
                if (topY > world.getMinHeight() + 2 && isSafeStandingSpot(world, x, topY + 1, z, false)) {
                    return new Location(world, x + 0.5, topY + 1, z + 0.5);
                }
            }
        }
        // Over the void: build a temporary 3x3 Obsidian platform so tester NEVER drops into void!
        int padY = Math.max(64, Math.min(120, hintY > 40 ? hintY : 72));
        ensureSafetyPad(world, cx, padY - 1, cz, false);
        return new Location(world, cx + 0.5, padY, cz + 0.5);
    }

    private static Location findSafeOverworldLocation(World world, int cx, int cz, int hintY, boolean allowWaterSurface) {
        // For deep underground structures (e.g. Ancient City at y ~ -51), check near hintY first
        if (hintY < 40 && hintY > world.getMinHeight() + 4) {
            for (int y = hintY + 12; y >= Math.max(world.getMinHeight() + 2, hintY - 12); y--) {
                if (isSafeStandingSpot(world, cx, y, cz, false)) {
                    return new Location(world, cx + 0.5, y, cz + 0.5);
                }
            }
        }
        int topY = world.getHighestBlockYAt(cx, cz);
        Block surface = world.getBlockAt(cx, topY, cz);
        if (surface.getType() == Material.WATER && allowWaterSurface) {
            return new Location(world, cx + 0.5, topY + 1, cz + 0.5);
        }
        if (isSafeStandingSpot(world, cx, topY + 1, cz, allowWaterSurface)) {
            return new Location(world, cx + 0.5, topY + 1, cz + 0.5);
        }
        // Spiral small horizontal neighborhood if surface block is lava/cactus/etc.
        int[] offsets = {2, -2, 4, -4};
        for (int dx : offsets) {
            for (int dz : offsets) {
                int hy = world.getHighestBlockYAt(cx + dx, cz + dz);
                if (isSafeStandingSpot(world, cx + dx, hy + 1, cz + dz, allowWaterSurface)) {
                    return new Location(world, cx + dx + 0.5, hy + 1, cz + dz + 0.5);
                }
            }
        }
        int fallbackY = Math.max(world.getMinHeight() + 5, topY + 1);
        return new Location(world, cx + 0.5, fallbackY, cz + 0.5);
    }

    private static boolean isSafeStandingSpot(World world, int x, int y, int z, boolean allowWaterFloor) {
        if (y <= world.getMinHeight() + 1 || y >= world.getMaxHeight() - 2) return false;
        Block floor = world.getBlockAt(x, y - 1, z);
        Block feet = world.getBlockAt(x, y, z);
        Block head = world.getBlockAt(x, y + 1, z);

        Material fm = floor.getType();
        if (fm == Material.LAVA || fm == Material.FIRE || fm == Material.SOUL_FIRE
            || fm == Material.MAGMA_BLOCK || fm == Material.CACTUS || fm == Material.CAMPFIRE
            || fm == Material.SOUL_CAMPFIRE || fm == Material.POWDER_SNOW) {
            return false;
        }
        boolean floorOk = floor.getType().isSolid() || (allowWaterFloor && fm == Material.WATER);
        if (!floorOk) return false;

        return isPassableAndSafe(feet) && isPassableAndSafe(head);
    }

    private static boolean isPassableAndSafe(Block block) {
        Material m = block.getType();
        if (m == Material.LAVA || m == Material.FIRE || m == Material.SOUL_FIRE || m == Material.WATER) {
            return false;
        }
        return block.isPassable();
    }

    private static void ensureSafetyPad(World world, int cx, int floorY, int cz, boolean clearHeadroom) {
        for (int dx = -1; dx <= 1; dx++) {
            for (int dz = -1; dz <= 1; dz++) {
                Block floor = world.getBlockAt(cx + dx, floorY, cz + dz);
                if (!floor.getType().isSolid() || floor.getType() == Material.LAVA) {
                    floor.setType(Material.OBSIDIAN, false);
                }
                if (clearHeadroom) {
                    Block feet = world.getBlockAt(cx + dx, floorY + 1, cz + dz);
                    Block head = world.getBlockAt(cx + dx, floorY + 2, cz + dz);
                    if (!feet.isPassable() || feet.getType() == Material.LAVA) feet.setType(Material.AIR, false);
                    if (!head.isPassable() || head.getType() == Material.LAVA) head.setType(Material.AIR, false);
                }
            }
        }
    }

    private void dispatchVfxFunction(Player player, String dimKey, Location anchor, float yaw, String vfxId, String fnName, String label) {
        String cmd = String.format(
            Locale.ROOT,
            "execute in %s positioned %.2f %.2f %.2f rotated %.1f 0 run function trip_monogatari:vfx/%s/%s",
            dimKey, anchor.getX(), anchor.getY(), anchor.getZ(), yaw, vfxId, fnName
        );
        Bukkit.dispatchCommand(Bukkit.getConsoleSender(), cmd);
        player.sendMessage(Component.text(label + " (" + vfxId + "/" + fnName + ")", NamedTextColor.AQUA));
    }

    private void recordTeleportTelemetry(Player player, BossEntry boss, String matchedStruct, Location loc, boolean found) {
        plugin.getSessionManager().getActiveSession().ifPresent(s ->
            s.recordEvent(
                found ? "INFO" : "WARN",
                "BOSS_LOCATOR",
                found ? "BOSS_SANCTUARY_TELEPORTED" : "BOSS_SANCTUARY_NOT_FOUND",
                player.getUniqueId().toString(),
                loc.getWorld().getName(),
                (found ? "Teleported to real structure " : "Structure not found for ") + boss.bossId(),
                Map.of(
                    "boss_id", boss.bossId(),
                    "structure_tag", boss.structureTag(),
                    "matched_structure", matchedStruct,
                    "x", loc.getBlockX(),
                    "y", loc.getBlockY(),
                    "z", loc.getBlockZ()
                )
            )
        );
    }

    private static String resolveStructureKeyString(Structure structure) {
        if (structure == null) return "unknown";
        try {
            NamespacedKey key = RegistryAccess.registryAccess().getRegistry(RegistryKey.STRUCTURE).getKey(structure);
            return key != null ? key.asString() : structure.toString();
        } catch (Throwable t) {
            return structure.toString();
        }
    }

    private static String worldDimensionKey(World world) {
        if (world == null) return BossLocationCatalog.DIM_OVERWORLD;
        return switch (world.getEnvironment()) {
            case NETHER -> BossLocationCatalog.DIM_NETHER;
            case THE_END -> BossLocationCatalog.DIM_END;
            default -> BossLocationCatalog.DIM_OVERWORLD;
        };
    }

    private static ItemStack enchant(ItemStack stack, Map<Enchantment, Integer> enchants) {
        for (var entry : enchants.entrySet()) {
            stack.addUnsafeEnchantment(entry.getKey(), entry.getValue());
        }
        return stack;
    }

    public static Component chatBtn(String label, String command, String hover, NamedTextColor color) {
        return Component.text(label, color, TextDecoration.BOLD)
            .clickEvent(ClickEvent.runCommand(command))
            .hoverEvent(HoverEvent.showText(Component.text(hover + "\n" + command, NamedTextColor.YELLOW)));
    }
}
