package com.tripmonogatari.testsuite.ui;

import com.tripmonogatari.testsuite.TripMonogatariTestSuitePlugin;
import com.tripmonogatari.testsuite.model.ScenarioDefinition;
import com.tripmonogatari.testsuite.model.TestEnums.SafetyMode;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog.BossEntry;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog.BossTier;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog.SpawnMode;
import com.tripmonogatari.testsuite.session.TestSession;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.Material;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.inventory.ClickType;
import org.bukkit.event.inventory.InventoryClickEvent;
import org.bukkit.event.inventory.InventoryDragEvent;
import org.bukkit.inventory.Inventory;
import org.bukkit.inventory.InventoryHolder;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Map;
import java.util.Optional;

/**
 * Anti-theft Inventory GUI for TripMonogatariTestSuite:
 * Dashboard, 20-Boss Sanctuary & Structure Browser (Left=TP to real structure, Right=Direct Spawn, Shift/Drop=VFX),
 * and Automated Scenario Browser.
 */
public final class TestGuiManager implements Listener {

    public enum PageType { DASHBOARD, BOSSES, SCENARIOS }

    public static final class SuiteGuiHolder implements InventoryHolder {
        private final PageType pageType;
        private final List<String> slotPayloads;
        private Inventory inventory;

        public SuiteGuiHolder(PageType pageType, List<String> slotPayloads) {
            this.pageType = pageType;
            this.slotPayloads = slotPayloads;
        }

        public PageType getPageType() { return pageType; }
        public String payloadAt(int slot) {
            return (slot >= 0 && slot < slotPayloads.size()) ? slotPayloads.get(slot) : null;
        }
        void setInventory(Inventory inv) { this.inventory = inv; }
        @Override
        public Inventory getInventory() { return inventory; }
    }

    private final TripMonogatariTestSuitePlugin plugin;

    public TestGuiManager(TripMonogatariTestSuitePlugin plugin) {
        this.plugin = plugin;
    }

