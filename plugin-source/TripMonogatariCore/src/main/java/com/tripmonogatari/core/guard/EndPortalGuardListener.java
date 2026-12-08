package com.tripmonogatari.core.guard;

import com.tripmonogatari.core.TripMonogatariPlugin;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Material;
import org.bukkit.Sound;
import org.bukkit.block.Block;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.inventory.ItemStack;

/**
 * Enforces the Trip Monogatari 16 End Remastered 3D Eyes progression (Step 3)
 * by blocking vanilla Eyes of Ender from being inserted into End Portal Frames.
 */
public final class EndPortalGuardListener implements Listener {

    private final TripMonogatariPlugin plugin;

    public EndPortalGuardListener(TripMonogatariPlugin plugin) {
        this.plugin = plugin;
    }

    @EventHandler(priority = EventPriority.HIGHEST, ignoreCancelled = true)
    public void onPortalFrameInteract(PlayerInteractEvent event) {
        if (!plugin.getConfig().getBoolean("guards.block-vanilla-ender-eye-portal", true)) {
            return;
        }
        if (event.getAction() != Action.RIGHT_CLICK_BLOCK) {
            return;
        }
        Block clicked = event.getClickedBlock();
        if (clicked == null || clicked.getType() != Material.END_PORTAL_FRAME) {
            return;
        }
        ItemStack hand = event.getItem();
        if (hand != null && hand.getType() == Material.ENDER_EYE) {
            event.setCancelled(true);
            var player = event.getPlayer();
            player.playSound(player.getLocation(), Sound.BLOCK_NOTE_BLOCK_BASS, 0.9f, 0.6f);
            player.sendMessage(
                Component.text("[16 Mắt Ender] ", NamedTextColor.LIGHT_PURPLE)
                    .append(Component.text(
                        "Mắt Ender thường không thể mở Cổng The End! Hãy lắp 12 Mắt Ender 3D khác nhau (xem /trigger tm_dialog).",
                        NamedTextColor.GRAY
                    ))
            );
        }
    }
}
