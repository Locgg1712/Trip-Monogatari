package com.tripmonogatari.core.character;

import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Material;

/**
 * Nine Elements for Trip Monogatari Race & Element System V0.2.
 * Strict one-dimensional rule: 1 active skill per Element, 0 ultimates, 0 skill trees, 0 levels.
 */
public enum ElementType {
    FIRE(
        "FIRE",
        "Hỏa",
        "Flame Burst",
        14_000L,
        Material.BLAZE_ROD,
        NamedTextColor.RED,
        "Bùng nổ vòng lửa cự ly gần (3.5b), đốt nhẹ quái thường. Sát thương Boss theo hệ số riêng, không ngắt chiêu Boss."
    ),
    WATER(
        "WATER",
        "Thủy",
        "Water Pulse",
        16_000L,
        Material.WATER_BUCKET,
        NamedTextColor.AQUA,
        "Phóng sóng thủy triều hình nón 6.5b đẩy lùi & làm chậm quái thường. Boss miễn đẩy lùi & giảm làm chậm."
    ),
    WIND(
        "WIND",
        "Phong",
        "Gale Dash",
        18_000L,
        Material.WIND_CHARGE,
        NamedTextColor.WHITE,
        "Lướt gió về phía trước tối đa 5.5b để né đòn/chọn vị trí. Chặn hoàn toàn bởi tường và rào đấu trường."
    ),
    EARTH(
        "EARTH",
        "Thổ",
        "Stone Guard",
        22_000L,
        Material.DEEPSLATE,
        NamedTextColor.GOLD,
        "Dựng khiên đá tạm thời 6s hấp thụ tối đa 8.0 sát thương. Không cộng dồn vô hạn hay bất tử."
    ),
    LIGHTNING(
        "LIGHTNING",
        "Lôi",
        "Thunder Strike",
        14_000L,
        Material.LIGHTNING_ROD,
        NamedTextColor.YELLOW,
        "Giáng sét đơn mục tiêu trong tầm nhìn (14b), khựng nhẹ quái thường 0.6s. Không làm choáng Boss."
    ),
    ICE(
        "ICE",
        "Băng",
        "Frost Lance",
        15_000L,
        Material.BLUE_ICE,
        NamedTextColor.BLUE,
        "Bắn thương băng thẳng 16b (dừng khi chạm tường), làm chậm quái thường 3s. Boss kháng làm chậm."
    ),
    LIGHT(
        "LIGHT",
        "Quang",
        "Holy Ray",
        12_000L,
        Material.GLOWSTONE_DUST,
        NamedTextColor.YELLOW,
        "Chiếu tia quang năng xuyên thấu 14b (+20% lên Undead thường). Không hồi máu diện rộng."
    ),
    SHADOW(
        "SHADOW",
        "Ảnh",
        "Shadow Step",
        20_000L,
        Material.ENDER_PEARL,
        NamedTextColor.DARK_PURPLE,
        "Dịch chuyển cự ly ngắn 7b theo hướng nhìn để thoát hiểm. Không xuyên tường, cửa khóa hay rào Boss."
    ),
    VOID(
        "VOID",
        "Hư Không",
        "Rift Pull",
        20_000L,
        Material.ECHO_SHARD,
        NamedTextColor.LIGHT_PURPLE,
        "Tạo khe nứt hút quái thường trong 5b về tâm để gom mục tiêu. Boss/Mini-Boss miễn nhiễm hoàn toàn."
    );

    public final String id;
    public final String displayName;
    public final String skillName;
    public final long baseCooldownMs;
    public final Material icon;
    public final NamedTextColor color;
    public final String skillDescription;

    ElementType(
        String id,
        String displayName,
        String skillName,
        long baseCooldownMs,
        Material icon,
        NamedTextColor color,
        String skillDescription
    ) {
        this.id = id;
        this.displayName = displayName;
        this.skillName = skillName;
        this.baseCooldownMs = baseCooldownMs;
        this.icon = icon;
        this.color = color;
        this.skillDescription = skillDescription;
    }

    public static ElementType fromId(String raw) {
        if (raw == null || raw.isBlank()) {
            return null;
        }
        String norm = raw.trim().toUpperCase();
        for (ElementType e : values()) {
            if (e.id.equals(norm) || e.name().equals(norm)) {
                return e;
            }
        }
        return null;
    }
}
