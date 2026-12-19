package com.tripmonogatari.core.command;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.boss.BossCombatListener;
import com.tripmonogatari.core.boss.BossMechanicsListener;
import com.tripmonogatari.core.character.AwakeningManager;
import com.tripmonogatari.core.character.CharacterGui;
import com.tripmonogatari.core.character.ElementManager;
import com.tripmonogatari.core.character.ElementSkillManager;
import com.tripmonogatari.core.character.ElementType;
import com.tripmonogatari.core.character.PlayerProfile;
import com.tripmonogatari.core.character.ProfileStorage;
import com.tripmonogatari.core.character.RaceManager;
import com.tripmonogatari.core.character.RaceType;
import com.tripmonogatari.core.curios.CuriosGuiManager;
import com.tripmonogatari.core.spirit.SpiritElement;
import com.tripmonogatari.core.spirit.SpiritProfile;
import com.tripmonogatari.core.spirit.SpiritProfileManager;
import com.tripmonogatari.core.survival.BackpackManager;
import com.tripmonogatari.core.survival.CorpseGraveManager;
import com.tripmonogatari.core.survival.WaystoneManager;
import com.tripmonogatari.core.wildlife.QuirkyWildlifeManager;
import com.tripmonogatari.core.wildlife.RibbitProfession;
import com.tripmonogatari.core.wildlife.WildlifeType;
import io.papermc.paper.command.brigadier.BasicCommand;
import io.papermc.paper.command.brigadier.CommandSourceStack;
import io.papermc.paper.plugin.lifecycle.event.types.LifecycleEvents;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.event.ClickEvent;
import net.kyori.adventure.text.event.HoverEvent;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.OfflinePlayer;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collection;
import java.util.List;
import java.util.Locale;
import java.util.Set;
import java.util.UUID;
import java.util.regex.Pattern;

/**
 * Native Paper 26.3 Brigadier commands for Trip Monogatari (Physical-First UX):
 *  - `/trip` (aliases: `/tm`, `/menu`) -> opens Main Hub Dialog immediately when called with no args
 *  - 1-word player shortcuts: `/char` (`/nhanvat`), `/quest` (`/nhiemvu`)
 *  - Physical world/item systems (Waystones Lodestone, Handheld Backpacks, Hộp Cổ Vật Curios Pouch)
 *    have NO top-level chat shortcuts so players interact physically in-world.
 *  - Preserves all `/trip admin` MythicMobs hooks (`recover`, `parry`, `interrupt`), `status`, and `reload`.
 */
public final class TripCommand implements BasicCommand {

    public static final Set<String> REGISTERED_PLAYER_COMMANDS = Set.of(
        "trip", "tm", "menu", "char", "nhanvat", "quest", "nhiemvu"
    );

    private static final Pattern DIALOG_ID_PATTERN = Pattern.compile("^[a-z0-9_]{1,64}$");
    private static final Pattern SAFE_PLAYER_NAME = Pattern.compile("^[A-Za-z0-9_.]{1,32}$");
    private static final Pattern SAFE_OBJECTIVE = Pattern.compile("^[a-z0-9_]{1,32}$");

    private final TripMonogatariPlugin plugin;
    private final CuriosGuiManager curios;
    private final BackpackManager backpacks;
    private final WaystoneManager waystones;
    private final CorpseGraveManager graves;
    private final BossCombatListener bossCombat;
    private final BossMechanicsListener bossMechanics;
    private final CharacterGui characterGui;
    private final RaceManager raceManager;
    private final ElementManager elementManager;
    private final AwakeningManager awakeningManager;
    private final ElementSkillManager elementSkillManager;
    private final ProfileStorage profileStorage;
    private final SpiritProfileManager spiritManager;
    private final QuirkyWildlifeManager wildlifeManager;

    private TripCommand(
        TripMonogatariPlugin plugin,
        CuriosGuiManager curios,
        BackpackManager backpacks,
        WaystoneManager waystones,
        CorpseGraveManager graves,
        BossCombatListener bossCombat,
        BossMechanicsListener bossMechanics,
        CharacterGui characterGui,
        RaceManager raceManager,
        ElementManager elementManager,
        AwakeningManager awakeningManager,
        ElementSkillManager elementSkillManager,
        ProfileStorage profileStorage,
        SpiritProfileManager spiritManager,
        QuirkyWildlifeManager wildlifeManager
    ) {
        this.plugin = plugin;
        this.curios = curios;
        this.backpacks = backpacks;
        this.waystones = waystones;
        this.graves = graves;
        this.bossCombat = bossCombat;
        this.bossMechanics = bossMechanics;
        this.characterGui = characterGui;
        this.raceManager = raceManager;
        this.elementManager = elementManager;
        this.awakeningManager = awakeningManager;
        this.elementSkillManager = elementSkillManager;
        this.profileStorage = profileStorage;
        this.spiritManager = spiritManager;
        this.wildlifeManager = wildlifeManager;
    }

