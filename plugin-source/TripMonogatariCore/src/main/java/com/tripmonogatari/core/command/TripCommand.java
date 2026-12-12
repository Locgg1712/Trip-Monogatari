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
import com.tripmonogatari.core.survival.CorpseGraveManager;
import com.tripmonogatari.core.survival.WaystoneManager;
import io.papermc.paper.command.brigadier.BasicCommand;
import io.papermc.paper.command.brigadier.CommandSourceStack;
import io.papermc.paper.plugin.lifecycle.event.types.LifecycleEvents;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;

import java.util.Arrays;
import java.util.Collection;
import java.util.List;
import java.util.UUID;

/**
 * Native Paper 26.3 Brigadier command `/trip`
 * (curios | character | race | element | skill | awaken | rank | dummy | waystone | grave | status | admin | reload).
 */
public final class TripCommand implements BasicCommand {

    private final TripMonogatariPlugin plugin;
    private final CuriosGuiManager curios;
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
            plugin, curios, waystones, graves, bossCombat, bossMechanics,
            characterGui, raceManager, elementManager, awakeningManager, elementSkillManager, profileStorage
        );
        plugin.getLifecycleManager().registerEventHandler(LifecycleEvents.COMMANDS, event ->
            event.registrar().register("trip", "Trip Monogatari Core RPG Command", List.of("tm", "curios"), cmd)
        );
    }

    @Override
    public void execute(CommandSourceStack stack, String[] args) {
        var sender = stack.getSender();
        if (args.length == 0) {
            if (sender instanceof Player p) {
                curios.openGui(p);
                return;
            }
            sender.sendMessage(Component.text("Usage: /trip <curios|character|race|element|skill|awaken|waystone|grave|status|admin|reload>", NamedTextColor.YELLOW));
            return;
        }

        String sub = args[0].toLowerCase();
        switch (sub) {
            case "curios" -> {
                if (sender instanceof Player p) curios.openGui(p);
            }
            case "character", "char", "race", "element" -> {
                if (!isRaceElementEnabled(sender)) return;
                if (sender instanceof Player p) characterGui.open(p);
            }
            case "awaken" -> {
                if (!isRaceElementEnabled(sender)) return;
                if (sender instanceof Player p) {
                    characterGui.openElementChoice(p);
                }
            }
            case "rank" -> {
                if (sender instanceof Player p) {
                    bossMechanics.upgradeHeldItemRank(p);
                }
            }
            case "dummy" -> {
                if (sender instanceof Player p) {
                    boolean clear = args.length > 1 && ("clear".equalsIgnoreCase(args[1]) || "remove".equalsIgnoreCase(args[1]));
                    bossMechanics.spawnOrClearDummy(p, clear);
                }
            }
            case "skill", "cast" -> {
                if (!isRaceElementEnabled(sender)) return;
                if (sender instanceof Player p) elementSkillManager.activateSkill(p);
            }
            case "waystone", "ws" -> {
                if (sender instanceof Player p) {
                    waystones.listOrTeleport(p, args.length > 1 ? args[1] : null);
                }
            }
            case "grave" -> {
                if (sender instanceof Player p) {
                    var pm = Bukkit.getPluginManager();
                    if (pm.isPluginEnabled("GravesX") || pm.isPluginEnabled("Graves")) {
                        p.performCommand("graves");
                    } else if (plugin.getConfig().getBoolean("survival.corpse-graves.enabled", false)) {
                        graves.reclaimNearestGrave(p);
                    } else {
                        p.sendMessage(Component.text("✝ [Mộ Giữ Đồ] Hệ thống bia mộ do plugin GravesX quản lý (gõ /graves hoặc chuột phải vào bia mộ).", NamedTextColor.YELLOW));
                    }
                }
            }
            case "admin" -> handleAdmin(sender, args);
            case "status" -> sender.sendMessage(
                Component.text("[TripMonogatariCore 26.3] ", NamedTextColor.GOLD)
                    .append(Component.text("Active tracked bosses: " + bossCombat.getActiveTrackedBossCount(), NamedTextColor.GREEN))
            );
            case "reload" -> {
                if (!sender.hasPermission("tripmonogatari.admin")) {
                    sender.sendMessage(Component.text("Bạn không có quyền admin!", NamedTextColor.RED));
                    return;
                }
                plugin.reloadConfig();
                bossMechanics.reloadMechanicsConfig();
                sender.sendMessage(Component.text("✦ Đã tải lại config.yml & boss-mechanics.yml của TripMonogatariCore!", NamedTextColor.GREEN));
            }
            default -> sender.sendMessage(Component.text("Lệnh: /trip <curios|character|race|element|skill|awaken|rank|dummy|waystone|grave|status|reload>", NamedTextColor.YELLOW));
        }
    }

    private void handleAdmin(CommandSender sender, String[] args) {
        if (!sender.hasPermission("tripmonogatari.admin")) {
            sender.sendMessage(Component.text("Bạn không có quyền admin!", NamedTextColor.RED));
            return;
        }
        if (args.length >= 2 && "recover".equalsIgnoreCase(args[1])) {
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
        if (!isRaceElementEnabled(sender)) {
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
        String kind = args[1].toLowerCase();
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

    private boolean isRaceElementEnabled(CommandSender sender) {
        if (!plugin.getConfig().getBoolean("race-element.enabled", true)) {
            sender.sendMessage(Component.text("Hệ thống Tộc & Nguyên Tố hiện đang tắt trong config.yml.", NamedTextColor.RED));
            return false;
        }
        return true;
    }

    @Override
    public Collection<String> suggest(CommandSourceStack stack, String[] args) {
        if (args.length <= 1) {
            return List.of("curios", "character", "race", "element", "skill", "awaken", "rank", "dummy", "waystone", "grave", "status", "admin", "reload");
        }
        if ("dummy".equalsIgnoreCase(args[0]) && args.length == 2) {
            return List.of("spawn", "clear");
        }
        if ("admin".equalsIgnoreCase(args[0])) {
            if (args.length == 2) return List.of("race", "element", "recover", "parry", "interrupt");
            if (args.length == 3) return Bukkit.getOnlinePlayers().stream().map(Player::getName).toList();
            if (args.length == 4) {
                if ("race".equalsIgnoreCase(args[1])) {
                    return Arrays.stream(RaceType.values()).map(r -> r.id).toList();
                }
                if ("element".equalsIgnoreCase(args[1])) {
                    return Arrays.stream(ElementType.values()).map(e -> e.id).toList();
                }
            }
        }
        return List.of();
    }
}
