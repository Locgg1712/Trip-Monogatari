package com.tripmonogatari.core.survival;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.db.DatabaseManager;
import io.papermc.paper.datacomponent.DataComponentTypes;
import net.kyori.adventure.key.Key;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.Sound;
import org.bukkit.entity.Player;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.inventory.ClickType;
import org.bukkit.event.inventory.InventoryAction;
import org.bukkit.event.inventory.InventoryClickEvent;
import org.bukkit.event.inventory.InventoryCloseEvent;
import org.bukkit.event.inventory.InventoryDragEvent;
import org.bukkit.event.inventory.InventoryType;
import org.bukkit.event.inventory.PrepareItemCraftEvent;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.inventory.CraftingInventory;
import org.bukkit.inventory.EquipmentSlot;
import org.bukkit.inventory.Inventory;
import org.bukkit.inventory.InventoryHolder;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;

import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.IOException;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Unified 6-Tier Multi-Page Handheld 3D Backpack System (Paper 26.3):
 * - Strictly handheld (NO equippable armor slot, never wearable on head/body).
 * - ALLOWS Shulker Boxes inside the backpack; ONLY blocks nesting Backpacks inside Backpacks.
 * - Capacity scales generously with material investment:
 *     Tier I   (9 slots,  1 page)  : Craft 8 Leather + 1 Chest           -> shared skin `explorer_default`
 *     Tier II  (18 slots, 1 page)  : Surround with 8 Iron Ingots         -> shared skin `scavenger_default`
 *     Tier III (27 slots, 1 page)  : Surround with 8 Gold Ingots         -> shared skin `scavenger_adventurer`
 *     Tier IV  (45 slots, 1 page)  : Surround with 8 Diamonds            -> shared skin `explorer_tactical`
 *     Tier V   (90 slots, 2 pages) : Surround with 8 Netherite Ingots    -> shared skin `nomad_default`
 *     Tier VI  (180 slots, 4 pages): 3 Nether Stars + 1 Special Theme Item -> 11 distinct 3D Tier VI skins!
 * - Supports BOTH 3x3 Crafting Table surround upgrades AND Shift+Right-Click / `/trip backpack` GUI.
 * - Preserves 100% of stored items across all upgrades and page switches via SQLite.
 */
public final class BackpackManager implements Listener {

    public static final String MAIN_PACK_KEY = "main";
    public static final int PAGE_STORAGE_SLOTS = 45;
    public static final int MAX_CAPACITY_SLOTS = 180;
    public static final int TIER6_STAR_COST = 3;
    public static final String DEFAULT_SKIN = "explorer_default";
    private static final Pattern SLOTS_PATTERN = Pattern.compile("trip_monogatari:backpack_slots\"?\\s*[:=]\\s*(\\d+)");

    public record UpgradeTier(
        int tier,
        int slots,
        int pages,
        String roman,
        Material surroundMaterial,
        int surroundCount,
        String sharedSkinId,
        String displayName,
        String costLabel
    ) {}

    public record Tier6Variant(
        String skinId,
        String displayName,
        Material catalyst,
        String catalystViName
    ) {}

    public record CraftUpgradeMatch(
        int targetTier,
        int targetSlots,
        String targetSkinId,
        String targetDisplayName,
        Material requiredSurround,
        Material catalyst
    ) {}

    // 5 shared progressive tiers (I -> V) + Tier VI (180 slots, 4 pages, 11 special-item skins)
    public static final List<UpgradeTier> TIERS = List.of(
        new UpgradeTier(1, 9, 1, "I", Material.LEATHER, 8, "explorer_default", "Ba Lô Thám Hiểm", "Chế tạo mặc định (8 Da + 1 Rương)"),
        new UpgradeTier(2, 18, 1, "II", Material.IRON_INGOT, 8, "scavenger_default", "Ba Lô Sắt Thu Nhặt", "Bọc kín 8 Thỏi Sắt quanh Ba Lô Bậc I"),
        new UpgradeTier(3, 27, 1, "III", Material.GOLD_INGOT, 8, "scavenger_adventurer", "Ba Lô Vàng Phiêu Lưu", "Bọc kín 8 Thỏi Vàng quanh Ba Lô Bậc II"),
        new UpgradeTier(4, 45, 1, "IV", Material.DIAMOND, 8, "explorer_tactical", "Ba Lô Kim Cương Chiến Thuật", "Bọc kín 8 Kim Cương quanh Ba Lô Bậc III"),
        new UpgradeTier(5, 90, 2, "V", Material.NETHERITE_INGOT, 8, "nomad_default", "Ba Lô Netherite Du Mục", "Bọc kín 8 Thỏi Netherite quanh Ba Lô Bậc IV"),
        new UpgradeTier(6, 180, 4, "VI", Material.NETHER_STAR, 3, "nomad_expanded_caravan", "Đại Ba Lô Huyền Thoại", "3 Sao Nether + 1 Vật Phẩm Đặc Biệt (11 giao diện riêng)")
    );

    // 11 exclusive Tier VI 3D skins unlocked by 3 Nether Stars + 1 unique thematic catalyst item
    public static final List<Tier6Variant> TIER6_VARIANTS = List.of(
        new Tier6Variant("explorer_cargo", "Ba Lô Hàng Hóa", Material.SHULKER_BOX, "Hộp Shulker"),
        new Tier6Variant("recruit_cartographer", "Ba Lô Bản Đồ", Material.RECOVERY_COMPASS, "La Bàn Phục Hồi"),
        new Tier6Variant("recruit_medic", "Ba Lô Y Tế", Material.ENCHANTED_GOLDEN_APPLE, "Táo Vàng Phù Phép"),
        new Tier6Variant("scavenger_survivalist", "Ba Lô Sinh Tồn", Material.SOUL_CAMPFIRE, "Lửa Trại Linh Hồn"),
        new Tier6Variant("nomad_wanderers", "Ba Lô Lữ Hành", Material.HEART_OF_THE_SEA, "Trái Tim Đại Dương"),
        new Tier6Variant("nomad_caravan", "Ba Lô Thương Nhân", Material.EMERALD_BLOCK, "Khối Ngọc Lục Bảo"),
        new Tier6Variant("nomad_frost", "Ba Lô Băng Giá", Material.BLUE_ICE, "Băng Xanh"),
        new Tier6Variant("nomad_flesh", "Ba Lô Huyết Quái", Material.WITHER_SKELETON_SKULL, "Đầu Wither Skeleton"),
        new Tier6Variant("nomad_radio", "Ba Lô Bộ Đàm", Material.CALIBRATED_SCULK_SENSOR, "Cảm Biến Sculk Hiệu Chỉnh"),
        new Tier6Variant("nomad_expanded_caravan", "Đại Ba Lô Thương Hội", Material.TOTEM_OF_UNDYING, "Totem Bất Tử"),
        new Tier6Variant("nomad_expanded_frost", "Đại Ba Lô Bắc Cực", Material.TRIDENT, "Đinh Ba")
    );

