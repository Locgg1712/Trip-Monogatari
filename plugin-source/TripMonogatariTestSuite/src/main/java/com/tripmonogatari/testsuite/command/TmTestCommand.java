package com.tripmonogatari.testsuite.command;

import com.tripmonogatari.testsuite.TripMonogatariTestSuitePlugin;
import com.tripmonogatari.testsuite.model.ScenarioDefinition;
import com.tripmonogatari.testsuite.model.ScenarioDefinition.ScenarioStep;
import com.tripmonogatari.testsuite.model.TestEnums.SafetyMode;
import com.tripmonogatari.testsuite.model.TestEnums.Severity;
import com.tripmonogatari.testsuite.model.TestRecords.AssertionRecord;
import com.tripmonogatari.testsuite.model.TestRecords.CleanupReport;
import com.tripmonogatari.testsuite.model.TestRecords.MetricSample;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog.BossEntry;
import com.tripmonogatari.testsuite.registry.DynamicRegistryScanner.RegistrySnapshot;
import com.tripmonogatari.testsuite.scenario.ScenarioActionRegistry.ActionContext;
import com.tripmonogatari.testsuite.service.BossLocatorService;
import com.tripmonogatari.testsuite.session.SessionManager.ConfirmationToken;
import com.tripmonogatari.testsuite.session.TestSession;
import com.tripmonogatari.testsuite.ui.TestBookFactory;
import io.papermc.paper.command.brigadier.BasicCommand;
import io.papermc.paper.command.brigadier.CommandSourceStack;
import io.papermc.paper.plugin.lifecycle.event.types.LifecycleEvents;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.GameMode;
import org.bukkit.Location;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Entity;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.entity.Tameable;
import org.bukkit.entity.Villager;
import org.bukkit.inventory.ItemStack;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Collection;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;
import java.util.Set;
import java.util.UUID;
import java.util.stream.Stream;

/**
 * Complete /tmtest command contract (Guide V1 §2.2 + Direct QA Ergonomics):
 * - `/tmtest` (no args) opens the Test GUI directly for players!
 * - Crisp top-level QA commands: `tp`/`locate`, `spawn`, `vfx`, `kit`, `clean`, `gui`, `help`, `run`, `altar`, `guardian`, `survival`
 * - Full backward compatibility with `book`, `status`, `location`, `boss`, `mob`, `skill`, `item`, `player`, `scenario`, `session`, `report`, `diagnostics`, `cleanup`.
 */
public final class TmTestCommand implements BasicCommand {

    private static final UUID CONSOLE_UUID = new UUID(0L, 0L);
    private static final List<String> ROOT_SUBS = List.of(
        "tp", "locate", "spawn", "vfx", "kit", "clean", "gui", "help", "run",
        "altar", "guardian", "survival",
        "book", "status", "location", "boss", "mob", "skill",
        "item", "player", "scenario", "session", "report", "diagnostics", "cleanup"
    );

    private final TripMonogatariTestSuitePlugin plugin;

    public TmTestCommand(TripMonogatariTestSuitePlugin plugin) {
        this.plugin = plugin;
    }

    public static void register(TripMonogatariTestSuitePlugin plugin) {
        TmTestCommand cmd = new TmTestCommand(plugin);
        plugin.getLifecycleManager().registerEventHandler(LifecycleEvents.COMMANDS, event ->
            event.registrar().register("tmtest", "Trip Monogatari QA TestSuite", List.of("tmts"), cmd)
        );
    }

    @Override
    public String permission() {
        return "tmtest.use";
    }

    @Override
    public void execute(CommandSourceStack stack, String[] args) {
        CommandSender sender = stack.getSender();
        if (!sender.hasPermission("tmtest.use")) {
            sender.sendMessage(Component.text("✖ Bạn cần quyền tmtest.use để sử dụng TripMonogatariTestSuite.", NamedTextColor.RED));
            return;
        }
        if (args.length == 0) {
            if (sender instanceof Player p) {
                plugin.getGuiManager().openDashboard(p);
            } else {
                sendHelp(sender);
            }
            return;
        }

        String sub = args[0].toLowerCase(Locale.ROOT);
        try {
            switch (sub) {
                case "tp", "locate" -> handleBossLocateTeleport(sender, args, 1);
                case "spawn" -> handleQuickSpawn(sender, args, 1);
                case "vfx" -> handleBossVfx(sender, args, 1);
                case "altar" -> handlePlaceAltar(sender, args);
                case "guardian" -> handleTriggerGuardian(sender, args);
                case "survival" -> handleSurvivalToggle(sender);
                case "kit" -> handleKit(sender);
                case "clean" -> handleQuickClean(sender);
                case "run" -> handleQuickRun(sender, args);
                case "help" -> sendHelp(sender);
                case "book" -> handleBook(sender);
                case "gui" -> handleGui(sender, args);
                case "status" -> handleStatus(sender);
                case "location" -> handleLocation(sender, args);
                case "boss" -> handleBoss(sender, args);
                case "mob" -> handleMob(sender, args);
                case "skill" -> handleSkill(sender, args);
                case "item" -> handleItem(sender, args);
                case "player" -> handlePlayer(sender, args);
                case "scenario" -> handleScenario(sender, args);
                case "session" -> handleSession(sender, args);
                case "report" -> handleReport(sender, args);
                case "diagnostics" -> handleDiagnostics(sender);
                case "cleanup" -> handleCleanup(sender);
                default -> sendHelp(sender);
            }
        } catch (IllegalStateException | IllegalArgumentException ex) {
            sender.sendMessage(Component.text("✖ " + ex.getMessage(), NamedTextColor.RED));
        } catch (Exception ex) {
            sender.sendMessage(Component.text("✖ Lỗi hệ thống: " + ex.getMessage(), NamedTextColor.RED));
            String safeTarget = plugin.getPrivacyRedactor().sanitizeText(sub + " (argCount=" + args.length + ")");
            plugin.getSessionManager().getActiveSession().ifPresent(s ->
                s.recordError("COMMAND", sub, safeTarget, ex, List.of(), Severity.HIGH)
            );
        }
    }

    // =========================================================================
    // DIRECT QA ERGONOMICS COMMANDS (tp/locate, spawn, vfx, kit, clean, help, run)
    // =========================================================================

    private void handleBossLocateTeleport(CommandSender sender, String[] args, int bossArgIdx) {
        if (!(sender instanceof Player p)) {
            sender.sendMessage(Component.text("Lệnh /tmtest tp chỉ dùng cho người chơi.", NamedTextColor.YELLOW));
            return;
        }
        if (args.length <= bossArgIdx) {
            p.sendMessage(Component.text("Usage: /tmtest tp <boss_id> — Ví dụ: /tmtest tp tremorzilla", NamedTextColor.YELLOW));
            p.sendMessage(Component.text("• 20 Boss: " + String.join(", ", BossLocationCatalog.allBossIds()), NamedTextColor.GRAY));
            return;
        }
        Optional<BossEntry> opt = BossLocationCatalog.find(args[bossArgIdx]);
        if (opt.isEmpty()) {
            p.sendMessage(Component.text("✖ Không tìm thấy Boss '" + args[bossArgIdx] + "'. Dùng Tab hoặc mở /tmtest gui bosses.", NamedTextColor.RED));
            return;
        }
        plugin.getBossLocatorService().locateAndTeleport(p, opt.get());
    }

