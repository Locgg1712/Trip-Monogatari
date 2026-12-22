package com.tripmonogatari.core.curios;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.boss.BossScalingCalculator;
import com.tripmonogatari.core.db.DatabaseManager;
import io.papermc.paper.datacomponent.DataComponentTypes;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.attribute.Attribute;
import org.bukkit.attribute.AttributeModifier;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.inventory.InventoryClickEvent;
import org.bukkit.event.inventory.InventoryCloseEvent;
import org.bukkit.event.inventory.InventoryDragEvent;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.event.player.PlayerJoinEvent;
import org.bukkit.event.player.PlayerQuitEvent;
import org.bukkit.event.player.PlayerRespawnEvent;
import org.bukkit.inventory.EquipmentSlot;
import org.bukkit.inventory.Inventory;
import org.bukkit.inventory.InventoryHolder;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;

import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.util.EnumMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.function.Consumer;
import java.util.regex.Pattern;

/**
 * Anti-dupe 6-Slot Curios Accessory GUI (opened physically via right-clicking `Hộp Cổ Vật` / `curios_pouch`)
 * backed by async SQLite. Connects directly to all 16 Step 5 Artifacts (head, ring, necklace, belt, hands, boots)
 * and enforces hard stat caps to preserve server balance.
 */
public final class CuriosGuiManager implements Listener {

    private static final String CUSTOM_DATA_PREFIX = "minecraft:custom_data=";
    private static final Pattern CURIOS_POUCH_PATTERN = Pattern.compile(
        "(?:[{,]\\s*)[\"']?trip_monogatari:item[\"']?\\s*:\\s*[\"']curios_pouch[\"'](?=\\s*[,}])"
    );

    public enum CurioSlot {
        HEAD(10, "head", "Ô Mũ Cổ Vật (Head)"),
        NECKLACE(11, "necklace", "Ô Dây Chuyền (Necklace)"),
        RING(12, "ring", "Ô Nhẫn (Ring)"),
        BELT(14, "belt", "Ô Thắt Lưng (Belt)"),
        HANDS(15, "hands", "Ô Găng Tay (Hands)"),
        BOOTS(16, "boots", "Ô Giày Phụ Kiện (Boots)");

        public final int guiIndex;
        public final String id;
        public final String label;

        CurioSlot(int guiIndex, String id, String label) {
            this.guiIndex = guiIndex;
            this.id = id;
            this.label = label;
        }

        public static CurioSlot byGuiIndex(int idx) {
            for (CurioSlot s : values()) {
                if (s.guiIndex == idx) return s;
            }
            return null;
        }

        public static CurioSlot byId(String id) {
            for (CurioSlot s : values()) {
                if (s.id.equalsIgnoreCase(id)) return s;
            }
            return null;
        }
    }

    private static final class CuriosHolder implements InventoryHolder {
        private final UUID owner;
        private Inventory inventory;

        private CuriosHolder(UUID owner) {
            this.owner = owner;
        }

        @Override
        public Inventory getInventory() {
            return inventory;
        }
    }

    private final TripMonogatariPlugin plugin;
    private final DatabaseManager db;
    private final Map<UUID, Map<CurioSlot, ItemStack>> cache = new ConcurrentHashMap<>();
    private Consumer<Player> onCuriosChanged;

    public CuriosGuiManager(TripMonogatariPlugin plugin, DatabaseManager db) {
        this.plugin = plugin;
        this.db = db;
    }

    public void setOnCuriosChanged(Consumer<Player> listener) {
        this.onCuriosChanged = listener;
    }

    public boolean hasEquippedCurio(Player player, CurioSlot slot, String customItemKey) {
        Map<CurioSlot, ItemStack> eq = cache.get(player.getUniqueId());
        if (eq == null) {
            return false;
        }
        ItemStack item = eq.get(slot);
        if (item == null || item.getType().isAir()) {
            return false;
        }
        String raw = item.hasItemMeta() ? item.getItemMeta().getAsComponentString() : "";
        return raw.contains(customItemKey);
    }

