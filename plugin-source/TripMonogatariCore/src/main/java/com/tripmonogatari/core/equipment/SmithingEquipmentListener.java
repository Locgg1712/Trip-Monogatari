package com.tripmonogatari.core.equipment;

import com.tripmonogatari.core.TripMonogatariPlugin;
import io.papermc.paper.datacomponent.DataComponentTypes;
import io.papermc.paper.datacomponent.item.Equippable;
import net.kyori.adventure.key.Key;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.attribute.Attribute;
import org.bukkit.attribute.AttributeModifier;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.inventory.PrepareItemCraftEvent;
import org.bukkit.event.inventory.PrepareSmithingEvent;
import org.bukkit.inventory.EquipmentSlot;
import org.bukkit.inventory.EquipmentSlotGroup;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.SmithingInventory;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.persistence.PersistentDataType;

import java.util.List;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Handles Warden / Hell / Quartz Smithing Table upgrades & 7-Diamond Template Duplication:
 * - Templates (`echo`, `wither`, `prismatic`) CANNOT be crafted from scratch (world loot only).
 * - Duplication on Crafting Table 3x3:
 *     [Diamond, Template, Diamond]
 *     [Diamond, Catalyst, Diamond]   -> 2x Template
 *     [Diamond, Diamond,  Diamond]
 *   Catalysts: Echo = SCULK_CATALYST, Wither = WITHER_SKELETON_SKULL, Prismatic = AMETHYST_BLOCK.
 * - Smithing Table upgrades plain vanilla Netherite Armor / Weapons (and Diamond Sword -> Crystal Rapier,
 *   Bow -> Quartz Bow) while preserving 100% enchantments, custom name, and durability.
 * - Strictly locks branch (cannot cross-upgrade Warden/Hell/Quartz or overwrite Stellarity gear).
 */
public final class SmithingEquipmentListener implements Listener {

    public static final String BRANCH_WARDEN = "warden";
    public static final String BRANCH_HELL = "hell";
    public static final String BRANCH_QUARTZ = "quartz";

    private static final Pattern TPL_PATTERN = Pattern.compile("trip_monogatari:whq_template\"?\\s*[:=]\\s*\"?(warden|hell|quartz)\"?");
    private static final Pattern CORE_PATTERN = Pattern.compile("trip_monogatari:whq_core\"?\\s*[:=]\\s*\"?(warden|hell|quartz)\"?");
    private static final Pattern SET_PATTERN = Pattern.compile("trip_monogatari:whq_set\"?\\s*[:=]\\s*\"?(warden|hell|quartz)\"?");
    private static final Pattern WEAPON_PATTERN = Pattern.compile("trip_monogatari:whq_weapon\"?\\s*[:=]\\s*\"?([a-z0-9_]+)\"?");

    public static final Map<String, Material> DUPLICATION_CATALYSTS = Map.of(
        BRANCH_WARDEN, Material.SCULK_CATALYST,
        BRANCH_HELL, Material.WITHER_SKELETON_SKULL,
        BRANCH_QUARTZ, Material.AMETHYST_BLOCK
    );

    public record UpgradeOutput(
        String branch,
        String itemId,
        String displayName,
        NamedTextColor color,
        boolean isArmor,
        EquipmentSlot armorSlot,
        double defense,
        double weaponDmg,
        double weaponSpd,
        double extraReach,
        double sneakBonus,
        String perkLine,
        String summaryLine
    ) {}

    private final TripMonogatariPlugin plugin;
    private final NamespacedKey whqSetKey;
    private final NamespacedKey whqWeaponKey;

    public SmithingEquipmentListener(TripMonogatariPlugin plugin) {
        this.plugin = plugin;
        this.whqSetKey = new NamespacedKey(plugin, "whq_set");
        this.whqWeaponKey = new NamespacedKey(plugin, "whq_weapon");
    }

