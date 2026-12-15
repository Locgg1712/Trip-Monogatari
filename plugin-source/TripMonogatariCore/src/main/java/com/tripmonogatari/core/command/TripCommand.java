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
import com.tripmonogatari.core.survival.BackpackManager;
import com.tripmonogatari.core.survival.CorpseGraveManager;
import com.tripmonogatari.core.survival.WaystoneManager;
import io.papermc.paper.command.brigadier.BasicCommand;
import io.papermc.paper.command.brigadier.CommandSourceStack;
import io.papermc.paper.plugin.lifecycle.event.types.LifecycleEvents;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.event.ClickEvent;
import net.kyori.adventure.text.event.HoverEvent;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collection;
import java.util.List;
import java.util.Locale;
import java.util.UUID;
import java.util.regex.Pattern;

/**
 * Native Paper 26.3 Brigadier commands for Trip Monogatari (Datapack-First UX):
 *  - `/trip` (aliases: `/tm`, `/menu`) -> opens Main Hub Dialog immediately when called with no args
 *  - 1-word player shortcuts: `/char` (`/nhanvat`), `/curios` (`/phukien`),
 *    `/waystone` (`/ws`), `/backpack` (`/bp`, `/balo`), `/quest` (`/nhiemvu`)
 *  - Preserves all `/trip admin` MythicMobs hooks (`recover`, `parry`, `interrupt`), `status`, and `reload`.
 */