    private record BackpackRecord(byte[] blob, int capacitySlots, String skinId, Set<String> unlockedSkins) {}

    private final TripMonogatariPlugin plugin;
    private final DatabaseManager db;
    private final NamespacedKey slotsPdcKey;
    private final Set<UUID> openStoragePlayers = ConcurrentHashMap.newKeySet();

    public static final class StorageHolder implements InventoryHolder {
        private final UUID ownerUuid;
        private final int capacitySlots;
        private final String skinId;
        private final int pageIndex;
        private final int totalPages;
        private final ItemStack[] fullContents;
        private boolean switchingPage;
        private Inventory inventory;

        public StorageHolder(UUID ownerUuid, int capacitySlots, String skinId, int pageIndex, ItemStack[] fullContents) {
            this.ownerUuid = ownerUuid;
            this.capacitySlots = capacitySlots;
            this.skinId = skinId;
            this.totalPages = pagesForSlots(capacitySlots);
            this.pageIndex = Math.max(0, Math.min(pageIndex, this.totalPages - 1));
            this.fullContents = fullContents;
        }

        public UUID getOwnerUuid() { return ownerUuid; }
        public int getCapacitySlots() { return capacitySlots; }
        public String getSkinId() { return skinId; }
        public int getPageIndex() { return pageIndex; }
        public int getTotalPages() { return totalPages; }
        public boolean isMultiPage() { return totalPages > 1; }
        public ItemStack[] getFullContents() { return fullContents; }
        public boolean isSwitchingPage() { return switchingPage; }
        public void setSwitchingPage(boolean switchingPage) { this.switchingPage = switchingPage; }
        void setInventory(Inventory inv) { this.inventory = inv; }

        public void commitCurrentPageToFullArray() {
            if (inventory == null) return;
            if (!isMultiPage()) {
                int len = Math.min(capacitySlots, inventory.getSize());
                for (int i = 0; i < len; i++) {
                    fullContents[i] = inventory.getItem(i);
                }
            } else {
                int base = pageIndex * PAGE_STORAGE_SLOTS;
                for (int i = 0; i < PAGE_STORAGE_SLOTS && (base + i) < capacitySlots; i++) {
                    fullContents[base + i] = inventory.getItem(i);
                }
            }
        }

        @Override
        public Inventory getInventory() { return inventory; }
    }

    public static final class UpgradeHolder implements InventoryHolder {
        private final UUID ownerUuid;
        private final int currentSlots;
        private final String currentSkin;
        private final Set<String> unlockedSkins;
        private Inventory inventory;
        // A successful selection replaces this menu asynchronously. Ignore queued clicks on the old one.
        private boolean submitted;

        public UpgradeHolder(UUID ownerUuid, int currentSlots, String currentSkin, Set<String> unlockedSkins) {
            this.ownerUuid = ownerUuid;
            this.currentSlots = currentSlots;
            this.currentSkin = currentSkin;
            this.unlockedSkins = unlockedSkins;
        }

        public UUID getOwnerUuid() { return ownerUuid; }
        public int getCurrentSlots() { return currentSlots; }
        public String getCurrentSkin() { return currentSkin; }
        public Set<String> getUnlockedSkins() { return unlockedSkins; }
        void setInventory(Inventory inv) { this.inventory = inv; }

        @Override
        public Inventory getInventory() { return inventory; }
    }

    public BackpackManager(TripMonogatariPlugin plugin, DatabaseManager db) {
        this.plugin = plugin;
        this.db = db;
        this.slotsPdcKey = new NamespacedKey(plugin, "backpack_slots");
    }

    // =========================================================================
    // 1. RIGHT-CLICK OPEN STORAGE / SHIFT+RIGHT-CLICK OPEN UPGRADE & VARIANT GUI
    // =========================================================================
    @EventHandler(priority = EventPriority.HIGH)
    public void onRightClickBackpack(PlayerInteractEvent event) {
        if (event.getHand() != EquipmentSlot.HAND) {
            return;
        }
        Action action = event.getAction();
        if (action != Action.RIGHT_CLICK_AIR && action != Action.RIGHT_CLICK_BLOCK) {
            return;
        }
        ItemStack hand = event.getItem();
        if (!isBackpack(hand)) {
            return;
        }
        event.setCancelled(true);

        Player player = event.getPlayer();
        if (player.isSneaking()) {
            openUpgradeGui(player);
        } else {
            openStorageGui(player, hand);
        }
    }

    public void openStorageGui(Player player, ItemStack heldPack) {
        UUID pid = player.getUniqueId();
        if (!openStoragePlayers.add(pid)) {
            return;
        }
        int itemHintSlots = heldPack != null ? readItemSlots(heldPack) : 9;

        db.queryAsync(conn -> loadRecordSync(conn, pid)).thenAccept(rec -> {
            Bukkit.getScheduler().runTask(plugin, () -> {
                if (!player.isOnline()) {
                    openStoragePlayers.remove(pid);
                    return;
                }
                int slots = normalizeSlots(Math.max(rec.capacitySlots(), itemHintSlots));
                String skin = resolveActiveSkin(slots, rec.skinId());
                syncHeldBackpackVisual(player, slots, skin);

                ItemStack[] fullContents = new ItemStack[slots];
                if (rec.blob() != null && rec.blob().length > 0) {
                    ItemStack[] loaded = deserializeItems(rec.blob(), slots);
                    System.arraycopy(loaded, 0, fullContents, 0, Math.min(loaded.length, slots));
                }
                openStoragePage(player, slots, skin, 0, fullContents);
                player.playSound(player.getLocation(), Sound.ITEM_ARMOR_EQUIP_LEATHER, 0.9f, 1.15f);
            });
        });
    }

