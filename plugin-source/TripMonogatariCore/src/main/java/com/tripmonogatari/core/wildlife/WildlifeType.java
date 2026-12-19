package com.tripmonogatari.core.wildlife;

import org.bukkit.entity.EntityType;

import java.util.Locale;

/**
 * Canonical definitions for the 3 Alex's Mobs-inspired Quirky Wildlife species.
 * Zero BetterModel/MythicMobs dependencies — rendered via a single vanilla ItemDisplay per mob.
 */
public enum WildlifeType {
    RACCOON(
        "raccoon",
        EntityType.FOX,
        "Gấu Mèo",
        "#CBD5E1",
        "entity/wildlife/raccoon_idle",
        "entity/wildlife/raccoon_wash",
        12.0,
        "raccoon_tail"
    ),
    SEAGULL(
        "seagull",
        EntityType.PARROT,
        "Mòng Biển",
        "#F8FAFC",
        "entity/wildlife/seagull_idle",
        "entity/wildlife/seagull_fly",
        8.0,
        null
    ),
    CROW(
        "crow",
        EntityType.PARROT,
        "Quạ Đen",
        "#818CF8",
        "entity/wildlife/crow_idle",
        "entity/wildlife/crow_fly",
        8.0,
        "crow_feather"
    );

    private final String key;
    private final EntityType baseType;
    private final String displayName;
    private final String colorHex;
    private final String idleModel;
    private final String actionModel;
    private final double maxHealth;
    private final String dropLootId;

    WildlifeType(
        String key,
        EntityType baseType,
        String displayName,
        String colorHex,
        String idleModel,
        String actionModel,
        double maxHealth,
        String dropLootId
    ) {
        this.key = key;
        this.baseType = baseType;
        this.displayName = displayName;
        this.colorHex = colorHex;
        this.idleModel = idleModel;
        this.actionModel = actionModel;
        this.maxHealth = maxHealth;
        this.dropLootId = dropLootId;
    }

    public String key() {
        return key;
    }

    public EntityType baseType() {
        return baseType;
    }

    public String displayName() {
        return displayName;
    }

    public String colorHex() {
        return colorHex;
    }

    public String idleModel() {
        return idleModel;
    }

    public String actionModel() {
        return actionModel;
    }

    public double maxHealth() {
        return maxHealth;
    }

    public String dropLootId() {
        return dropLootId;
    }

    public static WildlifeType fromKey(String raw) {
        if (raw == null || raw.isBlank()) {
            return null;
        }
        String lower = raw.trim().toLowerCase(Locale.ROOT);
        for (WildlifeType type : values()) {
            if (type.key.equals(lower) || type.name().toLowerCase(Locale.ROOT).equals(lower)) {
                return type;
            }
        }
        return null;
    }
}
