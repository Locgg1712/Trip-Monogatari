package com.tripmonogatari.core.character;

import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.Material;
import org.bukkit.Sound;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.inventory.InventoryClickEvent;
import org.bukkit.event.inventory.InventoryDragEvent;
import org.bukkit.inventory.Inventory;
import org.bukkit.inventory.InventoryHolder;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;

import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

/**
 * Character Profile & 8-Race Selection GUI (/trip character | /trip race | /trip element).
 * Displays Race identity/restrictions, awakened Element skill, cooldown and activation guide.
 * Strictly obeys V0.2 rules: NO self-reroll / rebirth items or 72h reset buttons.
 */
public final class CharacterGui implements Listener {

    private static final int[] RACE_SLOTS = {10, 11, 12, 13, 19, 20, 21, 22};

    private static final class CharHolder implements InventoryHolder {
        private final UUID owner;
        private final boolean raceSelectMode;
        private Inventory inventory;

        private CharHolder(UUID owner, boolean raceSelectMode) {
            this.owner = owner;
            this.raceSelectMode = raceSelectMode;
        }

        @Override
        public Inventory getInventory() {
            return inventory;
        }
    }

    private final ProfileStorage storage;
    private final RaceManager races;
    private final AwakeningManager awakening;
    private final CooldownManager cooldowns;
    private final ElementSkillManager skills;

    public CharacterGui(
        ProfileStorage storage,
        RaceManager races,
        AwakeningManager awakening,
        CooldownManager cooldowns,
        ElementSkillManager skills
    ) {
        this.storage = storage;
        this.races = races;
        this.awakening = awakening;
        this.cooldowns = cooldowns;
        this.skills = skills;
    }

    public void open(Player player) {
        PlayerProfile profile = storage.getOrCreateCached(player.getUniqueId());
        if (!profile.hasRace()) {
            openRaceSelect(player);
        } else {
            openProfile(player, profile);
        }
    }

    public void openRaceSelect(Player player) {
        CharHolder holder = new CharHolder(player.getUniqueId(), true);
        Inventory inv = Bukkit.createInventory(
            holder,
            27,
            Component.text("Chọn Tộc Khởi Đầu (8 Chủng Tộc)", NamedTextColor.GOLD, TextDecoration.BOLD)
        );
        holder.inventory = inv;

        ItemStack filler = filler(Material.BLACK_STAINED_GLASS_PANE, " ");
        for (int i = 0; i < 27; i++) {
            inv.setItem(i, filler);
        }

        inv.setItem(4, infoBook(
            "Hướng Dẫn Chọn Tộc",
            List.of(
                Component.text("Chọn 1 trong 8 Chủng Tộc để định hình phong cách.", NamedTextColor.GRAY),
                Component.text("Không có Tộc nào bắt buộc để đánh Boss hoặc cày Lifestyle.", NamedTextColor.GREEN),
                Component.text("Sau khi chọn Tộc, bạn có thể Thức Tỉnh 1 Nguyên Tố ngẫu nhiên!", NamedTextColor.AQUA)
            )
        ));

        RaceType[] all = RaceType.values();
        for (int i = 0; i < all.length && i < RACE_SLOTS.length; i++) {
            inv.setItem(RACE_SLOTS[i], raceCard(all[i], true));
        }

        player.openInventory(inv);
    }