    public static void register(
        TripMonogatariPlugin plugin,
        CuriosGuiManager curios,
        BackpackManager backpacks,
        WaystoneManager waystones,
        CorpseGraveManager graves,
        BossCombatListener bossCombat,
        BossMechanicsListener bossMechanics,
        CharacterGui characterGui,
        RaceManager raceManager,
        ElementManager elementManager,
        AwakeningManager awakeningManager,
        ElementSkillManager elementSkillManager,
        ProfileStorage profileStorage,
        SpiritProfileManager spiritManager,
        QuirkyWildlifeManager wildlifeManager
    ) {
        TripCommand cmd = new TripCommand(
            plugin, curios, backpacks, waystones, graves, bossCombat, bossMechanics,
            characterGui, raceManager, elementManager, awakeningManager, elementSkillManager, profileStorage,
            spiritManager, wildlifeManager
        );
        plugin.getLifecycleManager().registerEventHandler(LifecycleEvents.COMMANDS, event -> {
            var registrar = event.registrar();
            registrar.register("trip", "Mở Menu Chính & Lệnh Trip Monogatari", List.of("tm", "menu"), cmd);
            registrar.register("char", "Mở Hồ Sơ Chức Nghiệp & Linh Giới", List.of("nhanvat"), shortcut(cmd, "char"));
            registrar.register("quest", "Mở Sổ Tay 4 Nhánh & 10 Chương Thành Tựu", List.of("nhiemvu"), shortcut(cmd, "quest"));
        });
    }

    private static BasicCommand shortcut(TripCommand delegate, String fixedSub) {
        return new BasicCommand() {
            @Override
            public void execute(CommandSourceStack stack, String[] args) {
                String[] forwarded = new String[args.length + 1];
                forwarded[0] = fixedSub;
                System.arraycopy(args, 0, forwarded, 1, args.length);
                delegate.execute(stack, forwarded);
            }

            @Override
            public Collection<String> suggest(CommandSourceStack stack, String[] args) {
                String[] forwarded = new String[args.length + 1];
                forwarded[0] = fixedSub;
                System.arraycopy(args, 0, forwarded, 1, args.length);
                return delegate.suggest(stack, forwarded);
            }
        };
    }