    private void openStoragePage(Player player, int capacitySlots, String skin, int pageIndex, ItemStack[] fullContents) {
        int totalPages = pagesForSlots(capacitySlots);
        int clampedPage = Math.max(0, Math.min(pageIndex, totalPages - 1));
        StorageHolder holder = new StorageHolder(player.getUniqueId(), capacitySlots, skin, clampedPage, fullContents);

        int guiSize = totalPages > 1 ? 54 : capacitySlots;
        String titleStr = totalPages > 1
            ? "🎒 Ba Lô Bậc " + romanForSlots(capacitySlots) + " • Trang " + (clampedPage + 1) + "/" + totalPages + " (" + capacitySlots + " Ô)"
            : "🎒 Ba Lô Bậc " + romanForSlots(capacitySlots) + " (" + capacitySlots + " Ô)";
        Inventory inv = Bukkit.createInventory(holder, guiSize, Component.text(titleStr, NamedTextColor.GOLD, TextDecoration.BOLD));
        holder.setInventory(inv);

        if (totalPages == 1) {
            for (int i = 0; i < capacitySlots; i++) {
                inv.setItem(i, fullContents[i]);
            }
        } else {
            int base = clampedPage * PAGE_STORAGE_SLOTS;
            for (int i = 0; i < PAGE_STORAGE_SLOTS && (base + i) < capacitySlots; i++) {
                inv.setItem(i, fullContents[base + i]);
            }
            // Bottom navigation bar (slots 45..53)
            ItemStack filler = makeUiItem(Material.GRAY_STAINED_GLASS_PANE, Component.text(" "), List.of());
            for (int s = 45; s < 54; s++) {
                inv.setItem(s, filler);
            }
            if (clampedPage > 0) {
                inv.setItem(45, makeUiItem(
                    Material.ARROW,
                    Component.text("◀ Trang Trước (Trang " + clampedPage + "/" + totalPages + ")", NamedTextColor.YELLOW, TextDecoration.BOLD),
                    List.of(Component.text("Bấm để chuyển trang trước.", NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, false))
                ));
            }
            inv.setItem(49, makeUiItem(
                Material.BOOK,
                Component.text("Trang " + (clampedPage + 1) + " / " + totalPages + " • Tổng " + capacitySlots + " Ô", NamedTextColor.AQUA, TextDecoration.BOLD),
                List.of(
                    Component.text("✔ Cho phép để cả Hộp Shulker vào trong!", NamedTextColor.GREEN).decoration(TextDecoration.ITALIC, false),
                    Component.text("✦ Bấm vào đây để mở bảng Nâng Cấp & Giao Diện.", NamedTextColor.GOLD).decoration(TextDecoration.ITALIC, false)
                )
            ));
            if (clampedPage + 1 < totalPages) {
                inv.setItem(53, makeUiItem(
                    Material.ARROW,
                    Component.text("Trang Sau (Trang " + (clampedPage + 2) + "/" + totalPages + ") ▶", NamedTextColor.YELLOW, TextDecoration.BOLD),
                    List.of(Component.text("Bấm để chuyển sang trang tiếp theo.", NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, false))
                ));
            }
        }
        player.openInventory(inv);
    }

    // =========================================================================
    // 2. UPGRADE & 11 TIER-VI VARIANT GUI (`Shift + Right-click` / `/trip backpack`)
    // =========================================================================
    public void openUpgradeGui(Player player) {
        if (findHeldOrAnyBackpack(player) == null) {
            player.sendMessage(Component.text("✖ Bạn cần mang theo Ba Lô Lữ Hành trong túi đồ để mở hoặc nâng cấp (chế tạo Bậc I: 8 Da + 1 Rương)!", NamedTextColor.RED));
            return;
        }
        UUID pid = player.getUniqueId();
        db.queryAsync(conn -> loadRecordSync(conn, pid)).thenAccept(rec -> {
            Bukkit.getScheduler().runTask(plugin, () -> {
                if (!player.isOnline()) return;
                int curSlots = normalizeSlots(rec.capacitySlots());
                String curSkin = resolveActiveSkin(curSlots, rec.skinId());
                Set<String> unlocked = rec.unlockedSkins();

                UpgradeHolder holder = new UpgradeHolder(pid, curSlots, curSkin, unlocked);
                Inventory inv = Bukkit.createInventory(
                    holder,
                    27,
                    Component.text("⚒ Nâng Cấp Ba Lô • Bậc " + romanForSlots(curSlots) + " (" + curSlots + "/180 Ô)", NamedTextColor.AQUA, TextDecoration.BOLD)
                );
                holder.setInventory(inv);

                // Slot 0: Open Storage shortcut
                inv.setItem(0, makeUiItem(
                    Material.CHEST,
                    Component.text("Mở Kho Đồ Ba Lô (" + curSlots + " Ô)", NamedTextColor.GREEN, TextDecoration.BOLD),
                    List.of(
                        Component.text("✔ Cho phép bỏ Hộp Shulker vào trong Ba Lô!", NamedTextColor.GREEN).decoration(TextDecoration.ITALIC, false),
                        Component.text("Bấm để mở thẳng kho chứa hiện tại.", NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, false)
                    )
                ));

                // Slots 1..5: 5 Shared Progressive Tiers (I -> V: 9 -> 18 -> 27 -> 45 -> 90 slots)
                UpgradeTier nextTier = nextTierFor(curSlots);
                for (int i = 0; i < 5; i++) {
                    UpgradeTier t = TIERS.get(i);
                    boolean done = curSlots >= t.slots();
                    boolean isNext = nextTier != null && nextTier.tier() == t.tier();

                    ItemStack icon = new ItemStack(Material.BOOK);
                    icon.setData(DataComponentTypes.ITEM_MODEL, Key.key("trip_monogatari", "backpack/" + t.sharedSkinId()));
                    ItemMeta meta = icon.getItemMeta();
                    NamedTextColor col = done ? NamedTextColor.GREEN : (isNext ? NamedTextColor.GOLD : NamedTextColor.GRAY);
                    meta.itemName(Component.text("Bậc " + t.roman() + " — " + t.slots() + " Ô (" + t.displayName() + ")", col, TextDecoration.BOLD));

                    List<Component> lore = new ArrayList<>();
                    lore.add(Component.text("Giao diện chung Bậc " + t.roman() + " • " + t.pages() + " Trang", NamedTextColor.AQUA).decoration(TextDecoration.ITALIC, false));
                    lore.add(Component.text("Công thức: " + t.costLabel(), NamedTextColor.WHITE).decoration(TextDecoration.ITALIC, false));
                    if (done) {
                        lore.add(Component.text("✔ Đã mở khóa", NamedTextColor.GREEN).decoration(TextDecoration.ITALIC, false));
                    } else if (isNext) {
                        boolean ok = hasMaterials(player, Map.of(t.surroundMaterial(), t.surroundCount()));
                        lore.add(Component.text(
                            ok ? "✦ Bấm để NÂNG CẤP ngay (hoặc bọc quanh ở Bàn Chế Tạo)!" : "✖ Cần " + t.surroundCount() + "x " + viMaterialName(t.surroundMaterial()) + " trong túi",
                            ok ? NamedTextColor.YELLOW : NamedTextColor.RED
                        ).decoration(TextDecoration.ITALIC, false));
                    } else {
                        lore.add(Component.text("🔒 Nâng cấp lần lượt từ bậc trước", NamedTextColor.DARK_GRAY).decoration(TextDecoration.ITALIC, false));
                    }
                    meta.lore(lore);
                    icon.setItemMeta(meta);
                    inv.setItem(1 + i, icon);
                }

                // Slot 7: Tier VI Info Legend
                inv.setItem(7, makeUiItem(
                    Material.NETHER_STAR,
                    Component.text("Bậc VI — 180 Ô (4 Trang) • 11 Giao Diện Riêng", NamedTextColor.LIGHT_PURPLE, TextDecoration.BOLD),
                    List.of(
                        Component.text("Chọn 1 trong 11 mẫu ở 2 hàng dưới để nâng lên Bậc VI:", NamedTextColor.WHITE).decoration(TextDecoration.ITALIC, false),
                        Component.text("• Từ Bậc V → VI: 3 Sao Nether + 1 Vật Phẩm Đặc Biệt.", NamedTextColor.GOLD).decoration(TextDecoration.ITALIC, false),
                        Component.text("• Đã đạt Bậc VI: chỉ cần 1 Vật Phẩm Đặc Biệt để mở thêm mẫu khác!", NamedTextColor.AQUA).decoration(TextDecoration.ITALIC, false),
                        Component.text("• Hỗ trợ cả Bàn Chế Tạo 3×3 (Ba Lô V ở giữa + 3 Sao + Món ĐB).", NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, false)
                    )
                ));

                // Slots 9..19: All 11 Tier VI Special-Item 3D Backpack Skins
                for (int i = 0; i < TIER6_VARIANTS.size(); i++) {
                    Tier6Variant v = TIER6_VARIANTS.get(i);
                    boolean isTier6 = curSlots >= 180;
                    boolean active = isTier6 && v.skinId().equals(curSkin);
                    boolean alreadyOwned = unlocked.contains(v.skinId());

                    ItemStack card = new ItemStack(Material.BOOK);
                    card.setData(DataComponentTypes.ITEM_MODEL, Key.key("trip_monogatari", "backpack/" + v.skinId()));
                    ItemMeta cm = card.getItemMeta();
                    NamedTextColor nameColor = active ? NamedTextColor.GOLD : (alreadyOwned ? NamedTextColor.GREEN : NamedTextColor.AQUA);
                    cm.itemName(Component.text((active ? "✦ " : "") + v.displayName() + " [Bậc VI • 180 Ô]", nameColor, TextDecoration.BOLD));

                    List<Component> lore = new ArrayList<>();
                    lore.add(Component.text("Vật phẩm đặc biệt: 1x " + v.catalystViName(), NamedTextColor.YELLOW).decoration(TextDecoration.ITALIC, false));
                    if (active) {
                        lore.add(Component.text("✔ Đang trang bị giao diện này (180 Ô • 4 Trang)", NamedTextColor.GREEN).decoration(TextDecoration.ITALIC, false));
                    } else if (isTier6 && alreadyOwned) {
                        lore.add(Component.text("✦ Đã mở khóa — bấm để chuyển miễn phí!", NamedTextColor.GREEN).decoration(TextDecoration.ITALIC, false));
                    } else if (isTier6) {
                        boolean hasCat = hasMaterials(player, Map.of(v.catalyst(), 1));
                        lore.add(Component.text(
                            hasCat ? "✦ Bấm để mở khóa mẫu này (tốn 1x " + v.catalystViName() + ")" : "✖ Cần 1x " + v.catalystViName() + " để mở thêm mẫu này",
                            hasCat ? NamedTextColor.AQUA : NamedTextColor.RED
                        ).decoration(TextDecoration.ITALIC, false));
                    } else if (curSlots >= 90) {
                        boolean ok = hasMaterials(player, Map.of(Material.NETHER_STAR, TIER6_STAR_COST, v.catalyst(), 1));
                        lore.add(Component.text(
                            ok ? "✦ Bấm để NÂNG LÊN BẬC VI (180 Ô) bằng 3 Sao Nether + 1x " + v.catalystViName() + "!"
                               : "✖ Cần 3 Sao Nether + 1x " + v.catalystViName(),
                            ok ? NamedTextColor.GOLD : NamedTextColor.RED
                        ).decoration(TextDecoration.ITALIC, false));
                    } else {
                        lore.add(Component.text("🔒 Cần nâng Ba Lô lên Bậc V (90 Ô • Netherite) trước", NamedTextColor.DARK_GRAY).decoration(TextDecoration.ITALIC, false));
                    }
                    cm.lore(lore);
                    card.setItemMeta(cm);
                    inv.setItem(9 + i, card);
                }

                player.openInventory(inv);
                player.playSound(player.getLocation(), Sound.UI_BUTTON_CLICK, 0.7f, 1.2f);
            });
        });
    }