    private void handleQuickSpawn(CommandSender sender, String[] args, int bossArgIdx) {
        if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;
        if (args.length <= bossArgIdx) {
            sender.sendMessage(Component.text("Usage: /tmtest spawn <boss_id|TRIP_BOSS_ID> [legacy] — Ví dụ: /tmtest spawn tremorzilla", NamedTextColor.YELLOW));
            return;
        }
        String raw = args[bossArgIdx].trim();
        String modeArg = args.length > bossArgIdx + 1 ? args[bossArgIdx + 1].trim().toLowerCase(Locale.ROOT) : "";
        boolean forceLegacy = "legacy".equals(modeArg) || "mythic".equals(modeArg);
        boolean forceDatapack = "datapack".equals(modeArg) || "dp".equals(modeArg);
        if (!modeArg.isEmpty() && !forceLegacy && !forceDatapack) {
            sender.sendMessage(Component.text("✖ Tham số backend không hợp lệ: '" + modeArg + "'. Dùng `legacy` hoặc `datapack` (hoặc bỏ trống).", NamedTextColor.RED));
            return;
        }

        Optional<BossEntry> catalogEntry = BossLocationCatalog.find(raw);
        String mobId = catalogEntry.map(BossEntry::mythicId).orElse(raw);
        if (!ScenarioDefinition.SAFE_IDENTIFIER.matcher(mobId).matches()) {
            sender.sendMessage(Component.text("✖ ID Boss không hợp lệ: " + raw, NamedTextColor.RED));
            return;
        }

        UUID actorId = actorUuid(sender);
        Player actor = sender instanceof Player p ? p : null;
        TestSession s = ensureControlledSessionForQuickSpawn(sender, actorId, actor != null ? actor.getWorld().getName() : null);
        if (s == null) return;

        boolean useDatapack = !forceLegacy
            && catalogEntry.isPresent()
            && (forceDatapack || plugin.getBossLocatorService().isDatapackBossBackend());

        AssertionRecord rec;
        String label;
        if (useDatapack) {
            BossEntry entry = catalogEntry.get();
            rec = plugin.getBossLocatorService().spawnDatapackBoss(s, actor, entry);
            label = "spawn " + entry.bossId() + " [Datapack Engine]";
        } else {
            rec = runSingleAction(s, actor, "boss.summon", Map.of("mob_id", mobId));
            label = "spawn " + mobId + " [Legacy MythicMobs]";
        }
        reportLastAction(sender, label, rec);

        if (actor != null) {
            if (actor.getGameMode() == GameMode.CREATIVE) {
                actor.sendMessage(Component.text("⚠ Bạn đang ở chế độ Creative — Boss sẽ KHÔNG nhắm mục tiêu hay tung chiêu lên bạn! ", NamedTextColor.YELLOW)
                    .append(BossLocatorService.chatBtn("[Chuyển Survival]", "/tmtest survival", "Đổi sang chế độ Survival ngay", NamedTextColor.GREEN)));
            }
            var actions = Component.text("• Thao tác nhanh: ", NamedTextColor.GRAY);
            if (catalogEntry.isPresent()) {
                BossEntry b = catalogEntry.get();
                actions = actions
                    .append(BossLocatorService.chatBtn("[Xem Hiệu Ứng VFX]", "/tmtest vfx " + b.bossId(), "Trình chiếu VFX của " + b.displayName(), NamedTextColor.LIGHT_PURPLE))
                    .append(Component.text(" "))
                    .append(BossLocatorService.chatBtn("[TP Tới Đền/Công Trình]", "/tmtest tp " + b.bossId(), "Dịch tới nơi triệu hồi thật của Boss", NamedTextColor.AQUA))
                    .append(Component.text(" "))
                    .append(useDatapack
                        ? BossLocatorService.chatBtn("[So Sánh Legacy]", "/tmtest spawn " + b.bossId() + " legacy", "Triệu hồi bản MythicMobs để so sánh", NamedTextColor.GOLD)
                        : BossLocatorService.chatBtn("[So Sánh Datapack]", "/tmtest spawn " + b.bossId() + " datapack", "Triệu hồi bản Datapack 26.3 để so sánh", NamedTextColor.GREEN))
                    .append(Component.text(" "));
            }
            actions = actions
                .append(BossLocatorService.chatBtn("[Inspect]", "/tmtest boss inspect", "Kiểm tra HP & Tags Boss", NamedTextColor.YELLOW))
                .append(Component.text(" "))
                .append(BossLocatorService.chatBtn("[Dọn Dẹp]", "/tmtest clean", "Xóa Boss vừa triệu hồi", NamedTextColor.RED));
            actor.sendMessage(actions);
        }
    }

    private TestSession ensureControlledSessionForQuickSpawn(CommandSender sender, UUID actorId, String worldName) {
        Optional<TestSession> existing = plugin.getSessionManager().getActiveSession();
        if (existing.isEmpty()) {
            TestSession created = plugin.getSessionManager().createSession(actorId, SafetyMode.CONTROLLED, worldName);
            sender.sendMessage(Component.text("✦ Đã tự động mở Test Session CONTROLLED (" + created.getSessionId() + ") để quản lý & dọn dẹp Boss.", NamedTextColor.GRAY));
            return created;
        }
        return plugin.getSessionManager().requireSessionAccess(actorId, isAdminOverride(sender), SafetyMode.CONTROLLED);
    }

    private void handleBossVfx(CommandSender sender, String[] args, int bossArgIdx) {
        if (!(sender instanceof Player p)) {
            sender.sendMessage(Component.text("Lệnh /tmtest vfx chỉ dùng cho người chơi.", NamedTextColor.YELLOW));
            return;
        }
        if (args.length <= bossArgIdx) {
            p.sendMessage(Component.text("Usage: /tmtest vfx <boss_id> — Ví dụ: /tmtest vfx tremorzilla", NamedTextColor.YELLOW));
            p.sendMessage(Component.text("• 20 Boss: " + String.join(", ", BossLocationCatalog.allBossIds()), NamedTextColor.GRAY));
            return;
        }
        String raw = args[bossArgIdx].trim();
        Optional<BossEntry> opt = BossLocationCatalog.find(raw);
        Optional<String> vfxId = BossLocationCatalog.resolveVfxBossId(raw);
        if (opt.isEmpty() || vfxId.isEmpty()) {
            p.sendMessage(Component.text("✖ Không tìm thấy VFX cho Boss '" + raw + "'. Dùng Tab để chọn Boss hợp lệ.", NamedTextColor.RED));
            return;
        }
        plugin.getBossLocatorService().previewBossVfx(p, opt.get(), vfxId.get());
    }

    private void handlePlaceAltar(CommandSender sender, String[] args) {
        if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;
        if (!(sender instanceof Player p) || args.length < 2) {
            sender.sendMessage(Component.text("Usage (Player): /tmtest altar <witch_sister|warped_mosco|hullbreaker|tremorzilla|void_worm|luxtructosaurus>", NamedTextColor.YELLOW));
            return;
        }
        Optional<BossEntry> opt = BossLocationCatalog.find(args[1]);
        if (opt.isEmpty()) {
            p.sendMessage(Component.text("✖ Không tìm thấy Boss '" + args[1] + "'.", NamedTextColor.RED));
            return;
        }
        plugin.getBossLocatorService().placeSanctuaryAltar(p, opt.get());
    }