    private void openProfile(Player player, PlayerProfile profile) {
        CharHolder holder = new CharHolder(player.getUniqueId(), false);
        Inventory inv = Bukkit.createInventory(
            holder,
            27,
            Component.text("Hồ Sơ Nhân Vật — Tộc & Nguyên Tố", NamedTextColor.GOLD, TextDecoration.BOLD)
        );
        holder.inventory = inv;

        ItemStack filler = filler(Material.GRAY_STAINED_GLASS_PANE, " ");
        for (int i = 0; i < 27; i++) {
            inv.setItem(i, filler);
        }

        inv.setItem(11, raceCard(profile.getRace(), false));
        inv.setItem(13, infoBook(
            "4 Nhánh Tự Do (Gameplay V2.1)",
            List.of(
                Component.text("• Combat · Lifestyle · Exploration · Collection", NamedTextColor.GOLD),
                Component.text("• Sức mạnh chính đến từ Vũ Khí, Giáp, Curios & kỹ năng.", NamedTextColor.GRAY),
                Component.text("• 1 Nguyên Tố chỉ có duy nhất 1 Kỹ Năng (0 Ultimate / 0 Cấp).", NamedTextColor.GRAY),
                Component.text("• Kích hoạt nhanh: Shift + F hoặc /trip skill", NamedTextColor.AQUA)
            )
        ));
        inv.setItem(15, elementCard(profile));

        player.openInventory(inv);
    }

    @EventHandler(priority = EventPriority.HIGHEST)
    public void onClick(InventoryClickEvent event) {
        if (!(event.getInventory().getHolder() instanceof CharHolder holder)) {
            return;
        }
        event.setCancelled(true);
        if (!(event.getWhoClicked() instanceof Player player) || !player.getUniqueId().equals(holder.owner)) {
            return;
        }
        int raw = event.getRawSlot();
        if (raw < 0 || raw >= 27) {
            return;
        }

        if (holder.raceSelectMode) {
            RaceType chosen = null;
            RaceType[] all = RaceType.values();
            for (int i = 0; i < RACE_SLOTS.length && i < all.length; i++) {
                if (RACE_SLOTS[i] == raw) {
                    chosen = all[i];
                    break;
                }
            }
            if (chosen == null) {
                return;
            }
            PlayerProfile profile = storage.getOrCreateCached(player.getUniqueId());
            if (profile.hasRace()) {
                player.closeInventory();
                return;
            }
            races.selectRace(player, chosen, "PLAYER_GUI");
            player.playSound(player.getLocation(), Sound.ENTITY_PLAYER_LEVELUP, 0.8f, 1.25f);
            player.sendMessage(
                Component.text("✦ [CHỌN TỘC THÀNH CÔNG] ", NamedTextColor.GOLD, TextDecoration.BOLD)
                    .append(Component.text("Bạn gia nhập ", NamedTextColor.GRAY))
                    .append(Component.text(chosen.displayName, chosen.color, TextDecoration.BOLD))
                    .append(Component.text(" — mở lại ", NamedTextColor.GRAY))
                    .append(Component.text("/trip character", NamedTextColor.AQUA))
                    .append(Component.text(" để Thức Tỉnh Nguyên Tố!", NamedTextColor.GRAY))
            );
            openProfile(player, profile);
            return;
        }

        // Profile mode: slot 15 triggers Awakening if unset, or casts Skill if ready
        if (raw == 15) {
            PlayerProfile profile = storage.getOrCreateCached(player.getUniqueId());
            player.closeInventory();
            if (!profile.hasElement()) {
                awakening.triggerAwakening(player);
            } else {
                skills.activateSkill(player);
            }
        }
    }

    @EventHandler(priority = EventPriority.HIGHEST)
    public void onDrag(InventoryDragEvent event) {
        if (event.getInventory().getHolder() instanceof CharHolder) {
            event.setCancelled(true);
        }
    }

    private ItemStack raceCard(RaceType race, boolean selectable) {
        ItemStack stack = new ItemStack(race.icon);
        ItemMeta meta = stack.getItemMeta();
        meta.displayName(Component.text("Chủng Tộc: " + race.displayName, race.color, TextDecoration.BOLD));
        List<Component> lore = new ArrayList<>();
        lore.add(Component.text("• Nội tại: ", NamedTextColor.GOLD).append(Component.text(race.passiveDesc, NamedTextColor.WHITE)));
        lore.add(Component.text("• Tiện ích: ", NamedTextColor.AQUA).append(Component.text(race.utilityDesc, NamedTextColor.WHITE)));
        lore.add(Component.text("• Giới hạn: ", NamedTextColor.RED).append(Component.text(race.restrictionDesc, NamedTextColor.GRAY)));
        if (selectable) {
            lore.add(Component.empty());
            lore.add(Component.text("▶ Bấm để chọn Tộc này", NamedTextColor.GREEN, TextDecoration.BOLD));
        }
        meta.lore(lore);
        stack.setItemMeta(meta);
        return stack;
    }