    // =========================================================================
    // 3. 3x3 CRAFTING TABLE SURROUND UPGRADES (I->II Iron, II->III Gold, III->IV Diamond, IV->V Netherite, V->VI 3 Stars + Catalyst)
    // =========================================================================
    @EventHandler(priority = EventPriority.HIGH)
    public void onPrepareBackpackCraft(PrepareItemCraftEvent event) {
        CraftingInventory inv = event.getInventory();
        ItemStack[] matrix = inv.getMatrix();
        if (matrix.length != 9) {
            return;
        }
        ItemStack center = matrix[4];
        if (!isBackpack(center)) {
            return;
        }

        int currentSlots = readItemSlots(center);
        Material[] outer = new Material[8];
        int[] outerIdx = {0, 1, 2, 3, 5, 6, 7, 8};
        for (int i = 0; i < 8; i++) {
            ItemStack it = matrix[outerIdx[i]];
            outer[i] = (it == null || it.getType().isAir()) ? Material.AIR : it.getType();
        }

        CraftUpgradeMatch match = matchCraftingUpgrade(currentSlots, outer);
        if (match == null) {
            return;
        }

        ItemStack result = center.clone();
        result.setAmount(1);
        applyBackpackItemVisual(result, match.targetSlots(), match.targetSkinId(), match.targetDisplayName());
        inv.setResult(result);
    }

    @EventHandler(priority = EventPriority.MONITOR, ignoreCancelled = true)
    public void onCompleteBackpackCraft(InventoryClickEvent event) {
        // Paper can expose a custom PrepareItemCraft result without a registered recipe.
        // Taking it then produces an ordinary result click instead of CraftItemEvent.
        if (event.getRawSlot() != 0 || event.getSlotType() != InventoryType.SlotType.RESULT
            || event.getAction() == InventoryAction.NOTHING
            || !(event.getView().getTopInventory() instanceof CraftingInventory inv)) {
            return;
        }
        if (!(event.getWhoClicked() instanceof Player player)) {
            return;
        }
        // Closing the table also empties its grid. A non-stackable result cannot
        // move into a full inventory, even if the grid is empty by the next tick.
        if (event.isShiftClick() && player.getInventory().firstEmpty() == -1) {
            return;
        }
        ItemStack result = inv.getResult();
        if (!isBackpack(result)) {
            return;
        }
        ItemStack[] matrix = inv.getMatrix();
        if (matrix.length != 9 || !isBackpack(matrix[4])) {
            return;
        }
        int curSlots = readItemSlots(matrix[4]);
        Material[] outer = new Material[8];
        int[] outerIdx = {0, 1, 2, 3, 5, 6, 7, 8};
        for (int i = 0; i < 8; i++) {
            ItemStack it = matrix[outerIdx[i]];
            outer[i] = (it == null || it.getType().isAir()) ? Material.AIR : it.getType();
        }
        CraftUpgradeMatch match = matchCraftingUpgrade(curSlots, outer);
        if (match == null) {
            return;
        }

        // The single, non-stackable backpack must actually leave the center.
        Bukkit.getScheduler().runTask(plugin, () -> {
            if (!isBackpack(inv.getMatrix()[4])) {
                recordCraftUpgrade(player, match);
            }
        });
    }

