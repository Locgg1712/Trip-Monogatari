#!/usr/bin/env python3
"""
Step 4B Builder — Worldgen Tremorzilla Arena + 6 Non-Craftable Sanctuary Summon Altars + 14 Structure Guardian Bosses (MC 26.3).

Zero-Command Boss Progression:
1. Custom Outdoor Worldgen Structure `trip_monogatari:tremorzilla_arena` (29x12x29 Gzipped NBT):
   - Circular Volcanic Nuclear Reactor Arena with 4 open entry gates, 4 oxidized-copper reactor pylons,
     glowing magma conduits, and a central crying-obsidian Summon Pedestal for Godzilla-scale Tremorzilla!
2. 6 Dedicated Boss Summon Altars bound to World Structures (CANNOT be crafted!):
   - Witch Sisters      -> DnT Witch Villa / Katter Witch Circle / Swamp Hut Overhaul
   - Warped Mosco       -> Structory Warped Outpost / DnT Nether Warped Tower & Camp
   - Hullbreaker        -> DnT Trident Trial Monument / Conduit Ruin / Hopo Underwater City / Katter Deep Blue City
   - Tremorzilla        -> Trip Monogatari Tremorzilla Arena (29x29!) / DnT Badlands Miner Outpost
   - Void Worm          -> Nullscape Dragon Skeleton / Nullscape Rift / DnT End Castle / Stellarity Obsidian Spike
   - Luxtructosaurus    -> Incendium Infernal Altar / Forbidden Castle / Nether Reactor
   Toss (Q) the matching 3x3 Summon Relic onto that Boss's Sanctuary Altar -> 3-second ritual -> Boss spawns!
   Also generates 6 Explorer Map loot tables (`item/map_sanctuary/<boss_id>`) pointing directly to each sanctuary!
3. 14 Natural Bosses bound Zero-Tick to their exact themed Mega-Structures across all 24 installed datapacks
   (each structure claims a permanent marker so it spawns its Guardian Boss ONCE — zero wild spam!).
"""
from __future__ import annotations

import gzip
import json
import math
import struct
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
DP = ROOT / "datapack" / "trip_monogatari"
NS = "trip_monogatari"


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


# ==============================================================================
# MINIMAL PURE-PYTHON MINECRAFT NBT BINARY WRITER (for 26.3 Structure .nbt)
# ==============================================================================
TAG_END = 0
TAG_BYTE = 1
TAG_SHORT = 2
TAG_INT = 3
TAG_LONG = 4
TAG_FLOAT = 5
TAG_DOUBLE = 6
TAG_BYTE_ARRAY = 7
TAG_STRING = 8
TAG_LIST = 9
TAG_COMPOUND = 10


def _nbt_str(s: str) -> bytes:
    b = s.encode("utf-8")
    return struct.pack(">H", len(b)) + b


def _nbt_payload(tag_type: int, val) -> bytes:
    if tag_type == TAG_BYTE:
        return struct.pack(">b", val)
    if tag_type == TAG_SHORT:
        return struct.pack(">h", val)
    if tag_type == TAG_INT:
        return struct.pack(">i", val)
    if tag_type == TAG_LONG:
        return struct.pack(">q", val)
    if tag_type == TAG_FLOAT:
        return struct.pack(">f", val)
    if tag_type == TAG_DOUBLE:
        return struct.pack(">d", val)
    if tag_type == TAG_STRING:
        return _nbt_str(val)
    if tag_type == TAG_LIST:
        elem_type, items = val
        out = bytearray(struct.pack(">bi", elem_type, len(items)))
        for it in items:
            out.extend(_nbt_payload(elem_type, it))
        return bytes(out)
    if tag_type == TAG_COMPOUND:
        out = bytearray()
        for k, (tt, v) in val.items():
            out.append(tt)
            out.extend(_nbt_str(k))
            out.extend(_nbt_payload(tt, v))
        out.append(TAG_END)
        return bytes(out)
    raise ValueError(f"Unsupported NBT tag: {tag_type}")