    private void handleTriggerGuardian(CommandSender sender, String[] args) {
        if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;
        if (!(sender instanceof Player p) || args.length < 2) {
            sender.sendMessage(Component.text("Usage (Player): /tmtest guardian <boss_id>", NamedTextColor.YELLOW));
            return;
        }
        Optional<BossEntry> opt = BossLocationCatalog.find(args[1]);
        if (opt.isEmpty()) {
            p.sendMessage(Component.text("✖ Không tìm thấy Boss '" + args[1] + "'.", NamedTextColor.RED));
            return;
        }
        plugin.getBossLocatorService().triggerStructureGuardian(p, opt.get());
    }

    private void handleSurvivalToggle(CommandSender sender) {
        if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;
        if (!(sender instanceof Player p)) {
            sender.sendMessage(Component.text("Lệnh /tmtest survival chỉ dùng cho người chơi.", NamedTextColor.YELLOW));
            return;
        }
        p.setGameMode(GameMode.SURVIVAL);
        p.sendMessage(Component.text("✔ Đã chuyển sang chế độ SURVIVAL — Boss sẽ nhắm mục tiêu & tung chiêu bình thường!", NamedTextColor.GREEN));
    }

    private void handleKit(CommandSender sender) {
        if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;
        if (!(sender instanceof Player p)) {
            sender.sendMessage(Component.text("Lệnh /tmtest kit chỉ dùng cho người chơi.", NamedTextColor.YELLOW));
            return;
        }
        plugin.getBossLocatorService().giveTestKit(p);
    }

    private void handleQuickClean(CommandSender sender) {
        if (!sender.hasPermission("tmtest.cleanup")) {
            sender.sendMessage(Component.text("✖ Thiếu quyền tmtest.cleanup.", NamedTextColor.RED));
            return;
        }
        UUID actorId = actorUuid(sender);
        Optional<TestSession> active = plugin.getSessionManager().getActiveSession();
        int sessionRemoved = 0;
        if (active.isPresent()) {
            TestSession s = plugin.getSessionManager().requireSessionAccess(actorId, isAdminOverride(sender), SafetyMode.SAFE);
            CleanupReport r = plugin.getSessionManager().cleanupSession(s, actorId.toString());
            sessionRemoved = r.entitiesRemoved();
            sender.sendMessage(Component.text(
                "✦ Session Cleanup [" + r.status() + "]: removed=" + r.entitiesRemoved() + " remaining=" + r.entitiesRemaining() + " tasks=" + r.tasksCancelled(),
                r.status().name().equals("CLEAN") ? NamedTextColor.GREEN : NamedTextColor.RED
            ));
        }

        // 1. Run Datapack Boss Engine global despawn (cleans cores, rigs, and interaction hitboxes)
        boolean dpDespawned = plugin.getBossLocatorService().despawnAllDatapackBosses();

        // 2. Also sweep any nearby datapack-triggered `trip_boss` / `tm.dp_*` test entities within 64 blocks of the player
        int nearbyBossesRemoved = 0;
        if (sender instanceof Player p) {
            for (Entity e : p.getNearbyEntities(64, 64, 64)) {
                if (e instanceof Player || e instanceof Villager) continue;
                if (e instanceof Tameable t && t.isTamed()) continue;
                Set<String> tags = e.getScoreboardTags();
                boolean isDpAux = tags.contains("tm.dp_boss_core")
                    || tags.contains("tm.dp_hitbox")
                    || tags.contains("tm.dp_rig");
                boolean isBossLiving = (e instanceof LivingEntity)
                    && (tags.contains("trip_boss") || tags.contains("tm.test_spawned"));
                if (isDpAux || isBossLiving) {
                    e.remove();
                    nearbyBossesRemoved++;
                }
            }
        }
        sender.sendMessage(Component.text(
            "✔ Đã chạy `dp_boss/despawn_all` (" + (dpDespawned ? "OK" : "skipped")
                + ") và dọn thêm " + nearbyBossesRemoved + " thực thể test trong bán kính 64 block (Session removed=" + sessionRemoved + ").",
            NamedTextColor.GREEN
        ));
    }

    private void handleQuickRun(CommandSender sender, String[] args) {
        if (args.length < 2) {
            sender.sendMessage(Component.text("Usage: /tmtest run <scenario_id>", NamedTextColor.YELLOW));
            return;
        }
        handleScenario(sender, new String[]{"scenario", "run", args[1]});
    }

    private void sendHelp(CommandSender sender) {
        sender.sendMessage(Component.text("═══ TripMonogatari TestSuite — Menu Lệnh Nhanh ═══", NamedTextColor.GOLD, TextDecoration.BOLD));
        sender.sendMessage(helpLine("/tmtest", "Mở thẳng Giao Diện GUI kiểm thử (20 Boss & Scenarios)", "/tmtest gui"));
        sender.sendMessage(helpLine("/tmtest tp <boss>", "Dịch tới Đền Triệu Hồi / Công Trình THẬT + phát Vật Triệu Hồi", "/tmtest gui bosses"));
        sender.sendMessage(helpLine("/tmtest spawn <boss> [legacy]", "Triệu hồi Boss (Datapack Engine mặc định, thêm `legacy` để dùng MythicMobs)", "/tmtest gui bosses"));
        sender.sendMessage(helpLine("/tmtest boss backend <datapack|mythic>", "Chuyển đổi nhanh giữa 100% Datapack Boss Engine và MythicMobs Rollback", "/tmtest boss backend"));
        sender.sendMessage(helpLine("/tmtest vfx <boss>", "Xem thử toàn bộ hiệu ứng hạt VFX (Phase 2 + Cast + Phase 3)", "/tmtest vfx tremorzilla"));
        sender.sendMessage(helpLine("/tmtest kit", "Nhận bộ Giáp/Kiếm test + 6 Vật Triệu Hồi Đền Tế", "/tmtest kit"));
        sender.sendMessage(helpLine("/tmtest clean", "Dọn dẹp Boss test & thực thể của phiên hiện tại", "/tmtest clean"));
        sender.sendMessage(helpLine("/tmtest run <scenario>", "Chạy nhanh Scenario kiểm thử tự động", "/tmtest scenario list"));
        sender.sendMessage(helpLine("/tmtest session | item inspect | report | status", "Quản lý phiên, kiểm tra vật phẩm & xuất báo cáo AI", "/tmtest status"));
    }

    private static Component helpLine(String cmdText, String desc, String clickCmd) {
        return Component.text("• ", NamedTextColor.DARK_GRAY)
            .append(BossLocatorService.chatBtn(cmdText, clickCmd, "Bấm để chạy: " + clickCmd, NamedTextColor.AQUA))
            .append(Component.text(" — " + desc, NamedTextColor.GRAY));
    }

    // =========================================================================
    // EXISTING FULL CONTRACT SUBCOMMANDS (100% COMPATIBLE)
    // =========================================================================

    private UUID actorUuid(CommandSender sender) {
        return sender instanceof Player p ? p.getUniqueId() : CONSOLE_UUID;
    }

