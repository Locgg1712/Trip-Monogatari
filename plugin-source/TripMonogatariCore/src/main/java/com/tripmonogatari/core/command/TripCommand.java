package com.tripmonogatari.core.command;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.boss.BossCombatListener;
import com.tripmonogatari.core.curios.CuriosGuiManager;
import com.tripmonogatari.core.survival.CorpseGraveManager;
import com.tripmonogatari.core.survival.WaystoneManager;
import io.papermc.paper.command.brigadier.BasicCommand;
import io.papermc.paper.command.brigadier.CommandSourceStack;
import io.papermc.paper.plugin.lifecycle.event.types.LifecycleEvents;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.entity.Player;

import java.util.Collection;
import java.util.List;

/**
 * Native Paper 26.3 Brigadier command `/trip` (curios | waystone | grave | status | reload).
 */
public final class TripCommand implements BasicCommand {

    private final TripMonogatariPlugin plugin;
    private final CuriosGuiManager curios;
    private final WaystoneManager waystones;
    private final CorpseGraveManager graves;
    private final BossCombatListener bossCombat;

    private TripCommand(
        TripMonogatariPlugin plugin,
        CuriosGuiManager curios,
        WaystoneManager waystones,
        CorpseGraveManager graves,
        BossCombatListener bossCombat
    ) {
        this.plugin = plugin;
        this.curios = curios;
        this.waystones = waystones;
        this.graves = graves;
        this.bossCombat = bossCombat;
    }

    public static void register(
        TripMonogatariPlugin plugin,
        CuriosGuiManager curios,
        WaystoneManager waystones,
        CorpseGraveManager graves,
        BossCombatListener bossCombat
    ) {
        TripCommand cmd = new TripCommand(plugin, curios, waystones, graves, bossCombat);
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
            sender.sendMessage(Component.text("Usage: /trip <curios|waystone|grave|status|reload>", NamedTextColor.YELLOW));
            return;
        }

        String sub = args[0].toLowerCase();
        switch (sub) {
            case "curios" -> {
                if (sender instanceof Player p) curios.openGui(p);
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
                sender.sendMessage(Component.text("✦ Đã tải lại config.yml của TripMonogatariCore!", NamedTextColor.GREEN));
            }
            default -> sender.sendMessage(Component.text("Lệnh: /trip <curios|waystone|grave|status|reload>", NamedTextColor.YELLOW));
        }
    }

    @Override
    public Collection<String> suggest(CommandSourceStack stack, String[] args) {
        if (args.length <= 1) {
            return List.of("curios", "waystone", "grave", "status", "reload");
        }
        return List.of();
    }
}