    // =========================================================================
    // 1. 7-DIAMOND TEMPLATE DUPLICATION (3x3 Crafting Table)
    // =========================================================================
    @EventHandler(priority = EventPriority.HIGH)
    public void onPrepareTemplateDuplication(PrepareItemCraftEvent event) {
        ItemStack[] matrix = event.getInventory().getMatrix();
        if (matrix.length != 9) return;

        String tplBranch = detectTemplateBranch(matrix[1]);
        if (tplBranch == null) return;

        Material[] mats = new Material[9];
        for (int i = 0; i < 9; i++) {
            mats[i] = (matrix[i] == null || matrix[i].getType().isAir()) ? Material.AIR : matrix[i].getType();
        }
        if (!matchesDuplicationPattern(tplBranch, mats)) {
            return;
        }

        ItemStack out = matrix[1].clone();
        out.setAmount(2);
        event.getInventory().setResult(out);
    }

    // =========================================================================
    // 2. SMITHING TABLE UPGRADE (Base + Template + Core -> Upgraded Gear preserving 100% enchants)
    // =========================================================================
    @EventHandler(priority = EventPriority.HIGH)
    public void onPrepareSmithing(PrepareSmithingEvent event) {
        SmithingInventory inv = event.getInventory();
        ItemStack template = inv.getInputTemplate();
        ItemStack base = inv.getInputEquipment();
        ItemStack addition = inv.getInputMineral();

        String tplBranch = detectTemplateBranch(template);
        String coreBranch = detectCoreBranch(addition);
        if (tplBranch == null && coreBranch == null) {
            return;
        }
        if (tplBranch == null || coreBranch == null || !tplBranch.equals(coreBranch)) {
            event.setResult(null);
            return;
        }
        if (base == null || base.getType().isAir()) {
            event.setResult(null);
            return;
        }
        // Strict branch lock & Stellarity protection: never allow re-upgrading custom items!
        if (isAlreadyCustomOrUpgraded(base)) {
            event.setResult(null);
            return;
        }

        UpgradeOutput spec = resolveSmithingOutput(tplBranch, base.getType());
        if (spec == null) {
            event.setResult(null);
            return;
        }

        // Clone preserves 100% enchantments, durability/damage, custom anvil name & repair cost!
        ItemStack result = base.clone();
        result.setAmount(1);
        applyUpgradeToClonedItem(result, spec);
        event.setResult(result);
    }