    public void openDashboard(Player player) {
        Optional<TestSession> active = plugin.getSessionManager().getActiveSession();
        int catalogCount = BossLocationCatalog.all().size();

        List<String> payloads = new ArrayList<>(Collections.nCopies(27, null));
        SuiteGuiHolder holder = new SuiteGuiHolder(PageType.DASHBOARD, payloads);
        Inventory inv = Bukkit.createInventory(holder, 27, Component.text("✦ TripMonogatari TestSuite — Dashboard", NamedTextColor.DARK_PURPLE, TextDecoration.BOLD));
        holder.setInventory(inv);

        // Slot 4: Session Status
        if (active.isPresent()) {
            TestSession s = active.get();
            inv.setItem(4, icon(Material.EMERALD_BLOCK, "Session Đang Chạy: " + s.getSessionId(), NamedTextColor.GREEN, List.of(
                loreLine("Mode: " + s.getSafetyMode().name(), NamedTextColor.AQUA),
                loreLine("Events: " + s.snapshotEvents().size() + " | Assertions: " + s.snapshotAssertions().size() + " | Errors: " + s.snapshotErrors().size(), NamedTextColor.GRAY),
                loreLine("Entities owned: " + s.snapshotOwnedEntities().size(), NamedTextColor.GRAY),
                loreLine("✦ Bấm để in chi tiết /tmtest status", NamedTextColor.YELLOW)
            )));
            payloads.set(4, "cmd:tmtest status");
        } else {
            inv.setItem(4, icon(Material.REDSTONE_BLOCK, "Chưa Có Test Session", NamedTextColor.RED, List.of(
                loreLine("Bạn vẫn có thể dùng Boss Menu để TP / VFX / Spawn ngay.", NamedTextColor.GRAY),
                loreLine("(Spawn tự động mở Session CONTROLLED khi cần)", NamedTextColor.YELLOW)
            )));
        }

        // Row 2: Quick QA actions & browsers
        inv.setItem(10, icon(Material.LIME_CONCRETE, "Tạo Session: SAFE", NamedTextColor.GREEN, List.of(
            loreLine("Chỉ quan sát, không tạo thực thể tạm.", NamedTextColor.GRAY)
        )));
        payloads.set(10, "cmd:tmtest session create SAFE");

        inv.setItem(11, icon(Material.GOLD_BLOCK, "Tạo Session: CONTROLLED", NamedTextColor.GOLD, List.of(
            loreLine("Cho phép tạo Boss/Mob tạm có ownership registry.", NamedTextColor.GRAY)
        )));
        payloads.set(11, "cmd:tmtest session create CONTROLLED");

        inv.setItem(12, icon(Material.NETHERITE_CHESTPLATE, "Nhận Test Kit Boss", NamedTextColor.AQUA, List.of(
            loreLine("Giáp + Kiếm Netherite, Cung, Táo Vàng, Sữa", NamedTextColor.GRAY),
            loreLine("+ Vũ khí Custom & đủ 6 Vật Triệu Hồi Đền Tế!", NamedTextColor.GREEN)
        )));
        payloads.set(12, "cmd:tmtest kit");

        inv.setItem(14, icon(Material.WITHER_SKELETON_SKULL, "20 Boss Testing (Đền Tế & Công Trình)", NamedTextColor.RED, List.of(
            loreLine("Đủ " + catalogCount + " Boss (6 Đền Triệu Hồi · 14 Thủ Hộ Công Trình)", NamedTextColor.YELLOW),
            loreLine("Chuột Trái: Dịch tới nơi triệu hồi thật", NamedTextColor.GREEN),
            loreLine("Chuột Phải: Triệu hồi trực tiếp tại đây", NamedTextColor.GOLD),
            loreLine("Shift+Click: Xem hiệu ứng hạt VFX", NamedTextColor.LIGHT_PURPLE)
        )));
        payloads.set(14, "nav:bosses");

        inv.setItem(15, icon(Material.COMMAND_BLOCK, "Scenario Browser (" + plugin.getScenarios().size() + " Scenarios)", NamedTextColor.AQUA, List.of(
            loreLine("Chạy kiểm thử tự động & xuất AI Logs", NamedTextColor.GRAY)
        )));
        payloads.set(15, "nav:scenarios");

        inv.setItem(16, icon(Material.CLOCK, "Diagnostics (TPS / MSPT / RAM)", NamedTextColor.YELLOW, List.of(
            loreLine("Thu thập số liệu thời gian thực", NamedTextColor.GRAY)
        )));
        payloads.set(16, "cmd:tmtest diagnostics");

        // Row 3: Cleanup, Export, Close, Book, Help
        inv.setItem(18, icon(Material.OAK_SIGN, "Xem Menu Lệnh /tmtest help", NamedTextColor.YELLOW, List.of(
            loreLine("In danh sách lệnh nhanh có nút bấm trong chat", NamedTextColor.GRAY)
        )));
        payloads.set(18, "cmd:tmtest help");

        inv.setItem(20, icon(Material.BRUSH, "Dọn Dẹp Boss & Session (/tmtest clean)", NamedTextColor.GOLD, List.of(
            loreLine("Xóa Boss test / thực thể thuộc phiên hiện tại", NamedTextColor.GRAY)
        )));
        payloads.set(20, "cmd:tmtest clean");

        inv.setItem(22, icon(Material.WRITABLE_BOOK, "Xuất AI Report Bundle", NamedTextColor.LIGHT_PURPLE, List.of(
            loreLine("Ghi local manifest, jsonl, summary, ai-analysis-input", NamedTextColor.GRAY)
        )));
        payloads.set(22, "cmd:tmtest report export");

        inv.setItem(24, icon(Material.BARRIER, "Đóng Session & Export", NamedTextColor.RED, List.of(
            loreLine("Cleanup + đóng session + xuất bộ file đầy đủ", NamedTextColor.GRAY)
        )));
        payloads.set(24, "cmd:tmtest session close");

        inv.setItem(26, icon(Material.BOOK, "Mở Written Book", NamedTextColor.AQUA, List.of(
            loreLine("Chuyển sang giao diện Sách nhanh", NamedTextColor.GRAY)
        )));
        payloads.set(26, "cmd:tmtest book");

        player.openInventory(inv);
    }

