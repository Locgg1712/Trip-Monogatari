package com.tripmonogatari.core.guard;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.equipment.SmithingEquipmentListener;
import com.tripmonogatari.core.survival.BackpackManager;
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
        // Exempt ONLY the expected custom input slot for Backpack upgrades (slot 4) or rollback WHQ template duplication (slot 1),
        // while still blocking any OTHER Trip custom item (Trophies, Relics, Artifacts, Weapons) placed in outer slots!
        ItemStack preparedResult = event.getInventory().getResult();
        ItemStack[] matrix = event.getInventory().getMatrix();
        int exemptSlot = -1;
        if (BackpackManager.isBackpack(preparedResult) && matrix.length == 9 && BackpackManager.isBackpack(matrix[4])) {
            exemptSlot = 4;
        } else if (plugin.getConfig().getBoolean("equipment.smithing-enabled", false)
            && SmithingEquipmentListener.isWhqTemplate(preparedResult)
            && matrix.length == 9
            && SmithingEquipmentListener.isWhqTemplate(matrix[1])) {
            exemptSlot = 1;
        }
        for (int i = 0; i < matrix.length; i++) {
            if (i == exemptSlot) {
                continue;
            }
            if (isTripCustomItem(matrix[i])) {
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
        // Check PDC keys & minecraft:custom_data payload only (avoids false positives on Anvil custom_name or Written Books!)
        if (item.hasItemMeta()) {
            var meta = item.getItemMeta();
            if (hasTripCustomData(meta.getAsComponentString())) {
                return true;
            }
            var pdc = meta.getPersistentDataContainer();
            for (var key : pdc.getKeys()) {
                if ("trip_monogatari".equals(key.getNamespace())) {
                    return true;
                }
            }
        }
        CustomModelData cmd = item.getData(DataComponentTypes.CUSTOM_MODEL_DATA);
        return cmd != null && cmd.strings().stream().anyMatch(s -> s.startsWith("trip_monogatari:"));
    }

    public static boolean hasTripCustomData(String componentSnbt) {
        if (componentSnbt == null || componentSnbt.isEmpty()) {
            return false;
        }
        int idx = componentSnbt.indexOf("minecraft:custom_data=");
        if (idx < 0) {
            return false;
        }
        int start = componentSnbt.indexOf('{', idx);
        if (start < 0) {
            return false;
        }
        int depth = 0;
        boolean inQuotes = false;
        for (int i = start; i < componentSnbt.length(); i++) {
            char c = componentSnbt.charAt(i);
            if (c == '"' && (i == 0 || componentSnbt.charAt(i - 1) != '\\')) {
                inQuotes = !inQuotes;
            } else if (!inQuotes) {
                if (c == '{') depth++;
                else if (c == '}') {
                    depth--;
                    if (depth == 0) {
                        return componentSnbt.substring(start, i + 1).contains("trip_monogatari:");
                    }
                }
            }
        }
        return false;
    }
}