    public static boolean isCuriosPouch(ItemStack item) {
        if (item == null || item.getType().isAir() || !item.hasItemMeta()) {
            return false;
        }
        return isCuriosPouchComponentString(item.getItemMeta().getAsComponentString());
    }

    public static boolean isCuriosPouchComponentString(String raw) {
        if (raw == null || raw.isEmpty()) {
            return false;
        }
        int idx = raw.indexOf(CUSTOM_DATA_PREFIX);
        if (idx < 0) {
            return false;
        }
        int pos = idx + CUSTOM_DATA_PREFIX.length();
        while (pos < raw.length() && Character.isWhitespace(raw.charAt(pos))) {
            pos++;
        }
        if (pos >= raw.length() || raw.charAt(pos) != '{') {
            return false;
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
                        String payload = raw.substring(start, i + 1);
                        return CURIOS_POUCH_PATTERN.matcher(payload).find();
                    }
                }
            }
        }
        return false;
    }

    @EventHandler(priority = EventPriority.HIGH)
    public void onCuriosPouchUse(PlayerInteractEvent event) {
        Action action = event.getAction();
        if (action != Action.RIGHT_CLICK_AIR && action != Action.RIGHT_CLICK_BLOCK) {
            return;
        }
        EquipmentSlot hand = event.getHand();
        if (hand != EquipmentSlot.HAND && hand != EquipmentSlot.OFF_HAND) {
            return;
        }
        if (!isCuriosPouch(event.getItem())) {
            return;
        }
        event.setCancelled(true);
        Player player = event.getPlayer();
        if (player.getOpenInventory().getTopInventory().getHolder() instanceof CuriosHolder) {
            return;
        }
        openGui(player);
    }

    public void openGui(Player player) {
        if (!plugin.getConfig().getBoolean("curios.enabled", true)) {
            player.sendMessage(Component.text("✦ [Curios] Khoang 6 ô Cổ Vật đang tắt trong config.yml.", NamedTextColor.RED));
            return;
        }
        if (!cache.containsKey(player.getUniqueId())) {
            player.sendMessage(Component.text("Chưa tải được túi. Hãy thử lại sau."));
            return;
        }
        CuriosHolder holder = new CuriosHolder(player.getUniqueId());
        Inventory inv = Bukkit.createInventory(
            holder,
            27,
            Component.text("Khoang Phụ Kiện & Cổ Vật (Curios)", NamedTextColor.GOLD, TextDecoration.BOLD)
        );
        holder.inventory = inv;

        ItemStack filler = createFiller(Material.GRAY_STAINED_GLASS_PANE, " ");
        for (int i = 0; i < 27; i++) {
            inv.setItem(i, filler);
        }

        Map<CurioSlot, ItemStack> equipped = cache.get(player.getUniqueId());
        for (CurioSlot slot : CurioSlot.values()) {
            // Put informative label pane directly above each slot
            inv.setItem(slot.guiIndex - 9, createFiller(Material.CYAN_STAINED_GLASS_PANE, slot.label));
            ItemStack item = equipped.get(slot);
            inv.setItem(slot.guiIndex, item != null ? item.clone() : null);
        }
        player.openInventory(inv);
    }

    @EventHandler(priority = EventPriority.HIGHEST)
    public void onClick(InventoryClickEvent event) {
        if (!(event.getInventory().getHolder() instanceof CuriosHolder)) {
            return;
        }
        if (event.isCancelled()) return;
        int rawSlot = event.getRawSlot();
        if (rawSlot < 27) {
            CurioSlot slot = CurioSlot.byGuiIndex(rawSlot);
            if (slot == null) {
                event.setCancelled(true);
                return;
            }
            // Block hotbar swap / shift exploits on GUI slots
            if (event.getClick().isKeyboardClick()) {
                event.setCancelled(true);
                return;
            }
            ItemStack cursor = event.getCursor();
            if (cursor != null && !cursor.getType().isAir() && !isValidForSlot(cursor, slot)) {
                event.setCancelled(true);
                if (event.getWhoClicked() instanceof Player p) {
                    p.sendMessage(Component.text("[Curios] ", NamedTextColor.RED)
                        .append(Component.text("Vật phẩm này không phù hợp với " + slot.label + "!", NamedTextColor.GRAY)));
                }
            }
        } else if (event.isShiftClick()) {
            event.setCancelled(true);
            ItemStack stack = event.getCurrentItem();
            if (stack == null || stack.getAmount() != 1) return;
            Inventory top = event.getView().getTopInventory();
            for (CurioSlot target : CurioSlot.values()) {
                if (!isValidForSlot(stack, target)) continue;
                if (top.getItem(target.guiIndex) != null) {
                    event.getWhoClicked().sendMessage(Component.text("Hãy tháo món cũ trước."));
                    return;
                }
                top.setItem(target.guiIndex, stack.clone());
                event.setCurrentItem(null);
                return;
            }
            event.getWhoClicked().sendMessage(Component.text("Chỉ nhận cổ vật đúng loại."));
        }
    }

    @EventHandler(priority = EventPriority.HIGHEST)
    public void onDrag(InventoryDragEvent event) {
        if (!(event.getInventory().getHolder() instanceof CuriosHolder)) {
            return;
        }
        for (int rawSlot : event.getRawSlots()) {
            if (rawSlot < 27) {
                CurioSlot slot = CurioSlot.byGuiIndex(rawSlot);
                ItemStack next = event.getNewItems().get(rawSlot);
                if (slot == null || event.getRawSlots().size() != 1 || next == null
                    || next.getAmount() != 1 || !isValidForSlot(next, slot)) {
                    event.setCancelled(true);
                }
                return;
            }
        }
    }

    @EventHandler
    public void onClose(InventoryCloseEvent event) {
        if (!(event.getInventory().getHolder() instanceof CuriosHolder holder)) {
            return;
        }
        if (!(event.getPlayer() instanceof Player player)) {
            return;
        }
        Map<CurioSlot, ItemStack> updated = new EnumMap<>(CurioSlot.class);
        for (CurioSlot slot : CurioSlot.values()) {
            ItemStack stack = event.getInventory().getItem(slot.guiIndex);
            if (stack != null && !stack.getType().isAir()) {
                updated.put(slot, stack.clone());
            }
        }
        cache.put(holder.owner, updated);
        applyCappedModifiers(player, updated);
        savePlayerAsync(holder.owner, updated);
        if (onCuriosChanged != null) {
            onCuriosChanged.accept(player);
        }
    }

    @EventHandler
    public void onJoin(PlayerJoinEvent event) {
        Player player = event.getPlayer();
        UUID uuid = player.getUniqueId();
        db.queryAsync(conn -> {
            Map<CurioSlot, ItemStack> loaded = new EnumMap<>(CurioSlot.class);
            try (PreparedStatement ps = conn.prepareStatement("SELECT slot_name, item_bytes FROM curios_slots WHERE player_uuid = ?")) {
                ps.setString(1, uuid.toString());
                try (ResultSet rs = ps.executeQuery()) {
                    while (rs.next()) {
                        CurioSlot slot = CurioSlot.byId(rs.getString("slot_name"));
                        byte[] bytes = rs.getBytes("item_bytes");
                        if (slot != null && bytes != null && bytes.length > 0) {
                            loaded.put(slot, ItemStack.deserializeBytes(bytes));
                        }
                    }
                }
            } catch (Exception e) {
                plugin.getLogger().warning("Failed loading curios for " + uuid + ": " + e.getMessage());
                return null;
            }
            return loaded;
        }).thenAccept(loaded -> {
            if (loaded != null) {
                Bukkit.getScheduler().runTask(plugin, () -> {
                    if (player.isOnline()) {
                        cache.put(uuid, loaded);
                        applyCappedModifiers(player, loaded);
                    }
                });
            }
        });
    }

    @EventHandler
    public void onRespawn(PlayerRespawnEvent event) {
        Player p = event.getPlayer();
        Map<CurioSlot, ItemStack> eq = cache.get(p.getUniqueId());
        if (eq != null) {
            Bukkit.getScheduler().runTaskLater(plugin, () -> {
                if (p.isOnline()) {
                    applyCappedModifiers(p, eq);
                }
            }, 2L);
        }
    }

    @EventHandler
    public void onQuit(PlayerQuitEvent event) {
        UUID uuid = event.getPlayer().getUniqueId();
        Map<CurioSlot, ItemStack> eq = cache.remove(uuid);
        if (eq != null) {
            savePlayerAsync(uuid, eq);
        }
    }

    public void saveAllOnlineSync() {
        for (var entry : cache.entrySet()) {
            UUID uuid = entry.getKey();
            Map<CurioSlot, ItemStack> eq = entry.getValue();
            db.runSync(conn -> writeSlots(conn, uuid, eq));
        }
    }

    private void savePlayerAsync(UUID uuid, Map<CurioSlot, ItemStack> eq) {
        Map<CurioSlot, byte[]> serialized = new EnumMap<>(CurioSlot.class);
        for (var e : eq.entrySet()) {
            if (e.getValue() != null && !e.getValue().getType().isAir()) {
                serialized.put(e.getKey(), e.getValue().serializeAsBytes());
            }
        }
        db.runAsync(conn -> {
            try (PreparedStatement del = conn.prepareStatement("DELETE FROM curios_slots WHERE player_uuid = ?")) {
                del.setString(1, uuid.toString());
                del.executeUpdate();
            }
            try (PreparedStatement ins = conn.prepareStatement("INSERT INTO curios_slots(player_uuid, slot_name, item_bytes) VALUES(?, ?, ?)")) {
                for (var e : serialized.entrySet()) {
                    ins.setString(1, uuid.toString());
                    ins.setString(2, e.getKey().id);
                    ins.setBytes(3, e.getValue());
                    ins.addBatch();
                }
                ins.executeBatch();
            }
        });
    }

    private static void writeSlots(java.sql.Connection conn, UUID uuid, Map<CurioSlot, ItemStack> eq) throws java.sql.SQLException {
        try (PreparedStatement del = conn.prepareStatement("DELETE FROM curios_slots WHERE player_uuid = ?")) {
            del.setString(1, uuid.toString());
            del.executeUpdate();
        }
        try (PreparedStatement ins = conn.prepareStatement("INSERT INTO curios_slots(player_uuid, slot_name, item_bytes) VALUES(?, ?, ?)")) {
            for (var e : eq.entrySet()) {
                if (e.getValue() != null && !e.getValue().getType().isAir()) {
                    ins.setString(1, uuid.toString());
                    ins.setString(2, e.getKey().id);
                    ins.setBytes(3, e.getValue().serializeAsBytes());
                    ins.addBatch();
                }
            }
            ins.executeBatch();
        }
    }

    /**
     * Reads equipped Curio artifacts and applies a single capped modifier per stat so stacking cannot break balance.
     */
    private void applyCappedModifiers(Player player, Map<CurioSlot, ItemStack> equipped) {
        double addHp = 0.0, addDmg = 0.0, addArmor = 0.0, addSpeed = 0.0, addLuck = 0.0, addReach = 0.0;
        for (ItemStack item : equipped.values()) {
            if (item == null || item.getType().isAir()) continue;
            var attrData = item.getData(DataComponentTypes.ATTRIBUTE_MODIFIERS);
            if (attrData == null) continue;
            for (var entry : attrData.modifiers()) {
                Attribute attr = entry.attribute();
                double amt = entry.modifier().getAmount();
                if (attr == Attribute.MAX_HEALTH) addHp += amt;
                else if (attr == Attribute.ATTACK_DAMAGE) addDmg += amt;
                else if (attr == Attribute.ARMOR) addArmor += amt;
                else if (attr == Attribute.MOVEMENT_SPEED) addSpeed += amt;
                else if (attr == Attribute.LUCK) addLuck += amt;
                else if (attr == Attribute.ENTITY_INTERACTION_RANGE) addReach += amt;
            }
        }

        setMod(player, Attribute.MAX_HEALTH, "curios_hp",
            BossScalingCalculator.clampStat(addHp, plugin.getConfig().getDouble("curios.caps.max-health", 0.0)),
            AttributeModifier.Operation.ADD_NUMBER);
        setMod(player, Attribute.ATTACK_DAMAGE, "curios_dmg",
            BossScalingCalculator.clampStat(addDmg, plugin.getConfig().getDouble("curios.caps.attack-damage", 0.0)),
            AttributeModifier.Operation.ADD_NUMBER);
        setMod(player, Attribute.ARMOR, "curios_armor",
            BossScalingCalculator.clampStat(addArmor, plugin.getConfig().getDouble("curios.caps.armor", 6.0)),
            AttributeModifier.Operation.ADD_NUMBER);
        setMod(player, Attribute.MOVEMENT_SPEED, "curios_spd",
            BossScalingCalculator.clampStat(addSpeed, plugin.getConfig().getDouble("curios.caps.movement-speed-mult", 0.20)),
            AttributeModifier.Operation.ADD_SCALAR);
        setMod(player, Attribute.LUCK, "curios_luck",
            BossScalingCalculator.clampStat(addLuck, plugin.getConfig().getDouble("curios.caps.luck", 4.0)),
            AttributeModifier.Operation.ADD_NUMBER);
        setMod(player, Attribute.ENTITY_INTERACTION_RANGE, "curios_reach",
            BossScalingCalculator.clampStat(addReach, plugin.getConfig().getDouble("curios.caps.entity-interaction-range", 0.5)),
            AttributeModifier.Operation.ADD_NUMBER);
    }

    private void setMod(Player player, Attribute attr, String keyName, double amount, AttributeModifier.Operation op) {
        var inst = player.getAttribute(attr);
        if (inst == null) return;
        NamespacedKey key = new NamespacedKey(plugin, keyName);
        inst.removeModifier(key);
        if (Math.abs(amount) > 1e-4) {
            inst.addModifier(new AttributeModifier(key, amount, op));
        }
    }

    private static boolean isValidForSlot(ItemStack item, CurioSlot slot) {
        if (item == null || item.getType().isAir() || !item.hasItemMeta()) {
            return false;
        }
        if (item.getAmount() != 1 || isCuriosPouch(item)) {
            return false;
        }
        // Prevent double-stacking Stellarity trinkets inside Trip's Curios GUI
        String rawCustom = item.getItemMeta().getAsComponentString();
        if (rawCustom.contains("stellarity")) {
            return false;
        }
        ItemMeta meta = item.getItemMeta();
        List<Component> lore = meta.lore();
        if (lore == null) return false;
        String marker = "(" + slot.id.toUpperCase() + ")";
        for (Component line : lore) {
            String plain = net.kyori.adventure.text.serializer.plain.PlainTextComponentSerializer.plainText().serialize(line);
            if (plain.toLowerCase().contains("stellarity")) {
                return false;
            }
            if (plain.contains(marker)) {
                return true;
            }
        }
        return false;
    }

    private static ItemStack createFiller(Material mat, String name) {
        ItemStack stack = new ItemStack(mat);
        ItemMeta meta = stack.getItemMeta();
        meta.displayName(Component.text(name, NamedTextColor.AQUA));
        stack.setItemMeta(meta);
        return stack;
    }
}