def write_nbt_gz(path: Path, root_compound: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = bytes([TAG_COMPOUND]) + _nbt_str("") + _nbt_payload(TAG_COMPOUND, root_compound)
    with gzip.open(path, "wb") as f:
        f.write(raw)


# ==============================================================================
# 1. BUILD 29x12x29 OUTDOOR TREMORZILLA NUCLEAR REACTOR ARENA (.nbt + WORLDGEN)
# ==============================================================================
def build_tremorzilla_arena_nbt() -> None:
    W, H, D = 29, 12, 29
    cx, cz = 14, 14

    palette_list: list[tuple[str, dict[str, str]]] = []
    palette_idx: dict[tuple[str, tuple[tuple[str, str], ...]], int] = {}

    def get_state(name: str, props: dict[str, str] | None = None) -> int:
        props = props or {}
        key = (name, tuple(sorted(props.items())))
        if key not in palette_idx:
            palette_idx[key] = len(palette_list)
            palette_list.append((name, props))
        return palette_idx[key]

    blocks: dict[tuple[int, int, int], int] = {}

    def set_b(x: int, y: int, z: int, name: str, props: dict[str, str] | None = None) -> None:
        if 0 <= x < W and 0 <= y < H and 0 <= z < D:
            blocks[(x, y, z)] = get_state(name, props)

    # Clear entire interior cylinder to air first so hills don't clip inside the arena!
    for x in range(W):
        for z in range(D):
            dx, dz = x - cx, z - cz
            dist = math.hypot(dx, dz)
            if dist <= 13.6:
                for y in range(2, H):
                    set_b(x, y, z, "minecraft:air")

            # Circular Arena Floor (y=0 foundation, y=1 fighting floor)
            if dist <= 13.4:
                set_b(x, 0, z, "minecraft:cobbled_deepslate")
                if dist <= 2.3:
                    set_b(x, 1, z, "minecraft:polished_blackstone_bricks")
                elif abs(dx) == 0 or abs(dz) == 0:
                    # 4 Cardinal glowing reactor conduits
                    set_b(x, 1, z, "minecraft:oxidized_cut_copper" if int(dist) % 2 == 0 else "minecraft:magma_block")
                elif abs(abs(dx) - abs(dz)) <= 0 and dist <= 10.5:
                    # 4 Diagonal basalt power ribs
                    set_b(x, 1, z, "minecraft:polished_basalt")
                elif (x + z) % 5 == 0 and dist <= 11.2:
                    set_b(x, 1, z, "minecraft:deepslate_bricks")
                else:
                    set_b(x, 1, z, "minecraft:deepslate_tiles")

            # Jagged Outer Volcanic Rim Wall with 4 Wide Open Gates (N/S/E/W, width 5b)
            if 11.8 <= dist <= 13.4:
                in_gate = abs(dx) <= 2 or abs(dz) <= 2
                if not in_gate:
                    wall_h = 3 + ((x * 7 + z * 13) % 3)  # jagged height 3..5
                    for y in range(2, min(2 + wall_h, H)):
                        blk = "minecraft:blackstone" if y == 2 else ("minecraft:cobbled_deepslate" if y < 4 else "minecraft:basalt")
                        set_b(x, y, z, blk)
                    if (x + z) % 4 == 0:
                        set_b(x, 2, z, "minecraft:gilded_blackstone")

    # 4 Towering Nuclear Reactor Pylons at NE, NW, SE, SW
    for px, pz in [(6, 6), (22, 6), (6, 22), (22, 22)]:
        for ox in (-1, 0, 1):
            for oz in (-1, 0, 1):
                set_b(px + ox, 2, pz + oz, "minecraft:polished_deepslate")
                if abs(ox) + abs(oz) == 1:
                    set_b(px + ox, 3, pz + oz, "minecraft:oxidized_cut_copper")
        for y in range(3, 10):
            if y in (4, 6, 8):
                set_b(px, y, pz, "minecraft:sea_lantern")
                for ox, oz in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    set_b(px + ox, y, pz + oz, "minecraft:iron_bars")
            else:
                set_b(px, y, pz, "minecraft:crying_obsidian" if y == 9 else "minecraft:oxidized_copper")
        set_b(px, 10, pz, "minecraft:lightning_rod", {"facing": "up"})

    # Center Tremorzilla Summon Pedestal (14, 2, 14)
    for ox, oz in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        set_b(cx + ox, 2, cz + oz, "minecraft:gilded_blackstone")
    for ox, oz in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        set_b(cx + ox, 1, cz + oz, "minecraft:magma_block")
    set_b(cx, 2, cz, "minecraft:crying_obsidian")

    # Convert to Minecraft Structure NBT format (DataVersion 3463 -> cleanly DataFixed on 26.3!)
    nbt_palette = []
    for name, props in palette_list:
        entry = {"Name": (TAG_STRING, name)}
        if props:
            entry["Properties"] = (TAG_COMPOUND, {k: (TAG_STRING, v) for k, v in props.items()})
        nbt_palette.append(entry)

    nbt_blocks = []
    for (x, y, z), state in sorted(blocks.items()):
        nbt_blocks.append(
            {
                "pos": (TAG_LIST, (TAG_INT, [x, y, z])),
                "state": (TAG_INT, state),
            }
        )

    # Bake central Summon Altar marker at exact center pedestal (14.5, 3.0, 14.5)!
    nbt_entities = [
        {
            "blockPos": (TAG_LIST, (TAG_INT, [cx, 3, cz])),
            "pos": (TAG_LIST, (TAG_DOUBLE, [cx + 0.5, 3.0, cz + 0.5])),
            "nbt": (
                TAG_COMPOUND,
                {
                    "id": (TAG_STRING, "minecraft:marker"),
                    "Tags": (
                        TAG_LIST,
                        (
                            TAG_STRING,
                            [
                                "tm.marker",
                                "tm.summon_altar",
                                "tm.sa_tremorzilla",
                                "tm.sa_needs_visual",
                                "smithed.entity",
                            ],
                        ),
                    ),
                },
            ),
        }
    ]

    root = {
        "DataVersion": (TAG_INT, 3463),
        "size": (TAG_LIST, (TAG_INT, [W, H, D])),
        "palette": (TAG_LIST, (TAG_COMPOUND, nbt_palette)),
        "blocks": (TAG_LIST, (TAG_COMPOUND, nbt_blocks)),
        "entities": (TAG_LIST, (TAG_COMPOUND, nbt_entities)),
    }

    write_nbt_gz(DP / f"data/{NS}/structure/tremorzilla_arena.nbt", root)

    # Worldgen JSONs for `trip_monogatari:tremorzilla_arena`
    write_json(
        DP / f"data/{NS}/tags/worldgen/biome/has_structure/tremorzilla_arena.json",
        {
            "replace": False,
            "values": [
                "#minecraft:is_badlands",
                "#minecraft:is_mountain",
                "#minecraft:is_savanna",
                "minecraft:stony_peaks",
                "minecraft:windswept_hills",
                "minecraft:windswept_gravelly_hills",
                {"id": "terralith:volcanic_peaks", "required": False},
                {"id": "terralith:volcanic_crater", "required": False},
                {"id": "terralith:caldera", "required": False},
                {"id": "terralith:yellowstone", "required": False},
                {"id": "terralith:rocky_mountains", "required": False},
            ],
        },
    )
    write_json(
        DP / f"data/{NS}/worldgen/template_pool/tremorzilla_arena.json",
        {
            "name": f"{NS}:tremorzilla_arena",
            "fallback": "minecraft:empty",
            "elements": [
                {
                    "weight": 1,
                    "element": {
                        "location": f"{NS}:tremorzilla_arena",
                        "processors": "minecraft:empty",
                        "projection": "rigid",
                        "element_type": "minecraft:single_pool_element",
                    },
                }
            ],
        },
    )
    write_json(
        DP / f"data/{NS}/worldgen/structure/tremorzilla_arena.json",
        {
            "type": "minecraft:jigsaw",
            "biomes": f"#{NS}:has_structure/tremorzilla_arena",
            "spawn_overrides": {},
            "start_pool": f"{NS}:tremorzilla_arena",
            "size": 1,
            "step": "surface_structures",
            "terrain_adaptation": "beard_thin",
            "start_height": {"absolute": -1},
            "project_start_to_heightmap": "WORLD_SURFACE_WG",
            "max_distance_from_center": 48,
            "use_expansion_hack": False,
        },
    )
    write_json(
        DP / f"data/{NS}/worldgen/structure_set/tremorzilla_arena.json",
        {
            "structures": [{"structure": f"{NS}:tremorzilla_arena", "weight": 1}],
            "placement": {
                "type": "minecraft:random_spread",
                "spacing": 44,
                "separation": 18,
                "salt": 73918245,
            },
        },
    )


# ==============================================================================
# 2. 6 NON-CRAFTABLE WORLD BOSS SUMMON ALTARS (BOUND TO REAL STRUCTURES!)
# ==============================================================================
SUMMON_ALTARS: list[dict] = [
    {
        "boss_id": "witch_sister",
        "mm_id": "TRIP_BOSS_WITCH_KAIDAIA",
        "title": "Tam Tỷ Phù Thủy (Witch Sisters)",
        "color": "#C084FC",
        "relic_name": "Chén Độc Tam Tỷ",
        "relic_item_id": "summon_coven_chalice_summon",
        "display_item": "minecraft:fermented_spider_eye",
        "pedestal_block": "minecraft:crying_obsidian",
        "particle": "minecraft:witch",
        "sanctuary_name": "Biệt Thự / Vòng Tròn Phù Thủy (DnT / Katter)",
        "structures": [
            "nova_structures:witch_villa",
            "kattersstructures:witch_circle",
            "minecraft:swamp_hut",
            "nova_structures:mangrove_witch_hut",
            "nova_structures:dappled_witch_hut",
        ],
    },
    {
        "boss_id": "warped_mosco",
        "mm_id": "TRIP_BOSS_WARPED_MOSCO",
        "title": "Warped Mosco — Quái Vật Nấm Xanh",
        "color": "#2DD4BF",
        "relic_name": "Túi Máu Warped",
        "relic_item_id": "summon_hemolymph_sac",
        "display_item": "minecraft:magma_cream",
        "pedestal_block": "minecraft:crying_obsidian",
        "particle": "minecraft:warped_spore",
        "sanctuary_name": "Tiền Đồn & Tháp Warped (Structory / DnT · Nether)",
        "structures": [
            "structory_towers:nether/warped_outpost",
            "nova_structures:nether_skeleton_tower_warped",
            "nova_structures:nether_skeleton_camp_warped",
        ],
    },
    {
        "boss_id": "hullbreaker",
        "mm_id": "TRIP_BOSS_HULLBREAKER",
        "title": "Hullbreaker — Quái Vật Vực Thẳm",
        "color": "#38BDF8",
        "relic_name": "Ngọc Trai Vực Thẳm",
        "relic_item_id": "summon_abyssal_pearl_summon",
        "display_item": "minecraft:heart_of_the_sea",
        "pedestal_block": "minecraft:dark_prismarine",
        "particle": "minecraft:bubble_pop",
        "sanctuary_name": "Đền Đinh Ba / Thành Phố Biển Sâu (DnT / Hopo / Katter)",
        "structures": [
            "nova_structures:trident_trial_monument",
            "nova_structures:conduit_ruin",
            "hopo:underwater/underwater_city",
            "kattersstructures:deep_blue_city",
            "minecraft:monument",
        ],
    },
    {
        "boss_id": "tremorzilla",
        "mm_id": "TRIP_BOSS_TREMORZILLA",
        "title": "Tremorzilla — Quái Thú Hạt Nhân",
        "color": "#4ADE80",
        "relic_name": "Lõi Hạt Nhân Sơ Khai",
        "relic_item_id": "summon_nuclear_core_summon",
        "display_item": "minecraft:emerald",
        "pedestal_block": "minecraft:crying_obsidian",
        "particle": "minecraft:soul_fire_flame",
        "sanctuary_name": "Đấu Trường Lò Phản Ứng Tremorzilla (29×29 Ngoài Trời) / Badlands Outpost",
        "structures": [
            f"{NS}:tremorzilla_arena",
            "nova_structures:badlands_miner_outpost",
        ],
    },
    {
        "boss_id": "void_worm",
        "mm_id": "TRIP_BOSS_VOID_WORM",
        "title": "Void Worm — Rồng Giun Hư Không",
        "color": "#A855F7",
        "relic_name": "Ấu Trùng Hư Không",
        "relic_item_id": "summon_mysterious_worm",
        "display_item": "minecraft:chorus_fruit",
        "pedestal_block": "minecraft:crying_obsidian",
        "particle": "minecraft:portal",
        "sanctuary_name": "Xương Rồng Hư Vô / Vết Nứt Nullscape / Lâu Đài End (The End)",
        "structures": [
            "nullscape:dragon_skeleton",
            "nullscape:rift",
            "nova_structures:end_castle",
            "stellarity:obsidian_spike",
        ],
    },
    {
        "boss_id": "luxtructosaurus",
        "mm_id": "TRIP_BOSS_LUXTRUCTOSAURUS",
        "title": "Luxtructosaurus — Khủng Long Nhật Thực (Tier 5)",
        "color": "#F97316",
        "relic_name": "Hổ Phách Cổ Đại",
        "relic_item_id": "summon_amber_curiosity_summon",
        "display_item": "minecraft:blaze_powder",
        "pedestal_block": "minecraft:gilded_blackstone",
        "particle": "minecraft:flame",
        "sanctuary_name": "Bàn Tế Địa Ngục / Thành Cấm Địa / Lò Nether (Incendium)",
        "structures": [
            "incendium:infernal_altar",
            "incendium:forbidden_castle",
            "incendium:nether_reactor",
        ],
    },
]


# ==============================================================================
# 3. 14 NATURAL STRUCTURE GUARDIAN BOSSES (ZERO-TICK, 1 BOSS PER STRUCTURE!)
# ==============================================================================
STRUCTURE_GUARDIANS: list[dict] = [
    {
        "boss_id": "mimic",
        "mm_id": "TRIP_BOSS_MIMIC",
        "title": "Mimic — Rương Quái Ăn Thịt",
        "color": "#F59E0B",
        "loc_label": "Đền Rừng / Di Tích Sa Mạc / Mimic Desert / Hầm Ngục",
        "structures": [
            "towns_and_towers:mimic_desert",
            "minecraft:jungle_pyramid",
            "nova_structures:jungle_ruins",
            "nova_structures:desert_ruins",
            "kattersstructures:better_vanilla_dungeon",
        ],
    },
    {
        "boss_id": "royal_guard",
        "mm_id": "TRIP_BOSS_ROYAL_GUARD",
        "title": "Royal Guard — Vệ Binh Hoàng Gia",
        "color": "#EAB308",
        "loc_label": "Dinh Thự Illager Manor / Woodland Mansion / Doanh Trại",
        "structures": [
            "nova_structures:illager_manor",
            "nova_structures:illager_barracks",
            "minecraft:mansion",
            "minecraft:pillager_outpost",
        ],
    },
    {
        "boss_id": "fair_challenger",
        "mm_id": "TRIP_BOSS_FAIR_CHALLENGER",
        "title": "Fair Challenger — Vị Vua Sa Ngã",
        "color": "#6AE4FF",
        "loc_label": "Thành Cổ Cô Độc Tuyết (Lone Citadel) / Pháo Đài Tuyết",
        "structures": [
            "nova_structures:lone_citadel",
            "nova_structures:stray_fort",
            "structory:northern_ruin",
            "terralith:underground/frosted_dungeon",
        ],
    },
    {
        "boss_id": "farseer",
        "mm_id": "TRIP_BOSS_FARSEER",
        "title": "Farseer — Nhà Tiên Tri Hư Không",
        "color": "#C084FC",
        "loc_label": "Hải Đăng The End / Tháp End / Nhà Nguyện Ánh Sáng",
        "structures": [
            "nova_structures:end_lighthouse",
            "structory_towers:end/end_tower",
            "stellarity:chapel_of_light",
            "explorify:end_shipwreck",
        ],
    },
    {
        "boss_id": "magnetron",
        "mm_id": "TRIP_BOSS_MAGNETRON",
        "title": "Magnetron — Khổng Lồ Từ Trường",
        "color": "#38BDF8",
        "loc_label": "Hầm Mỏ Deepslate / Sulfur Hopo / Tiền Đồn Khai Mỏ",
        "structures": [
            "hopo:mineshaft/deepslate_mineshaft",
            "hopo:mineshaft/biomes/sulfur_mineshaft",
            "terralith:underground/mining_outpost",
            "nova_structures:cave_chamber_dungeon_colony",
        ],
    },
    {
        "boss_id": "the_immortal",
        "mm_id": "TRIP_BOSS_THE_IMMORTAL",
        "title": "The Immortal — Bất Tử Cổ Mộ",
        "color": "#4ADE80",
        "loc_label": "Hầm Mộ Catacomb / Undead Crypt / Lăng Mộ Mausoleum",
        "structures": [
            "nova_structures:catacomb",
            "nova_structures:undead_crypt",
            "explorify:mausoleum",
            "kattersstructures:graveyard",
        ],
    },
    {
        "boss_id": "mega_knight",
        "mm_id": "TRIP_BOSS_MEGA_KNIGHT",
        "title": "Mega Knight — Hắc Kỵ Sĩ",
        "color": "#60A5FA",
        "loc_label": "Pháo Đài Mây Skyhold / Căn Cứ Illager Hideout / Lâu Đài Taiga",
        "structures": [
            "kattersstructures:skyhold",
            "nova_structures:illager_hideout",
            "nova_structures:remnant_taiga_castle",
            "kattersstructures:armory",
        ],
    },
    {
        "boss_id": "grimgar_bugbear",
        "mm_id": "TRIP_BOSS_GRIMGAR",
        "title": "Grimgar — Chiến Tướng Hung Tàn",
        "color": "#D97706",
        "loc_label": "Trại Rừng Đen / Hang Độc Toxic Lair / Nhà Cây Illager",
        "structures": [
            "nova_structures:toxic_lair",
            "explorify:dark_forest_settlement",
            "nova_structures:illager_camp",
            "nova_structures:illager_treehouse",
        ],
    },
    {
        "boss_id": "morbex_feared",
        "mm_id": "TRIP_BOSS_MORBEX",
        "title": "Morbex — Tử Linh Pháp Sư",
        "color": "#9333EA",
        "loc_label": "Tháp Pháp Sư (Katter / Structory / Terralith) / Pale Residence",
        "structures": [
            "kattersstructures:magic_tower",
            "structory_towers:wizard_tower",
            "terralith:mage_complex",
            "terralith:mage_tower",
            "nova_structures:pale_residence",
        ],
    },
    {
        "boss_id": "blighted_marrow",
        "mm_id": "TRIP_BOSS_BLIGHTED_MARROW",
        "title": "The Blighted Marrow — Tướng Xương Dịch Bệnh",
        "color": "#84CC16",
        "loc_label": "Hầm Mộ Dịch Bệnh (Creeping Crypt) / Stronghold / Trại Đầm Lầy",
        "structures": [
            "nova_structures:creeping_crypt",
            "nova_structures:bogged_camp",
            "minecraft:stronghold",
        ],
    },
    {
        "boss_id": "redstone_golem",
        "mm_id": "TRIP_BOSS_REDSTONE_GOLEM",
        "title": "Redstone Golem — Cỗ Máy Hủy Diệt",
        "color": "#EF4444",
        "loc_label": "Phòng Thí Nghiệm Biển Sâu / Tháp Kỹ Sư / Đền Chiến Đấu T4–T5",
        "structures": [
            "kattersstructures:deep_blue_labs",
            "structory_towers:engineer_tower",
            "nova_structures:shrine_combat_tier_4",
            "nova_structures:shrine_combat_tier_5",
        ],
    },
    {
        "boss_id": "blazing_devil",
        "mm_id": "TRIP_BOSS_BLAZING_DEVIL",
        "title": "Blazing Devil — Ác Quỷ Rực Cháy",
        "color": "#EA580C",
        "loc_label": "Pháo Đài Nether / Nether Keep / Sanctum Incendium",
        "structures": [
            "minecraft:fortress",
            "nova_structures:nether_keep",
            "incendium:sanctum",
            "incendium:pipeline",
        ],
    },
    {
        "boss_id": "master_samurai",
        "mm_id": "TRIP_BOSS_SHOGUN",
        "title": "Shogun — Kiếm Thánh",
        "color": "#FACC15",
        "loc_label": "Đền Thánh Tích / Đền Chiến Đấu T6 / Tháp Phương Đông",
        "structures": [
            "structory_towers:sacred_relic_temple",
            "nova_structures:shrine_combat_tier_6",
            "structory_towers:ancient_temple",
            "towns_and_towers:exclusives/pillager_outpost_oriental",
        ],
    },
    {
        "boss_id": "forsaken",
        "mm_id": "TRIP_BOSS_THE_FORSAKEN",
        "title": "The Forsaken — Ác Ma Hắc Ám",
        "color": "#6366F1",
        "loc_label": "Thành Cổ Ancient City (DnT Overhaul) / Đại Điện Phong Ấn",
        "structures": [
            "minecraft:ancient_city",
            "nova_structures:sealing_halls",
            "explorify:black_spiral",
        ],
    },
]


def make_struct_tag(boss_id: str, structs: list[str]) -> None:
    vals = []
    for s in structs:
        if s.startswith(f"{NS}:"):
            vals.append(s)
        else:
            vals.append({"id": s, "required": False})
    write_json(
        DP / f"data/{NS}/tags/worldgen/structure/boss_loc/{boss_id}.json",
        {"replace": False, "values": vals},
    )


def make_location_adv(adv_name: str, boss_id: str, reward_fn: str) -> None:
    write_json(
        DP / f"data/{NS}/advancement/event/{adv_name}.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "in_structure": {
                    "trigger": "minecraft:location",
                    "conditions": {
                        "player": {
                            "type": "minecraft:entity_properties",
                            "entity": "this",
                            "predicate": {
                                "minecraft:location": {
                                    "structures": f"#{NS}:boss_loc/{boss_id}"
                                }
                            },
                        }
                    },
                }
            },
            "rewards": {"function": reward_fn},
        },
    )