    private boolean isAdminOverride(CommandSender sender) {
        return !(sender instanceof Player) || sender.hasPermission("tmtest.destructive");
    }

    private boolean checkModePermission(CommandSender sender, SafetyMode required) {
        if (required == SafetyMode.CONTROLLED && !sender.hasPermission("tmtest.controlled")) {
            sender.sendMessage(Component.text("✖ Thiếu quyền tmtest.controlled.", NamedTextColor.RED));
            return false;
        }
        if (required == SafetyMode.DESTRUCTIVE && !sender.hasPermission("tmtest.destructive")) {
            sender.sendMessage(Component.text("✖ Thiếu quyền tmtest.destructive.", NamedTextColor.RED));
            return false;
        }
        return true;
    }

    private void handleBook(CommandSender sender) {
        if (!(sender instanceof Player p)) {
            sender.sendMessage(Component.text("Lệnh /tmtest book chỉ dùng cho người chơi.", NamedTextColor.YELLOW));
            return;
        }
        openBook(p);
    }

    private void openBook(Player p) {
        RegistrySnapshot snap = plugin.getRegistryScanner().scanLiveServer();
        p.openBook(TestBookFactory.buildGuideBook(plugin.getSessionManager().getActiveSession(), snap, plugin.getScenarios().values()));
    }

    private void handleGui(CommandSender sender, String[] args) {
        if (!(sender instanceof Player p)) {
            sender.sendMessage(Component.text("Lệnh /tmtest gui chỉ dùng cho người chơi.", NamedTextColor.YELLOW));
            return;
        }
        if (args.length >= 2) {
            String tab = args[1].toLowerCase(Locale.ROOT);
            if ("bosses".equals(tab) || "boss".equals(tab)) {
                plugin.getGuiManager().openBossBrowser(p);
                return;
            }
            if ("scenarios".equals(tab) || "scenario".equals(tab)) {
                plugin.getGuiManager().openScenarioBrowser(p);
                return;
            }
        }
        plugin.getGuiManager().openDashboard(p);
    }

    private void handleStatus(CommandSender sender) {
        RegistrySnapshot snap = plugin.getRegistryScanner().scanLiveServerFresh();
        Optional<TestSession> active = plugin.getSessionManager().getActiveSession();
        sender.sendMessage(Component.text("═══ TripMonogatariTestSuite Status ═══", NamedTextColor.GOLD));
        sender.sendMessage(Component.text("• Paper: " + Bukkit.getVersion() + " | Java: " + System.getProperty("java.version"), NamedTextColor.GRAY));
        sender.sendMessage(Component.text("• Registry động: " + snap.bossIds().size() + " Boss (" + BossLocationCatalog.all().size() + " cataloged) | " + snap.mobIds().size() + " Mob | " + snap.skillIds().size() + " Skill | " + snap.modelIds().size() + " .bbmodel | " + plugin.getScenarios().size() + " Scenarios", NamedTextColor.AQUA));
        for (String dep : List.of("TripMonogatariCore", "MythicMobs", "BetterModel", "GravesX")) {
            String state = snap.pluginVersions().getOrDefault(dep, "MISSING");
            sender.sendMessage(Component.text("  - " + dep + ": " + state, state.startsWith("ENABLED") ? NamedTextColor.GREEN : NamedTextColor.RED));
        }
        if (active.isPresent()) {
            TestSession s = active.get();
            sender.sendMessage(Component.text("• Active Session: " + s.getSessionId() + " [" + s.getSafetyMode() + "] | Events=" + s.snapshotEvents().size() + " Assert=" + s.snapshotAssertions().size() + " Err=" + s.snapshotErrors().size() + " OwnedEntities=" + s.snapshotOwnedEntities().size(), NamedTextColor.GREEN));
        } else {
            sender.sendMessage(Component.text("• Active Session: NONE (tạo bằng /tmtest session create <SAFE|CONTROLLED|DESTRUCTIVE>)", NamedTextColor.YELLOW));
        }
        sender.sendMessage(Component.text("• Scenario Runner: " + plugin.getScenarioRunner().getState().name(), NamedTextColor.GRAY));
    }

    private void handleSession(CommandSender sender, String[] args) throws Exception {
        if (args.length < 2) {
            sender.sendMessage(Component.text("Usage: /tmtest session <create <SAFE|CONTROLLED|DESTRUCTIVE>|confirm <token>|info|close>", NamedTextColor.YELLOW));
            return;
        }
        String op = args[1].toLowerCase(Locale.ROOT);
        UUID actorId = actorUuid(sender);
        String world = sender instanceof Player p ? p.getWorld().getName() : null;

        switch (op) {
            case "create" -> {
                SafetyMode mode = args.length >= 3 ? SafetyMode.parse(args[2]) : SafetyMode.SAFE;
                if (!checkModePermission(sender, mode)) return;
                if (mode == SafetyMode.DESTRUCTIVE) {
                    ConfirmationToken dt = plugin.getSessionManager().requestDestructiveConfirmation(actorId);
                    sender.sendMessage(Component.text("⚠ [DESTRUCTIVE] Xác nhận trong 60s bằng lệnh: /tmtest session confirm " + dt.token(), NamedTextColor.RED));
                    return;
                }
                TestSession s = plugin.getSessionManager().createSession(actorId, mode, world);
                sender.sendMessage(Component.text("✔ Đã tạo Test Session " + s.getSessionId() + " (mode=" + mode + ").", NamedTextColor.GREEN));
            }
            case "confirm" -> {
                if (args.length < 3) {
                    sender.sendMessage(Component.text("Usage: /tmtest session confirm <token>", NamedTextColor.YELLOW));
                    return;
                }
                if (!checkModePermission(sender, SafetyMode.DESTRUCTIVE)) return;
                if (!plugin.getSessionManager().verifyAndConsumeDestructiveToken(actorId, args[2])) {
                    sender.sendMessage(Component.text("✖ Token không hợp lệ hoặc đã hết hạn.", NamedTextColor.RED));
                    return;
                }
                TestSession s = plugin.getSessionManager().createSession(actorId, SafetyMode.DESTRUCTIVE, world);
                sender.sendMessage(Component.text("✔ Đã tạo DESTRUCTIVE Test Session " + s.getSessionId() + ".", NamedTextColor.GOLD));
            }
            case "info" -> handleStatus(sender);
            case "close" -> {
                if (!sender.hasPermission("tmtest.cleanup") || !sender.hasPermission("tmtest.export")) {
                    sender.sendMessage(Component.text("✖ Cần quyền tmtest.cleanup và tmtest.export để đóng & xuất report session.", NamedTextColor.RED));
                    return;
                }
                plugin.getSessionManager().requireSessionAccess(actorId, isAdminOverride(sender), SafetyMode.SAFE);
                Path outDir = plugin.getSessionManager().closeActiveSession(actorId.toString());
                sender.sendMessage(Component.text("✔ Đã cleanup, đóng session và xuất report tại: " + outDir, NamedTextColor.GREEN));
            }
            default -> sender.sendMessage(Component.text("Usage: /tmtest session <create|confirm|info|close>", NamedTextColor.YELLOW));
        }
    }