    private void recordCraftUpgrade(Player player, CraftUpgradeMatch match) {
        long now = System.currentTimeMillis();
        UUID pid = player.getUniqueId();
        db.runAsync(conn -> {
            BackpackRecord rec = loadRecordSync(conn, pid);
            Set<String> unlocked = new LinkedHashSet<>(rec.unlockedSkins());
            if (match.targetTier() == 6) {
                unlocked.add(match.targetSkinId());
            }
            updateMetaSync(conn, pid, Math.max(rec.capacitySlots(), match.targetSlots()), match.targetSkinId(), unlocked, now);
        });
        player.playSound(player.getLocation(), Sound.ENTITY_PLAYER_LEVELUP, 0.9f, 1.25f);
        player.sendMessage(Component.text(
            "Ba lô lên bậc " + romanForSlots(match.targetSlots()) + " (" + match.targetSlots() + " ô)",
            NamedTextColor.GREEN,
            TextDecoration.BOLD
        ));
    }

    // =========================================================================
    // 4. INVENTORY CLICK & CLOSE HANDLERS (Storage Multi-Page, Upgrade GUI, Anti-Equip & Anti-Nest)
    // =========================================================================
    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onInventoryClick(InventoryClickEvent event) {
        // 1. Never allow equipping handheld backpacks into any armor slot
        if (event.getSlotType() == InventoryType.SlotType.ARMOR) {
            if (isBackpack(event.getCursor()) || isBackpack(event.getCurrentItem())) {
                event.setCancelled(true);
                if (event.getWhoClicked() instanceof Player p) {
                    p.sendActionBar(Component.text("✦ Ba Lô là vật phẩm cầm tay — không thể mặc vào ô giáp!", NamedTextColor.YELLOW));
                }
                return;
            }
        }

        InventoryHolder topHolder = event.getView().getTopInventory().getHolder();

        // 2. Upgrade & Tier VI Variant GUI click handling
        if (topHolder instanceof UpgradeHolder uh) {
            event.setCancelled(true);
            if (!(event.getWhoClicked() instanceof Player player)) return;
            int rawSlot = event.getRawSlot();
            if (uh.submitted || rawSlot < 0 || rawSlot >= 27) return;

            if (rawSlot == 0) {
                ItemStack pack = findHeldOrAnyBackpack(player);
                player.closeInventory();
                if (pack == null) {
                    player.sendMessage(Component.text("✖ Không tìm thấy Ba Lô Lữ Hành trong túi đồ!", NamedTextColor.RED));
                    return;
                }
                openStorageGui(player, pack);
                return;
            }
            // Shared Tiers I..V (slots 1..5)
            if (rawSlot >= 1 && rawSlot <= 5) {
                UpgradeTier clicked = TIERS.get(rawSlot - 1);
                UpgradeTier next = nextTierFor(uh.getCurrentSlots());
                if (next == null || next.tier() == 6) {
                    player.sendActionBar(Component.text("✦ Bạn đã đạt Bậc V (90 Ô) — chọn 1 trong 11 mẫu ở hàng dưới để nâng lên Bậc VI (180 Ô)!", NamedTextColor.AQUA));
                    return;
                }
                if (clicked.tier() != next.tier()) {
                    player.sendActionBar(Component.text("✦ Hãy nâng lần lượt lên Bậc " + next.roman() + " (" + next.slots() + " Ô)!", NamedTextColor.YELLOW));
                    return;
                }
                Map<Material, Integer> cost = Map.of(next.surroundMaterial(), next.surroundCount());
                if (!hasMaterials(player, cost)) {
                    player.sendMessage(Component.text("✖ Bạn cần " + next.surroundCount() + "x " + viMaterialName(next.surroundMaterial()) + " để nâng Ba Lô lên Bậc " + next.roman() + " (" + next.slots() + " Ô)!", NamedTextColor.RED));
                    player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 0.8f, 1.0f);
                    return;
                }
                uh.submitted = true;
                consumeMaterials(player, cost);
                int newSlots = next.slots();
                String newSkin = next.sharedSkinId();
                long now = System.currentTimeMillis();
                db.runAsync(conn -> updateMetaSync(conn, player.getUniqueId(), newSlots, newSkin, uh.getUnlockedSkins(), now)).thenRun(() ->
                    Bukkit.getScheduler().runTask(plugin, () -> {
                        if (!player.isOnline()) return;
                        syncHeldBackpackVisual(player, newSlots, newSkin);
                        player.playSound(player.getLocation(), Sound.ENTITY_PLAYER_LEVELUP, 0.9f, 1.25f);
                        player.sendMessage(Component.text("✦ Đã nâng Ba Lô lên Bậc " + next.roman() + " (" + newSlots + " Ô) — " + next.displayName() + "!", NamedTextColor.GREEN, TextDecoration.BOLD));
                        openUpgradeGui(player);
                    })
                );
                return;
            }
            // 11 Tier VI Special-Item Variants (slots 9..19)
            if (rawSlot >= 9 && rawSlot < 9 + TIER6_VARIANTS.size()) {
                Tier6Variant variant = TIER6_VARIANTS.get(rawSlot - 9);
                int curSlots = uh.getCurrentSlots();
                if (curSlots < 90) {
                    player.sendActionBar(Component.text("✦ Hãy nâng Ba Lô lên Bậc V (90 Ô • Netherite) trước khi lên Bậc VI!", NamedTextColor.RED));
                    player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 0.8f, 1.0f);
                    return;
                }
                Set<String> unlocked = new LinkedHashSet<>(uh.getUnlockedSkins());
                boolean alreadyTier6 = curSlots >= 180;
                if (alreadyTier6 && unlocked.contains(variant.skinId())) {
                    // Free switch to an already-unlocked Tier VI skin
                    uh.submitted = true;
                    long now = System.currentTimeMillis();
                    db.runAsync(conn -> updateMetaSync(conn, player.getUniqueId(), 180, variant.skinId(), unlocked, now)).thenRun(() ->
                        Bukkit.getScheduler().runTask(plugin, () -> {
                            if (!player.isOnline()) return;
                            syncHeldBackpackVisual(player, 180, variant.skinId());
                            player.playSound(player.getLocation(), Sound.ITEM_ARMOR_EQUIP_LEATHER, 0.9f, 1.35f);
                            player.sendActionBar(Component.text("✦ Đã chuyển giao diện Ba Lô Bậc VI sang " + variant.displayName() + "!", NamedTextColor.GOLD));
                            openUpgradeGui(player);
                        })
                    );
                    return;
                }

                Map<Material, Integer> cost = alreadyTier6
                    ? Map.of(variant.catalyst(), 1)
                    : Map.of(Material.NETHER_STAR, TIER6_STAR_COST, variant.catalyst(), 1);
                if (!hasMaterials(player, cost)) {
                    String need = alreadyTier6
                        ? "1x " + variant.catalystViName()
                        : "3 Sao Nether + 1x " + variant.catalystViName();
                    player.sendMessage(Component.text("✖ Bạn cần " + need + " để mở khóa " + variant.displayName() + "!", NamedTextColor.RED));
                    player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 0.8f, 1.0f);
                    return;
                }