    public void openBossBrowser(Player player) {
        List<BossEntry> altars = BossLocationCatalog.sanctuaryAltars();
        List<BossEntry> guardians = BossLocationCatalog.structureGuardians();

        List<String> payloads = new ArrayList<>(Collections.nCopies(54, null));
        SuiteGuiHolder holder = new SuiteGuiHolder(PageType.BOSSES, payloads);
        Inventory inv = Bukkit.createInventory(holder, 54, Component.text("⚔ 20 Boss Testing (Trái: TP | Phải: Spawn | Shift: VFX)", NamedTextColor.DARK_RED, TextDecoration.BOLD));
        holder.setInventory(inv);

        // Row 1 (slots 0..5): 6 Sanctuary Altar Bosses
        int slot = 0;
        for (BossEntry boss : altars) {
            inv.setItem(slot, buildBossIcon(boss));
            payloads.set(slot, "boss:" + boss.bossId());
            slot++;
        }
        // Slot 8: Legend info item
        inv.setItem(8, icon(Material.PAPER, "Hướng Dẫn Thao Tác", NamedTextColor.YELLOW, List.of(
            loreLine("Hàng 1: 6 Boss Đền Triệu Hồi (tự phát Vật + Bản Đồ)", NamedTextColor.GOLD),
            loreLine("Hàng 2–3: 14 Boss Thủ Hộ Công Trình", NamedTextColor.AQUA),
            loreLine("Chuột Trái: Dịch tới nơi triệu hồi thật", NamedTextColor.GREEN),
            loreLine("Chuột Phải: Triệu hồi trực tiếp tại đây", NamedTextColor.GOLD),
            loreLine("Shift+Click / Q: Test hiệu ứng hạt VFX", NamedTextColor.LIGHT_PURPLE)
        )));

        // Rows 2–3 (slots 9..22): 14 Structure Guardian Bosses
        slot = 9;
        for (BossEntry boss : guardians) {
            if (slot >= 45) break;
            inv.setItem(slot, buildBossIcon(boss));
            payloads.set(slot, "boss:" + boss.bossId());
            slot++;
        }

        // Row 6: Utility bar
        inv.setItem(45, icon(Material.ARROW, "◀ Quay Lại Dashboard", NamedTextColor.YELLOW, List.of(
            loreLine("Về màn hình chính", NamedTextColor.GRAY)
        )));
        payloads.set(45, "nav:dashboard");

        inv.setItem(47, icon(Material.NETHERITE_CHESTPLATE, "Nhận Test Kit Boss", NamedTextColor.AQUA, List.of(
            loreLine("Giáp + Vũ khí + 6 Vật Triệu Hồi", NamedTextColor.GRAY)
        )));
        payloads.set(47, "cmd:tmtest kit");

        inv.setItem(48, icon(Material.SPYGLASS, "Inspect Active Boss", NamedTextColor.AQUA, List.of(
            loreLine("Đọc HP, MaxHP, Tags, Phase", NamedTextColor.GRAY)
        )));
        payloads.set(48, "cmd:tmtest boss inspect");

        inv.setItem(49, icon(Material.IRON_SWORD, "Combat Gate Test (65/45/35%)", NamedTextColor.RED, List.of(
            loreLine("Gây sát thương thật kiểm tra kẹp Phase Gate", NamedTextColor.GRAY)
        )));
        payloads.set(49, "cmd:tmtest boss combatgate");

        inv.setItem(50, icon(Material.REDSTONE, "Direct HP Test (65%)", NamedTextColor.LIGHT_PURPLE, List.of(
            loreLine("Đặt HP trực tiếp về 65% để quan sát trạng thái", NamedTextColor.GRAY)
        )));
        payloads.set(50, "cmd:tmtest boss directhp 65");

        inv.setItem(52, icon(Material.APPLE, "Chuyển Sang Survival", NamedTextColor.GREEN, List.of(
            loreLine("Để Boss nhắm mục tiêu & tung chiêu vào bạn", NamedTextColor.GRAY)
        )));
        payloads.set(52, "cmd:tmtest survival");

        inv.setItem(53, icon(Material.BRUSH, "Cleanup Bosses (/tmtest clean)", NamedTextColor.GOLD, List.of(
            loreLine("Dọn Boss test & thực thể session", NamedTextColor.GRAY)
        )));
        payloads.set(53, "cmd:tmtest clean");

        player.openInventory(inv);
    }