    private void applyUpgradeToClonedItem(ItemStack item, UpgradeOutput spec) {
        item.setData(DataComponentTypes.ITEM_MODEL, Key.key("trip_monogatari", "whq/" + spec.itemId()));
        if (spec.isArmor()) {
            item.setData(
                DataComponentTypes.EQUIPPABLE,
                Equippable.equippable(spec.armorSlot())
                    .assetId(Key.key("trip_monogatari", spec.branch()))
                    .build()
            );
        }

        ItemMeta meta = item.getItemMeta();
        if (meta != null) {
            meta.getPersistentDataContainer().set(whqSetKey, PersistentDataType.STRING, spec.branch());
            if (!spec.isArmor()) {
                meta.getPersistentDataContainer().set(whqWeaponKey, PersistentDataType.STRING, spec.itemId());
            }
            if (!meta.hasDisplayName()) {
                meta.itemName(Component.text(spec.displayName(), spec.color(), TextDecoration.BOLD));
            }
            meta.lore(List.of(
                Component.text(
                    spec.isArmor()
                        ? "Bộ Giáp " + spec.branch().toUpperCase() + " • Nâng Từ Netherite (20 Def / 12 Tough / 40% KB)"
                        : "Vũ Khí / Công Cụ Nhánh " + spec.branch().toUpperCase() + " • Nâng Bằng Smithing Table",
                    NamedTextColor.GOLD
                ).decoration(TextDecoration.ITALIC, false),
                Component.text("✦ " + spec.perkLine(), spec.color()).decoration(TextDecoration.ITALIC, false),
                Component.text("✦ " + spec.summaryLine(), NamedTextColor.GRAY).decoration(TextDecoration.ITALIC, false),
                Component.text("Khóa nhánh cố định — giữ nguyên 100% Phù Phép & Độ Bền.", NamedTextColor.DARK_GRAY).decoration(TextDecoration.ITALIC, true)
            ));

            if (spec.isArmor()) {
                EquipmentSlotGroup group = slotGroupOf(spec.armorSlot());
                meta.removeAttributeModifier(Attribute.ARMOR);
                meta.removeAttributeModifier(Attribute.ARMOR_TOUGHNESS);
                meta.removeAttributeModifier(Attribute.KNOCKBACK_RESISTANCE);
                meta.addAttributeModifier(Attribute.ARMOR, new AttributeModifier(
                    new NamespacedKey(plugin, spec.itemId() + "_armor"), spec.defense(), AttributeModifier.Operation.ADD_NUMBER, group));
                meta.addAttributeModifier(Attribute.ARMOR_TOUGHNESS, new AttributeModifier(
                    new NamespacedKey(plugin, spec.itemId() + "_tough"), 3.0, AttributeModifier.Operation.ADD_NUMBER, group));
                meta.addAttributeModifier(Attribute.KNOCKBACK_RESISTANCE, new AttributeModifier(
                    new NamespacedKey(plugin, spec.itemId() + "_kb"), 0.1, AttributeModifier.Operation.ADD_NUMBER, group));
                if (spec.sneakBonus() > 0) {
                    meta.removeAttributeModifier(Attribute.SNEAKING_SPEED);
                    meta.addAttributeModifier(Attribute.SNEAKING_SPEED, new AttributeModifier(
                        new NamespacedKey(plugin, "warden_sneak"), spec.sneakBonus(), AttributeModifier.Operation.ADD_NUMBER, group));
                }
            } else if (spec.weaponDmg() > 0) {
                meta.removeAttributeModifier(Attribute.ATTACK_DAMAGE);
                meta.removeAttributeModifier(Attribute.ATTACK_SPEED);
                meta.addAttributeModifier(Attribute.ATTACK_DAMAGE, new AttributeModifier(
                    new NamespacedKey(plugin, spec.itemId() + "_dmg"), spec.weaponDmg() - 1.0, AttributeModifier.Operation.ADD_NUMBER, EquipmentSlotGroup.MAINHAND));
                meta.addAttributeModifier(Attribute.ATTACK_SPEED, new AttributeModifier(
                    new NamespacedKey(plugin, spec.itemId() + "_spd"), spec.weaponSpd(), AttributeModifier.Operation.ADD_NUMBER, EquipmentSlotGroup.MAINHAND));
                if (spec.extraReach() > 0) {
                    meta.removeAttributeModifier(Attribute.ENTITY_INTERACTION_RANGE);
                    meta.addAttributeModifier(Attribute.ENTITY_INTERACTION_RANGE, new AttributeModifier(
                        new NamespacedKey(plugin, spec.itemId() + "_reach"), spec.extraReach(), AttributeModifier.Operation.ADD_NUMBER, EquipmentSlotGroup.MAINHAND));
                }
            }
            item.setItemMeta(meta);
        }
    }

    // =========================================================================
    // 3. PURE STATIC LOGIC (Unit-Tested in SmithingEquipmentTest)
    // =========================================================================
    public static boolean matchesDuplicationPattern(String templateBranch, Material[] matrix9) {
        if (templateBranch == null || matrix9 == null || matrix9.length != 9) return false;
        Material expectedCatalyst = DUPLICATION_CATALYSTS.get(templateBranch);
        if (expectedCatalyst == null) return false;
        if (matrix9[4] != expectedCatalyst) return false;
        int[] diamondSlots = {0, 2, 3, 5, 6, 7, 8};
        for (int idx : diamondSlots) {
            if (matrix9[idx] != Material.DIAMOND) return false;
        }
        return true;
    }