public final class TripCommand implements BasicCommand {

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
        ProfileStorage profileStorage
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
        ProfileStorage profileStorage
    ) {
        TripCommand cmd = new TripCommand(
            plugin, curios, backpacks, waystones, graves, bossCombat, bossMechanics,
            characterGui, raceManager, elementManager, awakeningManager, elementSkillManager, profileStorage
        );
        plugin.getLifecycleManager().registerEventHandler(LifecycleEvents.COMMANDS, event -> {
            var registrar = event.registrar();
            registrar.register("trip", "Mở Menu Chính & Lệnh Trip Monogatari", List.of("tm", "menu"), cmd);
            registrar.register("char", "Mở Hồ Sơ Tộc & Nguyên Tố", List.of("nhanvat"), shortcut(cmd, "char"));
            registrar.register("curios", "Mở Khoang 6 Ô Cổ Vật Curios", List.of("phukien"), shortcut(cmd, "curios"));
            registrar.register("waystone", "Mở Bảng Dịch Chuyển 16 Waystones", List.of("ws"), shortcut(cmd, "waystone"));
            registrar.register("backpack", "Mở & Nâng Cấp Ba Lô Lữ Hành", List.of("bp", "balo"), shortcut(cmd, "backpack"));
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
            sender.sendMessage(Component.text("Usage: /trip <status|reload|admin ...> (Player shortcuts: /trip, /char, /curios, /waystone, /backpack, /quest)", NamedTextColor.YELLOW));
            return;
        }

        String sub = args[0].toLowerCase(Locale.ROOT);
        switch (sub) {
            case "menu", "hub" -> {
                if (sender instanceof Player p) {
                    openDatapackDialog(p, "main");
                }
            }
            case "char", "nhanvat", "character", "race", "element" -> {
                if (sender instanceof Player p) {
                    if (isRollbackRaceElementEnabled()) {
                        characterGui.open(p);
                    } else {
                        openDatapackDialog(p, "character");
                    }
                }
            }
            case "curios", "phukien" -> {
                if (sender instanceof Player p) {
                    if (curios != null && plugin.getConfig().getBoolean("curios.enabled", false)) {
                        curios.openGui(p);
                    } else {
                        openDatapackDialog(p, "curios");
                    }
                }
            }
            case "waystone", "ws" -> {
                if (sender instanceof Player p) {
                    if (waystones != null && plugin.getConfig().getBoolean("survival.waystones.enabled", false)) {
                        waystones.listOrTeleport(p, args.length > 1 ? args[1] : null);
                    } else {
                        openDatapackDialog(p, "waystones");
                    }
                }
            }
            case "quest", "nhiemvu" -> {
                if (sender instanceof Player p) {
                    openDatapackDialog(p, "quest_book");
                }
            }
            case "backpack", "bp", "balo", "bag" -> {
                if (sender instanceof Player p) {
                    if (backpacks == null || !plugin.getConfig().getBoolean("survival.backpacks.enabled", true)) {
                        p.sendMessage(Component.text("Hệ thống Ba Lô đang tắt trong config.yml.", NamedTextColor.RED));
                        return;
                    }
                    backpacks.openUpgradeGui(p);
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
                        openDatapackDialog(p, "character");
                    }
                }
            }
            case "skill", "cast" -> {
                if (sender instanceof Player p) {
                    if (isRollbackRaceElementEnabled()) {
                        elementSkillManager.activateSkill(p);
                    } else {
                        triggerDatapackScore(p, "tm_skill", 1);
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
        sender.sendMessage(Component.text("═══ ✦ Trip Monogatari — Bảng Lệnh Nhanh ✦ ═══", NamedTextColor.GOLD, TextDecoration.BOLD));
        if (sender instanceof Player) {
            Component buttons = Component.empty()
                .append(chatButton("[Mở Menu]", "/trip", "Mở Sổ Tay & Menu Chính", NamedTextColor.GOLD))
                .append(Component.text(" "))
                .append(chatButton("[Nhân Vật]", "/char", "Mở Hồ Sơ Tộc & Nguyên Tố", NamedTextColor.AQUA))
                .append(Component.text(" "))
                .append(chatButton("[Phụ Kiện]", "/curios", "Mở 6 Ô Cổ Vật Curios", NamedTextColor.LIGHT_PURPLE))
                .append(Component.text(" "))
                .append(chatButton("[Waystone]", "/waystone", "Mở 16 Điểm Dịch Chuyển", NamedTextColor.GREEN))
                .append(Component.text(" "))
                .append(chatButton("[Balo]", "/bp", "Mở & Nâng Cấp Ba Lô", NamedTextColor.YELLOW));
            sender.sendMessage(buttons);
        }
        sender.sendMessage(Component.text("• /trip (/tm, /menu) — Mở Menu Chính | /quest (/nhiemvu) — 4 Nhánh & Thành Tựu", NamedTextColor.GRAY));
        sender.sendMessage(Component.text("• /char (/nhanvat) — Tộc & Nguyên Tố | /curios (/phukien) — 6 Ô Cổ Vật", NamedTextColor.GRAY));
        sender.sendMessage(Component.text("• /waystone (/ws) — Dịch Chuyển | /bp (/balo) — Ba Lô | /trip boss · /trip rank · /trip grave", NamedTextColor.GRAY));
        if (sender.hasPermission("tripmonogatari.admin")) {
            sender.sendMessage(Component.text("• [Admin] /trip status · /trip reload · /trip admin <recover|parry|interrupt>", NamedTextColor.DARK_GRAY));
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
            + " | BossKernel=" + (bossMechanics != null) + " (tracked=" + tracked + ", SpawnBridge=" + cfg.getBoolean("boss-system.enabled", true) + ")"
            + " | SoulDecayHealHook=true", NamedTextColor.GREEN));
        sender.sendMessage(Component.text("• Datapack-Owned: EndPortalGuard, ThirstTempHUD, Waystones, WHQ Altar/Combat, Curios+Ironclad, RaceElement, BossDrops/Scaling/Rank/Plague/Dummy", NamedTextColor.AQUA));
        sender.sendMessage(Component.text("• External GravesX: " + (hasGravesX ? "ACTIVE (NOT_IN_MIGRATION_SCOPE)" : "Not installed"), NamedTextColor.YELLOW));
    }

    private void handleAdmin(CommandSender sender, String[] args) {
        if (!sender.hasPermission("tripmonogatari.admin")) {
            sender.sendMessage(Component.text("Bạn không có quyền admin!", NamedTextColor.RED));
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

    @Override
    public Collection<String> suggest(CommandSourceStack stack, String[] args) {
        var cfg = plugin.getConfig();
        if (args.length <= 1) {
            List<String> subs = new ArrayList<>(List.of(
                "menu", "char", "curios", "waystone", "quest", "backpack", "boss", "rank", "dummy", "skill", "grave", "help", "status"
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
                List<String> adminSubs = new ArrayList<>(List.of("recover", "parry", "interrupt"));
                if (raceManager != null && cfg.getBoolean("race-element.enabled", false)) {
                    adminSubs.addAll(List.of("race", "element"));
                }
                return filterPrefix(adminSubs, args[1]);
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
