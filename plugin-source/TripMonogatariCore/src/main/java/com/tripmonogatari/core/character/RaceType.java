package com.tripmonogatari.core.character;

import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Material;

/**
 * Eight playable Races for Trip Monogatari Race & Element System V0.2.
 * Duplicate Race effects from early drafts are cleanly differentiated here:
 *  - Elf holds fall damage reduction (-20%) + land-traversal step height (+0.5 block)
 *  - Celestial holds Wither duration reduction (-15%) + curse duration reduction (-20% Darkness/Blindness/Poison)
 *  - Merfolk exclusively holds underwater swim speed (+20%) + air capacity (+15%)
 */
public enum RaceType {
    ELF(
        "ELF",
        "Tiên Tộc",
        Material.FEATHER,
        NamedTextColor.GREEN,
        "Giảm 20% sát thương rơi ngã.",
        "+0.5 block bước chân (vượt bậc thềm/địa hình rừng mượt).",
        "Không cộng dồn với giảm sát thương rơi của trang bị/bùa ngoài quy tắc mạnh nhất."
    ),
    DWARF(
        "DWARF",
        "Người Lùn",
        Material.IRON_PICKAXE,
        NamedTextColor.GRAY,
        "Giảm 15% sát thương nổ.",
        "+10% tốc độ đào block.",
        "Không bỏ qua quy tắc bảo vệ vùng/công trình server."
    ),
    HUMAN(
        "HUMAN",
        "Nhân Tộc",
        Material.TOTEM_OF_UNDYING,
        NamedTextColor.YELLOW,
        "Giảm 15% hồi chiêu Kỹ Năng Nguyên Tố (sàn tối thiểu 8 giây).",
        "+15% EXP từ Thành Tựu / Nhiệm Vụ Trip Monogatari.",
        "Không tăng sát thương trực tiếp; chỉ thưởng thêm EXP nguồn quest Trip."
    ),
    DEMON(
        "DEMON",
        "Ác Quỷ",
        Material.BLAZE_POWDER,
        NamedTextColor.RED,
        "Giảm 25% thời gian Bị Đốt Cháy (Burning).",
        "Chống suy nhược do kiệt sức nhiệt Nether (48°C).",
        "Không miễn nhiễm hoàn toàn Lửa hay Dung Nham."
    ),
    CELESTIAL(
        "CELESTIAL",
        "Thiên Tộc",
        Material.NETHER_STAR,
        NamedTextColor.GOLD,
        "Giảm 15% thời lượng hiệu ứng Khô Héo (Wither).",
        "Giảm 20% thời lượng Nguyền Rủa (Bóng Tối, Mù Lòa, Độc).",
        "Không miễn nhiễm sát thương Boss hoặc hiệu ứng tức thời."
    ),
    MERFOLK(
        "MERFOLK",
        "Hải Tộc",
        Material.HEART_OF_THE_SEA,
        NamedTextColor.AQUA,
        "+20% tốc độ bơi dưới nước.",
        "+15% thời lượng thở dưới nước (345 ticks thay vì 300).",
        "Không cộng dồn vô hạn với bùa bơi ngoài quy tắc mạnh nhất."
    ),
    DRAGONKIN(
        "DRAGONKIN",
        "Long Duệ",
        Material.MAGMA_CREAM,
        NamedTextColor.GOLD,
        "Giảm 15% sát thương Lửa (Fire / Fire Tick / Hot Floor).",
        "Giảm 10% sát thương Dung Nham (Lava).",
        "Hai nguồn Lửa và Dung Nham tính riêng; không miễn nhiễm hoàn toàn."
    ),
    BEASTKIN(
        "BEASTKIN",
        "Thú Nhân",
        Material.RABBIT_FOOT,
        NamedTextColor.LIGHT_PURPLE,
        "+12% sát thương mở màn lên quái thường đang trên 80% HP.",
        "+10% tốc độ di chuyển khi không mặc giáp Vanilla (4 ô giáp trống).",
        "Không áp dụng +12% sát thương lên Boss, Mini-Boss hoặc PvP."
    );

    public final String id;
    public final String displayName;
    public final Material icon;
    public final NamedTextColor color;
    public final String passiveDesc;
    public final String utilityDesc;
    public final String restrictionDesc;

    RaceType(
        String id,
        String displayName,
        Material icon,
        NamedTextColor color,
        String passiveDesc,
        String utilityDesc,
        String restrictionDesc
    ) {
        this.id = id;
        this.displayName = displayName;
        this.icon = icon;
        this.color = color;
        this.passiveDesc = passiveDesc;
        this.utilityDesc = utilityDesc;
        this.restrictionDesc = restrictionDesc;
    }

    public static RaceType fromId(String raw) {
        if (raw == null || raw.isBlank()) {
            return null;
        }
        String norm = raw.trim().toUpperCase();
        for (RaceType r : values()) {
            if (r.id.equals(norm) || r.name().equals(norm)) {
                return r;
            }
        }
        return null;
    }
}
