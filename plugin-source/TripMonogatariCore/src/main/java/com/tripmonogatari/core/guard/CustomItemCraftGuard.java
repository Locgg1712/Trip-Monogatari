package com.tripmonogatari.core.guard;

import com.tripmonogatari.core.TripMonogatariPlugin;
import io.papermc.paper.datacomponent.DataComponentTypes;
import io.papermc.paper.datacomponent.item.CustomModelData;
import org.bukkit.Keyed;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.inventory.PrepareItemCraftEvent;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.Recipe;

/**
 * Prevents custom Trip Monogatari items (Ender Eyes, Boss Trophies, Artifacts,
 * Boss Weapons) from accidentally being consumed in vanilla crafting recipes
 * (e.g. Echo Shard -> Recovery Compass, Heart of the Sea -> Conduit).
 */
public final class CustomItemCraftGuard implements Listener {

    private final TripMonogatariPlugin plugin;

    public CustomItemCraftGuard(TripMonogatariPlugin plugin) {
        this.plugin = plugin;
    }

    @EventHandler(priority = EventPriority.HIGHEST)
    public void onPrepareCraft(PrepareItemCraftEvent event) {
        if (!plugin.getConfig().getBoolean("guards.block-custom-item-vanilla-craft", true)) {
            return;
        }
        Recipe recipe = event.getRecipe();
        if (recipe instanceof Keyed keyed && "trip_monogatari".equals(keyed.getKey().getNamespace())) {
            // Allow our own namespaced custom recipes!
            return;
        }
        for (ItemStack item : event.getInventory().getMatrix()) {
            if (isTripCustomItem(item)) {
                event.getInventory().setResult(null);
                return;
            }
        }
    }

    public static boolean isTripCustomItem(ItemStack item) {
        if (item == null || item.getType().isAir()) {
            return false;
        }
        var itemModel = item.getData(DataComponentTypes.ITEM_MODEL);
        if (itemModel != null && "trip_monogatari".equals(itemModel.namespace())) {
            return true;
        }
        // Fallback: check custom_data string serialized representation via PDC / item meta
        if (item.hasItemMeta()) {
            var pdc = item.getItemMeta().getPersistentDataContainer();
            for (var key : pdc.getKeys()) {
                if ("trip_monogatari".equals(key.getNamespace())) {
                    return true;
                }
            }
        }
        CustomModelData cmd = item.getData(DataComponentTypes.CUSTOM_MODEL_DATA);
        return cmd != null && cmd.strings().stream().anyMatch(s -> s.startsWith("trip_monogatari:"));
    }
}