    public void openScenarioBrowser(Player player) {
        Map<String, ScenarioDefinition> map = plugin.getScenarios();
        List<String> payloads = new ArrayList<>(Collections.nCopies(36, null));
        SuiteGuiHolder holder = new SuiteGuiHolder(PageType.SCENARIOS, payloads);
        Inventory inv = Bukkit.createInventory(holder, 36, Component.text("▶ Scenario Browser (" + map.size() + ")", NamedTextColor.DARK_GREEN, TextDecoration.BOLD));
        holder.setInventory(inv);

        int slot = 0;
        for (ScenarioDefinition sc : map.values()) {
            if (slot >= 27) break;
            Material mat = sc.safetyMode() == SafetyMode.SAFE ? Material.LIME_DYE : Material.ORANGE_DYE;
            inv.setItem(slot, icon(mat, sc.id(), NamedTextColor.GREEN, List.of(
                loreLine(sc.name(), NamedTextColor.WHITE),
                loreLine("Safety Mode: " + sc.safetyMode().name() + " | Timeout: " + sc.timeoutSeconds() + "s", NamedTextColor.GRAY),
                loreLine("Steps: " + sc.steps().size() + " | Plugins: " + String.join(", ", sc.requiredPlugins()), NamedTextColor.GRAY),
                loreLine("✦ Bấm để chạy Scenario tự động", NamedTextColor.YELLOW)
            )));
            payloads.set(slot, "cmd:tmtest scenario run " + sc.id());
            slot++;
        }

        inv.setItem(27, icon(Material.ARROW, "◀ Quay Lại Dashboard", NamedTextColor.YELLOW, List.of(
            loreLine("Về màn hình chính", NamedTextColor.GRAY)
        )));
        payloads.set(27, "nav:dashboard");

        inv.setItem(31, icon(Material.PAPER, "Scenario Status", NamedTextColor.AQUA, List.of(
            loreLine("Xem bước hiện tại", NamedTextColor.GRAY)
        )));
        payloads.set(31, "cmd:tmtest scenario status");

        inv.setItem(35, icon(Material.BARRIER, "Cancel Scenario", NamedTextColor.RED, List.of(
            loreLine("Hủy scenario đang chạy & cleanup", NamedTextColor.GRAY)
        )));
        payloads.set(35, "cmd:tmtest scenario cancel");

        player.openInventory(inv);
    }