    public static UpgradeOutput resolveSmithingOutput(String branch, Material baseMat) {
        if (branch == null || baseMat == null) return null;
        return switch (branch) {
            case BRANCH_WARDEN -> switch (baseMat) {
                case NETHERITE_HELMET -> new UpgradeOutput(BRANCH_WARDEN, "warden_helmet", "Mũ Cộng Hưởng Warden", NamedTextColor.AQUA, true, EquipmentSlot.HEAD, 3, 0, 0, 0, 0, "+1.5b tầm phát hiện rung động", "Full Set 4/4: Resonant Sense + 15% Echo Disruption");
                case NETHERITE_CHESTPLATE -> new UpgradeOutput(BRANCH_WARDEN, "warden_chestplate", "Áo Giáp Cộng Hưởng Warden", NamedTextColor.AQUA, true, EquipmentSlot.CHEST, 8, 0, 0, 0, 0, "Phòng thủ chuẩn Netherite", "Full Set 4/4: Resonant Sense + 15% Echo Disruption");
                case NETHERITE_LEGGINGS -> new UpgradeOutput(BRANCH_WARDEN, "warden_leggings", "Quần Cộng Hưởng Warden", NamedTextColor.AQUA, true, EquipmentSlot.LEGS, 6, 0, 0, 0, 0.05, "+5% tốc độ đi lén (Sneaking Speed)", "Full Set 4/4: Resonant Sense + 15% Echo Disruption");
                case NETHERITE_BOOTS -> new UpgradeOutput(BRANCH_WARDEN, "warden_boots", "Giày Cộng Hưởng Warden", NamedTextColor.AQUA, true, EquipmentSlot.FEET, 3, 0, 0, 0, 0, "Giảm 10% thời gian bị Slowness", "Full Set 4/4: Resonant Sense + 15% Echo Disruption");
                case NETHERITE_SWORD -> new UpgradeOutput(BRANCH_WARDEN, "echo_greatsword", "Đại Kiếm Cộng Hưởng Echo", NamedTextColor.AQUA, false, null, 0, 7.5, -2.4, 0, 0, "Tích 3 Echo → đòn 4 nổ xung Sculk (7s CD)", "Cộng hưởng Warden 4/4: tích nhanh hơn");
                case NETHERITE_AXE -> new UpgradeOutput(BRANCH_WARDEN, "sonic_hammer", "Chiến Búa Sóng Âm Sonic", NamedTextColor.AQUA, false, null, 0, 10.0, -3.1, 0, 0, "20% gián đoạn mob thường (6s CD)", "Cộng hưởng Warden 4/4: kéo dài Disruption +0.5s");
                case NETHERITE_PICKAXE -> new UpgradeOutput(BRANCH_WARDEN, "sculk_pickaxe", "Cuốc Cộng Hưởng Sculk", NamedTextColor.AQUA, false, null, 0, 6.0, -2.8, 0, 0, "Đào Sculk/Deepslate 10% nhận Echo Shard (10s CD)", "Dùng độc lập không cần giáp");
                default -> null;
            };
            case BRANCH_HELL -> switch (baseMat) {
                case NETHERITE_HELMET -> new UpgradeOutput(BRANCH_HELL, "hell_helmet", "Mũ Linh Hồn Địa Ngục", NamedTextColor.GOLD, true, EquipmentSlot.HEAD, 3, 0, 0, 0, 0, "+10% kháng sát thương Wither", "Full Set 4/4: 20% Soul Decay + Soul Guard (-20% Wither/Độc)");
                case NETHERITE_CHESTPLATE -> new UpgradeOutput(BRANCH_HELL, "hell_chestplate", "Áo Giáp Linh Hồn Địa Ngục", NamedTextColor.GOLD, true, EquipmentSlot.CHEST, 8, 0, 0, 0, 0, "Giảm 5% sát thương Lửa nội bộ", "Full Set 4/4: 20% Soul Decay + Soul Guard (-20% Wither/Độc)");
                case NETHERITE_LEGGINGS -> new UpgradeOutput(BRANCH_HELL, "hell_leggings", "Quần Linh Hồn Địa Ngục", NamedTextColor.GOLD, true, EquipmentSlot.LEGS, 6, 0, 0, 0, 0, "+5% hiệu quả kháng Độc", "Full Set 4/4: 20% Soul Decay + Soul Guard (-20% Wither/Độc)");
                case NETHERITE_BOOTS -> new UpgradeOutput(BRANCH_HELL, "hell_boots", "Giày Linh Hồn Địa Ngục", NamedTextColor.GOLD, true, EquipmentSlot.FEET, 3, 0, 0, 0, 0, "+5% tốc độ di chuyển tại The Nether", "Full Set 4/4: 20% Soul Decay + Soul Guard (-20% Wither/Độc)");
                case NETHERITE_SWORD -> new UpgradeOutput(BRANCH_HELL, "witherblade", "Hắc Kiếm Witherblade", NamedTextColor.GOLD, false, null, 0, 7.0, -2.4, 0, 0, "15% Soul Mark 3s (+5% sát thương nhận, 8s CD)", "Cộng hưởng Hell 4/4: kéo dài Soul Decay +1s");
                case NETHERITE_HOE -> new UpgradeOutput(BRANCH_HELL, "soul_reaper", "Lưỡi Hái Thu Hồn Soul Reaper", NamedTextColor.GOLD, false, null, 0, 8.0, -2.8, 0, 0, "Hạ mob thu Mảnh Linh Hồn (tối đa 3, 5s CD)", "Cộng hưởng Hell 4/4: +1 mảnh khi mục tiêu bị Soul Decay");
                case NETHERITE_AXE -> new UpgradeOutput(BRANCH_HELL, "infernal_axe", "Chiến Phủ Địa Ngục Infernal", NamedTextColor.GOLD, false, null, 0, 10.0, -3.0, 0, 0, "15% Thiêu Đốt 3s (7s CD)", "Dùng độc lập không cần giáp");
                case NETHERITE_PICKAXE -> new UpgradeOutput(BRANCH_HELL, "hell_pickaxe", "Cuốc Rèn Địa Ngục Hellforged", NamedTextColor.GOLD, false, null, 0, 6.0, -2.8, 0, 0, "Khai thác Nether ngang Netherite (không nhân đôi quặng)", "Dùng độc lập không cần giáp");
                default -> null;
            };
            case BRANCH_QUARTZ -> switch (baseMat) {
                case NETHERITE_HELMET -> new UpgradeOutput(BRANCH_QUARTZ, "quartz_helmet", "Mũ Tinh Thể Lăng Kính", NamedTextColor.LIGHT_PURPLE, true, EquipmentSlot.HEAD, 3, 0, 0, 0, 0, "+2% kháng sát thương đạn/tên", "Full Set 4/4: Prismatic Guard (3 Charge → 2 Phép 2.5b, 12s CD) + Precision");
                case NETHERITE_CHESTPLATE -> new UpgradeOutput(BRANCH_QUARTZ, "quartz_chestplate", "Áo Giáp Tinh Thể Lăng Kính", NamedTextColor.LIGHT_PURPLE, true, EquipmentSlot.CHEST, 8, 0, 0, 0, 0, "+3% giảm sát thương khi có Crystal Guard", "Full Set 4/4: Prismatic Guard + 5% Precision");
                case NETHERITE_LEGGINGS -> new UpgradeOutput(BRANCH_QUARTZ, "quartz_leggings", "Quần Tinh Thể Lăng Kính", NamedTextColor.LIGHT_PURPLE, true, EquipmentSlot.LEGS, 6, 0, 0, 0, 0, "Ổn định nhịp tích tụ tinh thể", "Full Set 4/4: Prismatic Guard + 5% Precision");
                case NETHERITE_BOOTS -> new UpgradeOutput(BRANCH_QUARTZ, "quartz_boots", "Giày Tinh Thể Lăng Kính", NamedTextColor.LIGHT_PURPLE, true, EquipmentSlot.FEET, 3, 0, 0, 0, 0, "+5% tốc độ khi không bị đánh trong 4s", "Full Set 4/4: Prismatic Guard + 5% Precision");
                case NETHERITE_SWORD -> new UpgradeOutput(BRANCH_QUARTZ, "prismatic_sword", "Kiếm Lăng Kính Prismatic", NamedTextColor.LIGHT_PURPLE, false, null, 0, 7.0, -2.3, 0, 0, "Đòn 3 bắn tia tinh thể +2.0 Phép (6s CD)", "Cộng hưởng Quartz 4/4: giảm 10% CD tia tinh thể");
                case DIAMOND_SWORD -> new UpgradeOutput(BRANCH_QUARTZ, "crystal_rapier", "Kiếm Đâm Tinh Thể Rapier", NamedTextColor.LIGHT_PURPLE, false, null, 0, 6.0, -2.0, 0.2, 0, "Đâm nhanh 2.0/s + thêm 0.2b tầm đánh", "Cộng hưởng Quartz 4/4: kích hoạt Precision +5%");
                case BOW -> new UpgradeOutput(BRANCH_QUARTZ, "quartz_bow", "Cung Tinh Thể Quartz", NamedTextColor.LIGHT_PURPLE, false, null, 0, 0, 0, 0, 0, "Mũi tên hạt tinh thể (+5% sát thương tối đa)", "Dùng độc lập không cần giáp");
                case NETHERITE_PICKAXE -> new UpgradeOutput(BRANCH_QUARTZ, "prism_pickaxe", "Cuốc Lăng Kính Prism", NamedTextColor.LIGHT_PURPLE, false, null, 0, 6.0, -2.8, 0, 0, "Đào Amethyst/Quartz 15% rơi thêm mảnh (10s CD)", "Dùng độc lập không cần giáp");
                default -> null;
            };
            default -> null;
        };
    }

