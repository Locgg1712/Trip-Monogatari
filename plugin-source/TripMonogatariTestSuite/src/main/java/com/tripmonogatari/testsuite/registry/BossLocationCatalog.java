package com.tripmonogatari.testsuite.registry;

import org.bukkit.Material;

import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;

/**
 * Immutable catalog of all 20 Trip Monogatari Boss Encounters:
 * 6 Sanctuary Altar Bosses (world structure + non-craftable Summon Altar + Summon Relic + Explorer Map)
 * and 14 Natural Structure Guardian Bosses (zero-tick structure discovery guardians).
 *
 * Every tag ID, loot table ID, MythicMobs ID, and VFX boss ID matches `datapack/trip_monogatari/`
 * and `plugin-config/MythicMobs/Mobs/`.
 */
public final class BossLocationCatalog {

    public static final String NAMESPACE = "trip_monogatari";
    public static final String WORLD_OVERWORLD = "world";
    public static final String WORLD_NETHER = "world_nether";
    public static final String WORLD_END = "world_the_end";

    public static final String DIM_OVERWORLD = "minecraft:overworld";
    public static final String DIM_NETHER = "minecraft:the_nether";
    public static final String DIM_END = "minecraft:the_end";

    public enum SpawnMode {
        SANCTUARY_ALTAR,
        STRUCTURE_DISCOVERY
    }

    public enum BossTier {
        T1, T2, T3, T4, T5
    }

    public record BossEntry(
        String bossId,
        String mythicId,
        BossTier tier,
        String categoryLabel,
        String displayName,
        String worldName,
        String dimensionKey,
        String structureTag,
        List<String> candidateStructures,
        SpawnMode spawnMode,
        String summonRelicLoot,
        String sanctuaryMapLoot,
        String sanctuaryLabel,
        String vfxBossId,
        Material iconMaterial
    ) {
        public BossEntry {
            candidateStructures = List.copyOf(candidateStructures);
        }

        public String structureTagKeyPath() {
            return "boss_loc/" + bossId;
        }

        public String altarPlaceFunction() {
            return spawnMode == SpawnMode.SANCTUARY_ALTAR
                ? NAMESPACE + ":summon_altar/place_" + bossId
                : null;
        }

        public String structureExecFunction() {
            return spawnMode == SpawnMode.STRUCTURE_DISCOVERY
                ? NAMESPACE + ":structure_boss/exec_" + bossId
                : null;
        }

        public String worldDisplayName() {
            return switch (worldName) {
                case WORLD_NETHER -> "The Nether (" + worldName + ")";
                case WORLD_END -> "The End (" + worldName + ")";
                default -> "Overworld (" + worldName + ")";
            };
        }
    }