    @Override
    public void execute(CommandSourceStack stack, String[] args) {
        var sender = stack.getSender();
        if (args.length == 0) {
            if (sender instanceof Player p) {
                openDatapackDialog(p, "main");
                return;
            }
            sender.sendMessage(Component.text("Usage: /trip <status|reload|admin ...> (Player shortcuts: /trip, /char, /quest)", NamedTextColor.YELLOW));
            return;
        }

        String sub = args[0].toLowerCase(Locale.ROOT);
        switch (sub) {
            case "menu", "hub" -> {
                if (sender instanceof Player p) {
                    openDatapackDialog(p, "main");
                }
            }
            case "char", "nhanvat", "character", "class" -> {
                if (sender instanceof Player p) {
                    if (isRollbackRaceElementEnabled()) {
                        characterGui.open(p);
                    } else {
                        openDatapackDialog(p, "class_hub");
                    }
                }
            }
            case "spirit", "element" -> {
                if (sender instanceof Player p) {
                    openDatapackDialog(p, "spirit_journal");
                }
            }
            case "curios", "phukien" -> {
                if (sender instanceof Player p) {
                    p.sendMessage(Component.text("✦ [Hộp Cổ Vật] Cầm Hộp Cổ Vật trên tay và Chuột Phải để mở khoang 6 ô kéo-thả!", NamedTextColor.LIGHT_PURPLE));
                }
            }
            case "waystone", "ws" -> {
                if (sender instanceof Player p) {
                    p.sendMessage(Component.text("✦ [Waystone] Chuột Phải trực tiếp vào khối Đá Định Hướng (Lodestone) ngoài thế giới để dịch chuyển!", NamedTextColor.GREEN));
                }
            }
            case "quest", "nhiemvu" -> {
                if (sender instanceof Player p) {
                    openDatapackDialog(p, "quest_book");
                }
            }
            case "backpack", "bp", "balo", "bag" -> {
                if (sender instanceof Player p) {
                    p.sendMessage(Component.text("✦ [Ba Lô] Cầm Ba Lô trên tay và Chuột Phải để mở (Shift + Chuột Phải để nâng cấp)!", NamedTextColor.YELLOW));
                }
            }
            case "boss" -> {
                if (sender instanceof Player p) {
                    if (args.length > 1 && "rank".equalsIgnoreCase(args[1])) {
                        openDatapackDialog(p, "altar_rank");
                    } else {
                        openDatapackDialog(p, "boss_guide");
                    }
                }
            }
            case "rank" -> {
                if (sender instanceof Player p) {
                    if (bossMechanics != null && plugin.getConfig().getBoolean("boss-system.altar-rank.enabled", false)) {
                        bossMechanics.upgradeHeldItemRank(p);
                    } else {
                        openDatapackDialog(p, "altar_rank");
                    }
                }
            }
            case "awaken" -> {
                if (sender instanceof Player p) {
                    if (isRollbackRaceElementEnabled()) {
                        characterGui.openElementChoice(p);
                    } else {
                        openDatapackDialog(p, "spirit_journal");
                    }
                }
            }
            case "skill", "cast" -> {
                if (sender instanceof Player p) {
                    if (isRollbackRaceElementEnabled()) {
                        elementSkillManager.activateSkill(p);
                    } else {
                        triggerDatapackScore(p, "tm_skill_cfg", 1);
                    }
                }
            }
            case "dummy" -> {
                if (sender instanceof Player p) {
                    boolean clear = args.length > 1 && ("clear".equalsIgnoreCase(args[1]) || "remove".equalsIgnoreCase(args[1]));
                    if (bossMechanics != null && !plugin.getConfig().getBoolean("boss-system.datapack-owned.companion", true)) {
                        bossMechanics.spawnOrClearDummy(p, clear);
                    } else {
                        triggerDatapackScore(p, "tm_dummy", clear ? 2 : 1);
                    }
                }
            }
            case "grave" -> {
                if (sender instanceof Player p) {
                    var pm = Bukkit.getPluginManager();
                    if (pm.isPluginEnabled("GravesX") || pm.isPluginEnabled("Graves")) {
                        p.performCommand("graves");
                    } else if (graves != null && plugin.getConfig().getBoolean("survival.corpse-graves.enabled", false)) {
                        graves.reclaimNearestGrave(p);
                    } else {
                        p.sendMessage(Component.text("✝ [Mộ Giữ Đồ] Hệ thống bia mộ do plugin GravesX quản lý (gõ /graves hoặc chuột phải vào bia mộ).", NamedTextColor.YELLOW));
                    }
                }
            }
            case "help", "?" -> sendHelpCheatSheet(sender);
            case "admin" -> handleAdmin(sender, args);
            case "status" -> handleStatus(sender);
            case "reload" -> {
                if (!sender.hasPermission("tripmonogatari.admin")) {
                    sender.sendMessage(Component.text("Bạn không có quyền admin!", NamedTextColor.RED));
                    return;
                }
                plugin.reloadConfig();
                if (bossMechanics != null) {
                    bossMechanics.reloadMechanicsConfig();
                }
                sender.sendMessage(Component.text("✦ Đã tải lại config.yml & boss-mechanics.yml (thay đổi bật/tắt module cần restart server).", NamedTextColor.GREEN));
            }
            default -> sendHelpCheatSheet(sender);
        }
    }

    private void openDatapackDialog(Player player, String dialogId) {
        String command = buildDialogShowCommand(player.getName(), dialogId);
        if (command == null) {
            player.sendMessage(Component.text("✖ Không thể mở giao diện Dialog.", NamedTextColor.RED));
            return;
        }
        boolean ok = Bukkit.dispatchCommand(Bukkit.getConsoleSender(), command);
        if (!ok) {
            player.sendMessage(Component.text("✖ Không thể mở giao diện " + dialogId + " (hãy kiểm tra Datapack trip_monogatari đã tải).", NamedTextColor.RED));
        }
    }

    private void triggerDatapackScore(Player player, String objective, int value) {
        String command = buildScoreboardSetCommand(player.getName(), objective, value);
        if (command == null) {
            player.sendMessage(Component.text("✖ Không thể kích hoạt tính năng Datapack.", NamedTextColor.RED));
            return;
        }
        boolean ok = Bukkit.dispatchCommand(Bukkit.getConsoleSender(), command);
        if (!ok) {
            player.sendMessage(Component.text("✖ Không thể kích hoạt " + objective + " (kiểm tra Datapack trip_monogatari đã tải).", NamedTextColor.RED));
        }
    }

    public static String buildDialogShowCommand(String playerName, String dialogId) {
        if (playerName == null || !SAFE_PLAYER_NAME.matcher(playerName).matches()) {
            return null;
        }
        if (dialogId == null || !DIALOG_ID_PATTERN.matcher(dialogId).matches()) {
            return null;
        }
        return "dialog show " + playerName + " trip_monogatari:" + dialogId;
    }

    public static String buildScoreboardSetCommand(String playerName, String objective, int value) {
        if (playerName == null || !SAFE_PLAYER_NAME.matcher(playerName).matches()) {
            return null;
        }
        if (objective == null || !SAFE_OBJECTIVE.matcher(objective).matches()) {
            return null;
        }
        return "scoreboard players set " + playerName + " " + objective + " " + value;
    }