    public static boolean isWhqTemplate(ItemStack item) {
        return detectTemplateBranch(item) != null;
    }

    public static String detectTemplateBranch(ItemStack item) {
        if (item == null || item.getType().isAir()) return null;
        String raw = item.hasItemMeta() ? item.getItemMeta().getAsComponentString() : "";
        Matcher m = TPL_PATTERN.matcher(raw);
        return m.find() ? m.group(1) : null;
    }

    public static String detectCoreBranch(ItemStack item) {
        if (item == null || item.getType().isAir()) return null;
        String raw = item.hasItemMeta() ? item.getItemMeta().getAsComponentString() : "";
        Matcher m = CORE_PATTERN.matcher(raw);
        return m.find() ? m.group(1) : null;
    }

    public static String detectWhqSet(ItemStack item, NamespacedKey pdcKey) {
        if (item == null || item.getType().isAir()) return null;
        if (pdcKey != null && item.hasItemMeta()) {
            String pdc = item.getItemMeta().getPersistentDataContainer().get(pdcKey, PersistentDataType.STRING);
            if (pdc != null && !pdc.isEmpty()) return pdc;
        }
        String raw = item.hasItemMeta() ? item.getItemMeta().getAsComponentString() : "";
        Matcher m = SET_PATTERN.matcher(raw);
        return m.find() ? m.group(1) : null;
    }