    private static final List<BossEntry> ALL_BOSSES = List.of(
        // =========================================================================
        // 6 SANCTUARY ALTAR BOSSES (Non-craftable World Altars + Summon Relics)
        // =========================================================================
        new BossEntry(
            "witch_sister",
            "TRIP_BOSS_WITCH_KAIDAIA",
            BossTier.T2,
            "Mini T2",
            "Tam Tỷ Phù Thủy (Witch Sisters)",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/witch_sister",
            List.of(
                "nova_structures:witch_villa",
                "kattersstructures:witch_circle",
                "minecraft:swamp_hut",
                "nova_structures:mangrove_witch_hut",
                "nova_structures:dappled_witch_hut"
            ),
            SpawnMode.SANCTUARY_ALTAR,
            "trip_monogatari:item/summon/coven_chalice_summon",
            "trip_monogatari:item/map_sanctuary/witch_sister",
            "Biệt Thự / Vòng Tròn Phù Thủy (DnT / Katter)",
            "witch_kaidaia",
            Material.BREWING_STAND
        ),
        new BossEntry(
            "warped_mosco",
            "TRIP_BOSS_WARPED_MOSCO",
            BossTier.T3,
            "World T3",
            "Warped Mosco — Quái Vật Nấm Xanh",
            WORLD_NETHER,
            DIM_NETHER,
            "#trip_monogatari:boss_loc/warped_mosco",
            List.of(
                "structory_towers:nether/warped_outpost",
                "nova_structures:nether_skeleton_tower_warped",
                "nova_structures:nether_skeleton_camp_warped"
            ),
            SpawnMode.SANCTUARY_ALTAR,
            "trip_monogatari:item/summon/hemolymph_sac",
            "trip_monogatari:item/map_sanctuary/warped_mosco",
            "Tiền Đồn & Tháp Warped (Structory / DnT · Nether)",
            "warped_mosco",
            Material.WARPED_FUNGUS
        ),
        new BossEntry(
            "hullbreaker",
            "TRIP_BOSS_HULLBREAKER",
            BossTier.T4,
            "World T4",
            "Hullbreaker — Quái Vật Vực Thẳm",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/hullbreaker",
            List.of(
                "nova_structures:trident_trial_monument",
                "nova_structures:conduit_ruin",
                "hopo:underwater/underwater_city",
                "kattersstructures:deep_blue_city",
                "minecraft:monument"
            ),
            SpawnMode.SANCTUARY_ALTAR,
            "trip_monogatari:item/summon/abyssal_pearl_summon",
            "trip_monogatari:item/map_sanctuary/hullbreaker",
            "Đền Đinh Ba / Thành Phố Biển Sâu (DnT / Hopo / Katter)",
            "hullbreaker",
            Material.HEART_OF_THE_SEA
        ),
        new BossEntry(
            "tremorzilla",
            "TRIP_BOSS_TREMORZILLA",
            BossTier.T4,
            "World T4",
            "Tremorzilla — Quái Thú Hạt Nhân",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/tremorzilla",
            List.of(
                "trip_monogatari:tremorzilla_arena",
                "nova_structures:badlands_miner_outpost"
            ),
            SpawnMode.SANCTUARY_ALTAR,
            "trip_monogatari:item/summon/nuclear_core_summon",
            "trip_monogatari:item/map_sanctuary/tremorzilla",
            "Đấu Trường Lò Phản Ứng Tremorzilla (29×29) / Badlands Outpost",
            "tremorzilla",
            Material.EMERALD_BLOCK
        ),
        new BossEntry(
            "void_worm",
            "TRIP_BOSS_VOID_WORM",
            BossTier.T4,
            "World T4",
            "Void Worm — Rồng Giun Hư Không",
            WORLD_END,
            DIM_END,
            "#trip_monogatari:boss_loc/void_worm",
            List.of(
                "nullscape:dragon_skeleton",
                "nullscape:rift",
                "nova_structures:end_castle",
                "stellarity:obsidian_spike"
            ),
            SpawnMode.SANCTUARY_ALTAR,
            "trip_monogatari:item/summon/mysterious_worm",
            "trip_monogatari:item/map_sanctuary/void_worm",
            "Xương Rồng Hư Vô / Vết Nứt Nullscape / Lâu Đài End (The End)",
            "void_worm",
            Material.CHORUS_FRUIT
        ),
        new BossEntry(
            "luxtructosaurus",
            "TRIP_BOSS_LUXTRUCTOSAURUS",
            BossTier.T5,
            "World T5",
            "Luxtructosaurus — Khủng Long Nhật Thực",
            WORLD_NETHER,
            DIM_NETHER,
            "#trip_monogatari:boss_loc/luxtructosaurus",
            List.of(
                "incendium:infernal_altar",
                "incendium:forbidden_castle",
                "incendium:nether_reactor"
            ),
            SpawnMode.SANCTUARY_ALTAR,
            "trip_monogatari:item/summon/amber_curiosity_summon",
            "trip_monogatari:item/map_sanctuary/luxtructosaurus",
            "Bàn Tế Địa Ngục / Thành Cấm Địa / Lò Nether (Incendium)",
            "luxtructosaurus",
            Material.BLAZE_POWDER
        ),

        // =========================================================================
        // 14 NATURAL STRUCTURE GUARDIAN BOSSES (Zero-Tick Structure Discovery)
        // =========================================================================
        new BossEntry(
            "mimic",
            "TRIP_BOSS_MIMIC",
            BossTier.T1,
            "Mini T1",
            "Mimic — Rương Quái Ăn Thịt",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/mimic",
            List.of(
                "towns_and_towers:mimic_desert",
                "minecraft:jungle_pyramid",
                "nova_structures:jungle_ruins",
                "nova_structures:desert_ruins",
                "kattersstructures:better_vanilla_dungeon"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Đền Rừng / Di Tích Sa Mạc / Mimic Desert / Hầm Ngục",
            "mimic",
            Material.CHEST
        ),
        new BossEntry(
            "royal_guard",
            "TRIP_BOSS_ROYAL_GUARD",
            BossTier.T2,
            "Mini T2",
            "Royal Guard — Vệ Binh Hoàng Gia",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/royal_guard",
            List.of(
                "nova_structures:illager_manor",
                "nova_structures:illager_barracks",
                "minecraft:mansion",
                "minecraft:pillager_outpost"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Dinh Thự Illager Manor / Woodland Mansion / Doanh Trại",
            "royal_guard",
            Material.SHIELD
        ),
        new BossEntry(
            "fair_challenger",
            "TRIP_BOSS_FAIR_CHALLENGER",
            BossTier.T2,
            "Mini T2",
            "Fair Challenger — Vị Vua Sa Ngã",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/fair_challenger",
            List.of(
                "nova_structures:lone_citadel",
                "nova_structures:stray_fort",
                "structory:northern_ruin",
                "terralith:underground/frosted_dungeon"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Thành Cổ Cô Độc Tuyết (Lone Citadel) / Pháo Đài Tuyết",
            "fair_challenger",
            Material.DIAMOND_SWORD
        ),
        new BossEntry(
            "the_immortal",
            "TRIP_BOSS_THE_IMMORTAL",
            BossTier.T2,
            "Dungeon T2",
            "The Immortal — Bất Tử Cổ Mộ",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/the_immortal",
            List.of(
                "nova_structures:catacomb",
                "nova_structures:undead_crypt",
                "explorify:mausoleum",
                "kattersstructures:graveyard"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Hầm Mộ Catacomb / Undead Crypt / Lăng Mộ Mausoleum",
            "the_immortal",
            Material.SOUL_LANTERN
        ),
        new BossEntry(
            "mega_knight",
            "TRIP_BOSS_MEGA_KNIGHT",
            BossTier.T2,
            "Raid T2",
            "Mega Knight — Hắc Kỵ Sĩ",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/mega_knight",
            List.of(
                "kattersstructures:skyhold",
                "nova_structures:illager_hideout",
                "nova_structures:remnant_taiga_castle",
                "kattersstructures:armory"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Pháo Đài Mây Skyhold / Căn Cứ Illager Hideout / Lâu Đài Taiga",
            "mega_knight",
            Material.NETHERITE_AXE
        ),
        new BossEntry(
            "grimgar_bugbear",
            "TRIP_BOSS_GRIMGAR",
            BossTier.T2,
            "Dungeon T2",
            "Grimgar — Chiến Tướng Hung Tàn",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/grimgar_bugbear",
            List.of(
                "nova_structures:toxic_lair",
                "explorify:dark_forest_settlement",
                "nova_structures:illager_camp",
                "nova_structures:illager_treehouse"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Trại Rừng Đen / Hang Độc Toxic Lair / Nhà Cây Illager",
            "grimgar_bugbear",
            Material.IRON_AXE
        ),
        new BossEntry(
            "redstone_golem",
            "TRIP_BOSS_REDSTONE_GOLEM",
            BossTier.T2,
            "Raid T2",
            "Redstone Golem — Cỗ Máy Hủy Diệt",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/redstone_golem",
            List.of(
                "kattersstructures:deep_blue_labs",
                "structory_towers:engineer_tower",
                "nova_structures:shrine_combat_tier_4",
                "nova_structures:shrine_combat_tier_5"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Phòng Thí Nghiệm Biển Sâu / Tháp Kỹ Sư / Đền Chiến Đấu T4–T5",
            "redstone_golem",
            Material.REDSTONE_BLOCK
        ),
        new BossEntry(
            "farseer",
            "TRIP_BOSS_FARSEER",
            BossTier.T3,
            "Mini T3",
            "Farseer — Nhà Tiên Tri Hư Không",
            WORLD_END,
            DIM_END,
            "#trip_monogatari:boss_loc/farseer",
            List.of(
                "nova_structures:end_lighthouse",
                "structory_towers:end/end_tower",
                "stellarity:chapel_of_light",
                "explorify:end_shipwreck"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Hải Đăng The End / Tháp End / Nhà Nguyện Ánh Sáng (The End)",
            "farseer",
            Material.ENDER_EYE
        ),
        new BossEntry(
            "magnetron",
            "TRIP_BOSS_MAGNETRON",
            BossTier.T3,
            "Mini T3",
            "Magnetron — Khổng Lồ Từ Trường",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/magnetron",
            List.of(
                "hopo:mineshaft/deepslate_mineshaft",
                "hopo:mineshaft/biomes/sulfur_mineshaft",
                "terralith:underground/mining_outpost",
                "nova_structures:cave_chamber_dungeon_colony"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Hầm Mỏ Deepslate / Sulfur Hopo / Tiền Đồn Khai Mỏ",
            "magnetron",
            Material.LIGHTNING_ROD
        ),
        new BossEntry(
            "morbex_feared",
            "TRIP_BOSS_MORBEX",
            BossTier.T3,
            "Dungeon T3",
            "Morbex — Tử Linh Pháp Sư",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/morbex_feared",
            List.of(
                "kattersstructures:magic_tower",
                "structory_towers:wizard_tower",
                "terralith:mage_complex",
                "terralith:mage_tower",
                "nova_structures:pale_residence"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Tháp Pháp Sư (Katter / Structory / Terralith) / Pale Residence",
            "morbex_feared",
            Material.AMETHYST_SHARD
        ),
        new BossEntry(
            "blighted_marrow",
            "TRIP_BOSS_BLIGHTED_MARROW",
            BossTier.T3,
            "Dungeon T3",
            "The Blighted Marrow — Tướng Xương Dịch Bệnh",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/blighted_marrow",
            List.of(
                "nova_structures:creeping_crypt",
                "nova_structures:bogged_camp",
                "minecraft:stronghold"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Hầm Mộ Dịch Bệnh (Creeping Crypt) / Stronghold / Trại Đầm Lầy",
            "blighted_marrow",
            Material.WITHER_SKELETON_SKULL
        ),
        new BossEntry(
            "blazing_devil",
            "TRIP_BOSS_BLAZING_DEVIL",
            BossTier.T3,
            "Dungeon T3",
            "Blazing Devil — Ác Quỷ Rực Cháy",
            WORLD_NETHER,
            DIM_NETHER,
            "#trip_monogatari:boss_loc/blazing_devil",
            List.of(
                "minecraft:fortress",
                "nova_structures:nether_keep",
                "incendium:sanctum",
                "incendium:pipeline"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Pháo Đài Nether / Nether Keep / Sanctum Incendium (Nether)",
            "blazing_devil",
            Material.BLAZE_ROD
        ),
        new BossEntry(
            "master_samurai",
            "TRIP_BOSS_SHOGUN",
            BossTier.T3,
            "Raid T3",
            "Shogun — Kiếm Thánh",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/master_samurai",
            List.of(
                "structory_towers:sacred_relic_temple",
                "nova_structures:shrine_combat_tier_6",
                "structory_towers:ancient_temple",
                "towns_and_towers:exclusives/pillager_outpost_oriental"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Đền Thánh Tích / Đền Chiến Đấu T6 / Tháp Phương Đông",
            "master_samurai",
            Material.NETHERITE_SWORD
        ),
        new BossEntry(
            "forsaken",
            "TRIP_BOSS_THE_FORSAKEN",
            BossTier.T4,
            "Dungeon T4",
            "The Forsaken — Ác Ma Hắc Ám",
            WORLD_OVERWORLD,
            DIM_OVERWORLD,
            "#trip_monogatari:boss_loc/forsaken",
            List.of(
                "minecraft:ancient_city",
                "nova_structures:sealing_halls",
                "explorify:black_spiral"
            ),
            SpawnMode.STRUCTURE_DISCOVERY,
            null,
            null,
            "Thành Cổ Ancient City (DnT Overhaul) / Đại Điện Phong Ấn",
            "forsaken",
            Material.SCULK_SHRIEKER
        )
    );

    private static final List<BossEntry> SANCTUARY_ALTARS = ALL_BOSSES.stream()
        .filter(e -> e.spawnMode() == SpawnMode.SANCTUARY_ALTAR)
        .toList();

    private static final List<BossEntry> STRUCTURE_GUARDIANS = ALL_BOSSES.stream()
        .filter(e -> e.spawnMode() == SpawnMode.STRUCTURE_DISCOVERY)
        .toList();

    private static final List<String> ALL_BOSS_IDS = ALL_BOSSES.stream()
        .map(BossEntry::bossId)
        .toList();

    private static final Map<String, BossEntry> LOOKUP;

    static {
        Map<String, BossEntry> map = new LinkedHashMap<>();
        for (BossEntry e : ALL_BOSSES) {
            map.put(e.bossId().toLowerCase(Locale.ROOT), e);
            map.put(e.mythicId().toLowerCase(Locale.ROOT), e);
            map.put(e.vfxBossId().toLowerCase(Locale.ROOT), e);
        }
        // Friendly tester aliases
        putAlias(map, "shogun", "master_samurai");
        putAlias(map, "grimgar", "grimgar_bugbear");
        putAlias(map, "morbex", "morbex_feared");
        putAlias(map, "the_forsaken", "forsaken");
        putAlias(map, "witch_sisters", "witch_sister");
        putAlias(map, "witch_malificaia", "witch_sister");
        putAlias(map, "witch_sylvanaia", "witch_sister");
        putAlias(map, "trip_boss_witch_malificaia", "witch_sister");
        putAlias(map, "trip_boss_witch_sylvanaia", "witch_sister");
        LOOKUP = Collections.unmodifiableMap(map);
    }

    private static void putAlias(Map<String, BossEntry> map, String alias, String targetBossId) {
        BossEntry target = map.get(targetBossId);
        if (target != null) {
            map.put(alias.toLowerCase(Locale.ROOT), target);
        }
    }

    private BossLocationCatalog() {}

    public static List<BossEntry> all() {
        return ALL_BOSSES;
    }

    public static List<BossEntry> sanctuaryAltars() {
        return SANCTUARY_ALTARS;
    }

    public static List<BossEntry> structureGuardians() {
        return STRUCTURE_GUARDIANS;
    }

    public static List<String> allBossIds() {
        return ALL_BOSS_IDS;
    }

    public static Optional<BossEntry> find(String rawQuery) {
        if (rawQuery == null || rawQuery.isBlank()) {
            return Optional.empty();
        }
        String norm = rawQuery.trim().toLowerCase(Locale.ROOT);
        return Optional.ofNullable(LOOKUP.get(norm));
    }

    /**
     * Resolves exact VFX folder ID under `function/vfx/<vfxBossId>/`, preserving explicit
     * Witch Sister sister names (`witch_malificaia`, `witch_sylvanaia`) when requested.
     */
    public static Optional<String> resolveVfxBossId(String rawQuery) {
        if (rawQuery == null || rawQuery.isBlank()) {
            return Optional.empty();
        }
        String norm = rawQuery.trim().toLowerCase(Locale.ROOT);
        if ("witch_malificaia".equals(norm) || "trip_boss_witch_malificaia".equals(norm)) {
            return Optional.of("witch_malificaia");
        }
        if ("witch_sylvanaia".equals(norm) || "trip_boss_witch_sylvanaia".equals(norm)) {
            return Optional.of("witch_sylvanaia");
        }
        return find(norm).map(BossEntry::vfxBossId);
    }
}