    private void sendHelpCheatSheet(CommandSender sender) {
        sender.sendMessage(Component.text("═══ ✦ Trip Monogatari — Sổ Tay & Tương Tác Thế Giới ✦ ═══", NamedTextColor.GOLD, TextDecoration.BOLD));
        if (sender instanceof Player) {
            Component buttons = Component.empty()
                .append(chatButton("[Mở Menu]", "/menu", "Mở Sổ Tay & Menu Chính", NamedTextColor.GOLD))
                .append(Component.text(" "))
                .append(chatButton("[Nhân Vật]", "/char", "Mở Hồ Sơ Tộc & Nguyên Tố", NamedTextColor.AQUA))
                .append(Component.text(" "))
                .append(chatButton("[Nhiệm Vụ]", "/quest", "Mở 4 Nhánh & 10 Chương Thành Tựu", NamedTextColor.GREEN));
            sender.sendMessage(buttons);
        }
        sender.sendMessage(Component.text("• Lệnh nhanh: /menu (/trip, /tm) · /char (/nhanvat) · /quest (/nhiemvu) · /trip boss · /trip rank · /trip grave", NamedTextColor.GRAY));
        sender.sendMessage(Component.text("• Tương tác vật lý: Waystone (Chuột Phải khối Lodestone) · Ba Lô (Chuột Phải trên tay) · Hộp Cổ Vật (Chuột Phải mở 6 ô kéo-thả)", NamedTextColor.AQUA));
        if (sender.hasPermission("tripmonogatari.admin")) {
            sender.sendMessage(Component.text("• [Admin] /trip status · /trip reload · /trip admin <spirit|recover|parry|interrupt>", NamedTextColor.DARK_GRAY));
        }
    }

    private static Component chatButton(String label, String command, String hoverText, NamedTextColor color) {
        return Component.text(label, color, TextDecoration.BOLD)
            .clickEvent(ClickEvent.runCommand(command))
            .hoverEvent(HoverEvent.showText(Component.text(hoverText + " (" + command + ")", color)));
    }

    private boolean isRollbackRaceElementEnabled() {
        return characterGui != null && raceManager != null && elementManager != null && elementSkillManager != null
            && plugin.getConfig().getBoolean("race-element.enabled", false);
    }

    private void handleStatus(CommandSender sender) {
        var cfg = plugin.getConfig();
        int tracked = bossCombat != null ? bossCombat.getActiveTrackedBossCount() : 0;
        boolean hasGravesX = Bukkit.getPluginManager().isPluginEnabled("GravesX") || Bukkit.getPluginManager().isPluginEnabled("Graves");
        sender.sendMessage(Component.text("═══ [TripMonogatariCore 26.3 — Phase 5 Minimal Kernel] ═══", NamedTextColor.GOLD));
        sender.sendMessage(Component.text("• Java Kernel Active: CraftGuard=" + cfg.getBoolean("guards.block-custom-item-vanilla-craft", true)
            + " | Backpack=" + (backpacks != null)
            + " | CuriosGui=" + (curios != null)
            + " | SpiritProfile=" + (spiritManager != null)
            + " | BossKernel=" + (bossMechanics != null) + " (tracked=" + tracked + ", SpawnBridge=" + cfg.getBoolean("boss-system.enabled", true) + ")"
            + " | SoulDecayHealHook=true", NamedTextColor.GREEN));
        sender.sendMessage(Component.text("• Datapack-Owned: EndPortalGuard, ThirstTempHUD, Waystones, WHQ Altar/Combat, RaceElement, BossDrops/Scaling/Rank/Plague/Dummy", NamedTextColor.AQUA));
        sender.sendMessage(Component.text("• External GravesX: " + (hasGravesX ? "ACTIVE (NOT_IN_MIGRATION_SCOPE)" : "Not installed"), NamedTextColor.YELLOW));
    }

