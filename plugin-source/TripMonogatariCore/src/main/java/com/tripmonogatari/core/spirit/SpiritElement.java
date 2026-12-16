package com.tripmonogatari.core.spirit;

import net.kyori.adventure.text.format.NamedTextColor;

import java.util.Locale;
import java.util.Optional;

/**
 * Official Four Elements for the Spirit Awakening & Elemental Bending system.
 * Replaces the legacy 9-element random awakening model while keeping migration strictly non-destructive.
 */
public enum SpiritElement {
    FIRE(1, "Hỏa", "spirit_soul_flame", "fire", "Spirit Soul: Flame", NamedTextColor.RED),
    WATER(2, "Thủy", "spirit_soul_tide", "water", "Spirit Soul: Tide", NamedTextColor.AQUA),
    AIR(3, "Phong", "spirit_soul_gale", "air", "Spirit Soul: Gale", NamedTextColor.WHITE),
    EARTH(4, "Thổ", "spirit_soul_stone", "earth", "Spirit Soul: Stone", NamedTextColor.GOLD);

    public static final String LEGACY_UNMAPPED = "LEGACY_UNMAPPED";

    public final int id;
    public final String displayName;
    public final String soulItemId;
    public final String key;
    public final String soulDisplayTitle;
    public final NamedTextColor color;

    SpiritElement(
        int id,
        String displayName,
        String soulItemId,
        String key,
        String soulDisplayTitle,
        NamedTextColor color
    ) {
        this.id = id;
        this.displayName = displayName;
        this.soulItemId = soulItemId;
        this.key = key;
        this.soulDisplayTitle = soulDisplayTitle;
        this.color = color;
    }

    public static Optional<SpiritElement> fromId(int id) {
        for (SpiritElement element : values()) {
            if (element.id == id) {
                return Optional.of(element);
            }
        }
        return Optional.empty();
    }

    public static Optional<SpiritElement> fromName(String raw) {
        if (raw == null || raw.isBlank()) {
            return Optional.empty();
        }
        String norm = raw.trim().toUpperCase(Locale.ROOT);
        for (SpiritElement element : values()) {
            if (element.name().equals(norm)) {
                return Optional.of(element);
            }
        }
        return Optional.empty();
    }

    public static Optional<SpiritElement> fromSoulItemId(String soulItemId) {
        if (soulItemId == null || soulItemId.isBlank()) {
            return Optional.empty();
        }
        String norm = soulItemId.trim().toLowerCase(Locale.ROOT);
        for (SpiritElement element : values()) {
            if (element.soulItemId.equals(norm)) {
                return Optional.of(element);
            }
        }
        return Optional.empty();
    }

    /**
     * Pure 9->4 legacy element migration mapper (Spec Section 9.3).
     * Maps FIRE/WATER/WIND/AIR/EARTH cleanly; returns empty for LIGHTNING/ICE/LIGHT/SHADOW/VOID
     * so callers preserve them in {@code legacy_element} without silent overwrite.
     */
    public static Optional<SpiritElement> mapLegacyElement(String oldElement) {
        if (oldElement == null || oldElement.isBlank()) {
            return Optional.empty();
        }
        return switch (oldElement.trim().toUpperCase(Locale.ROOT)) {
            case "FIRE" -> Optional.of(FIRE);
            case "WATER" -> Optional.of(WATER);
            case "WIND", "AIR" -> Optional.of(AIR);
            case "EARTH" -> Optional.of(EARTH);
            default -> Optional.empty();
        };
    }

    public static boolean isLegacyUnmappedElement(String oldElement) {
        if (oldElement == null || oldElement.isBlank()) {
            return false;
        }
        return switch (oldElement.trim().toUpperCase(Locale.ROOT)) {
            case "LIGHTNING", "ICE", "LIGHT", "SHADOW", "VOID" -> true;
            default -> false;
        };
    }
}