    private ItemStack elementCard(PlayerProfile profile) {
        if (!profile.hasElement()) {
            ItemStack stack = new ItemStack(Material.AMETHYST_CLUSTER);
            ItemMeta meta = stack.getItemMeta();
            meta.displayName(Component.text("✦ Thức Tỉnh Nguyên Tố (Ngẫu Nhiên 1/9)", NamedTextColor.LIGHT_PURPLE, TextDecoration.BOLD));
            meta.lore(List.of(
                Component.text("Đánh thức ngẫu nhiên 1 trong 9 Nguyên Tố:", NamedTextColor.GRAY),
                Component.text("Hỏa · Thủy · Phong · Thổ · Lôi · Băng · Quang · Ảnh · Hư Không", NamedTextColor.WHITE),
                Component.text("Mỗi Nguyên Tố sở hữu 1 Kỹ Năng chủ động riêng biệt.", NamedTextColor.GRAY),
                Component.empty(),
                Component.text("▶ Bấm để Thức Tỉnh ngay!", NamedTextColor.GOLD, TextDecoration.BOLD)
            ));
            stack.setItemMeta(meta);
            return stack;
        }

        ElementType el = profile.getElement();
        long cdMs = cooldowns.effectiveCooldownMs(profile);
        long remMs = cooldowns.remainingMs(profile, System.currentTimeMillis());
        ItemStack stack = new ItemStack(el.icon);
        ItemMeta meta = stack.getItemMeta();
        meta.displayName(Component.text("Nguyên Tố: " + el.displayName + " (" + el.skillName + ")", el.color, TextDecoration.BOLD));
        List<Component> lore = new ArrayList<>();
        lore.add(Component.text("Kỹ năng: ", NamedTextColor.GOLD).append(Component.text(el.skillName, el.color)));
        lore.add(Component.text(el.skillDescription, NamedTextColor.GRAY));
        lore.add(Component.text("Hồi chiêu thực tế: ", NamedTextColor.AQUA).append(Component.text(String.format("%.1fs", cdMs / 1000.0), NamedTextColor.WHITE)));
        lore.add(Component.text("Trạng thái: ", NamedTextColor.YELLOW).append(
            remMs <= 0L
                ? Component.text("Sẵn sàng", NamedTextColor.GREEN, TextDecoration.BOLD)
                : Component.text(String.format("Đang hồi (%.1fs)", remMs / 1000.0), NamedTextColor.RED)
        ));
        lore.add(Component.empty());
        lore.add(Component.text("▶ Bấm vào đây, Shift+F hoặc /trip skill để thi triển!", NamedTextColor.AQUA));
        meta.lore(lore);
        stack.setItemMeta(meta);
        return stack;
    }

    private static ItemStack infoBook(String title, List<Component> lines) {
        ItemStack stack = new ItemStack(Material.WRITTEN_BOOK);
        ItemMeta meta = stack.getItemMeta();
        meta.displayName(Component.text(title, NamedTextColor.GOLD, TextDecoration.BOLD));
        meta.lore(lines);
        stack.setItemMeta(meta);
        return stack;
    }

    private static ItemStack filler(Material mat, String name) {
        ItemStack stack = new ItemStack(mat);
        ItemMeta meta = stack.getItemMeta();
        meta.displayName(Component.text(name));
        stack.setItemMeta(meta);
        return stack;
    }
}