    private void handleAdmin(CommandSender sender, String[] args) {
        if (!sender.hasPermission("tripmonogatari.admin")) {
            sender.sendMessage(Component.text("Bạn không có quyền admin!", NamedTextColor.RED));
            return;
        }
        if (args.length >= 2 && "spirit".equalsIgnoreCase(args[1])) {
            handleAdminSpirit(sender, args);
            return;
        }
        if (args.length >= 2 && "wildlife".equalsIgnoreCase(args[1])) {
            handleAdminWildlife(sender, args);
            return;
        }
        if (args.length >= 2 && "recover".equalsIgnoreCase(args[1])) {
            if (bossMechanics == null) return;
            if (args.length < 5) {
                sender.sendMessage(Component.text("Dùng: /trip admin recover <bossUuid> <ticks> <mult>", NamedTextColor.YELLOW));
                return;
            }
            try {
                UUID bossUuid = UUID.fromString(args[2]);
                long ticks = Long.parseLong(args[3]);
                double mult = Double.parseDouble(args[4]);
                bossMechanics.triggerRecoveryWindow(bossUuid, ticks, mult);
            } catch (IllegalArgumentException e) {
                sender.sendMessage(Component.text("Tham số recover không hợp lệ.", NamedTextColor.RED));
            }
            return;
        }
        if (args.length >= 2 && "parry".equalsIgnoreCase(args[1])) {
            if (bossMechanics == null) return;
            if (args.length < 4) {
                sender.sendMessage(Component.text("Dùng: /trip admin parry <bossUuid> <ticks>", NamedTextColor.YELLOW));
                return;
            }
            try {
                UUID bossUuid = UUID.fromString(args[2]);
                long ticks = Long.parseLong(args[3]);
                bossMechanics.triggerParryWindow(bossUuid, ticks);
            } catch (IllegalArgumentException e) {
                sender.sendMessage(Component.text("Tham số parry không hợp lệ.", NamedTextColor.RED));
            }
            return;
        }
        if (args.length >= 2 && "interrupt".equalsIgnoreCase(args[1])) {
            if (bossMechanics == null) return;
            if (args.length < 4) {
                sender.sendMessage(Component.text("Dùng: /trip admin interrupt <bossUuid> <ticks>", NamedTextColor.YELLOW));
                return;
            }
            try {
                UUID bossUuid = UUID.fromString(args[2]);
                long ticks = Long.parseLong(args[3]);
                bossMechanics.triggerInterruptWindow(bossUuid, ticks);
            } catch (IllegalArgumentException e) {
                sender.sendMessage(Component.text("Tham số interrupt không hợp lệ.", NamedTextColor.RED));
            }
            return;
        }
        if (!isRollbackRaceElementEnabled()) {
            sender.sendMessage(Component.text("✦ [Tộc & Nguyên Tố Datapack] Admin override: /execute as <player> run function trip_monogatari:character/admin_set_race {race_id:1..8}", NamedTextColor.AQUA));
            return;
        }
        if (args.length < 4) {
            sender.sendMessage(Component.text("Dùng: /trip admin <race|element|recover|parry|interrupt> ...", NamedTextColor.YELLOW));
            return;
        }
        Player target = Bukkit.getPlayerExact(args[2]);
        if (target == null) {
            sender.sendMessage(Component.text("Không tìm thấy người chơi online: " + args[2], NamedTextColor.RED));
            return;
        }
        String kind = args[1].toLowerCase(Locale.ROOT);
        String actor = "ADMIN:" + sender.getName();
        if ("race".equals(kind)) {
            RaceType r = RaceType.fromId(args[3]);
            if (r == null) {
                sender.sendMessage(Component.text("Tộc không hợp lệ (ELF, DWARF, HUMAN, DEMON, CELESTIAL, MERFOLK, DRAGONKIN, BEASTKIN).", NamedTextColor.RED));
                return;
            }
            raceManager.selectRace(target, r, actor);
            sender.sendMessage(Component.text("✦ Đã đặt Tộc " + r.displayName + " cho " + target.getName() + " (đã ghi audit log).", NamedTextColor.GREEN));
            target.sendMessage(Component.text("✦ [Admin] Chủng tộc của bạn đã được cập nhật thành " + r.displayName + ".", r.color));
        } else if ("element".equals(kind)) {
            ElementType el = ElementType.fromId(args[3]);
            if (el == null) {
                sender.sendMessage(Component.text("Nguyên Tố không hợp lệ (FIRE, WATER, WIND, EARTH, LIGHTNING, ICE, LIGHT, SHADOW, VOID).", NamedTextColor.RED));
                return;
            }
            PlayerProfile profile = profileStorage.getOrCreateCached(target.getUniqueId());
            elementManager.adminOverrideElement(profile, el, actor);
            sender.sendMessage(Component.text("✦ Đã đặt Nguyên Tố " + el.displayName + " (" + el.skillName + ") cho " + target.getName() + " (đã ghi audit log).", NamedTextColor.GREEN));
            target.sendMessage(Component.text("✦ [Admin] Nguyên Tố của bạn đã được đặt thành " + el.displayName + " — " + el.skillName + ".", el.color));
        } else {
            sender.sendMessage(Component.text("Dùng: /trip admin <race|element> <player> <VALUE>", NamedTextColor.YELLOW));
        }
    }

