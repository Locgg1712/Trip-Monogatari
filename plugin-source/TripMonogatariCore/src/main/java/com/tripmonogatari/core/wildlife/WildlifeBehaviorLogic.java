package com.tripmonogatari.core.wildlife;

import org.bukkit.Material;

import java.util.ArrayList;
import java.util.EnumSet;
import java.util.List;
import java.util.Locale;
import java.util.Set;

/**
 * Pure, unit-testable rules for Alex's Mobs-inspired Quirky Wildlife (Raccoon, Seagull, Crow).
 * Enforces strict anti-grief protections so custom/renamed/enchanted/valuable items are NEVER stolen.
 */
public final class WildlifeBehaviorLogic {

    private static final Set<Material> STEALABLE_VANILLA_FOODS = EnumSet.of(
        Material.BREAD,
        Material.APPLE,
        Material.BAKED_POTATO,
        Material.POTATO,
        Material.CARROT,
        Material.BEETROOT,
        Material.MELON_SLICE,
        Material.SWEET_BERRIES,
        Material.GLOW_BERRIES,
        Material.COOKIE,
        Material.PUMPKIN_PIE,
        Material.COOKED_BEEF,
        Material.COOKED_PORKCHOP,
        Material.COOKED_CHICKEN,
        Material.COOKED_MUTTON,
        Material.COOKED_RABBIT,
        Material.COOKED_COD,
        Material.COOKED_SALMON,
        Material.BEEF,
        Material.PORKCHOP,
        Material.CHICKEN,
        Material.MUTTON,
        Material.RABBIT,
        Material.COD,
        Material.SALMON,
        Material.TROPICAL_FISH,
        Material.DRIED_KELP
    );

    private static final Set<Material> PROTECTED_FOODS = EnumSet.of(
        Material.GOLDEN_APPLE,
        Material.ENCHANTED_GOLDEN_APPLE,
        Material.CHORUS_FRUIT,
        Material.OMINOUS_BOTTLE,
        Material.SUSPICIOUS_STEW,
        Material.ROTTEN_FLESH,
        Material.SPIDER_EYE,
        Material.PUFFERFISH,
        Material.POISONOUS_POTATO
    );

    private static final Set<Material> CROW_SHINY_ITEMS = EnumSet.of(
        Material.GOLD_NUGGET,
        Material.IRON_NUGGET,
        Material.AMETHYST_SHARD,
        Material.EMERALD,
        Material.GLOW_BERRIES,
        Material.PRISMARINE_CRYSTALS,
        Material.COPPER_INGOT,
        Material.GOLD_INGOT
    );

    private static final Set<Material> RACCOON_TAMING = EnumSet.of(
        Material.EGG,
        Material.SWEET_BERRIES,
        Material.CHICKEN,
        Material.COOKED_CHICKEN
    );

    private static final Set<Material> SEAGULL_BRIBE = EnumSet.of(
        Material.COD,
        Material.SALMON,
        Material.TROPICAL_FISH
    );

    private static final Set<Material> CROW_TAMING = EnumSet.of(
        Material.PUMPKIN_SEEDS
    );

    private WildlifeBehaviorLogic() {
    }

    public static boolean isStealableFood(
        Material mat,
        boolean isTripCustomItem,
        boolean hasCustomName,
        boolean hasEnchants
    ) {
        if (mat == null || isTripCustomItem || hasCustomName || hasEnchants) {
            return false;
        }
        return STEALABLE_VANILLA_FOODS.contains(mat) && !PROTECTED_FOODS.contains(mat);
    }

    public static boolean isCrowShinyItem(Material mat, boolean isTripCustomItem) {
        if (mat == null || isTripCustomItem) {
            return false;
        }
        return CROW_SHINY_ITEMS.contains(mat);
    }

    public static boolean isTamingOrBribeItem(WildlifeType type, Material mat) {
        if (type == null || mat == null) {
            return false;
        }
        return switch (type) {
            case RACCOON -> RACCOON_TAMING.contains(mat);
            case SEAGULL -> SEAGULL_BRIBE.contains(mat);
            case CROW -> CROW_TAMING.contains(mat);
        };
    }

    public static boolean canTriggerCooldown(long nowMs, long lastTriggerMs, long cooldownMs) {
        if (cooldownMs <= 0L) {
            return true;
        }
        return lastTriggerMs <= 0L || (nowMs - lastTriggerMs) >= cooldownMs;
    }

    public static boolean shouldSpawnInWorld(int currentActive, int maxActive, double roll01, double chance) {
        if (maxActive <= 0 || currentActive >= maxActive) {
            return false;
        }
        return roll01 >= 0.0 && roll01 < chance;
    }