    public static String detectWhqWeapon(ItemStack item, NamespacedKey pdcKey) {
        if (item == null || item.getType().isAir()) return null;
        if (pdcKey != null && item.hasItemMeta()) {
            String pdc = item.getItemMeta().getPersistentDataContainer().get(pdcKey, PersistentDataType.STRING);
            if (pdc != null && !pdc.isEmpty()) return pdc;
        }
        String raw = item.hasItemMeta() ? item.getItemMeta().getAsComponentString() : "";
        Matcher m = WEAPON_PATTERN.matcher(raw);
        return m.find() ? m.group(1) : null;
    }

    private boolean isAlreadyCustomOrUpgraded(ItemStack item) {
        if (detectWhqSet(item, whqSetKey) != null || detectWhqWeapon(item, whqWeaponKey) != null) {
            return true;
        }
        var model = item.getData(DataComponentTypes.ITEM_MODEL);
        if (model != null && !"minecraft".equals(model.namespace())) {
            return true;
        }
        String raw = item.hasItemMeta() ? item.getItemMeta().getAsComponentString() : "";
        return raw.contains("stellarity") || raw.contains("trip_monogatari:");
    }

    private static EquipmentSlotGroup slotGroupOf(EquipmentSlot slot) {
        return switch (slot) {
            case HEAD -> EquipmentSlotGroup.HEAD;
            case CHEST -> EquipmentSlotGroup.CHEST;
            case LEGS -> EquipmentSlotGroup.LEGS;
            case FEET -> EquipmentSlotGroup.FEET;
            default -> EquipmentSlotGroup.ARMOR;
        };
    }
}