    private void handleLocation(CommandSender sender, String[] args) {
        String op = args.length >= 2 ? args[1].toLowerCase(Locale.ROOT) : "list";
        switch (op) {
            case "list" -> {
                Map<String, Location> locs = plugin.getSavedLocations();
                sender.sendMessage(Component.text("✦ Test Locations (" + locs.size() + "): " + String.join(", ", locs.keySet()), NamedTextColor.AQUA));
            }
            case "set" -> {
                if (!sender.hasPermission("tmtest.controlled")) {
                    sender.sendMessage(Component.text("✖ Cần quyền tmtest.controlled để ghi điểm test vào locations.yml.", NamedTextColor.RED));
                    return;
                }
                if (!(sender instanceof Player p) || args.length < 3) {
                    sender.sendMessage(Component.text("Usage (Player): /tmtest location set <name>", NamedTextColor.YELLOW));
                    return;
                }
                String name = args[2].trim();
                if (!ScenarioDefinition.SAFE_WAYPOINT.matcher(name).matches()) {
                    sender.sendMessage(Component.text("✖ Tên waypoint chỉ được chứa chữ, số, '_', '-' (1–48 ký tự, không dấu chấm).", NamedTextColor.RED));
                    return;
                }
                plugin.saveLocation(name, p.getLocation());
                sender.sendMessage(Component.text("✔ Đã lưu điểm test '" + name + "' tại " + p.getWorld().getName() + " (" + p.getLocation().getBlockX() + "," + p.getLocation().getBlockY() + "," + p.getLocation().getBlockZ() + ").", NamedTextColor.GREEN));
            }
            case "tp" -> {
                if (!(sender instanceof Player p) || args.length < 3) {
                    sender.sendMessage(Component.text("Usage (Player): /tmtest location tp <name>", NamedTextColor.YELLOW));
                    return;
                }
                Location target = plugin.getSavedLocations().get(args[2].trim());
                if (target == null) {
                    sender.sendMessage(Component.text("✖ Không tìm thấy điểm test '" + args[2] + "'.", NamedTextColor.RED));
                    return;
                }
                p.teleport(target);
                sender.sendMessage(Component.text("✔ Đã dịch chuyển tới '" + args[2] + "'.", NamedTextColor.GREEN));
            }
            default -> sender.sendMessage(Component.text("Usage: /tmtest location <list|set <name>|tp <name>>", NamedTextColor.YELLOW));
        }
    }

    private void handleBoss(CommandSender sender, String[] args) {
        String op = args.length >= 2 ? args[1].toLowerCase(Locale.ROOT) : "list";
        Player actor = sender instanceof Player p ? p : null;
        UUID actorId = actorUuid(sender);
        switch (op) {
            case "list" -> {
                sender.sendMessage(Component.text("✦ 20 Boss Catalog (" + BossLocationCatalog.all().size() + "): " + String.join(", ", BossLocationCatalog.allBossIds()), NamedTextColor.GOLD));
                List<String> bosses = plugin.getRegistryScanner().scanLiveServer().bossIds();
                if (!bosses.isEmpty()) {
                    sender.sendMessage(Component.text("• MythicMobs Discovered (" + bosses.size() + "): " + String.join(", ", bosses), NamedTextColor.GRAY));
                }
            }
            case "tp", "locate" -> handleBossLocateTeleport(sender, args, 2);
            case "vfx" -> handleBossVfx(sender, args, 2);
            case "spawn" -> handleQuickSpawn(sender, args, 2);
            case "backend" -> handleBossBackend(sender, args);
            case "inspect" -> {
                TestSession s = plugin.getSessionManager().requireSessionAccess(actorId, true, SafetyMode.SAFE);
                reportLastAction(sender, "boss.inspect", runSingleAction(s, actor, "boss.inspect", Map.of()));
            }
            case "directhp" -> {
                if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;
                double pct = parseValidPercent(args.length >= 3 ? args[2] : "65");
                TestSession s = plugin.getSessionManager().requireSessionAccess(actorId, isAdminOverride(sender), SafetyMode.CONTROLLED);
                reportLastAction(sender, "boss.direct_hp_test (" + pct + "%)", runSingleAction(s, actor, "boss.direct_hp_test", Map.of("thresholds", List.of(pct))));
            }
            case "combatgate" -> {
                if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;
                TestSession s = plugin.getSessionManager().requireSessionAccess(actorId, isAdminOverride(sender), SafetyMode.CONTROLLED);
                List<Double> thresholds = args.length >= 3 ? List.of(parseValidPercent(args[2])) : List.of(65.0, 45.0, 35.0);
                reportLastAction(sender, "boss.combat_gate_test " + thresholds, runSingleAction(s, actor, "boss.combat_gate_test", Map.of("thresholds", thresholds)));
            }
            case "cleanup" -> handleCleanup(sender);
            default -> sender.sendMessage(Component.text("Usage: /tmtest boss <list|tp <id>|spawn <id> [legacy]|backend <datapack|mythic>|vfx <id>|inspect|directhp <pct>|combatgate [pct]|cleanup>", NamedTextColor.YELLOW));
        }
    }

    private void handleBossBackend(CommandSender sender, String[] args) {
        if (args.length < 3) {
            boolean isDp = plugin.getBossLocatorService().isDatapackBossBackend();
            sender.sendMessage(Component.text(
                "✦ Boss Backend hiện tại: " + (isDp ? "DATAPACK (#boss_backend = 1)" : "MYTHIC ROLLBACK (#boss_backend = 0)"),
                isDp ? NamedTextColor.GREEN : NamedTextColor.GOLD
            ));
            sender.sendMessage(Component.text("• Chuyển nhanh: ", NamedTextColor.GRAY)
                .append(BossLocatorService.chatBtn("[Datapack Engine]", "/tmtest boss backend datapack", "Đặt #boss_backend tm.cfg = 1", NamedTextColor.GREEN))
                .append(Component.text(" "))
                .append(BossLocatorService.chatBtn("[MythicMobs Rollback]", "/tmtest boss backend mythic", "Đặt #boss_backend tm.cfg = 0", NamedTextColor.GOLD)));
            return;
        }
        if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;

        String mode = args[2].trim().toLowerCase(Locale.ROOT);
        boolean datapack;
        if ("datapack".equals(mode) || "dp".equals(mode) || "1".equals(mode)) {
            datapack = true;
        } else if ("mythic".equals(mode) || "legacy".equals(mode) || "mm".equals(mode) || "0".equals(mode)) {
            datapack = false;
        } else {
            sender.sendMessage(Component.text("Usage: /tmtest boss backend <datapack|mythic>", NamedTextColor.YELLOW));
            return;
        }

        plugin.getBossLocatorService().setBossBackend(datapack);
        String backendName = datapack ? "datapack" : "mythic";
        sender.sendMessage(Component.text(
            datapack
                ? "✔ Đã chuyển Boss Backend sang 100% Datapack Boss Engine (`#boss_backend tm.cfg = 1`)."
                : "✔ Đã chuyển Boss Backend sang MythicMobs/BetterModel Rollback (`#boss_backend tm.cfg = 0`).",
            datapack ? NamedTextColor.GREEN : NamedTextColor.GOLD
        ));
        plugin.getSessionManager().getActiveSession().ifPresent(s ->
            s.recordEvent("INFO", "BOSS", "BOSS_BACKEND_SWITCHED", actorUuid(sender).toString(),
                sender instanceof Player p ? p.getWorld().getName() : null,
                "Switched boss backend to " + backendName,
                Map.of("backend", backendName, "score", datapack ? 1 : 0))
        );
    }