    private void handleAdminWildlife(CommandSender sender, String[] args) {
        if (wildlifeManager == null) {
            sender.sendMessage(Component.text("✖ QuirkyWildlife đang tắt trong config.yml (wildlife.enabled: false).", NamedTextColor.RED));
            return;
        }
        if (args.length < 3) {
            sender.sendMessage(Component.text("Dùng: /trip admin wildlife <spawn|clear|status> [raccoon|seagull|crow]", NamedTextColor.YELLOW));
            return;
        }
        String action = args[2].toLowerCase(Locale.ROOT);
        switch (action) {
            case "status" -> {
                int cap = plugin.getConfig().getInt("wildlife.max-active-per-world", 10);
                int rCap = plugin.getConfig().getInt("wildlife.max-ribbits-per-world", 12);
                sender.sendMessage(Component.text(
                    "✦ [Wildlife+Ribbits] Đang hoạt động: " + wildlifeManager.countAllActive() + " mob (wildlife cap=" + cap + ", ribbits cap=" + rCap + ").",
                    NamedTextColor.AQUA
                ));
            }
            case "clear" -> {
                if (!(sender instanceof Player p)) {
                    sender.sendMessage(Component.text("✖ Cần người chơi trong world để clear.", NamedTextColor.RED));
                    return;
                }
                int removed = wildlifeManager.clearAllInWorld(p.getWorld());
                sender.sendMessage(Component.text("✦ Đã dọn " + removed + " mob Wildlife/Ribbits trong world hiện tại.", NamedTextColor.GREEN));
            }
            case "spawn" -> {
                if (!(sender instanceof Player p)) {
                    sender.sendMessage(Component.text("✖ Cần người chơi trong world để spawn.", NamedTextColor.RED));
                    return;
                }
                String kind = args.length >= 4 ? args[3].toLowerCase(Locale.ROOT) : "";
                var spawnLoc = p.getLocation().add(p.getLocation().getDirection().setY(0).normalize().multiply(2.5));
                if ("ribbit_village".equals(kind)) {
                    wildlifeManager.placeRibbitVillageAt(p.getLocation());
                    sender.sendMessage(Component.text("✦ Đã dựng Làng Ếch Đầm Lầy (ribbit_swamp_village) và thả đủ 5 nghề Ribbits!", NamedTextColor.GREEN));
                    return;
                }
                if ("ribbit_band".equals(kind)) {
                    wildlifeManager.spawnRibbitBandShowcase(spawnLoc);
                    sender.sendMessage(Component.text("✦ Đã triệu hồi Ban Nhạc Ếch (4 nhạc cụ: Guitar/Bongo/Flute/Cello)!", NamedTextColor.GREEN));
                    return;
                }
                if ("ribbit_cluster".equals(kind)) {
                    wildlifeManager.spawnRibbitCluster(spawnLoc);
                    sender.sendMessage(Component.text("✦ Đã triệu hồi cụm Làng Ếch Ribbits (3-4 con)!", NamedTextColor.GREEN));
                    return;
                }
                if (kind.startsWith("ribbit_")) {
                    RibbitProfession prof = RibbitProfession.fromKey(kind.substring("ribbit_".length()));
                    if (prof != null) {
                        wildlifeManager.spawnRibbit(spawnLoc, prof);
                        sender.sendMessage(Component.text("✦ Đã triệu hồi " + prof.displayName() + " (" + kind + ").", NamedTextColor.GREEN));
                        return;
                    }
                }
                WildlifeType type = WildlifeType.fromKey(kind);
                if (type == null) {
                    sender.sendMessage(Component.text("Dùng: /trip admin wildlife spawn <raccoon|seagull|crow|ribbit_nitwit|ribbit_merchant|ribbit_fisherman|ribbit_gardener|ribbit_sorcerer|ribbit_band|ribbit_cluster>", NamedTextColor.YELLOW));
                    return;
                }
                wildlifeManager.spawnWildlife(spawnLoc, type);
                sender.sendMessage(Component.text("✦ Đã triệu hồi " + type.displayName() + " (" + type.key() + ").", NamedTextColor.GREEN));
            }
            default -> sender.sendMessage(Component.text("Dùng: /trip admin wildlife <spawn|clear|status> [raccoon|seagull|crow]", NamedTextColor.YELLOW));
        }
    }

