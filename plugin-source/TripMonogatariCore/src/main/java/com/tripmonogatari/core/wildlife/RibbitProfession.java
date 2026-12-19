package com.tripmonogatari.core.wildlife;

import java.util.Locale;

/**
 * The 5 authentic Ribbits frog-villager professions (inspired by joosh_7889 / YUNGNICKYOUNG's Ribbits).
 * Uses a unified squat cube frog body model (body + eyes + profession hat/backpack) plus 4 articulated limbs.
 */
public enum RibbitProfession {
    NITWIT(
        "nitwit",
        "Ếch Nhạc Công",
        "#A8C864",
        "entity/wildlife/ribbit_nitwit_body",
        null
    ),
    MERCHANT(
        "merchant",
        "Ếch Thương Nhân",
        "#FDE047",
        "entity/wildlife/ribbit_merchant_body",
        null
    ),
    FISHERMAN(
        "fisherman",
        "Ếch Ngư Dân",
        "#38BDF8",
        "entity/wildlife/ribbit_fisherman_body",
        "entity/wildlife/ribbit_tool_rod"
    ),
    GARDENER(
        "gardener",
        "Ếch Thợ Vườn",
        "#E2CC8C",
        "entity/wildlife/ribbit_gardener_body",
        "entity/wildlife/ribbit_tool_can"
    ),
    SORCERER(
        "sorcerer",
        "Ếch Pháp Sư",
        "#C084FC",
        "entity/wildlife/ribbit_sorcerer_body",
        "entity/wildlife/ribbit_tool_staff"
    );

    private final String key;
    private final String displayName;
    private final String colorHex;
    private final String bodyModel;
    private final String toolPropModel;

    RibbitProfession(
        String key,
        String displayName,
        String colorHex,
        String bodyModel,
        String toolPropModel
    ) {
        this.key = key;
        this.displayName = displayName;
        this.colorHex = colorHex;
        this.bodyModel = bodyModel;
        this.toolPropModel = toolPropModel;
    }

    public String key() {
        return key;
    }

    public String displayName() {
        return displayName;
    }

    public String colorHex() {
        return colorHex;
    }

    public String bodyModel() {
        return bodyModel;
    }

    public String toolPropModel() {
        return toolPropModel;
    }

    public static RibbitProfession fromKey(String raw) {
        if (raw == null || raw.isBlank()) {
            return null;
        }
        String lower = raw.trim().toLowerCase(Locale.ROOT);
        for (RibbitProfession p : values()) {
            if (p.key.equals(lower) || p.name().toLowerCase(Locale.ROOT).equals(lower)) {
                return p;
            }
        }
        return null;
    }
}