    @EventHandler(priority = EventPriority.HIGH)
    public void onInventoryClick(InventoryClickEvent event) {
        if (!(event.getView().getTopInventory().getHolder() instanceof SuiteGuiHolder holder)) {
            return;
        }
        event.setCancelled(true);
        if (!(event.getWhoClicked() instanceof Player player)) return;
        int raw = event.getRawSlot();
        if (raw < 0 || raw >= event.getView().getTopInventory().getSize()) return;
        String payload = holder.payloadAt(raw);
        if (payload == null) return;
        if (!player.hasPermission("tmtest.use")) return;

        if ("nav:dashboard".equals(payload)) {
            Bukkit.getScheduler().runTask(plugin, () -> { if (player.isOnline()) openDashboard(player); });
        } else if ("nav:bosses".equals(payload)) {
            Bukkit.getScheduler().runTask(plugin, () -> { if (player.isOnline()) openBossBrowser(player); });
        } else if ("nav:scenarios".equals(payload)) {
            Bukkit.getScheduler().runTask(plugin, () -> { if (player.isOnline()) openScenarioBrowser(player); });
        } else if (payload.startsWith("boss:")) {
            String bossId = payload.substring(5);
            ClickType click = event.getClick();
            String cmd;
            if (event.isShiftClick() || click == ClickType.DROP || click == ClickType.CONTROL_DROP) {
                cmd = "tmtest vfx " + bossId;
            } else if (event.isRightClick()) {
                cmd = "tmtest spawn " + bossId;
            } else {
                cmd = "tmtest tp " + bossId;
            }
            Bukkit.getScheduler().runTask(plugin, () -> {
                if (!player.isOnline()) return;
                player.closeInventory();
                player.performCommand(cmd);
            });
        } else if (payload.startsWith("cmd:")) {
            String cmd = payload.substring(4);
            Bukkit.getScheduler().runTask(plugin, () -> {
                if (!player.isOnline()) return;
                player.closeInventory();
                player.performCommand(cmd);
            });
        }
    }

    @EventHandler(priority = EventPriority.HIGH)
    public void onInventoryDrag(InventoryDragEvent event) {
        if (event.getView().getTopInventory().getHolder() instanceof SuiteGuiHolder) {
            event.setCancelled(true);
        }
    }

    private static ItemStack buildBossIcon(BossEntry boss) {
        NamedTextColor titleColor = tierColor(boss.tier());
        String modeTag = boss.spawnMode() == SpawnMode.SANCTUARY_ALTAR
            ? "[ĐỀN TRIỆU HỒI]"
            : "[THỦ HỘ CÔNG TRÌNH]";
        NamedTextColor modeColor = boss.spawnMode() == SpawnMode.SANCTUARY_ALTAR
            ? NamedTextColor.GOLD
            : NamedTextColor.AQUA;

        List<Component> lore = new ArrayList<>();
        lore.add(loreLine(modeTag + " • " + boss.categoryLabel() + " • " + boss.worldDisplayName(), modeColor));
        lore.add(loreLine("Địa điểm: " + boss.sanctuaryLabel(), NamedTextColor.GRAY));
        lore.add(loreLine("ID: " + boss.bossId() + " (" + boss.mythicId() + ")", NamedTextColor.DARK_GRAY));
        lore.add(Component.empty());
        lore.add(loreLine("▶ Chuột Trái: Dịch tới nơi triệu hồi thật", NamedTextColor.GREEN, true));
        lore.add(loreLine("▶ Chuột Phải: Triệu hồi trực tiếp tại đây", NamedTextColor.GOLD, false));
        lore.add(loreLine("▶ Shift+Click: Test hiệu ứng hạt VFX của Boss", NamedTextColor.LIGHT_PURPLE, false));
        return icon(boss.iconMaterial(), boss.displayName(), titleColor, lore);
    }

    private static NamedTextColor tierColor(BossTier tier) {
        return switch (tier) {
            case T1 -> NamedTextColor.GREEN;
            case T2 -> NamedTextColor.AQUA;
            case T3 -> NamedTextColor.GOLD;
            case T4 -> NamedTextColor.LIGHT_PURPLE;
            case T5 -> NamedTextColor.RED;
        };
    }

    private static Component loreLine(String text, NamedTextColor color) {
        return loreLine(text, color, false);
    }

    private static Component loreLine(String text, NamedTextColor color, boolean bold) {
        Component c = Component.text(text, color).decoration(TextDecoration.ITALIC, false);
        return bold ? c.decoration(TextDecoration.BOLD, true) : c;
    }

    private static ItemStack icon(Material mat, String title, NamedTextColor color, List<Component> loreLines) {
        ItemStack stack = new ItemStack(mat);
        ItemMeta meta = stack.getItemMeta();
        if (meta != null) {
            meta.itemName(Component.text(title, color, TextDecoration.BOLD).decoration(TextDecoration.ITALIC, false));
            meta.lore(loreLines);
            stack.setItemMeta(meta);
        }
        return stack;
    }
}