    private void handleMob(CommandSender sender, String[] args) {
        String op = args.length >= 2 ? args[1].toLowerCase(Locale.ROOT) : "list";
        Player actor = sender instanceof Player p ? p : null;
        UUID actorId = actorUuid(sender);
        switch (op) {
            case "list" -> {
                List<String> mobs = plugin.getRegistryScanner().scanLiveServer().mobIds();
                sender.sendMessage(Component.text("✦ Discovered Mobs (" + mobs.size() + "): " + String.join(", ", mobs), NamedTextColor.GREEN));
            }
            case "dummy" -> {
                if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;
                TestSession s = plugin.getSessionManager().requireSessionAccess(actorId, isAdminOverride(sender), SafetyMode.CONTROLLED);
                reportLastAction(sender, "mob.dummy (TRIP_DUMMY)", runSingleAction(s, actor, "boss.summon", Map.of("mob_id", "TRIP_DUMMY")));
            }
            case "spawn" -> {
                if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;
                if (args.length < 3 || !ScenarioDefinition.SAFE_IDENTIFIER.matcher(args[2].trim()).matches()) {
                    sender.sendMessage(Component.text("Usage: /tmtest mob spawn <valid_mob_id>", NamedTextColor.YELLOW));
                    return;
                }
                TestSession s = plugin.getSessionManager().requireSessionAccess(actorId, isAdminOverride(sender), SafetyMode.CONTROLLED);
                reportLastAction(sender, "mob.spawn " + args[2], runSingleAction(s, actor, "boss.summon", Map.of("mob_id", args[2].trim())));
            }
            default -> sender.sendMessage(Component.text("Usage: /tmtest mob <list|spawn <id>|dummy>", NamedTextColor.YELLOW));
        }
    }

    private void handleSkill(CommandSender sender, String[] args) {
        String op = args.length >= 2 ? args[1].toLowerCase(Locale.ROOT) : "list";
        List<String> skills = plugin.getRegistryScanner().scanLiveServer().skillIds();
        switch (op) {
            case "list" -> sender.sendMessage(Component.text("✦ MythicMobs Skills (" + skills.size() + "). Dùng /tmtest skill search <từ khóa> để lọc.", NamedTextColor.LIGHT_PURPLE));
            case "search" -> {
                String q = args.length >= 3 ? args[2].toLowerCase(Locale.ROOT) : "";
                List<String> matched = skills.stream().filter(s -> s.toLowerCase(Locale.ROOT).contains(q)).limit(25).toList();
                sender.sendMessage(Component.text("✦ Kết quả ('" + q + "', hiển thị " + matched.size() + "): " + String.join(", ", matched), NamedTextColor.AQUA));
            }
            case "cast" -> {
                if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;
                if (args.length < 3 || !ScenarioDefinition.SAFE_IDENTIFIER.matcher(args[2].trim()).matches()) {
                    sender.sendMessage(Component.text("Usage: /tmtest skill cast <valid_skill_id>", NamedTextColor.YELLOW));
                    return;
                }
                TestSession s = plugin.getSessionManager().requireSessionAccess(actorUuid(sender), isAdminOverride(sender), SafetyMode.CONTROLLED);
                reportLastAction(sender, "skill.cast " + args[2], runSingleAction(s, sender instanceof Player p ? p : null, "boss.skill_smoke_test", Map.of("skill", args[2].trim())));
            }
            default -> sender.sendMessage(Component.text("Usage: /tmtest skill <list|search <query>|cast <skill_id>>", NamedTextColor.YELLOW));
        }
    }

    private void handleItem(CommandSender sender, String[] args) {
        if (!(sender instanceof Player p)) {
            sender.sendMessage(Component.text("Lệnh /tmtest item cần người chơi.", NamedTextColor.YELLOW));
            return;
        }
        String op = args.length >= 2 ? args[1].toLowerCase(Locale.ROOT) : "inspect";
        if ("inspect".equals(op)) {
            ItemStack hand = p.getInventory().getItemInMainHand();
            if (hand.getType().isAir()) {
                p.sendMessage(Component.text("✖ Tay chính đang trống.", NamedTextColor.YELLOW));
                return;
            }
            String compStr = hand.hasItemMeta() ? hand.getItemMeta().getAsComponentString() : "{}";
            p.sendMessage(Component.text("✦ Item: " + hand.getType() + " x" + hand.getAmount(), NamedTextColor.GOLD));
            p.sendMessage(Component.text("• Components: " + plugin.getPrivacyRedactor().sanitizeText(compStr), NamedTextColor.GRAY));
            plugin.getSessionManager().getActiveSession().ifPresent(s ->
                s.recordEvent("INFO", "ITEM", "ITEM_INSPECTED", p.getUniqueId().toString(), p.getWorld().getName(),
                    "Inspected held item " + hand.getType(), Map.of("material", hand.getType().name(), "amount", hand.getAmount()))
            );
        } else {
            p.sendMessage(Component.text("Usage: /tmtest item inspect", NamedTextColor.YELLOW));
        }
    }

    private void handlePlayer(CommandSender sender, String[] args) {
        TestSession s = plugin.getSessionManager().requireSessionAccess(actorUuid(sender), true, SafetyMode.SAFE);
        Player target = (args.length >= 3) ? Bukkit.getPlayerExact(args[2]) : (sender instanceof Player p ? p : null);
        reportLastAction(sender, "player.inspect", runSingleAction(s, target, "player.inspect", Map.of()));
    }