    private void handleAdminSpirit(CommandSender sender, String[] args) {
        if (spiritManager == null) {
            sender.sendMessage(Component.text("✖ SpiritProfileManager chưa được khởi tạo.", NamedTextColor.RED));
            return;
        }
        if (args.length < 4) {
            sender.sendMessage(Component.text("Dùng: /trip admin spirit <status|reset|set|soul> <player> [FIRE|WATER|AIR|EARTH]", NamedTextColor.YELLOW));
            return;
        }
        String action = args[2].toLowerCase(Locale.ROOT);
        String targetArg = args[3];
        Player onlineTarget = Bukkit.getPlayerExact(targetArg);
        UUID targetUuid = onlineTarget != null ? onlineTarget.getUniqueId() : resolveTargetUuid(targetArg);
        String targetLabel = onlineTarget != null ? onlineTarget.getName() : targetArg;
        if (targetUuid == null) {
            sender.sendMessage(Component.text("✖ Không tìm thấy người chơi (online/cached/UUID): " + targetArg, NamedTextColor.RED));
            return;
        }
        String actor = "ADMIN:" + sender.getName();

        switch (action) {
            case "status" -> {
                SpiritProfile profile = spiritManager.getOrLoadSync(targetUuid);
                sender.sendMessage(Component.text("═══ [SpiritProfile: " + targetLabel + "] ═══", NamedTextColor.GOLD));
                sender.sendMessage(Component.text(
                    "• Element: " + (profile.element() != null ? profile.element().name() + " (" + profile.element().displayName + ", tm.elem_id=" + profile.scoreboardElementId() + ")" : "NONE (tm.elem_id=0)")
                        + " | Source: " + (profile.elementSource() != null ? profile.elementSource().name() : "NONE")
                        + " | SoulClaimed: " + (profile.spiritSoulClaimed() != null ? profile.spiritSoulClaimed().name() : "NONE"),
                    NamedTextColor.AQUA
                ));
                sender.sendMessage(Component.text(
                    "• LegacyElement: " + (profile.legacyElement() != null ? profile.legacyElement() : "NONE")
                        + " | NeedsMigration: " + profile.needsMigration()
                        + " | AwakenedAt: " + profile.awakenedAtEpochMs(),
                    NamedTextColor.GRAY
                ));
                sender.sendMessage(Component.text(
                    "• Trials: FIRE=" + profile.trialFire()
                        + " | WATER=" + profile.trialWater()
                        + " | AIR=" + profile.trialAir()
                        + " | EARTH=" + profile.trialEarth(),
                    NamedTextColor.YELLOW
                ));
            }
            case "reset" -> {
                SpiritProfile updated = spiritManager.adminResetElement(targetUuid, actor);
                if (onlineTarget != null) {
                    spiritManager.syncElementScoreboard(onlineTarget, updated.element());
                    onlineTarget.sendMessage(Component.text(
                        "✦ [Admin] Nguyên tố Linh Giới của bạn đã được đặt lại. Bạn có thể liên kết lại tại Điện Tâm Linh.",
                        NamedTextColor.YELLOW
                    ));
                }
                sender.sendMessage(Component.text(
                    "✦ Đã reset Spirit Element cho " + targetLabel + " (tm.elem_id=0, đã ghi profile_audit_log).",
                    NamedTextColor.GREEN
                ));
            }
            case "set" -> {
                if (args.length < 5) {
                    sender.sendMessage(Component.text("Dùng: /trip admin spirit set <player> <FIRE|WATER|AIR|EARTH>", NamedTextColor.YELLOW));
                    return;
                }
                SpiritElement element = SpiritElement.fromName(args[4]).orElse(null);
                if (element == null) {
                    sender.sendMessage(Component.text("✖ Nguyên tố không hợp lệ. Chỉ chấp nhận: FIRE, WATER, AIR, EARTH.", NamedTextColor.RED));
                    return;
                }
                spiritManager.adminSetElement(targetUuid, element, actor);
                if (onlineTarget != null) {
                    spiritManager.syncElementScoreboard(onlineTarget, element);
                    spiritManager.grantBendingSkillGems(onlineTarget, element);
                    onlineTarget.sendMessage(Component.text(
                        "✦ [Admin] Nguyên tố Linh Giới của bạn đã được đặt thành " + element.displayName + " (" + element.name() + ").",
                        element.color
                    ));
                }
                sender.sendMessage(Component.text(
                    "✦ Đã đặt Spirit Element " + element.name() + " (" + element.displayName + ") cho " + targetLabel + " (đã ghi profile_audit_log).",
                    NamedTextColor.GREEN
                ));
            }
            case "soul" -> {
                if (onlineTarget == null) {
                    sender.sendMessage(Component.text("✖ Người chơi phải đang online để nhận Spirit Soul: " + targetArg, NamedTextColor.RED));
                    return;
                }
                if (args.length < 5) {
                    sender.sendMessage(Component.text("Dùng: /trip admin spirit soul <player> <FIRE|WATER|AIR|EARTH>", NamedTextColor.YELLOW));
                    return;
                }
                SpiritElement element = SpiritElement.fromName(args[4]).orElse(null);
                if (element == null) {
                    sender.sendMessage(Component.text("✖ Nguyên tố không hợp lệ. Chỉ chấp nhận: FIRE, WATER, AIR, EARTH.", NamedTextColor.RED));
                    return;
                }
                boolean granted = spiritManager.adminGrantSpiritSoul(onlineTarget, element, actor);
                if (granted) {
                    SpiritProfile profile = spiritManager.getOrLoadSync(onlineTarget.getUniqueId());
                    String trialHint = profile.trialProgress(element) == SpiritProfile.TrialState.COMPLETED
                        ? ""
                        : " (Lưu ý: trial_" + element.key + "=" + profile.trialProgress(element) + "; cần hoàn thành thử thách hoặc tag tm.spirit_trial_done." + element.key + " để liên kết)";
                    sender.sendMessage(Component.text(
                        "✦ Đã trao " + element.soulDisplayTitle + " cho " + onlineTarget.getName() + " (đã ghi profile_audit_log)." + trialHint,
                        NamedTextColor.GREEN
                    ));
                } else {
                    sender.sendMessage(Component.text("✖ Không thể trao Spirit Soul cho " + onlineTarget.getName() + ".", NamedTextColor.RED));
                }
            }
            default -> sender.sendMessage(Component.text(
                "Dùng: /trip admin spirit <status|reset|set|soul> <player> [FIRE|WATER|AIR|EARTH]",
                NamedTextColor.YELLOW
            ));
        }
    }