                uh.submitted = true;
                consumeMaterials(player, cost);
                unlocked.add(variant.skinId());
                long now = System.currentTimeMillis();
                db.runAsync(conn -> updateMetaSync(conn, player.getUniqueId(), 180, variant.skinId(), unlocked, now)).thenRun(() ->
                    Bukkit.getScheduler().runTask(plugin, () -> {
                        if (!player.isOnline()) return;
                        syncHeldBackpackVisual(player, 180, variant.skinId());
                        player.playSound(player.getLocation(), Sound.UI_TOAST_CHALLENGE_COMPLETE, 0.9f, 1.1f);
                        player.sendMessage(Component.text(
                            alreadyTier6
                                ? "✦ Đã mở khóa & đổi giao diện Bậc VI: " + variant.displayName() + "!"
                                : "✦ ĐÃ NÂNG BA LÔ LÊN BẬC VI HUYỀN THOẠI (180 Ô • 4 TRANG) — " + variant.displayName() + "!",
                            NamedTextColor.GOLD,
                            TextDecoration.BOLD
                        ));
                        openUpgradeGui(player);
                    })
                );
            }
            return;
        }

        // 3. Storage GUI: Multi-page navigation bar + anti-backpack nesting (SHULKER BOXES ARE ALLOWED!)
        if (!(topHolder instanceof StorageHolder sh)) {
            return;
        }
        int rawSlot = event.getRawSlot();
        if (sh.isMultiPage() && rawSlot >= PAGE_STORAGE_SLOTS && rawSlot < 54) {
            event.setCancelled(true);
            if (!(event.getWhoClicked() instanceof Player player)) return;
            if (rawSlot == 45 && sh.getPageIndex() > 0) {
                sh.commitCurrentPageToFullArray();
                sh.setSwitchingPage(true);
                openStoragePage(player, sh.getCapacitySlots(), sh.getSkinId(), sh.getPageIndex() - 1, sh.getFullContents());
                player.playSound(player.getLocation(), Sound.ITEM_BOOK_PAGE_TURN, 0.9f, 1.0f);
            } else if (rawSlot == 53 && sh.getPageIndex() + 1 < sh.getTotalPages()) {
                sh.commitCurrentPageToFullArray();
                sh.setSwitchingPage(true);
                openStoragePage(player, sh.getCapacitySlots(), sh.getSkinId(), sh.getPageIndex() + 1, sh.getFullContents());
                player.playSound(player.getLocation(), Sound.ITEM_BOOK_PAGE_TURN, 0.9f, 1.0f);
            } else if (rawSlot == 49) {
                player.closeInventory();
                openUpgradeGui(player);
            }
            return;
        }

        ItemStack hotbarItem = null;
        if (event.getHotbarButton() >= 0 && event.getWhoClicked() instanceof Player p) {
            hotbarItem = p.getInventory().getItem(event.getHotbarButton());
        }
        ItemStack offhandSwap = null;
        if (event.getClick() == ClickType.SWAP_OFFHAND && event.getWhoClicked() instanceof Player p) {
            offhandSwap = p.getInventory().getItemInOffHand();
        }
        if (isForbiddenInsideBackpack(event.getCurrentItem())
            || isForbiddenInsideBackpack(event.getCursor())
            || isForbiddenInsideBackpack(hotbarItem)
            || isForbiddenInsideBackpack(offhandSwap)) {
            event.setCancelled(true);
            if (event.getWhoClicked() instanceof Player p) {
                p.sendActionBar(Component.text("✦ Không thể đặt Ba Lô lồng vào trong Ba Lô (Hộp Shulker thì được phép)!", NamedTextColor.RED));
            }
        }
    }

    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onInventoryDrag(InventoryDragEvent event) {
        if (!(event.getView().getTopInventory().getHolder() instanceof StorageHolder)) {
            return;
        }
        if (isForbiddenInsideBackpack(event.getOldCursor())) {
            int topSize = event.getView().getTopInventory().getSize();
            for (int rawSlot : event.getRawSlots()) {
                if (rawSlot < topSize) {
                    event.setCancelled(true);
                    if (event.getWhoClicked() instanceof Player p) {
                        p.sendActionBar(Component.text("✦ Không thể kéo Ba Lô vào trong Ba Lô!", NamedTextColor.RED));
                    }
                    return;
                }
            }
        }
    }

    @EventHandler(priority = EventPriority.MONITOR)
    public void onInventoryClose(InventoryCloseEvent event) {
        if (!(event.getInventory().getHolder() instanceof StorageHolder holder)) {
            return;
        }
        if (holder.isSwitchingPage()) {
            // Instant page flip in progress — keep lock & contents in memory
            return;
        }
        holder.commitCurrentPageToFullArray();
        openStoragePlayers.remove(holder.getOwnerUuid());
        byte[] blob = serializeItems(holder.getFullContents(), holder.getCapacitySlots());
        long now = System.currentTimeMillis();
        db.runAsync(conn -> saveBlobSync(conn, holder.getOwnerUuid(), blob, holder.getCapacitySlots(), holder.getSkinId(), now));
    }

    public void saveAllOpenSync() {
        long now = System.currentTimeMillis();
        for (Player player : Bukkit.getOnlinePlayers()) {
            InventoryHolder topHolder = player.getOpenInventory().getTopInventory().getHolder();
            if (topHolder instanceof StorageHolder holder) {
                holder.commitCurrentPageToFullArray();
                holder.setSwitchingPage(true); // suppress duplicate async save from closeInventory
                openStoragePlayers.remove(holder.getOwnerUuid());
                byte[] blob = serializeItems(holder.getFullContents(), holder.getCapacitySlots());
                db.runSync(conn -> saveBlobSync(conn, holder.getOwnerUuid(), blob, holder.getCapacitySlots(), holder.getSkinId(), now));
                player.closeInventory();
            }
        }
    }

    // =========================================================================
    // 5. PURE LOGIC HELPERS (Fully Unit-Tested in BackpackManagerTest)
    // =========================================================================
    public static boolean isBackpack(ItemStack item) {
        if (item == null || item.getType().isAir()) {
            return false;
        }
        String raw = item.hasItemMeta() ? item.getItemMeta().getAsComponentString() : "";
        return raw.contains("trip_monogatari:is_backpack");
    }

    /**
     * Shulker Boxes ARE ALLOWED inside the backpack so it provides real value over Shulker Boxes!
     * Only nesting another Trip Monogatari Backpack inside a Backpack is forbidden.
     */
    public static boolean isForbiddenInsideBackpack(ItemStack item) {
        return isBackpack(item);
    }

    public static int normalizeSlots(int rawSlots) {
        if (rawSlots >= 180) return 180;
        if (rawSlots >= 90) return 90;
        if (rawSlots >= 45) return 45;
        if (rawSlots >= 27) return 27;
        if (rawSlots >= 18) return 18;
        return 9;
    }

    public static int pagesForSlots(int rawSlots) {
        int norm = normalizeSlots(rawSlots);
        return norm <= PAGE_STORAGE_SLOTS ? 1 : (norm / PAGE_STORAGE_SLOTS);
    }

    public static UpgradeTier nextTierFor(int currentSlots) {
        int norm = normalizeSlots(currentSlots);
        for (UpgradeTier t : TIERS) {
            if (t.slots() > norm) {
                return t;
            }
        }
        return null;
    }

    public static String romanForSlots(int slots) {
        int norm = normalizeSlots(slots);
        for (UpgradeTier t : TIERS) {
            if (t.slots() == norm) return t.roman();
        }
        return "I";
    }

    public static String sharedSkinForSlots(int slots) {
        int norm = normalizeSlots(slots);
        for (UpgradeTier t : TIERS) {
            if (t.slots() == norm) return t.sharedSkinId();
        }
        return DEFAULT_SKIN;
    }

    public static Tier6Variant variantBySkin(String skinId) {
        if (skinId == null) return null;
        for (Tier6Variant v : TIER6_VARIANTS) {
            if (v.skinId().equals(skinId)) return v;
        }
        return null;
    }

    public static Tier6Variant variantByCatalyst(Material catalyst) {
        if (catalyst == null) return null;
        for (Tier6Variant v : TIER6_VARIANTS) {
            if (v.catalyst() == catalyst) return v;
        }
        return null;
    }

    public static String resolveActiveSkin(int capacitySlots, String storedSkinId) {
        int norm = normalizeSlots(capacitySlots);
        if (norm < 180) {
            return sharedSkinForSlots(norm);
        }
        return variantBySkin(storedSkinId) != null ? storedSkinId : TIER6_VARIANTS.get(0).skinId();
    }

    /**
     * Match 3x3 Crafting Table surround upgrade patterns:
     * - Tier I -> II:   8x IRON_INGOT surrounding center backpack
     * - Tier II -> III: 8x GOLD_INGOT surrounding center backpack
     * - Tier III -> IV: 8x DIAMOND surrounding center backpack
     * - Tier IV -> V:   8x NETHERITE_INGOT surrounding center backpack
     * - Tier V -> VI:   exactly 3x NETHER_STAR + 1x Tier VI catalyst (other 4 outer slots AIR)
     */
    public static CraftUpgradeMatch matchCraftingUpgrade(int currentSlots, Material[] outer8) {
        if (outer8 == null || outer8.length != 8) {
            return null;
        }
        int norm = normalizeSlots(currentSlots);
        UpgradeTier next = nextTierFor(norm);
        if (next == null) {
            return null;
        }

        if (next.tier() <= 5) {
            Material req = next.surroundMaterial();
            for (Material m : outer8) {
                if (m != req) return null;
            }
            return new CraftUpgradeMatch(next.tier(), next.slots(), next.sharedSkinId(), next.displayName(), req, null);
        }

        // Tier V -> Tier VI: 3 Nether Stars + 1 distinct Tier VI catalyst, remaining 4 outer slots empty
        int stars = 0;
        Tier6Variant matchedVariant = null;
        for (Material m : outer8) {
            if (m == null || m == Material.AIR) continue;
            if (m == Material.NETHER_STAR) {
                stars++;
            } else {
                Tier6Variant v = variantByCatalyst(m);
                if (v == null || matchedVariant != null) {
                    return null;
                }
                matchedVariant = v;
            }
        }
        if (stars == TIER6_STAR_COST && matchedVariant != null) {
            return new CraftUpgradeMatch(6, 180, matchedVariant.skinId(), matchedVariant.displayName(), Material.NETHER_STAR, matchedVariant.catalyst());
        }
        return null;
    }

    public static int parseBackpackSlots(String rawCustomData) {
        if (rawCustomData == null || rawCustomData.isEmpty()) {
            return 9;
        }
        Matcher m = SLOTS_PATTERN.matcher(rawCustomData);
        if (!m.find()) {
            return 9;
        }
        try {
            return normalizeSlots(Integer.parseInt(m.group(1)));
        } catch (NumberFormatException e) {
            return 9;
        }
    }

    // =========================================================================
    // 6. ITEM VISUAL SYNC & MATERIAL HELPERS
    // =========================================================================
    private static ItemStack findHeldOrAnyBackpack(Player player) {
        ItemStack main = player.getInventory().getItemInMainHand();
        if (isBackpack(main)) return main;
        for (ItemStack it : player.getInventory().getContents()) {
            if (isBackpack(it)) return it;
        }
        return null;
    }

    private int readItemSlots(ItemStack item) {
        if (item == null || item.getType().isAir()) return 9;
        if (item.hasItemMeta()) {
            Integer pdcSlots = item.getItemMeta().getPersistentDataContainer().get(slotsPdcKey, PersistentDataType.INTEGER);
            if (pdcSlots != null) {
                return normalizeSlots(pdcSlots);
            }
        }
        return parseBackpackSlots(item.hasItemMeta() ? item.getItemMeta().getAsComponentString() : "");
    }

    private void syncHeldBackpackVisual(Player player, int slots, String skinId) {
        ItemStack target = findHeldOrAnyBackpack(player);
        if (target == null) return;
        Tier6Variant v = variantBySkin(skinId);
        String name = v != null ? v.displayName() : displayNameForTierSlots(slots);
        applyBackpackItemVisual(target, slots, skinId, name);
    }

    private static String displayNameForTierSlots(int slots) {
        int norm = normalizeSlots(slots);
        for (UpgradeTier t : TIERS) {
            if (t.slots() == norm) return t.displayName();
        }
        return "Ba Lô Lữ Hành";
    }

    private void applyBackpackItemVisual(ItemStack target, int slots, String skinId, String displayName) {
        int normSlots = normalizeSlots(slots);
        String activeSkin = resolveActiveSkin(normSlots, skinId);
        target.setData(DataComponentTypes.ITEM_MODEL, Key.key("trip_monogatari", "backpack/" + activeSkin));
        ItemMeta meta = target.getItemMeta();
        if (meta != null) {
            meta.getPersistentDataContainer().set(slotsPdcKey, PersistentDataType.INTEGER, normSlots);
            int pages = pagesForSlots(normSlots);
            String capLabel = pages > 1 ? (normSlots + " Ô • " + pages + " Trang") : (normSlots + " Ô");
            NamedTextColor col = normSlots >= 180 ? NamedTextColor.LIGHT_PURPLE : (normSlots >= 90 ? NamedTextColor.GOLD : NamedTextColor.GREEN);
            meta.itemName(Component.text(displayName + " • " + romanForSlots(normSlots), col, TextDecoration.BOLD));
            meta.lore(List.of(
                Component.text(capLabel + " • Chứa được hộp Shulker", NamedTextColor.GOLD).decoration(TextDecoration.ITALIC, false),
                Component.text("Chuột phải để mở kho.", NamedTextColor.GREEN).decoration(TextDecoration.ITALIC, false),
                Component.text(normSlots >= 180 ? "Shift + chuột phải để đổi mẫu." : "Shift + chuột phải để nâng cấp.", NamedTextColor.AQUA).decoration(TextDecoration.ITALIC, false)
            ));
            target.setItemMeta(meta);
        }
    }

    private static ItemStack makeUiItem(Material mat, Component name, List<Component> lore) {
        ItemStack it = new ItemStack(mat);
        ItemMeta m = it.getItemMeta();
        m.itemName(name);
        if (!lore.isEmpty()) m.lore(lore);
        it.setItemMeta(m);
        return it;
    }

    private static String viMaterialName(Material mat) {
        return switch (mat) {
            case IRON_INGOT -> "Thỏi Sắt";
            case GOLD_INGOT -> "Thỏi Vàng";
            case DIAMOND -> "Kim Cương";
            case NETHERITE_INGOT -> "Thỏi Netherite";
            case NETHER_STAR -> "Sao Nether";
            default -> mat.name();
        };
    }

    private static boolean hasMaterials(Player player, Map<Material, Integer> cost) {
        for (Map.Entry<Material, Integer> e : cost.entrySet()) {
            if (!player.getInventory().containsAtLeast(new ItemStack(e.getKey()), e.getValue())) {
                return false;
            }
        }
        return true;
    }

    private static void consumeMaterials(Player player, Map<Material, Integer> cost) {
        for (Map.Entry<Material, Integer> e : cost.entrySet()) {
            int remaining = e.getValue();
            ItemStack[] contents = player.getInventory().getContents();
            for (int i = 0; i < contents.length && remaining > 0; i++) {
                ItemStack stack = contents[i];
                if (stack != null && stack.getType() == e.getKey()) {
                    int take = Math.min(remaining, stack.getAmount());
                    stack.setAmount(stack.getAmount() - take);
                    if (stack.getAmount() <= 0) {
                        contents[i] = null;
                    }
                    remaining -= take;
                }
            }
            player.getInventory().setContents(contents);
        }
    }

    // =========================================================================
    // 7. SQLITE SERIALIZATION & PERSISTENCE (Supports up to 180 slots)
    // =========================================================================
    private static byte[] serializeItems(ItemStack[] items, int maxSlots) {
        ByteArrayOutputStream baos = new ByteArrayOutputStream();
        try (DataOutputStream out = new DataOutputStream(baos)) {
            int count = Math.min(items.length, maxSlots);
            out.writeInt(count);
            for (int i = 0; i < count; i++) {
                ItemStack it = items[i];
                if (it == null || it.getType().isAir() || isForbiddenInsideBackpack(it)) {
                    out.writeInt(0);
                } else {
                    byte[] raw = it.serializeAsBytes();
                    out.writeInt(raw.length);
                    out.write(raw);
                }
            }
        } catch (IOException ignored) {
        }
        return baos.toByteArray();
    }

    private static ItemStack[] deserializeItems(byte[] blob, int maxSlots) {
        ItemStack[] result = new ItemStack[maxSlots];
        try (DataInputStream in = new DataInputStream(new ByteArrayInputStream(blob))) {
            int count = Math.min(in.readInt(), maxSlots);
            for (int i = 0; i < count; i++) {
                int len = in.readInt();
                if (len <= 0) continue;
                byte[] raw = in.readNBytes(len);
                if (raw.length == len) {
                    result[i] = ItemStack.deserializeBytes(raw);
                }
            }
        } catch (IOException | IllegalArgumentException ignored) {
        }
        return result;
    }

    private static Set<String> parseUnlockedSkins(String csv) {
        Set<String> set = new LinkedHashSet<>();
        if (csv != null && !csv.isBlank()) {
            Arrays.stream(csv.split(",")).map(String::trim).filter(s -> !s.isEmpty()).forEach(set::add);
        }
        return set;
    }

    private static String joinUnlockedSkins(Set<String> set) {
        return set == null ? "" : String.join(",", set);
    }

    private static BackpackRecord loadRecordSync(Connection conn, UUID playerUuid) {
        try (PreparedStatement ps = conn.prepareStatement(
            "SELECT items_blob, capacity_slots, skin_id, unlocked_skins FROM handheld_backpacks WHERE player_uuid = ? AND backpack_key = ?"
        )) {
            ps.setString(1, playerUuid.toString());
            ps.setString(2, MAIN_PACK_KEY);
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    byte[] blob = rs.getBytes(1);
                    int cap = normalizeSlots(rs.getInt(2));
                    String skin = rs.getString(3);
                    Set<String> unlocked = parseUnlockedSkins(rs.getString(4));
                    return new BackpackRecord(blob != null ? blob : new byte[0], cap, resolveActiveSkin(cap, skin), unlocked);
                }
            }
        } catch (Exception ignored) {
        }
        return new BackpackRecord(new byte[0], 9, DEFAULT_SKIN, new LinkedHashSet<>());
    }

    private static void saveBlobSync(Connection conn, UUID playerUuid, byte[] blob, int capacitySlots, String skinId, long nowMs) {
        try (PreparedStatement ps = conn.prepareStatement(
            "INSERT INTO handheld_backpacks(player_uuid, backpack_key, items_blob, capacity_slots, skin_id, unlocked_skins, updated_at) VALUES(?, ?, ?, ?, ?, '', ?) " +
            "ON CONFLICT(player_uuid, backpack_key) DO UPDATE SET items_blob=excluded.items_blob, capacity_slots=MAX(capacity_slots, excluded.capacity_slots), skin_id=excluded.skin_id, updated_at=excluded.updated_at"
        )) {
            ps.setString(1, playerUuid.toString());
            ps.setString(2, MAIN_PACK_KEY);
            ps.setBytes(3, blob);
            ps.setInt(4, normalizeSlots(capacitySlots));
            ps.setString(5, resolveActiveSkin(capacitySlots, skinId));
            ps.setLong(6, nowMs);
            ps.executeUpdate();
        } catch (Exception ignored) {
        }
    }

    private static void updateMetaSync(Connection conn, UUID playerUuid, int capacitySlots, String skinId, Set<String> unlocked, long nowMs) {
        try (PreparedStatement ps = conn.prepareStatement(
            "INSERT INTO handheld_backpacks(player_uuid, backpack_key, items_blob, capacity_slots, skin_id, unlocked_skins, updated_at) VALUES(?, ?, ?, ?, ?, ?, ?) " +
            "ON CONFLICT(player_uuid, backpack_key) DO UPDATE SET capacity_slots=MAX(capacity_slots, excluded.capacity_slots), skin_id=excluded.skin_id, unlocked_skins=excluded.unlocked_skins, updated_at=excluded.updated_at"
        )) {
            ps.setString(1, playerUuid.toString());
            ps.setString(2, MAIN_PACK_KEY);
            ps.setBytes(3, new byte[0]);
            ps.setInt(4, normalizeSlots(capacitySlots));
            ps.setString(5, resolveActiveSkin(capacitySlots, skinId));
            ps.setString(6, joinUnlockedSkins(unlocked));
            ps.setLong(7, nowMs);
            ps.executeUpdate();
        } catch (Exception ignored) {
        }
    }
}