def main() -> int:
    # 1. Build 29x12x29 Outdoor Tremorzilla Nuclear Reactor Arena (.nbt + Worldgen JSONs)
    build_tremorzilla_arena_nbt()

    # 2. Build 6 Non-Craftable Sanctuary Summon Altars (Toss-to-Summon, 0 Commands!)
    sa_tick_checks = [
        "# Check if matching Summon Relic is tossed onto this Sanctuary Boss Summon Altar",
        "scoreboard players set #sa_used tm.misc 0",
    ]
    sa_particle_lines = []

    for sa in SUMMON_ALTARS:
        bid = sa["boss_id"]
        make_struct_tag(bid, sa["structures"])
        make_location_adv(f"loc_altar_{bid}", bid, f"{NS}:summon_altar/discover_{bid}")

        # Explorer Map leading to this Boss's Summon Sanctuary!
        write_json(
            DP / f"data/{NS}/loot_table/item/map_sanctuary/{bid}.json",
            {
                "pools": [
                    {
                        "rolls": 1,
                        "entries": [
                            {
                                "type": "minecraft:item",
                                "name": "minecraft:map",
                                "modifier": [
                                    {
                                        "type": "minecraft:exploration_map",
                                        "destination": f"{NS}:boss_loc/{bid}",
                                        "decoration": "minecraft:target_x",
                                        "zoom": 2,
                                        "search_radius": 100,
                                        "skip_existing_chunks": False,
                                    },
                                    {
                                        "type": "minecraft:set_components",
                                        "components": {
                                            "minecraft:item_name": {
                                                "text": f"Bản Đồ Đền Triệu Hồi: {sa['title']}",
                                                "color": sa["color"],
                                                "bold": True,
                                            },
                                            "minecraft:rarity": "epic",
                                            "minecraft:lore": [
                                                {"text": f"Dẫn đường tới: {sa['sanctuary_name']}", "color": "gold", "italic": False},
                                                {"text": f"Ném [{sa['relic_name']}] lên Bàn Tế tại đó để triệu hồi Boss!", "color": "gray", "italic": True},
                                            ],
                                        },
                                    },
                                ],
                            }
                        ],
                    }
                ]
            },
        )

        # Discovery function: places ONE permanent non-craftable Summon Altar in the structure
        write_text(
            DP / f"data/{NS}/function/summon_altar/discover_{bid}.mcfunction",
            f"""
# Zero-Tick Sanctuary Summon Altar Discovery for {sa['title']}
advancement revoke @s only {NS}:event/loc_altar_{bid}
execute unless entity @e[type=marker,tag=tm.sa_{bid},distance=..110] run function {NS}:summon_altar/place_{bid}
""",
        )

        # Placement function (places pedestal + marker + rotating relic + glowing floating title)
        label_json = json.dumps(
            [
                {"text": f"✦ BÀN TẾ TRIỆU HỒI: {sa['title']}\n", "color": sa["color"], "bold": True},
                {"text": f"Ném (Q) [{sa['relic_name']}] lên bệ để khai chiến!", "color": "gray"},
            ],
            ensure_ascii=False,
        )
        write_text(
            DP / f"data/{NS}/function/summon_altar/place_{bid}.mcfunction",
            f"""
# Place permanent non-craftable Sanctuary Summon Altar for {sa['title']}
execute positioned ^ ^ ^4 align xyz positioned ~0.5 ~ ~0.5 run function {NS}:summon_altar/place_exec_{bid}
""",
        )
        write_text(
            DP / f"data/{NS}/function/summon_altar/place_exec_{bid}.mcfunction",
            f"""
execute if block ~ ~ ~ #minecraft:replaceable run setblock ~ ~ ~ {sa['pedestal_block']}
execute unless block ~ ~ ~ {sa['pedestal_block']} if block ~ ~1 ~ #minecraft:replaceable run setblock ~ ~1 ~ {sa['pedestal_block']}
summon minecraft:marker ~ ~1.0 ~ {{Tags:["tm.marker","tm.summon_altar","tm.sa_{bid}","smithed.entity"]}}
summon minecraft:item_display ~ ~1.55 ~ {{Tags:["tm.sa_disp","tm.sa_disp_{bid}","smithed.entity"],item:{{id:"{sa['display_item']}",count:1}},billboard:"fixed",Glowing:1b,brightness:{{block:15,sky:15}},transformation:{{left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[0.0f,0.0f,0.0f],scale:[0.65f,0.65f,0.65f]}}}}
summon minecraft:text_display ~ ~2.45 ~ {{Tags:["tm.sa_text","tm.sa_text_{bid}","smithed.entity"],billboard:"center",background:1711276032,see_through:0b,brightness:{{block:15,sky:15}},text:{label_json}}}
particle {sa['particle']} ~ ~1.5 ~ 0.8 0.8 0.8 0.1 40 force
playsound minecraft:block.beacon.activate block @a[distance=..48] ~ ~ ~ 1.2 0.85
tellraw @a[distance=..48] [{{"text":"✦ [BÀN TẾ TRIỆU HỒI] ","color":"gold","bold":true}},{{"text":"Bạn đã phát hiện Bàn Tế của ","color":"gray"}},{{"text":"{sa['title']}","color":"{sa['color']}","bold":true}},{{"text":"! Ném (Q) ","color":"gray"}},{{"text":"{sa['relic_name']}","color":"yellow","bold":true}},{{"text":" lên bệ để khai chiến!","color":"gray"}}]
""",
        )

        # Trigger function when matching Summon Relic is tossed onto this Altar
        write_text(
            DP / f"data/{NS}/function/summon_altar/trigger_{bid}.mcfunction",
            f"""
scoreboard players set #sa_used tm.misc 1
scoreboard players set @s tm.sa_cd 300
execute as @n[type=item,distance=..1.8,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:summon_boss":"{sa['mm_id']}"}}}}}}}}] run function {NS}:altar/consume_one
summon minecraft:marker ~ ~0.5 ~ {{Tags:["tm.marker","tm.summon_ritual","tm.summon_{bid}","smithed.entity"]}}
summon minecraft:lightning_bolt ~ ~0.5 ~
particle {sa['particle']} ~ ~1.0 ~ 1.4 1.2 1.4 0.18 65 force
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 1.2 0.85
tellraw @a[distance=..64] [{{"text":"⚠ [NGHI THỨC TRIỆU HỒI] ","color":"red","bold":true}},{{"text":"Bàn Tế đang thức tỉnh ","color":"gray"}},{{"text":"{sa['title']}","color":"{sa['color']}","bold":true}},{{"text":" trong 3 giây! Hãy lùi ra đấu trường!","color":"yellow"}}]
""",
        )

        sa_tick_checks.append(
            f'execute if score #sa_used tm.misc matches 0 if entity @s[tag=tm.sa_{bid}] '
            f'if entity @e[type=item,distance=..1.8,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:summon_boss":"{sa["mm_id"]}"}}}}}}}}] '
            f'run function {NS}:summon_altar/trigger_{bid}'
        )
        sa_particle_lines.append(
            f"execute if entity @s[tag=tm.sa_{bid}] run particle {sa['particle']} ~ ~0.6 ~ 0.45 0.35 0.45 0.03 4 normal"
        )

    write_text(
        DP / f"data/{NS}/function/summon_altar/check_item.mcfunction",
        "\n".join(sa_tick_checks),
    )
    trem_label = json.dumps(
        [
            {"text": "✦ BÀN TẾ TRIỆU HỒI: Tremorzilla — Quái Thú Hạt Nhân\n", "color": "#4ADE80", "bold": True},
            {"text": "Ném (Q) [Lõi Hạt Nhân Sơ Khai] lên bệ để khai chiến!", "color": "gray"},
        ],
        ensure_ascii=False,
    )
    write_text(
        DP / f"data/{NS}/function/summon_altar/init_baked_tremorzilla.mcfunction",
        f"""
tag @s remove tm.sa_needs_visual
summon minecraft:item_display ~ ~0.55 ~ {{Tags:["tm.sa_disp","tm.sa_disp_tremorzilla","smithed.entity"],item:{{id:"minecraft:emerald",count:1}},billboard:"fixed",Glowing:1b,brightness:{{block:15,sky:15}},transformation:{{left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[0.0f,0.0f,0.0f],scale:[0.65f,0.65f,0.65f]}}}}
summon minecraft:text_display ~ ~1.45 ~ {{Tags:["tm.sa_text","tm.sa_text_tremorzilla","smithed.entity"],billboard:"center",background:1711276032,see_through:0b,brightness:{{block:15,sky:15}},text:{trem_label}}}
""",
    )
    write_text(
        DP / f"data/{NS}/function/summon_altar/tick.mcfunction",
        "\n".join(
            [
                "# Unified marker tick for the 6 Non-Craftable World Boss Summon Altars",
                f"execute if entity @s[tag=tm.sa_needs_visual,tag=tm.sa_tremorzilla] run function {NS}:summon_altar/init_baked_tremorzilla",
                "execute if score @s tm.sa_cd matches 1.. run scoreboard players remove @s tm.sa_cd 1",
                "execute as @n[type=item_display,tag=tm.sa_disp,distance=..1.6] at @s run tp @s ~ ~ ~ ~3 ~",
                f"execute if score #tick tm.clock matches 0 run function {NS}:summon_altar/ambient_fx",
                f"execute unless score @s tm.sa_cd matches 1.. if entity @e[type=item,distance=..1.8] run function {NS}:summon_altar/check_item",
            ]
        ),
    )
    write_text(
        DP / f"data/{NS}/function/summon_altar/ambient_fx.mcfunction",
        "\n".join(sa_particle_lines),
    )

    # 3. Build 14 Zero-Tick Structure Guardian Bosses (1 Boss per Structure — Zero Wild Spam!)
    for g in STRUCTURE_GUARDIANS:
        bid = g["boss_id"]
        make_struct_tag(bid, g["structures"])
        make_location_adv(f"loc_guard_{bid}", bid, f"{NS}:structure_boss/enter_{bid}")

        write_text(
            DP / f"data/{NS}/function/structure_boss/enter_{bid}.mcfunction",
            f"""
# Zero-Tick Structure Guardian: {g['title']} ({g['loc_label']})
advancement revoke @s only {NS}:event/loc_guard_{bid}
execute unless entity @e[type=marker,tag=tm.guard_claimed_{bid},distance=..96] run function {NS}:structure_boss/spawn_{bid}
""",
        )
        write_text(
            DP / f"data/{NS}/function/structure_boss/spawn_{bid}.mcfunction",
            f"""
# Claim this structure permanently so it spawns its Guardian Boss ONCE (no spam!)
summon minecraft:marker ~ ~ ~ {{Tags:["tm.guard_claimed_{bid}","smithed.entity"]}}
scoreboard players set #g_spawned tm.misc 0
execute positioned ^ ^0.5 ^7 if block ~ ~ ~ #minecraft:replaceable if block ~ ~1 ~ #minecraft:replaceable run function {NS}:structure_boss/exec_{bid}
execute if score #g_spawned tm.misc matches 0 positioned ~ ~0.5 ~ run function {NS}:structure_boss/exec_{bid}
""",
        )
        write_text(
            DP / f"data/{NS}/function/structure_boss/exec_{bid}.mcfunction",
            f"""
scoreboard players set #g_spawned tm.misc 1
particle minecraft:soul_fire_flame ~ ~1 ~ 1.0 1.0 1.0 0.12 45 force
playsound minecraft:entity.elder_guardian.curse hostile @a[distance=..48] ~ ~ ~ 1.0 0.8
mm mobs spawn {g['mm_id']} 1
tellraw @a[distance=..48] [{{"text":"⚠ [THỦ HỘ CÔNG TRÌNH] ","color":"red","bold":true}},{{"text":"{g['title']}","color":"{g['color']}","bold":true}},{{"text":" đã thức tỉnh và đang canh giữ công trình này!","color":"gray"}}]
""",
        )

    # 4. Update unified marker loop + init.mcfunction (add tm.sa_cd scoreboard)
    marker_main = DP / f"data/{NS}/function/loop/marker/main.mcfunction"
    mm_txt = marker_main.read_text(encoding="utf-8")
    sa_line = f"execute if entity @s[tag=tm.summon_altar] run function {NS}:summon_altar/tick"
    if sa_line not in mm_txt:
        marker_main.write_text(mm_txt.rstrip() + "\n" + sa_line + "\n", encoding="utf-8")

    init_fn = DP / f"data/{NS}/function/init.mcfunction"
    init_txt = init_fn.read_text(encoding="utf-8")
    if "scoreboard objectives add tm.sa_cd dummy" not in init_txt:
        init_txt = init_txt.replace(
            "scoreboard objectives add tm.shield_cd dummy",
            "scoreboard objectives add tm.shield_cd dummy\nscoreboard objectives add tm.sa_cd dummy",
        )
        init_fn.write_text(init_txt, encoding="utf-8")

    # 5. Update 6 Summon Relic Recipes lore (no longer telling players to type /trigger tm_dialog!)
    for sa in SUMMON_ALTARS:
        rec_path = DP / f"data/{NS}/recipe/{sa['relic_item_id']}.json"
        if rec_path.exists():
            rd = json.loads(rec_path.read_text(encoding="utf-8"))
            rd["result"]["components"]["minecraft:lore"] = [
                {"text": f"Vật Phẩm Triệu Hồi {sa['title']} (KHÔNG cần lệnh!)", "color": "gold", "italic": False},
                {"text": f"Tìm Bàn Tế Triệu Hồi tại: {sa['sanctuary_name']}", "color": "aqua", "italic": False},
                {"text": "Ném (Q) vật phẩm này lên mặt Bàn Tế để khai chiến!", "color": "gray", "italic": True},
            ]
            write_json(rec_path, rd)

    # 6. Build "Biên Niên Sử Săn Boss" (10-page atmospheric Bestiary / Boss Field Guide with depth & terrain hints!)
    guide_pages = [
        [
            {"text": "━━━━━━━━━━━━━━\n", "color": "dark_red"},
            {"text": " BIÊN NIÊN SỬ\n", "color": "gold", "bold": True},
            {"text": "   20 BOSS 3D\n", "color": "dark_red", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n\n", "color": "dark_red"},
            {"text": "Ghi chép của Lữ Khách Cổ\n", "color": "dark_gray", "italic": True},
            {"text": "\nThế giới này có ", "color": "black"},
            {"text": "14 Thủ Hộ Công Trình", "color": "dark_blue", "bold": True},
            {"text": " tự thức tỉnh khi bạn đặt chân tới, và ", "color": "black"},
            {"text": "6 Thần Thú", "color": "dark_purple", "bold": True},
            {"text": " chỉ đáp lời tại Bàn Tế riêng của chúng.\n\n", "color": "black"},
            {"text": "Mẹo: Nhấn [L] để theo dõi 4 Tab Thành Tựu!", "color": "dark_green", "italic": True},
        ],
        [
            {"text": "✦ THỦ HỘ MẶT ĐẤT I\n", "color": "dark_blue", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
            {"text": "1. Mimic (Tier 1)\n", "color": "gold", "bold": True},
            {"text": "Ẩn mình trong Đền Rừng, Di Tích Sa Mạc & hầm ngục cũ... coi chừng những chiếc rương im ắng.\n\n", "color": "black"},
            {"text": "2. Royal Guard (Tier 2)\n", "color": "gold", "bold": True},
            {"text": "Tuần tra nơi Dinh Thự Illager bề thế, Woodland Mansion & Doanh Trại.\n\n", "color": "black"},
            {"text": "3. Grimgar (Tier 2)\n", "color": "dark_red", "bold": True},
            {"text": "Thống trị Trại Rừng Đen, Nhà Cây Cướp Bóc & Hang Độc giữa rừng rậm.", "color": "black"},
        ],
        [
            {"text": "✦ THỦ HỘ MẶT ĐẤT II\n", "color": "dark_blue", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
            {"text": "4. Fair Challenger (T2)\n", "color": "dark_aqua", "bold": True},
            {"text": "Vị Vua Sa Ngã canh giữ Thành Cổ Tuyết & Pháo Đài Băng... đôi khi ngủ trong hầm băng dưới đất.\n\n", "color": "black"},
            {"text": "5. Mega Knight (Tier 2)\n", "color": "dark_blue", "bold": True},
            {"text": "Hắc Kỵ Sĩ đóng quân tại Căn Cứ Illager, Lâu Đài Taiga & Pháo Đài trên tầng mây cao.\n\n", "color": "black"},
            {"text": "6. Morbex (Tier 3)\n", "color": "dark_purple", "bold": True},
            {"text": "Ngự trên đỉnh Tháp Pháp Sư cao vút & Dinh Thự Xám.", "color": "black"},
        ],
        [
            {"text": "✦ BÓNG TỐI LÒNG ĐẤT I\n", "color": "dark_green", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
            {"text": "7. The Immortal (T2)\n", "color": "dark_green", "bold": True},
            {"text": "Ngủ yên nơi Hầm Mộ Cổ (Catacomb) & Lăng Mộ âm u — ", "color": "black"},
            {"text": "có lẽ nó ở khá sâu.\n\n", "color": "dark_gray", "italic": True},
            {"text": "8. Blighted Marrow (T3)\n", "color": "dark_green", "bold": True},
            {"text": "Lẩn khuất trong Hầm Mộ Dịch Bệnh & Pháo Đài Stronghold — ", "color": "black"},
            {"text": "có lẽ nó ở khá sâu.\n\n", "color": "dark_gray", "italic": True},
            {"text": "9. Magnetron (Tier 3)\n", "color": "dark_aqua", "bold": True},
            {"text": "Vang vọng từ Hầm Mỏ Đá Sâu & Tiền Đồn Khai Mỏ — ", "color": "black"},
            {"text": "có lẽ nó ở rất sâu dưới mặt đất.", "color": "dark_gray", "italic": True},
        ],
        [
            {"text": "✦ BÓNG TỐI LÒNG ĐẤT II\n", "color": "dark_green", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
            {"text": "10. Redstone Golem (T2)\n", "color": "dark_red", "bold": True},
            {"text": "Canh giữ Tháp Kỹ Sư, Đền Chiến Đấu & Phòng Thí Nghiệm Ngầm — ", "color": "black"},
            {"text": "vài nơi có lẽ ở khá sâu.\n\n", "color": "dark_gray", "italic": True},
            {"text": "11. The Forsaken (T4)\n", "color": "dark_purple", "bold": True},
            {"text": "Ác Ma Hắc Ám rình rập nơi Thành Cổ Deep Dark (Ancient City) & Đại Điện Phong Ấn — ", "color": "black"},
            {"text": "chắc chắn nó nằm rất sâu dưới tầng Deepslate!", "color": "dark_red", "italic": True},
        ],
        [
            {"text": "✦ PHƯƠNG ĐÔNG & DỊ GIỚI\n", "color": "gold", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
            {"text": "12. Shogun (Tier 3)\n", "color": "gold", "bold": True},
            {"text": "Kiếm Thánh tu luyện tại Đền Thánh Tích Cổ, Tháp Phương Đông & Đền Chiến Đấu đỉnh cao.\n\n", "color": "black"},
            {"text": "13. Blazing Devil (T3)\n", "color": "dark_red", "bold": True},
            {"text": "Ngự trị tại Pháo Đài Địa Ngục, Nether Keep & Sanctum rực lửa ở The Nether.\n\n", "color": "black"},
            {"text": "14. Farseer (Tier 3)\n", "color": "dark_purple", "bold": True},
            {"text": "Quan sát hư vô từ Hải Đăng The End, Tháp End & Nhà Nguyện Ánh Sáng.", "color": "black"},
        ],
        [
            {"text": "🕯 6 ĐỀN TRIỆU HỒI I\n", "color": "dark_purple", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
            {"text": "Chế Di Vật 3×3 rồi tự tìm Bàn Tế (hoặc dò qua Quán Rượu / Dân Làng Vẽ Bản Đồ), ném (Q) lên bệ:\n\n", "color": "black"},
            {"text": "• Tam Tỷ Phù Thủy\n", "color": "dark_purple", "bold": True},
            {"text": "  Đền: Biệt Thự / Vòng Tròn Phù Thủy (Đầm lầy).\n  Dâng: Chén Độc Tam Tỷ.\n\n", "color": "black"},
            {"text": "• Warped Mosco\n", "color": "dark_aqua", "bold": True},
            {"text": "  Đền: Tiền Đồn / Tháp Nấm Xanh (The Nether).\n  Dâng: Túi Máu Warped.", "color": "black"},
        ],
        [
            {"text": "🕯 6 ĐỀN TRIỆU HỒI II\n", "color": "dark_purple", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
            {"text": "• Hullbreaker (T4)\n", "color": "dark_blue", "bold": True},
            {"text": "  Đền: Đền Đinh Ba & Thành Phố Chìm giữa Đại Dương Sâu — ", "color": "black"},
            {"text": "có lẽ nó nằm khá sâu dưới mặt nước!\n", "color": "dark_gray", "italic": True},
            {"text": "  Dâng: Ngọc Trai Vực Thẳm.\n\n", "color": "black"},
            {"text": "• Tremorzilla (T4)\n", "color": "dark_green", "bold": True},
            {"text": "  Đền: Đấu Trường 4 Tháp Đồng Xanh (29×29) ngoài trời ở Badlands / Núi Đá.\n  Dâng: Lõi Hạt Nhân Sơ Khai.", "color": "black"},
        ],
        [
            {"text": "🕯 6 ĐỀN TRIỆU HỒI III\n", "color": "dark_purple", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
            {"text": "• Void Worm (Tier 4)\n", "color": "dark_purple", "bold": True},
            {"text": "  Đền: Xương Rồng Hư Vô, Vết Nứt Nullscape & Lâu Đài ở đảo ngoài The End.\n  Dâng: Ấu Trùng Hư Không.\n\n", "color": "black"},
            {"text": "• Luxtructosaurus (T5)\n", "color": "dark_red", "bold": True},
            {"text": "  Đền: Bàn Tế Địa Ngục, Lò Nether & Thành Cấm Địa (Incendium Nether).\n  Dâng: Hổ Phách Cổ Đại.", "color": "black"},
        ],
        [
            {"text": "⚒ BÍ MẬT BÀN TẾ RÈN\n", "color": "gold", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
            {"text": "Khi hạ gục bất kỳ Boss nào, một ", "color": "black"},
            {"text": "Bàn Tế Rèn 3D", "color": "gold", "bold": True},
            {"text": " phát sáng sẽ hiện ra cùng một ", "color": "black"},
            {"text": "Sách Ấn Ký Trống", "color": "dark_purple", "bold": True},
            {"text": ".\n\n", "color": "black"},
            {"text": "1. Ném (Q) Sách đó lên Bàn Tế Rèn → nhận ", "color": "black"},
            {"text": "Thần Binh Cổ Thư", "color": "gold", "bold": True},
            {"text": " (24 công thức).\n\n", "color": "black"},
            {"text": "2. Ném Vũ Khí Nền + Chiến Lợi Phẩm Boss lên Bàn Tế → rèn 3D & ", "color": "black"},
            {"text": "giữ nguyên 100% Phù Phép!", "color": "dark_green", "bold": True},
        ],
    ]

    guide_book_comps = {
        "minecraft:item_name": {"text": "Biên Niên Sử 20 Boss (Sổ Tay Lữ Khách)", "color": "#F59E0B", "bold": True},
        "minecraft:rarity": "rare",
        "minecraft:enchantment_glint_override": True,
        "minecraft:damage_resistant": {"types": "#minecraft:is_fire"},
        "minecraft:custom_data": {f"{NS}:item": "boss_guide_book"},
        "minecraft:written_book_content": {
            "title": {"raw": "Biên Niên Sử 20 Boss"},
            "author": "Lữ Khách Cổ",
            "pages": guide_pages,
        },
        "minecraft:lore": [
            {"text": "Ghi chép gợi ý địa điểm & độ sâu của 20 Boss 3D", "color": "gold", "italic": False},
            {"text": "Chế tạo lại bất kỳ lúc nào: 1 Sách + 1 La Bàn", "color": "gray", "italic": True},
        ],
    }
    write_json(
        DP / f"data/{NS}/loot_table/item/boss_guide_book.json",
        {
            "pools": [
                {
                    "rolls": 1,
                    "entries": [
                        {
                            "type": "minecraft:item",
                            "name": "minecraft:written_book",
                            "modifier": [{"type": "minecraft:set_components", "components": guide_book_comps}],
                        }
                    ],
                }
            ]
        },
    )
    write_json(
        DP / f"data/{NS}/recipe/boss_guide_book.json",
        {
            "type": "minecraft:crafting_shapeless",
            "category": "misc",
            "ingredients": ["minecraft:book", "minecraft:compass"],
            "result": {
                "id": "minecraft:written_book",
                "count": 1,
                "components": guide_book_comps,
            },
        },
    )
    # Give 1 Starter Boss Field Guide ONCE when a player joins for the first time (Zero-Tick!)
    write_json(
        DP / f"data/{NS}/advancement/event/give_starter_guide.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {"joined": {"trigger": "minecraft:tick"}},
            "rewards": {"function": f"{NS}:guide/give_starter_book"},
        },
    )
    write_text(
        DP / f"data/{NS}/function/guide/give_starter_book.mcfunction",
        f"""
# Given ONCE on first join (not revoked so it costs 0 ticks forever!)
loot give @s loot {NS}:item/boss_guide_book
tellraw @s [{{"text":"📖 [SỔ TAY LỮ KHÁCH] ","color":"gold","bold":true}},{{"text":"Bạn vừa nhận được ","color":"gray"}},{{"text":"Biên Niên Sử 20 Boss","color":"yellow","bold":true}},{{"text":" — mở đọc gợi ý nơi ẩn náu của 14 Boss công trình & 6 Đền Triệu Hồi! (Chế lại: Sách + La Bàn)","color":"gray"}}]
""",
    )

    # 7. Clean up any legacy auto-grant Sanctuary Map files (players explore naturally via Book hints / Taverns / Cartographers!)
    for sa in SUMMON_ALTARS:
        bid = sa["boss_id"]
        for old_p in [
            DP / f"data/{NS}/advancement/event/grant_map_{bid}.json",
            DP / f"data/{NS}/function/summon_altar/grant_map_{bid}.mcfunction",
        ]:
            if old_p.exists():
                old_p.unlink()

    # 8. Update dialog/summon_guide.json so it explains the World-Structure Sanctuary Altars!
    write_json(
        DP / f"data/{NS}/dialog/summon_guide.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "6 Đền Triệu Hồi & 14 Boss Công Trình (0 Lệnh!)", "color": "red", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "✦ KHÔNG CẦN DÒNG LỆNH ĐỂ TRIỆU HỒI BOSS!\n• 14 Boss Tự Xuất Hiện: Tự động thức tỉnh khi bạn bước vào đúng công trình canh giữ (Ancient City, Lone Citadel, Catacomb, Illager Manor, Skyhold, Nether Keep, Đền Thánh Tích, Tháp Pháp Sư...).\n• 6 World Boss Triệu Hồi: Mỗi con có Bàn Tế Triệu Hồi cố định gắn tại Đền / Đấu Trường riêng (KHÔNG chế tạo được!). Chỉ cần chế Vật Phẩm Triệu Hồi 3×3 rồi ném (Q) lên Bàn Tế tại công trình tương ứng:\n  1. Tam Tỷ Phù Thủy → Biệt Thự / Vòng Tròn Phù Thủy\n  2. Warped Mosco → Tiền Đồn / Tháp Warped (Nether)\n  3. Hullbreaker → Đền Đinh Ba / Thành Phố Biển Sâu\n  4. Tremorzilla → Đấu Trường Lò Phản Ứng Tremorzilla (29×29 Ngoài Trời!)\n  5. Void Worm → Xương Rồng Hư Vô / Vết Nứt Nullscape / Lâu Đài End\n  6. Luxtructosaurus → Bàn Tế Địa Ngục / Thành Cấm Địa (Incendium)",
                        "color": "gray",
                    },
                }
            ],
            "columns": 1,
            "actions": [
                {"label": {"text": "← Quay Lại Menu Chính", "color": "gray"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 1"}},
            ],
        },
    )

    print(
        f"[OK] Step 4B built: 29x12x29 Tremorzilla Arena (.nbt + Worldgen) + "
        f"{len(SUMMON_ALTARS)} Non-Craftable Sanctuary Summon Altars (with 6 Explorer Maps) + "
        f"{len(STRUCTURE_GUARDIANS)} Zero-Tick Structure Guardian Bosses!"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