    private static UUID resolveTargetUuid(String raw) {
        try {
            return UUID.fromString(raw);
        } catch (IllegalArgumentException ignored) {
        }
        OfflinePlayer cached = Bukkit.getOfflinePlayerIfCached(raw);
        return cached != null ? cached.getUniqueId() : null;
    }

    @Override
    public Collection<String> suggest(CommandSourceStack stack, String[] args) {
        var cfg = plugin.getConfig();
        if (args.length <= 1) {
            List<String> subs = new ArrayList<>(List.of(
                "menu", "char", "quest", "boss", "rank", "dummy", "skill", "grave", "help", "status"
            ));
            if (stack.getSender().hasPermission("tripmonogatari.admin")) {
                subs.addAll(List.of("admin", "reload"));
            }
            return filterPrefix(subs, args.length == 1 ? args[0] : "");
        }
        String sub = args[0].toLowerCase(Locale.ROOT);
        if ("boss".equals(sub) && args.length == 2) {
            return filterPrefix(List.of("guide", "rank"), args[1]);
        }
        if ("dummy".equals(sub) && args.length == 2) {
            return filterPrefix(List.of("spawn", "clear"), args[1]);
        }
        if ("admin".equals(sub) && stack.getSender().hasPermission("tripmonogatari.admin")) {
            if (args.length == 2) {
                List<String> adminSubs = new ArrayList<>(List.of("spirit", "wildlife", "recover", "parry", "interrupt"));
                if (raceManager != null && cfg.getBoolean("race-element.enabled", false)) {
                    adminSubs.addAll(List.of("race", "element"));
                }
                return filterPrefix(adminSubs, args[1]);
            }
            if ("wildlife".equalsIgnoreCase(args[1])) {
                if (args.length == 3) {
                    return filterPrefix(List.of("spawn", "clear", "status"), args[2]);
                }
                if (args.length == 4 && "spawn".equalsIgnoreCase(args[2])) {
                    return filterPrefix(List.of(
                        "raccoon", "seagull", "crow",
                        "ribbit_nitwit", "ribbit_merchant", "ribbit_fisherman",
                        "ribbit_gardener", "ribbit_sorcerer", "ribbit_band", "ribbit_cluster", "ribbit_village"
                    ), args[3]);
                }
                return List.of();
            }
            if ("spirit".equalsIgnoreCase(args[1])) {
                if (args.length == 3) {
                    return filterPrefix(List.of("status", "reset", "set", "soul"), args[2]);
                }
                if (args.length == 4) {
                    return filterPrefix(Bukkit.getOnlinePlayers().stream().map(Player::getName).toList(), args[3]);
                }
                if (args.length == 5 && ("set".equalsIgnoreCase(args[2]) || "soul".equalsIgnoreCase(args[2]))) {
                    return filterPrefix(Arrays.stream(SpiritElement.values()).map(Enum::name).toList(), args[4]);
                }
                return List.of();
            }
            if (args.length == 3) {
                return filterPrefix(Bukkit.getOnlinePlayers().stream().map(Player::getName).toList(), args[2]);
            }
            if (args.length == 4 && raceManager != null) {
                if ("race".equalsIgnoreCase(args[1])) {
                    return filterPrefix(Arrays.stream(RaceType.values()).map(r -> r.id).toList(), args[3]);
                }
                if ("element".equalsIgnoreCase(args[1])) {
                    return filterPrefix(Arrays.stream(ElementType.values()).map(e -> e.id).toList(), args[3]);
                }
            }
        }
        return List.of();
    }

    private static List<String> filterPrefix(List<String> candidates, String prefix) {
        if (prefix == null || prefix.isEmpty()) {
            return candidates;
        }
        String lower = prefix.toLowerCase(Locale.ROOT);
        return candidates.stream()
            .filter(s -> s.toLowerCase(Locale.ROOT).startsWith(lower))
            .toList();
    }
}