    private void handleScenario(CommandSender sender, String[] args) {
        String op = args.length >= 2 ? args[1].toLowerCase(Locale.ROOT) : "list";
        UUID actorId = actorUuid(sender);
        switch (op) {
            case "list" -> {
                sender.sendMessage(Component.text("✦ Available Scenarios (" + plugin.getScenarios().size() + "):", NamedTextColor.GREEN));
                for (ScenarioDefinition sc : plugin.getScenarios().values()) {
                    sender.sendMessage(Component.text("  - " + sc.id() + " [" + sc.safetyMode() + ", " + sc.steps().size() + " steps] — " + sc.name(), NamedTextColor.GRAY));
                }
            }
            case "run" -> {
                if (args.length < 3) {
                    sender.sendMessage(Component.text("Usage: /tmtest scenario run <scenario_id>", NamedTextColor.YELLOW));
                    return;
                }
                ScenarioDefinition sc = plugin.getScenarios().get(args[2]);
                if (sc == null) {
                    sender.sendMessage(Component.text("✖ Không tìm thấy scenario '" + args[2] + "'.", NamedTextColor.RED));
                    return;
                }
                if (!checkModePermission(sender, sc.safetyMode())) return;
                if (!sender.hasPermission("tmtest.export")) {
                    sender.sendMessage(Component.text("✖ Chạy scenario tự động cần quyền tmtest.export (do tự xuất report cuối phiên).", NamedTextColor.RED));
                    return;
                }
                TestSession s = plugin.getSessionManager().requireSessionAccess(actorId, isAdminOverride(sender), sc.safetyMode());
                plugin.getScenarioRunner().start(sc, s, sender instanceof Player p ? p : null);
            }
            case "status" -> {
                var r = plugin.getScenarioRunner();
                String scName = r.getActiveScenario() != null ? r.getActiveScenario().id() : "NONE";
                sender.sendMessage(Component.text("✦ Scenario Runner: " + r.getState() + " | Scenario=" + scName + " | Step=" + r.getCurrentStepIndex(), NamedTextColor.AQUA));
            }
            case "pause" -> {
                if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;
                sender.sendMessage(Component.text(plugin.getScenarioRunner().pause() ? "⏸ Đã tạm dừng scenario." : "✖ Không có scenario đang chạy.", NamedTextColor.YELLOW));
            }
            case "resume" -> {
                if (!checkModePermission(sender, SafetyMode.CONTROLLED)) return;
                sender.sendMessage(Component.text(plugin.getScenarioRunner().resume() ? "▶ Đã tiếp tục scenario." : "✖ Không có scenario đang tạm dừng.", NamedTextColor.GREEN));
            }
            case "cancel" -> {
                if (!sender.hasPermission("tmtest.cleanup")) {
                    sender.sendMessage(Component.text("✖ Thiếu quyền tmtest.cleanup.", NamedTextColor.RED));
                    return;
                }
                TestSession active = plugin.getSessionManager().getActiveSession().orElse(null);
                if (active != null && !isAdminOverride(sender) && !active.getOwnerUuid().equals(actorId)) {
                    sender.sendMessage(Component.text("✖ Chỉ chủ phiên hoặc admin mới có thể hủy scenario.", NamedTextColor.RED));
                    return;
                }
                boolean ok = plugin.getScenarioRunner().cancel(active, actorId.toString());
                sender.sendMessage(Component.text(ok ? "✖ Đã hủy scenario & chạy cleanup." : "✖ Không có scenario nào đang chạy.", NamedTextColor.RED));
            }
            default -> sender.sendMessage(Component.text("Usage: /tmtest scenario <list|run <id>|status|pause|resume|cancel>", NamedTextColor.YELLOW));
        }
    }

    private void handleReport(CommandSender sender, String[] args) throws Exception {
        String op = args.length >= 2 ? args[1].toLowerCase(Locale.ROOT) : "list";
        UUID actorId = actorUuid(sender);
        switch (op) {
            case "export" -> {
                if (!sender.hasPermission("tmtest.export")) {
                    sender.sendMessage(Component.text("✖ Thiếu quyền tmtest.export.", NamedTextColor.RED));
                    return;
                }
                TestSession s = plugin.getSessionManager().requireSessionAccess(actorId, isAdminOverride(sender), SafetyMode.SAFE);
                if (plugin.getSessionManager().isExportRequiresConfirmation()) {
                    if (args.length >= 4 && "confirm".equalsIgnoreCase(args[2])) {
                        if (!plugin.getSessionManager().verifyAndConsumeExportToken(actorId, args[3])) {
                            sender.sendMessage(Component.text("✖ Token xác nhận export không hợp lệ hoặc đã hết hạn.", NamedTextColor.RED));
                            return;
                        }
                    } else {
                        ConfirmationToken tok = plugin.getSessionManager().requestExportConfirmation(actorId);
                        sender.sendMessage(Component.text("⚠ [Export Privacy Guard] Xác nhận xuất report trong 60s: /tmtest report export confirm " + tok.token(), NamedTextColor.YELLOW));
                        return;
                    }
                }
                Path dir = plugin.getSessionManager().exportReport(s, actorId.toString());
                sender.sendMessage(Component.text("✔ Đã xuất AI-readable report bundle cục bộ tại: " + dir, NamedTextColor.GREEN));
            }
            case "list" -> {
                Path root = plugin.getReportsRoot();
                if (!Files.exists(root)) {
                    sender.sendMessage(Component.text("Chưa có report nào trong " + root, NamedTextColor.YELLOW));
                    return;
                }
                List<String> names = new ArrayList<>();
                try (Stream<Path> walk = Files.walk(root, 4)) {
                    walk.filter(Files::isDirectory)
                        .filter(p -> p.getFileName().toString().startsWith("TMTS-"))
                        .sorted()
                        .forEach(p -> names.add(p.getFileName().toString()));
                }
                sender.sendMessage(Component.text("✦ Saved Reports (" + names.size() + "): " + String.join(", ", names.subList(Math.max(0, names.size() - 10), names.size())), NamedTextColor.AQUA));
            }
            case "ai-prompt" -> sender.sendMessage(Component.text("✦ Mỗi thư mục report đã tự tạo sẵn file `ai-analysis-input.md` chứa prompt chuẩn §5.3. Đính kèm `manifest.json`, `summary.md`, `events.jsonl`, `assertions.jsonl`, `environment.json`, `cleanup.json` (và `errors.jsonl` nếu có) cho AI.", NamedTextColor.LIGHT_PURPLE));
            default -> sender.sendMessage(Component.text("Usage: /tmtest report <export [confirm <token>]|list|ai-prompt>", NamedTextColor.YELLOW));
        }
    }

    private void handleDiagnostics(CommandSender sender) {
        Optional<TestSession> active = plugin.getSessionManager().getActiveSession();
        TestSession temp = active.orElseGet(() -> new TestSession("DIAG-SNAPSHOT", CONSOLE_UUID, SafetyMode.SAFE, java.time.Instant.now()));
        MetricSample m = plugin.getSessionManager().captureMetricSample(temp);
        active.ifPresent(s -> s.recordMetric(m));
        sender.sendMessage(Component.text("✦ Diagnostics — TPS(1m)=" + m.tps1m() + " | MSPT(avg)=" + m.msptAvg() + "ms | Heap=" + m.heapUsedMb() + "/" + m.heapMaxMb() + "MB | Entities=" + m.entities() + " | Chunks=" + m.loadedChunks(), NamedTextColor.AQUA));
    }

    private void handleCleanup(CommandSender sender) {
        if (!sender.hasPermission("tmtest.cleanup")) {
            sender.sendMessage(Component.text("✖ Thiếu quyền tmtest.cleanup.", NamedTextColor.RED));
            return;
        }
        UUID actorId = actorUuid(sender);
        TestSession s = plugin.getSessionManager().requireSessionAccess(actorId, isAdminOverride(sender), SafetyMode.SAFE);
        CleanupReport r = plugin.getSessionManager().cleanupSession(s, actorId.toString());
        sender.sendMessage(Component.text("✦ Cleanup [" + r.status() + "]: created=" + r.entitiesCreated() + " removed=" + r.entitiesRemoved() + " missing=" + r.entitiesAlreadyMissing() + " remaining=" + r.entitiesRemaining() + " tasks=" + r.tasksCancelled(), r.status().name().equals("CLEAN") ? NamedTextColor.GREEN : NamedTextColor.RED));
    }