    public static String modelKeyForState(WildlifeType type, boolean activePose) {
        return activePose ? type.actionModel() : type.idleModel();
    }

    public static boolean isBiomeMatch(WildlifeType type, String biomeKeyPath) {
        if (type == null || biomeKeyPath == null || biomeKeyPath.isBlank()) {
            return false;
        }
        String b = biomeKeyPath.toLowerCase(Locale.ROOT);
        if (b.contains("nether") || b.contains("end") || b.contains("crimson")
            || b.contains("warped") || b.contains("soul_sand") || b.contains("basalt")
            || b.contains("spirit_realm")) {
            return false;
        }
        return switch (type) {
            case RACCOON -> containsAny(b, "forest", "plains", "taiga", "meadow", "birch", "grove");
            case SEAGULL -> containsAny(b, "beach", "ocean", "coast", "shore", "river");
            case CROW -> containsAny(b, "forest", "plains", "swamp", "taiga", "dark_forest", "mangrove");
        };
    }

    public static boolean isSwampBiome(String biomeKeyPath) {
        if (biomeKeyPath == null || biomeKeyPath.isBlank()) {
            return false;
        }
        String b = biomeKeyPath.toLowerCase(Locale.ROOT);
        return containsAny(b, "swamp", "mangrove_swamp", "orchid_swamp", "marsh");
    }

    public static boolean shouldDeployUmbrella(
        boolean isRainingExposed,
        double fallDistance,
        double velocityY,
        boolean onGround
    ) {
        return isRainingExposed || fallDistance > 1.5 || (!onGround && velocityY < -0.25);
    }

    public static List<RibbitInstrument> assignBandInstruments(int count) {
        RibbitInstrument[] order = RibbitInstrument.values();
        int n = Math.max(0, Math.min(count, order.length));
        List<RibbitInstrument> assigned = new ArrayList<>(n);
        for (int i = 0; i < n; i++) {
            assigned.add(order[i]);
        }
        return assigned;
    }

    public static float computeWalkSwingRad(long tick, boolean moving, float amplitudeRad) {
        if (!moving) {
            return 0f;
        }
        return (float) (Math.sin(tick * 0.45) * amplitudeRad);
    }

    public static float computeWingFlapRad(long tick, boolean flying) {
        if (!flying) {
            // Folded neat resting wing angle
            return 1.25f;
        }
        return (float) (Math.sin(tick * 0.85) * 0.68);
    }

    // Major pentatonic swamp melody across 16 beat steps (pitches strictly within 0.5f..2.0f)
    private static final float[] MELODY_FLUTE = {
        1.0f, 1.122f, 1.260f, 1.498f, 1.260f, 1.122f, 1.0f, 0.0f,
        1.260f, 1.498f, 1.682f, 1.498f, 1.260f, 1.122f, 1.0f, 0.0f
    };
    private static final float[] MELODY_GUITAR = {
        0.749f, 0.0f, 0.944f, 0.0f, 0.749f, 0.0f, 1.122f, 0.0f,
        0.891f, 0.0f, 1.122f, 0.0f, 0.749f, 0.0f, 0.944f, 0.0f
    };
    private static final float[] MELODY_CELLO = {
        0.5f, 0.0f, 0.0f, 0.0f, 0.667f, 0.0f, 0.0f, 0.0f,
        0.595f, 0.0f, 0.0f, 0.0f, 0.5f, 0.0f, 0.0f, 0.0f
    };
    private static final float[] MELODY_BONGO = {
        1.0f, 0.0f, 1.25f, 1.0f, 0.0f, 1.0f, 1.25f, 0.0f,
        1.0f, 0.0f, 1.25f, 1.0f, 0.0f, 1.25f, 1.0f, 1.25f
    };

    public static float computeBandBeatPitch(RibbitInstrument inst, int beatStep) {
        if (inst == null) {
            return 0f;
        }
        int idx = Math.floorMod(beatStep, 16);
        return switch (inst) {
            case FLUTE -> MELODY_FLUTE[idx];
            case GUITAR -> MELODY_GUITAR[idx];
            case CELLO -> MELODY_CELLO[idx];
            case BONGO -> MELODY_BONGO[idx];
        };
    }

    public static boolean canSpawnRibbitCluster(
        int currentRibbits,
        int maxRibbits,
        double nearestClusterDistSq,
        double minClusterSpacing
    ) {
        if (maxRibbits < 3 || currentRibbits > maxRibbits - 3) {
            return false;
        }
        return nearestClusterDistSq >= (minClusterSpacing * minClusterSpacing);
    }

    private static boolean containsAny(String haystack, String... needles) {
        for (String n : needles) {
            if (haystack.contains(n)) {
                return true;
            }
        }
        return false;
    }
}