    private AssertionRecord runSingleAction(TestSession s, Player actor, String actionName, Map<String, Object> params) {
        var handler = plugin.getActionRegistry().get(actionName);
        if (handler == null) {
            throw new IllegalArgumentException("Unregistered action: " + actionName);
        }
        int before = s.snapshotAssertions().size();
        ScenarioDefinition adHoc = new ScenarioDefinition(
            s.getScenarioId(), "Manual Action", 1, List.of(), s.getSafetyMode(), 60,
            List.of(new ScenarioStep("manual", actionName, params)),
            s.getReportOptions()
        );
        handler.execute(new ActionContext(plugin, s, plugin.getSessionManager(), plugin.getRegistryScanner(), adHoc, actor, plugin.getSavedLocations()), new ScenarioStep("manual", actionName, params));
        List<AssertionRecord> after = s.snapshotAssertions();
        return after.size() > before ? after.get(after.size() - 1) : null;
    }

    private void reportLastAction(CommandSender sender, String label, AssertionRecord rec) {
        if (rec == null) {
            sender.sendMessage(Component.text("✦ " + label + " đã thực thi (không có assertion nào được ghi).", NamedTextColor.YELLOW));
            return;
        }
        NamedTextColor col = switch (rec.status()) {
            case PASS -> NamedTextColor.GREEN;
            case FAIL -> NamedTextColor.RED;
            case BLOCKED -> NamedTextColor.GOLD;
            case INCONCLUSIVE -> NamedTextColor.YELLOW;
        };
        sender.sendMessage(Component.text("✦ " + label + " [" + rec.status().name() + "]: " + plugin.getPrivacyRedactor().sanitizeMap(rec.actual()), col));
    }

    private static double parseValidPercent(String raw) {
        double v = Double.parseDouble(raw.trim());
        if (!Double.isFinite(v) || v <= 0.0 || v > 100.0) {
            throw new IllegalArgumentException("Tỷ lệ phần trăm HP phải nằm trong khoảng (0, 100], nhận được: " + raw);
        }
        return v;
    }

    @Override
    public Collection<String> suggest(CommandSourceStack stack, String[] args) {
        if (!stack.getSender().hasPermission("tmtest.use")) return List.of();
        if (args.length <= 1) {
            String p = args.length == 0 ? "" : args[0].toLowerCase(Locale.ROOT);
            return ROOT_SUBS.stream().filter(s -> s.startsWith(p)).toList();
        }
        String sub = args[0].toLowerCase(Locale.ROOT);
        String cur = args[args.length - 1].toLowerCase(Locale.ROOT);
        if (args.length == 2) {
            return switch (sub) {
                case "tp", "locate" -> suggestBossIds(cur, false);
                case "spawn" -> suggestBossIds(cur, true);
                case "vfx" -> suggestVfxBossIds(cur);
                case "altar" -> BossLocationCatalog.sanctuaryAltars().stream().map(BossEntry::bossId).filter(o -> o.startsWith(cur)).toList();
                case "guardian" -> BossLocationCatalog.structureGuardians().stream().map(BossEntry::bossId).filter(o -> o.startsWith(cur)).toList();
                case "run" -> plugin.getScenarios().keySet().stream().filter(o -> o.toLowerCase(Locale.ROOT).startsWith(cur)).toList();
                case "gui" -> List.of("dashboard", "bosses", "scenarios").stream().filter(o -> o.startsWith(cur)).toList();
                case "session" -> List.of("create", "confirm", "info", "close").stream().filter(o -> o.startsWith(cur)).toList();
                case "boss" -> List.of("list", "tp", "locate", "spawn", "backend", "vfx", "inspect", "directhp", "combatgate", "cleanup").stream().filter(o -> o.startsWith(cur)).toList();
                case "mob" -> List.of("list", "spawn", "dummy").stream().filter(o -> o.startsWith(cur)).toList();
                case "skill" -> List.of("list", "search", "cast").stream().filter(o -> o.startsWith(cur)).toList();
                case "location" -> List.of("list", "set", "tp").stream().filter(o -> o.startsWith(cur)).toList();
                case "scenario" -> List.of("list", "run", "status", "pause", "resume", "cancel").stream().filter(o -> o.startsWith(cur)).toList();
                case "report" -> List.of("export", "list", "ai-prompt").stream().filter(o -> o.startsWith(cur)).toList();
                case "item", "player" -> List.of("inspect").stream().filter(o -> o.startsWith(cur)).toList();
                default -> List.of();
            };
        }
        if (args.length == 3) {
            if ("spawn".equals(sub)) {
                return List.of("legacy", "datapack").stream().filter(o -> o.startsWith(cur)).toList();
            }
            if ("session".equals(sub) && "create".equalsIgnoreCase(args[1])) {
                return List.of("SAFE", "CONTROLLED", "DESTRUCTIVE").stream().filter(o -> o.toLowerCase(Locale.ROOT).startsWith(cur)).toList();
            }
            if ("scenario".equals(sub) && "run".equalsIgnoreCase(args[1])) {
                return plugin.getScenarios().keySet().stream().filter(o -> o.toLowerCase(Locale.ROOT).startsWith(cur)).toList();
            }
            if ("boss".equals(sub) && ("tp".equalsIgnoreCase(args[1]) || "locate".equalsIgnoreCase(args[1]))) {
                return suggestBossIds(cur, false);
            }
            if ("boss".equals(sub) && "vfx".equalsIgnoreCase(args[1])) {
                return suggestVfxBossIds(cur);
            }
            if ("boss".equals(sub) && "spawn".equalsIgnoreCase(args[1])) {
                return suggestBossIds(cur, true);
            }
            if ("boss".equals(sub) && "backend".equalsIgnoreCase(args[1])) {
                return List.of("datapack", "mythic").stream().filter(o -> o.startsWith(cur)).toList();
            }
            if ("mob".equals(sub) && "spawn".equalsIgnoreCase(args[1])) {
                return plugin.getRegistryScanner().scanLiveServer().mobIds().stream().filter(o -> o.toLowerCase(Locale.ROOT).startsWith(cur)).toList();
            }
            if ("location".equals(sub) && "tp".equalsIgnoreCase(args[1])) {
                return plugin.getSavedLocations().keySet().stream().filter(o -> o.toLowerCase(Locale.ROOT).startsWith(cur)).toList();
            }
        }
        if (args.length == 4 && "boss".equals(sub) && "spawn".equalsIgnoreCase(args[1])) {
            return List.of("legacy", "datapack").stream().filter(o -> o.startsWith(cur)).toList();
        }
        return List.of();
    }

    private List<String> suggestBossIds(String prefix, boolean includeMythicIds) {
        Set<String> out = new LinkedHashSet<>();
        for (String id : BossLocationCatalog.allBossIds()) {
            if (id.toLowerCase(Locale.ROOT).startsWith(prefix)) {
                out.add(id);
            }
        }
        if (includeMythicIds) {
            for (String mmId : plugin.getRegistryScanner().scanLiveServer().bossIds()) {
                if (mmId.toLowerCase(Locale.ROOT).startsWith(prefix)) {
                    out.add(mmId);
                }
            }
        }
        return List.copyOf(out);
    }

    private List<String> suggestVfxBossIds(String prefix) {
        Set<String> out = new LinkedHashSet<>();
        for (String id : BossLocationCatalog.allBossIds()) {
            if (id.toLowerCase(Locale.ROOT).startsWith(prefix)) {
                out.add(id);
            }
        }
        for (String extra : List.of("witch_kaidaia", "witch_malificaia", "witch_sylvanaia")) {
            if (extra.startsWith(prefix)) {
                out.add(extra);
            }
        }
        return List.copyOf(out);
    }
}
