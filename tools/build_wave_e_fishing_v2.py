#!/usr/bin/env python3
"""
Wave E Generator — Tide-Style Interactive Fishing Rework (MC 26.3 Datapack + RP).

Generates:
1. 12 new thematic fish species (cave/frozen/night/storm/deep-ocean) with 16x16 pixel-art PNGs,
   models, MC 26.3 item definitions, and edible loot tables — paired with the 16 existing
   Aquaculture/Nether fish = 28 total rich fish species!
   (100% leaves Stellarity 6.0.1 End Void Fishing & its 12 End Void Fish untouched!)
2. 8 Biome x Depth x Weather x Time catch pools (`loot_table/fishing_v2/*.json`) + 3 Crate reward pools.
3. 3 Physical Fishing Treasure Crates (`fishing_crate_{common,rare,abyssal}`) with 16x16 pixel-art
   icons, loot tables, and zero-tick `consume_item` event advancements.
4. Physical `Sổ Tay Kỷ Lục Câu Cá` (`fishing_journal`) with 16x16 pixel-art icon, recipe
   (1 Book + 1 Cod), zero-tick `using_item` advancement, and native MC 26.3 `dialog/fishing_journal.json`.
5. `function/fishing_v2/**`:
   - init.mcfunction
   - tick_2t.mcfunction & player_bar_2t.mcfunction (non-blocking ActionBar Reel Tension Minigame)
   - on_catch.mcfunction & on_lava_catch.mcfunction (pool routing, rarity/cm roll, sweet spot boost,
     macro `tag_fish_macro`, Personal Best `tm.fish_best_cm` & `tm.fish_total`, bonus crate rolls)
   - open_crate_{common,rare,abyssal}.mcfunction
   - open_journal.mcfunction & handle_trigger.mcfunction (/trigger tm_fish)
6. Updates `advancement/event/fishing_catch.json` reward -> `trip_monogatari:fishing_v2/on_catch`.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"
RP = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari"
NS = "trip_monogatari"


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def write_fn(rel_path: str, lines: list[str]) -> None:
    p = DP / "function" / rel_path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")


def save_pixel_art(rel_png: str, grid: list[str], palette: dict[str, tuple[int, int, int, int]]) -> None:
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            px[x, y] = palette[ch]
    dst = RP / "textures" / "item" / rel_png
    dst.parent.mkdir(parents=True, exist_ok=True)
    img.save(dst, format="PNG")


def emit_rp_item(item_key: str) -> None:
    write_json(
        RP / "models" / "item" / f"{item_key}.json",
        {
            "parent": "minecraft:item/generated",
            "textures": {"layer0": f"{NS}:item/{item_key}"},
        },
    )
    write_json(
        RP / "items" / f"{item_key}.json",
        {
            "model": {
                "type": "minecraft:model",
                "model": f"{NS}:item/{item_key}",
            }
        },
    )


def hex_rgba(h: str, a: int = 255) -> tuple[int, int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def darken(rgba: tuple[int, int, int, int], factor: float) -> tuple[int, int, int, int]:
    return (
        max(0, min(255, int(rgba[0] * factor))),
        max(0, min(255, int(rgba[1] * factor))),
        max(0, min(255, int(rgba[2] * factor))),
        rgba[3],
    )


def lighten(rgba: tuple[int, int, int, int], amount: int) -> tuple[int, int, int, int]:
    return (
        max(0, min(255, rgba[0] + amount)),
        max(0, min(255, rgba[1] + amount)),
        max(0, min(255, rgba[2] + amount)),
        rgba[3],
    )


# 12 New Thematic Fish Species (combined with 16 existing = 28 rich species!)
NEW_FISH: list[dict[str, Any]] = [
    # Cave / Underground (y <= 48)
    {
        "id": "cave_blindfish",
        "name": "Cá Mù Hang Sâu",
        "en": "Cave Blindfish",
        "zone": "cave_underground",
        "zone_vi": "Hang Ngầm (Y ≤ 48)",
        "color": "#CBD5E1",
        "body": "#E2E8F0",
        "fin": "#94A3B8",
        "accent": "#F8FAFC",
        "shape": "sleek",
        "nutrition": 6,
        "sat": 7.2,
        "effect": ("minecraft:night_vision", 400, 0),
    },
    {
        "id": "amethyst_carp",
        "name": "Cá Chép Thạch Anh Tím",
        "en": "Amethyst Carp",
        "zone": "cave_underground",
        "zone_vi": "Hang Ngầm (Y ≤ 48)",
        "color": "#C084FC",
        "body": "#A855F7",
        "fin": "#E9D5FF",
        "accent": "#F5D0FE",
        "shape": "plump",
        "nutrition": 7,
        "sat": 8.4,
        "effect": ("minecraft:luck", 600, 0),
    },
    {
        "id": "sculk_eel",
        "name": "Lươn Sculk Thầm Lặng",
        "en": "Sculk Eel",
        "zone": "cave_underground",
        "zone_vi": "Hang Ngầm (Y ≤ 48)",
        "color": "#14B8A6",
        "body": "#0F3D3E",
        "fin": "#14B8A6",
        "accent": "#5EEAD4",
        "shape": "eel",
        "nutrition": 8,
        "sat": 9.6,
        "effect": ("minecraft:speed", 400, 0),
    },
    # Frozen / Cold
    {
        "id": "frost_cod",
        "name": "Cá Tuyết Băng Giá",
        "en": "Frost Cod",
        "zone": "surface_frozen",
        "zone_vi": "Vùng Băng Giá",
        "color": "#93C5FD",
        "body": "#60A5FA",
        "fin": "#DBEAFE",
        "accent": "#EFF6FF",
        "shape": "sleek",
        "nutrition": 7,
        "sat": 8.4,
        "effect": ("minecraft:resistance", 300, 0),
    },
    {
        "id": "glacier_pike",
        "name": "Cá Măng Sông Băng",
        "en": "Glacier Pike",
        "zone": "surface_frozen",
        "zone_vi": "Vùng Băng Giá",
        "color": "#38BDF8",
        "body": "#0284C7",
        "fin": "#7DD3FC",
        "accent": "#E0F2FE",
        "shape": "pike",
        "nutrition": 8,
        "sat": 9.6,
        "effect": ("minecraft:haste", 400, 0),
    },
    {
        "id": "aurora_char",
        "name": "Cá Hồi Cực Quang",
        "en": "Aurora Char",
        "zone": "surface_frozen",
        "zone_vi": "Vùng Băng Giá",
        "color": "#67E8F9",
        "body": "#22D3EE",
        "fin": "#A855F7",
        "accent": "#6EE7B7",
        "shape": "plump",
        "nutrition": 8,
        "sat": 10.0,
        "effect": ("minecraft:regeneration", 200, 0),
    },
    # Night Rare
    {
        "id": "lunar_koi",
        "name": "Cá Koi Ánh Trăng",
        "en": "Lunar Koi",
        "zone": "night_rare",
        "zone_vi": "Đêm Khuya Huyền Bí",
        "color": "#E0E7FF",
        "body": "#C7D2FE",
        "fin": "#FDE047",
        "accent": "#FFFFFF",
        "shape": "plump",
        "nutrition": 7,
        "sat": 9.0,
        "effect": ("minecraft:night_vision", 600, 0),
    },
    {
        "id": "starlight_manta",
        "name": "Cá Đuối Tinh Quang",
        "en": "Starlight Manta",
        "zone": "night_rare",
        "zone_vi": "Đêm Khuya Huyền Bí",
        "color": "#818CF8",
        "body": "#4F46E5",
        "fin": "#A5B4FC",
        "accent": "#FEF08A",
        "shape": "manta",
        "nutrition": 8,
        "sat": 10.0,
        "effect": ("minecraft:slow_falling", 400, 0),
    },
    {
        "id": "midnight_lanternfish",
        "name": "Cá Đèn Lồng Nửa Đêm",
        "en": "Midnight Lanternfish",
        "zone": "night_rare",
        "zone_vi": "Đêm Khuya Huyền Bí",
        "color": "#6366F1",
        "body": "#312E81",
        "fin": "#6366F1",
        "accent": "#38BDF8",
        "shape": "angler",
        "nutrition": 7,
        "sat": 8.6,
        "effect": ("minecraft:water_breathing", 600, 0),
    },
    # Storm / Thunder & Deep Ocean
    {
        "id": "thunder_barracuda",
        "name": "Cá Nhồng Sấm Sét",
        "en": "Thunder Barracuda",
        "zone": "storm_thunder",
        "zone_vi": "Bão Sấm Sét",
        "color": "#FACC15",
        "body": "#475569",
        "fin": "#FACC15",
        "accent": "#FEF08A",
        "shape": "pike",
        "nutrition": 8,
        "sat": 9.6,
        "effect": ("minecraft:speed", 300, 1),
    },
    {
        "id": "tempest_marlin",
        "name": "Cá Cờ Cuồng Phong",
        "en": "Tempest Marlin",
        "zone": "storm_thunder",
        "zone_vi": "Bão Sấm Sét",
        "color": "#F59E0B",
        "body": "#1D4ED8",
        "fin": "#F59E0B",
        "accent": "#FDE047",
        "shape": "pike",
        "nutrition": 9,
        "sat": 11.0,
        "effect": ("minecraft:strength", 400, 0),
    },
    {
        "id": "abyssal_angler",
        "name": "Cá Quỷ Vực Thẳm",
        "en": "Abyssal Angler",
        "zone": "storm_thunder",
        "zone_vi": "Vực Thẳm / Bão Tố",
        "color": "#EC4899",
        "body": "#4C1D95",
        "fin": "#EC4899",
        "accent": "#FDE047",
        "shape": "angler",
        "nutrition": 9,
        "sat": 11.2,
        "effect": ("minecraft:conduit_power", 400, 0),
    },
]

FISH_SHAPES: dict[str, list[str]] = {
    "sleek": [
        "................",
        "................",
        "........OO......",
        ".......OFFO.....",
        "....OOOOOO......",
        "..OOBBHHBBOO..O.",
        ".OBBHEBBBBBO.OFO",
        "OBBHHBBBBBBBOFFO",
        "OBBAAAABBBBBFFFO",
        ".OBBBBBBBBBO.OFO",
        "..OOBBBBBOO...O.",
        "....OOFFOO......",
        ".....OOOO.......",
        "................",
        "................",
        "................",
    ],
    "plump": [
        "................",
        "................",
        "......OOOO......",
        ".....OFFFFO.....",
        "...OOBBHHBBOO...",
        "..OBBHEBBBBBOO..",
        ".OBBHHBAAAABBOO.",
        ".OBBBBAABBBBBBO.",
        ".OBBBBBBBBBBBFO.",
        "..OBBBBBBBBBFFO.",
        "...OOBBBBBBOFFO.",
        ".....OOBBO..OO..",
        "......OFFO......",
        ".......OO.......",
        "................",
        "................",
    ],
    "eel": [
        "................",
        "................",
        "................",
        "..OOO...........",
        ".OBHEO..........",
        ".OBBBBO...OOO...",
        "..OOBBBO.OABBO..",
        "....OOBBOOBBBO..",
        ".....OABBBBOO.O.",
        "......OOBBOO.OFO",
        "........OO..OFO.",
        "............OO..",
        "................",
        "................",
        "................",
        "................",
    ],
    "pike": [
        "................",
        "................",
        "................",
        ".........OOO....",
        "........OFFFO...",
        "..OOOOOOOOOOO.O.",
        ".OBHEBHHBBBBOOFO",
        "OOBBAAAABBBBBFFO",
        ".OBBBBBBBBBBBOFO",
        "..OOOOOOOOOOO.O.",
        "......OFFFO.....",
        ".......OOO......",
        "................",
        "................",
        "................",
        "................",
    ],
    "manta": [
        "................",
        ".......OO.......",
        "......OBBO......",
        ".....OBHBBO.....",
        "....OBBABBBO....",
        "...OBHBBBBHBO...",
        "..OFFBBBBBBFFO..",
        ".OFFBBHEBBBBFFO.",
        "..OOBBBBBBBOO...",
        "....OOBBBBO.....",
        "......OBBO......",
        ".......OFO......",
        "........OFO.....",
        ".........OO.....",
        "................",
        "................",
    ],
    "angler": [
        "................",
        "....OO..........",
        "...OAAO.........",
        "..OAO.O.........",
        "......O.OOOO....",
        ".....OOBBHHBOO..",
        "....OBBHEBBBBOO.",
        "...OBBBBBBAAABBO",
        "...OBBBBBBBBBFFO",
        "....OBBBBBBBFFO.",
        ".....OOBBBBO.OO.",
        ".......OFFO.....",
        "........OO......",
        "................",
        "................",
        "................",
    ],
}


def generate_rp_assets() -> None:
    # 1. 12 New Fish 16x16 Icons + Models + MC 26.3 Item Definitions
    for f in NEW_FISH:
        body = hex_rgba(f["body"])
        fin = hex_rgba(f["fin"])
        accent = hex_rgba(f["accent"])
        palette = {
            ".": (0, 0, 0, 0),
            "O": darken(body, 0.32),
            "B": body,
            "H": lighten(body, 38),
            "F": fin,
            "A": accent,
            "E": (20, 20, 28, 255),
        }
        key = f"fishing_{f['id']}"
        save_pixel_art(f"{key}.png", FISH_SHAPES[f["shape"]], palette)
        emit_rp_item(key)

    # 2. Fishing Journal 16x16 Icon (aqua-leather fish journal with golden emblem)
    journal_palette = {
        ".": (0, 0, 0, 0),
        "O": (18, 38, 52, 255),
        "T": (14, 116, 144, 255),    # deep teal cover
        "t": (34, 170, 198, 255),    # bright aqua highlight
        "d": (10, 74, 96, 255),      # spine shadow
        "G": (250, 204, 21, 255),    # gold emblem / trim
        "g": (180, 130, 18, 255),    # gold shadow
        "P": (244, 238, 220, 255),   # pages
        "p": (205, 196, 174, 255),   # shaded pages
        "W": (224, 242, 254, 255),   # water shimmer
    }
    journal_grid = [
        "....OOOOOOOOO...",
        "...OGtttttttGO..",
        "..OdGTttttttGO..",
        "..OdTTttWWttGO..",
        "..OdTTtGTTGtGO..",
        "..OdTTGGTTGGGO..",
        "..OdTTtGTTGtGO..",
        "..OdTTttWWttGO..",
        "..OdTTTTTTTTGO..",
        "..OdGTtttttGGO..",
        "..OgdGGGGGGgGO..",
        "..OOpPPPPPPpO...",
        "...OOpPPPPpO....",
        "....OOOOOOO.....",
        "................",
        "................",
    ]
    save_pixel_art("fishing_journal.png", journal_grid, journal_palette)
    emit_rp_item("fishing_journal")

    # 3. 3 Fishing Treasure Crates 16x16 Icons (Common / Rare / Abyssal)
    crate_grid = [
        "................",
        "..OOOOOOOOOOOO..",
        ".OIMMMMMMMMMMIO.",
        ".OMBBMMMMMMBBMO.",
        ".OIIIIIIIIIIIIO.",
        ".OMWMMLLLLMMWMO.",
        ".OMWMMGLLGMMWMO.",
        ".OMWMMLLLLMMWMO.",
        ".OIIIIIIIIIIIIO.",
        ".OMWWMMMMMMWWMO.",
        ".OMWWMMMMMMWWMO.",
        ".OMBBBBBBBBBBMO.",
        ".OIMMMMMMMMMMIO.",
        "..OOOOOOOOOOOO..",
        "................",
        "................",
    ]
    crates_style = {
        "fishing_crate_common": {
            ".": (0, 0, 0, 0),
            "O": (48, 30, 16, 255),
            "M": (146, 98, 52, 255),
            "W": (176, 124, 68, 255),
            "B": (106, 68, 34, 255),
            "I": (156, 163, 175, 255),
            "L": (226, 232, 240, 255),
            "G": (245, 194, 66, 255),
        },
        "fishing_crate_rare": {
            ".": (0, 0, 0, 0),
            "O": (16, 44, 52, 255),
            "M": (34, 114, 132, 255),
            "W": (56, 162, 180, 255),
            "B": (20, 76, 92, 255),
            "I": (245, 194, 66, 255),
            "L": (56, 189, 248, 255),
            "G": (254, 240, 138, 255),
        },
        "fishing_crate_abyssal": {
            ".": (0, 0, 0, 0),
            "O": (24, 10, 38, 255),
            "M": (64, 28, 102, 255),
            "W": (106, 46, 158, 255),
            "B": (42, 16, 68, 255),
            "I": (192, 132, 252, 255),
            "L": (236, 72, 153, 255),
            "G": (250, 204, 21, 255),
        },
    }
    for cname, pal in crates_style.items():
        save_pixel_art(f"{cname}.png", crate_grid, pal)
        emit_rp_item(cname)


def build_fish_and_pool_loot_tables() -> None:
    # 1. 12 New Edible Fish Loot Tables (`loot_table/fishing_v2/fish/<id>.json`)
    for f in NEW_FISH:
        fid = f["id"]
        eff_id, eff_dur, eff_amp = f["effect"]
        write_json(
            DP / "loot_table" / "fishing_v2" / "fish" / f"{fid}.json",
            {
                "pools": [
                    {
                        "rolls": 1,
                        "entries": [
                            {
                                "type": "minecraft:item",
                                "name": "minecraft:cooked_salmon",
                                "modifier": [
                                    {
                                        "type": "minecraft:set_components",
                                        "components": {
                                            "minecraft:item_name": {
                                                "text": f"{f['name']} ({f['en']})",
                                                "color": f["color"],
                                                "bold": True,
                                            },
                                            "minecraft:item_model": f"{NS}:fishing_{fid}",
                                            "minecraft:food": {
                                                "nutrition": f["nutrition"],
                                                "saturation": f["sat"],
                                                "can_always_eat": True,
                                            },
                                            "minecraft:consumable": {
                                                "consume_seconds": 1.4,
                                                "animation": "eat",
                                                "on_consume_effects": [
                                                    {
                                                        "type": "minecraft:apply_effects",
                                                        "effects": [
                                                            {
                                                                "id": eff_id,
                                                                "duration": eff_dur,
                                                                "amplifier": eff_amp,
                                                            }
                                                        ],
                                                    }
                                                ],
                                            },
                                            "minecraft:rarity": "rare" if f["zone"] in ("storm_thunder", "night_rare") else "uncommon",
                                            "minecraft:custom_data": {
                                                f"{NS}:item": f"fish_{fid}",
                                                f"{NS}:is_custom_fish": True,
                                                f"{NS}:fish_zone": f["zone"],
                                            },
                                        },
                                    },
                                    {
                                        "type": "minecraft:set_lore",
                                        "entity": "this",
                                        "mode": "replace_all",
                                        "lore": [
                                            {
                                                "text": f"Đặc sản vùng: {f['zone_vi']}",
                                                "color": "gray",
                                                "italic": False,
                                            },
                                            {
                                                "text": "Ăn để nhận hiệu ứng đặc biệt từ loài cá!",
                                                "color": "green",
                                                "italic": True,
                                            },
                                        ],
                                    },
                                ],
                            }
                        ],
                    }
                ]
            },
        )

    # 2. 8 Biome x Depth x Weather x Time Pools (`loot_table/fishing_v2/*.json`)
    pools: dict[str, list[tuple[str, int]]] = {
        "surface_freshwater": [
            (f"{NS}:item/fish/brown_trout", 30),
            (f"{NS}:item/fish/rainbow_trout", 28),
            (f"{NS}:item/fish/smallmouth_bass", 24),
            (f"{NS}:item/fish/catfish", 18),
        ],
        "surface_ocean": [
            (f"{NS}:item/fish/tuna", 32),
            (f"{NS}:item/fish/atlantic_halibut", 30),
            (f"{NS}:item/fish/pink_salmon", 26),
            (f"{NS}:fishing_v2/fish/abyssal_angler", 12),
        ],
        "surface_jungle": [
            (f"{NS}:item/fish/piranha", 38),
            (f"{NS}:item/fish/gar", 34),
            (f"{NS}:item/fish/arapaima", 28),
        ],
        "surface_frozen": [
            (f"{NS}:fishing_v2/fish/frost_cod", 32),
            (f"{NS}:fishing_v2/fish/glacier_pike", 26),
            (f"{NS}:fishing_v2/fish/aurora_char", 20),
            (f"{NS}:item/fish/pink_salmon", 22),
        ],
        "cave_underground": [
            (f"{NS}:fishing_v2/fish/cave_blindfish", 42),
            (f"{NS}:fishing_v2/fish/amethyst_carp", 34),
            (f"{NS}:fishing_v2/fish/sculk_eel", 24),
        ],
        "night_rare": [
            (f"{NS}:fishing_v2/fish/lunar_koi", 40),
            (f"{NS}:fishing_v2/fish/midnight_lanternfish", 35),
            (f"{NS}:fishing_v2/fish/starlight_manta", 25),
        ],
        "storm_thunder": [
            (f"{NS}:fishing_v2/fish/thunder_barracuda", 40),
            (f"{NS}:fishing_v2/fish/tempest_marlin", 35),
            (f"{NS}:fishing_v2/fish/abyssal_angler", 25),
        ],
        "nether_lava": [
            (f"{NS}:item/fish/blazefish", 18),
            (f"{NS}:item/fish/searing_cod", 18),
            (f"{NS}:item/fish/glowdine", 17),
            (f"{NS}:item/fish/magmacubefish", 17),
            (f"{NS}:item/fish/obsidianfish", 15),
            (f"{NS}:item/fish/soulsucker", 15),
        ],
    }

    for pname, entries in pools.items():
        write_json(
            DP / "loot_table" / "fishing_v2" / f"{pname}.json",
            {
                "pools": [
                    {
                        "rolls": 1,
                        "entries": [
                            {
                                "type": "minecraft:loot_table",
                                "value": lt_ref,
                                "weight": weight,
                            }
                            for lt_ref, weight in entries
                        ],
                    }
                ]
            },
        )

    # 3. 3 Fishing Crate Reward Pools
    write_json(
        DP / "loot_table" / "fishing_v2" / "crate_common_rewards.json",
        {
            "pools": [
                {
                    "rolls": 2,
                    "entries": [
                        {"type": "minecraft:item", "name": "minecraft:iron_ingot", "weight": 22, "modifier": [{"type": "minecraft:set_count", "count": {"min": 2, "max": 5}}]},
                        {"type": "minecraft:item", "name": "minecraft:gold_ingot", "weight": 18, "modifier": [{"type": "minecraft:set_count", "count": {"min": 2, "max": 4}}]},
                        {"type": "minecraft:item", "name": "minecraft:lapis_lazuli", "weight": 18, "modifier": [{"type": "minecraft:set_count", "count": {"min": 4, "max": 8}}]},
                        {"type": "minecraft:item", "name": "minecraft:emerald", "weight": 16, "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 3}}]},
                        {"type": "minecraft:item", "name": "minecraft:experience_bottle", "weight": 18, "modifier": [{"type": "minecraft:set_count", "count": {"min": 3, "max": 6}}]},
                        {"type": "minecraft:item", "name": "minecraft:prismarine_crystals", "weight": 12, "modifier": [{"type": "minecraft:set_count", "count": {"min": 2, "max": 5}}]},
                        {"type": "minecraft:loot_table", "value": f"{NS}:item/rods/iron_fishing_rod", "weight": 6},
                    ],
                }
            ]
        },
    )

    write_json(
        DP / "loot_table" / "fishing_v2" / "crate_rare_rewards.json",
        {
            "pools": [
                {
                    "rolls": 2,
                    "entries": [
                        {"type": "minecraft:item", "name": "minecraft:diamond", "weight": 20, "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 3}}]},
                        {"type": "minecraft:item", "name": "minecraft:emerald", "weight": 18, "modifier": [{"type": "minecraft:set_count", "count": {"min": 4, "max": 8}}]},
                        {"type": "minecraft:item", "name": "minecraft:nautilus_shell", "weight": 16, "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 2}}]},
                        {"type": "minecraft:item", "name": "minecraft:amethyst_shard", "weight": 16, "modifier": [{"type": "minecraft:set_count", "count": {"min": 4, "max": 10}}]},
                        {"type": "minecraft:item", "name": "minecraft:experience_bottle", "weight": 16, "modifier": [{"type": "minecraft:set_count", "count": {"min": 6, "max": 12}}]},
                        {"type": "minecraft:item", "name": "minecraft:golden_apple", "weight": 12, "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 2}}]},
                        {"type": "minecraft:item", "name": "minecraft:book", "weight": 12, "modifier": [{"type": "minecraft:enchant_with_levels", "levels": {"min": 20, "max": 30}}]},
                        {"type": "minecraft:loot_table", "value": f"{NS}:item/rods/diamond_fishing_rod", "weight": 6},
                    ],
                }
            ]
        },
    )

    write_json(
        DP / "loot_table" / "fishing_v2" / "crate_abyssal_rewards.json",
        {
            "pools": [
                {
                    "rolls": 3,
                    "entries": [
                        {"type": "minecraft:item", "name": "minecraft:diamond", "weight": 22, "modifier": [{"type": "minecraft:set_count", "count": {"min": 2, "max": 5}}]},
                        {"type": "minecraft:item", "name": "minecraft:netherite_scrap", "weight": 12, "modifier": [{"type": "minecraft:set_count", "count": 1}]},
                        {"type": "minecraft:item", "name": "minecraft:heart_of_the_sea", "weight": 12, "modifier": [{"type": "minecraft:set_count", "count": 1}]},
                        {"type": "minecraft:item", "name": "minecraft:echo_shard", "weight": 14, "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 3}}]},
                        {"type": "minecraft:item", "name": "minecraft:experience_bottle", "weight": 18, "modifier": [{"type": "minecraft:set_count", "count": {"min": 10, "max": 18}}]},
                        {"type": "minecraft:item", "name": "minecraft:book", "weight": 14, "modifier": [{"type": "minecraft:enchant_with_levels", "levels": {"min": 28, "max": 30}}]},
                        {"type": "minecraft:loot_table", "value": f"{NS}:item/rods/neptunium_fishing_rod", "weight": 4},
                    ],
                }
            ]
        },
    )


def build_crates_and_journal_items() -> None:
    # 1. 3 Fishing Treasure Crates (inert minecraft:flint with short consumable -> zero-tick open!)
    crate_defs = [
        (
            "fishing_crate_common",
            "Rương Kho Báu Câu Cá (Thường)",
            "#E5E7EB",
            "uncommon",
            "Giữ Chuột Phải để mở Rương Thường (Khoáng sản, XP & cơ hội Cần Câu Sắt).",
            False,
        ),
        (
            "fishing_crate_rare",
            "Rương Hải Lưu (Hiếm)",
            "#38BDF8",
            "rare",
            "Giữ Chuột Phải để mở Rương Hiếm (Kim Cương, Sách Phù Phép & cơ hội Cần Kim Cương).",
            True,
        ),
        (
            "fishing_crate_abyssal",
            "Rương Vực Thẳm (Huyền Thoại)",
            "#C084FC",
            "epic",
            "Giữ Chuột Phải để mở Rương Vực Thẳm (Mảnh Netherite, Trái Tim Biển & Cần Hải Thần).",
            True,
        ),
    ]
    for cid, title, color, rarity, lore_line, glint in crate_defs:
        comps: dict[str, Any] = {
            "minecraft:item_name": {"text": title, "color": color, "bold": True},
            "minecraft:item_model": f"{NS}:{cid}",
            "minecraft:max_stack_size": 16,
            "minecraft:rarity": rarity,
            "minecraft:consumable": {
                "consume_seconds": 0.35,
                "animation": "none",
                "sound": "minecraft:block.barrel.open",
                "has_consume_particles": False,
            },
            "minecraft:custom_data": {f"{NS}:item": cid},
            "minecraft:lore": [
                {"text": lore_line, "color": "#E2E8F0", "italic": False},
                {"text": "✦ Chiến lợi phẩm từ Hệ Thống Câu Cá V2!", "color": "gold", "italic": True},
            ],
        }
        if glint:
            comps["minecraft:enchantment_glint_override"] = True
        write_json(
            DP / "loot_table" / "item" / f"{cid}.json",
            {
                "pools": [
                    {
                        "rolls": 1,
                        "entries": [
                            {
                                "type": "minecraft:item",
                                "name": "minecraft:flint",
                                "modifier": [
                                    {
                                        "type": "minecraft:set_components",
                                        "components": comps,
                                    }
                                ],
                            }
                        ],
                    }
                ]
            },
        )

    # 2. Physical Sổ Tay Kỷ Lục Câu Cá (`fishing_journal`, Recipe: 1 Book + 1 Cod)
    journal_comps = {
        "minecraft:item_name": {
            "text": "Sổ Tay Kỷ Lục Câu Cá (28 Loài)",
            "color": "#38BDF8",
            "bold": True,
        },
        "minecraft:item_model": f"{NS}:fishing_journal",
        "minecraft:max_stack_size": 1,
        "minecraft:rarity": "uncommon",
        "minecraft:enchantment_glint_override": True,
        "minecraft:damage_resistant": {"types": "#minecraft:is_fire"},
        "minecraft:consumable": {
            "consume_seconds": 3600.0,
            "animation": "none",
            "has_consume_particles": False,
        },
        "minecraft:use_cooldown": {
            "seconds": 0.5,
            "cooldown_group": f"{NS}:fishing_journal",
        },
        "minecraft:custom_data": {f"{NS}:item": "fishing_journal"},
        "minecraft:lore": [
            {
                "text": "Chuột Phải để xem Kỷ Lục Cá Nhân (cm), 8 Vùng Câu & Mẹo Canh Tâm!",
                "color": "#BAE6FD",
                "italic": False,
            },
            {
                "text": "28 loài cá (16 Aquaculture/Nether + 12 Hang/Băng/Đêm/Bão) + 3 Rương Kho Báu.",
                "color": "green",
                "italic": False,
            },
            {
                "text": "Chế tạo: 1 Sách + 1 Cá Tuyết Sống",
                "color": "gray",
                "italic": True,
            },
        ],
    }

    write_json(
        DP / "loot_table" / "item" / "fishing_journal.json",
        {
            "pools": [
                {
                    "rolls": 1,
                    "entries": [
                        {
                            "type": "minecraft:item",
                            "name": "minecraft:flint",
                            "modifier": [
                                {
                                    "type": "minecraft:set_components",
                                    "components": journal_comps,
                                }
                            ],
                        }
                    ],
                }
            ]
        },
    )

    write_json(
        DP / "recipe" / "fishing_journal.json",
        {
            "type": "minecraft:crafting_shapeless",
            "category": "misc",
            "ingredients": ["minecraft:book", "minecraft:cod"],
            "result": {
                "id": "minecraft:flint",
                "count": 1,
                "components": journal_comps,
            },
        },
    )


def build_predicates_dialogs_advancements() -> None:
    # 1. MC 26.3 Predicates (`type` not `condition`)
    write_json(
        DP / "predicate" / "fishing_v2" / "is_thundering.json",
        {"type": "minecraft:weather_check", "thundering": True},
    )
    write_json(
        DP / "predicate" / "fishing_v2" / "is_frozen.json",
        {
            "type": "minecraft:location_check",
            "predicate": {
                "biomes": [
                    "minecraft:frozen_ocean",
                    "minecraft:deep_frozen_ocean",
                    "minecraft:frozen_river",
                    "minecraft:snowy_plains",
                    "minecraft:ice_spikes",
                    "minecraft:snowy_taiga",
                    "minecraft:snowy_beach",
                    "minecraft:frozen_peaks",
                    "minecraft:jagged_peaks",
                    "minecraft:grove",
                ]
            },
        },
    )

    # 2. Native MC 26.3 Fishing Journal Dialog (`dialog/fishing_journal.json`)
    write_json(
        DP / "dialog" / "fishing_journal.json",
        {
            "type": "minecraft:multi_action",
            "title": {
                "text": "🎣 Sổ Tay Kỷ Lục Câu Cá — Tide V2 (28 Loài)",
                "color": "aqua",
                "bold": True,
            },
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": (
                            "Hệ thống Câu Cá V2 theo Vùng × Độ Sâu × Thời Tiết × Giờ Đêm "
                            "(giữ nguyên 100% 12 loài Cá Hư Không Stellarity ở The End!).\n"
                            "• 4 Phẩm chất: Thường (60%) · Hiếm (26%) · Sử Thi (11%) · Huyền Thoại (3%) — kích thước 18–240 cm.\n"
                            "• Canh tâm ★ trên thanh Căng Dây ActionBar khi giật cần: +1 Phẩm chất, +25% chiều dài cm & thêm cơ hội Rương Kho Báu!"
                        ),
                        "color": "gray",
                    },
                }
            ],
            "columns": 1,
            "actions": [
                {
                    "label": {
                        "text": "🏆 Xem Kỷ Lục Cá Nhân (Tổng Cá · Best cm · Rương)",
                        "color": "gold",
                    },
                    "action": {
                        "type": "minecraft:run_command",
                        "command": "trigger tm_fish set 1",
                    },
                },
                {
                    "label": {
                        "text": "🗺 Bản Đồ 8 Vùng Câu & 28 Loài Cá Đặc Sản",
                        "color": "aqua",
                    },
                    "action": {
                        "type": "minecraft:run_command",
                        "command": "trigger tm_fish set 2",
                    },
                },
                {
                    "label": {
                        "text": "🎁 Hướng Dẫn Thanh Căng Dây & 3 Bậc Rương Kho Báu",
                        "color": "light_purple",
                    },
                    "action": {
                        "type": "minecraft:run_command",
                        "command": "trigger tm_fish set 3",
                    },
                },
                {
                    "label": {
                        "text": "⬅ Quay Lại Sổ Tay Chính",
                        "color": "gray",
                    },
                    "action": {
                        "type": "minecraft:run_command",
                        "command": "trigger tm_dialog set 1",
                    },
                },
            ],
        },
    )

    # 3. Update `advancement/event/fishing_catch.json` -> call `fishing_v2/on_catch`!
    write_json(
        DP / "advancement" / "event" / "fishing_catch.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "reeled": {
                    "trigger": "minecraft:fishing_rod_hooked",
                    "conditions": {"item": {"items": "#minecraft:fishes"}},
                }
            },
            "rewards": {"function": f"{NS}:fishing_v2/on_catch"},
        },
    )

    # 4. Zero-tick Crate Open Advancements (`fishing_crate_{common,rare,abyssal}.json`)
    for tier in ("common", "rare", "abyssal"):
        write_json(
            DP / "advancement" / "event" / f"fishing_crate_{tier}.json",
            {
                "parent": f"{NS}:event/root",
                "criteria": {
                    "open": {
                        "trigger": "minecraft:consume_item",
                        "conditions": {
                            "item": {
                                "items": "minecraft:flint",
                                "predicates": {
                                    "minecraft:custom_data": {
                                        f"{NS}:item": f"fishing_crate_{tier}"
                                    }
                                },
                            }
                        },
                    }
                },
                "rewards": {"function": f"{NS}:fishing_v2/open_crate_{tier}"},
            },
        )

    # 5. Zero-tick Fishing Journal Use Advancement (`fishing_crate_journal`? No, `fishing_journal_use.json`)
    write_json(
        DP / "advancement" / "event" / "fishing_journal_use.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "use": {
                    "trigger": "minecraft:using_item",
                    "conditions": {
                        "item": {
                            "items": "minecraft:flint",
                            "predicates": {
                                "minecraft:custom_data": {
                                    f"{NS}:item": "fishing_journal"
                                }
                            },
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:fishing_v2/open_journal"},
        },
    )


def build_functions() -> int:
    fn_count = 0

    def emit(rel: str, lines: list[str]) -> None:
        nonlocal fn_count
        write_fn(f"fishing_v2/{rel}.mcfunction", lines)
        fn_count += 1

    # 1. fishing_v2/init.mcfunction
    emit(
        "init",
        [
            "# Wave E: Tide-Style Interactive Fishing V2 Init (Stellarity End-Safe)",
            "scoreboard objectives add tm_fish trigger",
            "scoreboard objectives add tm.fish_total dummy",
            "scoreboard objectives add tm.fish_best_cm dummy",
            "scoreboard objectives add tm.fish_epic dummy",
            "scoreboard objectives add tm.fish_crates dummy",
            "scoreboard objectives add tm.fish_cm dummy",
            "scoreboard objectives add tm.fish_rarity dummy",
            "scoreboard objectives add tm.fish_bar dummy",
            "scoreboard objectives add tm.fish_dir dummy",
            "scoreboard objectives add tm.fish_step dummy",
            "scoreboard objectives add tm.fish_sweet dummy",
            "scoreboard objectives add tm.fish_grace dummy",
            "scoreboard objectives add tm.fish_ui_cd dummy",
            "execute unless score #fishing_v2 tm.cfg matches 0..1 run scoreboard players set #fishing_v2 tm.cfg 1",
            "scoreboard players enable @a tm_fish",
        ],
    )

    # 2. fishing_v2/tick_2t.mcfunction (self-throttled 2-tick ActionBar Reel Tension Minigame)
    emit(
        "tick_2t",
        [
            "# Self-throttled 2-tick cadence (non-blocking ActionBar Reel Tension Minigame)",
            "execute unless score #fishing_v2 tm.cfg matches 1 run return 0",
            "scoreboard players add #f2_t tm.clock 1",
            "execute if score #f2_t tm.clock matches 1 run return 0",
            "scoreboard players set #f2_t tm.clock 0",
            "# Fast filter: only players holding a fishing rod outside The End (leaves Stellarity 100% untouched!)",
            f"execute as @a unless predicate {NS}:dim/is_end if items entity @s weapon.* minecraft:fishing_rod at @s run function {NS}:fishing_v2/player_bar_2t",
            "# Decay grace timer for players who just reeled in or swapped away from rod",
            f"execute as @a[scores={{tm.fish_grace=1..}}] unless items entity @s weapon.* minecraft:fishing_rod run function {NS}:fishing_v2/decay_grace",
        ],
    )

    emit(
        "decay_grace",
        [
            "scoreboard players remove @s tm.fish_grace 1",
            "execute if score @s tm.fish_grace matches ..0 run scoreboard players set @s tm.fish_sweet 0",
        ],
    )

    # 3. fishing_v2/player_bar_2t.mcfunction
    emit(
        "player_bar_2t",
        [
            "# Active bobber within 32b? Run oscillating tension bar; otherwise decay sweet-spot grace",
            f"execute unless entity @e[type=minecraft:fishing_bobber,distance=..32] run return run function {NS}:fishing_v2/decay_grace",
            "# Initialize direction & cursor cleanly on first cast",
            "scoreboard players add @s tm.fish_bar 0",
            "scoreboard players add @s tm.fish_step 0",
            "execute unless score @s tm.fish_dir matches -1..1 run scoreboard players set @s tm.fish_dir 1",
            "execute if score @s tm.fish_dir matches 0 run scoreboard players set @s tm.fish_dir 1",
            "# Advance bar every 4 ticks (2 calls of 2t = 0.2s per notch -> crisp & lag-friendly)",
            "scoreboard players add @s tm.fish_step 1",
            "execute if score @s tm.fish_step matches 2.. run scoreboard players set @s tm.fish_step 0",
            "execute if score @s tm.fish_step matches 0 if score @s tm.fish_dir matches 1 run scoreboard players add @s tm.fish_bar 1",
            "execute if score @s tm.fish_step matches 0 if score @s tm.fish_dir matches -1 run scoreboard players remove @s tm.fish_bar 1",
            "execute if score @s tm.fish_bar matches 6.. run scoreboard players set @s tm.fish_bar 6",
            "execute if score @s tm.fish_bar matches 6.. run scoreboard players set @s tm.fish_dir -1",
            "execute if score @s tm.fish_bar matches ..0 run scoreboard players set @s tm.fish_bar 0",
            "execute if score @s tm.fish_bar matches ..0 run scoreboard players set @s tm.fish_dir 1",
            "# Sweet spot center (notch 3) sets tm.fish_sweet=1 + 6t (0.3s) ping grace window",
            "execute if score @s tm.fish_bar matches 3 run scoreboard players set @s tm.fish_sweet 1",
            "execute if score @s tm.fish_bar matches 3 run scoreboard players set @s tm.fish_grace 3",
            f"execute unless score @s tm.fish_bar matches 3 if score @s tm.fish_grace matches 1.. run function {NS}:fishing_v2/decay_grace",
            # Render oscillating ActionBar indicator
            'execute if score @s tm.fish_bar matches 0 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"aqua"},{"text":"[","color":"dark_gray"},{"text":"●","color":"red","bold":true},{"text":" ■ ■ ","color":"gray"},{"text":"| ★ |","color":"gold"},{"text":" ■ ■ ■","color":"gray"},{"text":"]","color":"dark_gray"}]',
            'execute if score @s tm.fish_bar matches 1 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"aqua"},{"text":"[","color":"dark_gray"},{"text":"■ ","color":"gray"},{"text":"●","color":"yellow","bold":true},{"text":" ■ ","color":"gray"},{"text":"| ★ |","color":"gold"},{"text":" ■ ■ ■","color":"gray"},{"text":"]","color":"dark_gray"}]',
            'execute if score @s tm.fish_bar matches 2 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"aqua"},{"text":"[","color":"dark_gray"},{"text":"■ ■ ","color":"gray"},{"text":"●","color":"green","bold":true},{"text":" ","color":"gray"},{"text":"| ★ |","color":"gold"},{"text":" ■ ■ ■","color":"gray"},{"text":"] ","color":"dark_gray"},{"text":"Sắp Tới!","color":"green"}]',
            'execute if score @s tm.fish_bar matches 3 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"gold","bold":true},{"text":"[","color":"yellow"},{"text":"■ ■ ■ ","color":"dark_gray"},{"text":"| ✦ ★ ✦ |","color":"gold","bold":true},{"text":" ■ ■ ■","color":"dark_gray"},{"text":"] ","color":"yellow"},{"text":"★ TÂM VÀNG!","color":"green","bold":true}]',
            'execute if score @s tm.fish_bar matches 4 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"aqua"},{"text":"[","color":"dark_gray"},{"text":"■ ■ ■ ","color":"gray"},{"text":"| ★ |","color":"gold"},{"text":" ","color":"gray"},{"text":"●","color":"green","bold":true},{"text":" ■ ■","color":"gray"},{"text":"] ","color":"dark_gray"},{"text":"Sắp Tới!","color":"green"}]',
            'execute if score @s tm.fish_bar matches 5 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"aqua"},{"text":"[","color":"dark_gray"},{"text":"■ ■ ■ ","color":"gray"},{"text":"| ★ |","color":"gold"},{"text":" ■ ","color":"gray"},{"text":"●","color":"yellow","bold":true},{"text":" ■","color":"gray"},{"text":"]","color":"dark_gray"}]',
            'execute if score @s tm.fish_bar matches 6 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"aqua"},{"text":"[","color":"dark_gray"},{"text":"■ ■ ■ ","color":"gray"},{"text":"| ★ |","color":"gold"},{"text":" ■ ■ ","color":"gray"},{"text":"●","color":"red","bold":true},{"text":"]","color":"dark_gray"}]',
        ],
    )

    # 4. fishing_v2/on_catch.mcfunction (Overworld / Nether fishing catch entry point)
    emit(
        "on_catch",
        [
            f"advancement revoke @s only {NS}:event/fishing_catch",
            "# CRITICAL: Strictly never interfere with Stellarity End Void Fishing!",
            f"execute if predicate {NS}:dim/is_end run return 0",
            "execute unless score #fishing_v2 tm.cfg matches 1 run return 0",
            "# Determine Biome x Depth x Weather x Time pool",
            "scoreboard players set #f_pool tm.misc 0",
            "execute store result score #f_y tm.misc run data get entity @s Pos[1] 1",
            "execute store result score #f_tod tm.misc run time query daytime",
            "execute store result score #f_cond_roll tm.misc run random value 1..100",
            # Pool IDs:
            # 1=surface_freshwater, 2=surface_ocean, 3=surface_jungle, 4=surface_frozen,
            # 5=cave_underground, 6=night_rare, 7=storm_thunder, 8=nether_lava
            f"execute if predicate {NS}:dim/is_nether run scoreboard players set #f_pool tm.misc 8",
            "execute if score #f_pool tm.misc matches 0 if score #f_y tm.misc matches ..48 run scoreboard players set #f_pool tm.misc 5",
            f"execute if score #f_pool tm.misc matches 0 if predicate {NS}:fishing_v2/is_thundering if score #f_cond_roll tm.misc matches 1..70 run scoreboard players set #f_pool tm.misc 7",
            "execute if score #f_pool tm.misc matches 0 if score #f_tod tm.misc matches 13000..23000 if score #f_cond_roll tm.misc matches 1..45 run scoreboard players set #f_pool tm.misc 6",
            f"execute if score #f_pool tm.misc matches 0 if predicate {NS}:fishing_v2/is_frozen run scoreboard players set #f_pool tm.misc 4",
            f"execute if score #f_pool tm.misc matches 0 if predicate {NS}:biome/is_ocean run scoreboard players set #f_pool tm.misc 2",
            f"execute if score #f_pool tm.misc matches 0 if predicate {NS}:biome/is_jungle run scoreboard players set #f_pool tm.misc 3",
            "execute if score #f_pool tm.misc matches 0 run scoreboard players set #f_pool tm.misc 1",
            f"function {NS}:fishing_v2/resolve_catch",
        ],
    )

    # 5. fishing_v2/on_lava_catch.mcfunction (Optional hook for Nether Lava fishing to get Tide V2 cm/rarity/record!)
    emit(
        "on_lava_catch",
        [
            "execute unless score #fishing_v2 tm.cfg matches 1 run return 0",
            "scoreboard players set #f_pool tm.misc 8",
            f"function {NS}:fishing_v2/resolve_catch",
        ],
    )

    # 6. fishing_v2/resolve_catch.mcfunction (rolls rarity, length cm, sweet-spot boost, macro tag, PB, crates)
    emit(
        "resolve_catch",
        [
            "# Roll base rarity (1..100) + Rod & Luck bonuses",
            "execute store result score #f_roll tm.misc run random value 1..100",
            'execute if items entity @s weapon.* minecraft:fishing_rod[minecraft:custom_data~{"trip_monogatari:item":"iron_fishing_rod"}] run scoreboard players add #f_roll tm.misc 4',
            'execute if items entity @s weapon.* minecraft:fishing_rod[minecraft:custom_data~{"trip_monogatari:item":"diamond_fishing_rod"}] run scoreboard players add #f_roll tm.misc 9',
            'execute if items entity @s weapon.* minecraft:fishing_rod[minecraft:custom_data~{"trip_monogatari:item":"neptunium_fishing_rod"}] run scoreboard players add #f_roll tm.misc 16',
            'execute if items entity @s weapon.* minecraft:fishing_rod[minecraft:custom_data~{"trip_monogatari:item":"lava_fishing_rod"}] run scoreboard players add #f_roll tm.misc 9',
            "execute store result score #f_luck tm.misc run attribute @s minecraft:luck get 2",
            "execute if score #f_luck tm.misc matches 11.. run scoreboard players set #f_luck tm.misc 10",
            "execute if score #f_luck tm.misc matches 1.. run scoreboard players operation #f_roll tm.misc += #f_luck tm.misc",
            "# Map roll -> 4 Rarity Tiers (Thường 60% / Hiếm 26% / Sử Thi 11% / Huyền Thoại 3%)",
            "scoreboard players set @s tm.fish_rarity 1",
            "execute if score #f_roll tm.misc matches 61..86 run scoreboard players set @s tm.fish_rarity 2",
            "execute if score #f_roll tm.misc matches 87..97 run scoreboard players set @s tm.fish_rarity 3",
            "execute if score #f_roll tm.misc matches 98.. run scoreboard players set @s tm.fish_rarity 4",
            "# Apply Minigame Sweet Spot boost (+1 Rarity Tier, capped at 4!)",
            "scoreboard players set #f_was_sweet tm.misc 0",
            "execute if score @s tm.fish_sweet matches 1 run scoreboard players set #f_was_sweet tm.misc 1",
            "execute if score #f_was_sweet tm.misc matches 1 if score @s tm.fish_rarity matches ..3 run scoreboard players add @s tm.fish_rarity 1",
            "scoreboard players set @s tm.fish_sweet 0",
            "scoreboard players set @s tm.fish_grace 0",
            "# Roll Dynamic Length (18..240 cm) scaled by rarity",
            "execute if score @s tm.fish_rarity matches 1 store result score @s tm.fish_cm run random value 18..62",
            "execute if score @s tm.fish_rarity matches 2 store result score @s tm.fish_cm run random value 58..115",
            "execute if score @s tm.fish_rarity matches 3 store result score @s tm.fish_cm run random value 110..175",
            "execute if score @s tm.fish_rarity matches 4 store result score @s tm.fish_cm run random value 170..240",
            "# Sweet Spot +25% size bonus (clamped to 240 cm)",
            "scoreboard players set #c125 tm.misc 125",
            "scoreboard players set #c100 tm.misc 100",
            "execute if score #f_was_sweet tm.misc matches 1 run scoreboard players operation @s tm.fish_cm *= #c125 tm.misc",
            "execute if score #f_was_sweet tm.misc matches 1 run scoreboard players operation @s tm.fish_cm /= #c100 tm.misc",
            "execute if score @s tm.fish_cm matches 241.. run scoreboard players set @s tm.fish_cm 240",
            "# Spawn temporary invulnerable item entity & fill from selected pool",
            'summon minecraft:item ~ ~0.25 ~ {Tags:["tm.fish_fresh"],PickupDelay:40s,Invulnerable:1b,Item:{id:"minecraft:cooked_salmon",count:1}}',
            f"execute if score #f_pool tm.misc matches 1 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot {NS}:fishing_v2/surface_freshwater",
            f"execute if score #f_pool tm.misc matches 2 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot {NS}:fishing_v2/surface_ocean",
            f"execute if score #f_pool tm.misc matches 3 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot {NS}:fishing_v2/surface_jungle",
            f"execute if score #f_pool tm.misc matches 4 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot {NS}:fishing_v2/surface_frozen",
            f"execute if score #f_pool tm.misc matches 5 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot {NS}:fishing_v2/cave_underground",
            f"execute if score #f_pool tm.misc matches 6 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot {NS}:fishing_v2/night_rare",
            f"execute if score #f_pool tm.misc matches 7 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot {NS}:fishing_v2/storm_thunder",
            f"execute if score #f_pool tm.misc matches 8 run loot replace entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] contents loot {NS}:fishing_v2/nether_lava",
            "# Prepare macro payload in storage trip_monogatari:fish_tmp",
            f'data modify storage {NS}:fish_tmp payload set value {{name:"Cá Đặc Sản",cm:50,rarity_id:1,rarity_vi:"Thường",rarity_color:"#E5E7EB",rarity_icon:"◆",env_vi:"Nước Ngọt"}}',
            f'data modify storage {NS}:fish_tmp payload.name set from entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] Item.components."minecraft:item_name".text',
            f"execute store result storage {NS}:fish_tmp payload.cm int 1 run scoreboard players get @s tm.fish_cm",
            f"execute store result storage {NS}:fish_tmp payload.rarity_id int 1 run scoreboard players get @s tm.fish_rarity",
            f'execute if score @s tm.fish_rarity matches 1 run data modify storage {NS}:fish_tmp payload merge value {{rarity_vi:"Thường",rarity_color:"#E5E7EB",rarity_icon:"◆"}}',
            f'execute if score @s tm.fish_rarity matches 2 run data modify storage {NS}:fish_tmp payload merge value {{rarity_vi:"Hiếm",rarity_color:"#38BDF8",rarity_icon:"✦"}}',
            f'execute if score @s tm.fish_rarity matches 3 run data modify storage {NS}:fish_tmp payload merge value {{rarity_vi:"Sử Thi",rarity_color:"#C084FC",rarity_icon:"★"}}',
            f'execute if score @s tm.fish_rarity matches 4 run data modify storage {NS}:fish_tmp payload merge value {{rarity_vi:"Huyền Thoại",rarity_color:"#F59E0B",rarity_icon:"♛"}}',
            f'execute if score #f_pool tm.misc matches 1 run data modify storage {NS}:fish_tmp payload.env_vi set value "Sông Suối / Nước Ngọt"',
            f'execute if score #f_pool tm.misc matches 2 run data modify storage {NS}:fish_tmp payload.env_vi set value "Đại Dương Sâu"',
            f'execute if score #f_pool tm.misc matches 3 run data modify storage {NS}:fish_tmp payload.env_vi set value "Rừng Rậm / Đầm Lầy"',
            f'execute if score #f_pool tm.misc matches 4 run data modify storage {NS}:fish_tmp payload.env_vi set value "Vùng Băng Giá"',
            f'execute if score #f_pool tm.misc matches 5 run data modify storage {NS}:fish_tmp payload.env_vi set value "Hang Ngầm (Y ≤ 48)"',
            f'execute if score #f_pool tm.misc matches 6 run data modify storage {NS}:fish_tmp payload.env_vi set value "Đêm Khuya Huyền Bí"',
            f'execute if score #f_pool tm.misc matches 7 run data modify storage {NS}:fish_tmp payload.env_vi set value "Bão Sấm Sét"',
            f'execute if score #f_pool tm.misc matches 8 run data modify storage {NS}:fish_tmp payload.env_vi set value "Biển Dung Nham Nether"',
            "# Apply dynamic custom_name & lore via MC 26.3 macro item_modifier",
            f"function {NS}:fishing_v2/tag_fish_macro with storage {NS}:fish_tmp payload",
            "# Deliver immediately into angler's inventory",
            "execute as @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] run data merge entity @s {PickupDelay:0s}",
            "execute as @n[type=minecraft:item,tag=tm.fish_fresh,distance=..3] run tp @s ~ ~0.1 ~",
            "tag @e[type=minecraft:item,tag=tm.fish_fresh,distance=..4] remove tm.fish_fresh",
            "# Update totals, Epic/Legendary counter & Personal Best record (init unset scores to 0 first!)",
            "scoreboard players add @s tm.fish_best_cm 0",
            "scoreboard players add @s tm.fish_epic 0",
            "scoreboard players add @s tm.fish_crates 0",
            "scoreboard players add @s tm.fish_total 1",
            "execute if score @s tm.fish_rarity matches 3.. run scoreboard players add @s tm.fish_epic 1",
            "scoreboard players set #f_new_pb tm.misc 0",
            "execute if score @s tm.fish_cm > @s tm.fish_best_cm run scoreboard players set #f_new_pb tm.misc 1",
            "execute if score #f_new_pb tm.misc matches 1 run scoreboard players operation @s tm.fish_best_cm = @s tm.fish_cm",
            f"execute if score #f_new_pb tm.misc matches 1 run function {NS}:fishing_v2/celebrate_pb with storage {NS}:fish_tmp payload",
            f"execute if score #f_new_pb tm.misc matches 0 run function {NS}:fishing_v2/announce_catch with storage {NS}:fish_tmp payload",
            "# Roll bonus Fishing Treasure Crate (boosted by Sweet Spot!)",
            f"function {NS}:fishing_v2/roll_crate",
        ],
    )

    # 7. fishing_v2/tag_fish_macro.mcfunction (MC 26.3 inline item_modifier macro!)
    emit(
        "tag_fish_macro",
        [
            "# MC 26.3 Macro Item Modifier: tag fish with exact cm, Rarity & Environment",
            '$item modify entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..4] contents {type:"minecraft:set_name",target:"custom_name",name:{text:"$(rarity_icon) $(name) [$(cm) cm]",color:"$(rarity_color)",italic:false,bold:true}}',
            '$item modify entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..4] contents {type:"minecraft:set_lore",entity:"this",mode:"append",lore:[{text:"✦ Phẩm Chất: $(rarity_vi) · Kích Thước: $(cm) cm",color:"$(rarity_color)",italic:false},{text:"✦ Môi Trường: $(env_vi)",color:"aqua",italic:false}]}',
            '$item modify entity @n[type=minecraft:item,tag=tm.fish_fresh,distance=..4] contents {type:"minecraft:set_custom_data",tag:{"trip_monogatari:fish_cm":$(cm),"trip_monogatari:fish_rarity":$(rarity_id)}}',
        ],
    )

    # 8. Catch feedback & Personal Best celebration macros
    emit(
        "celebrate_pb",
        [
            "playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.25",
            "particle minecraft:totem_of_undying ~ ~1.2 ~ 0.5 0.5 0.5 0.12 20 force @a[distance=..32]",
            '$title @s actionbar [{"text":"🏆 KỶ LỤC MỚI! ","color":"gold","bold":true},{"text":"$(rarity_icon) $(name) ","color":"$(rarity_color)","bold":true},{"text":"[$(cm) cm · $(rarity_vi)]","color":"yellow"}]',
            '$tellraw @s [{"text":"🏆 [KỶ LỤC CÂU CÁ MỚI] ","color":"gold","bold":true},{"text":"$(rarity_icon) $(name) ","color":"$(rarity_color)","bold":true},{"text":"dài ","color":"gray"},{"text":"$(cm) cm","color":"yellow","bold":true},{"text":" ($(rarity_vi) · $(env_vi))!","color":"aqua"}]',
        ],
    )

    emit(
        "announce_catch",
        [
            "playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 0.7 1.35",
            '$execute if score #f_was_sweet tm.misc matches 1 run title @s actionbar [{"text":"★ TÂM VÀNG! ","color":"gold","bold":true},{"text":"$(rarity_icon) $(name) ","color":"$(rarity_color)","bold":true},{"text":"[$(cm) cm · $(rarity_vi)]","color":"green"}]',
            '$execute if score #f_was_sweet tm.misc matches 0 run title @s actionbar [{"text":"🎣 Câu trúng: ","color":"aqua"},{"text":"$(rarity_icon) $(name) ","color":"$(rarity_color)","bold":true},{"text":"[$(cm) cm · $(rarity_vi)]","color":"gray"}]',
        ],
    )

    # 9. fishing_v2/roll_crate.mcfunction
    emit(
        "roll_crate",
        [
            "# Roll bonus Fishing Treasure Crate (Base 17% total; Sweet Spot +20% total = 37%!)",
            "execute store result score #f_crate tm.misc run random value 1..100",
            "scoreboard players set #f_c_abyss tm.misc 1",
            "scoreboard players set #f_c_rare tm.misc 5",
            "scoreboard players set #f_c_comm tm.misc 17",
            "execute if score #f_was_sweet tm.misc matches 1 run scoreboard players set #f_c_abyss tm.misc 4",
            "execute if score #f_was_sweet tm.misc matches 1 run scoreboard players set #f_c_rare tm.misc 14",
            "execute if score #f_was_sweet tm.misc matches 1 run scoreboard players set #f_c_comm tm.misc 37",
            "execute if score @s tm.fish_rarity matches 4 run scoreboard players add #f_c_abyss tm.misc 4",
            f"execute if score #f_crate tm.misc <= #f_c_abyss tm.misc run loot give @s loot {NS}:item/fishing_crate_abyssal",
            'execute if score #f_crate tm.misc <= #f_c_abyss tm.misc run tellraw @s [{"text":"🎁 [KHO BÁU VỰC THẲM] ","color":"light_purple","bold":true},{"text":"Bạn vớt được Rương Vực Thẳm! Giữ Chuột Phải để mở!","color":"yellow"}]',
            "execute if score #f_crate tm.misc <= #f_c_abyss tm.misc run return 0",
            f"execute if score #f_crate tm.misc <= #f_c_rare tm.misc run loot give @s loot {NS}:item/fishing_crate_rare",
            'execute if score #f_crate tm.misc <= #f_c_rare tm.misc run tellraw @s [{"text":"🎁 [KHO BÁU HIẾM] ","color":"aqua","bold":true},{"text":"Bạn vớt được Rương Hải Lưu! Giữ Chuột Phải để mở!","color":"green"}]',
            "execute if score #f_crate tm.misc <= #f_c_rare tm.misc run return 0",
            f"execute if score #f_crate tm.misc <= #f_c_comm tm.misc run loot give @s loot {NS}:item/fishing_crate_common",
            'execute if score #f_crate tm.misc <= #f_c_comm tm.misc run tellraw @s [{"text":"🎁 [RƯƠNG CÂU CÁ] ","color":"gold","bold":true},{"text":"Bạn vớt được Rương Kho Báu Thường! Giữ Chuột Phải để mở!","color":"gray"}]',
        ],
    )

    # 10. Crate Open Handlers (Common / Rare / Abyssal)
    crate_meta = [
        ("common", "Rương Kho Báu Thường", "#E5E7EB", 20, "minecraft:happy_villager", "1.1"),
        ("rare", "Rương Hải Lưu Hiếm", "#38BDF8", 45, "minecraft:enchant", "1.25"),
        ("abyssal", "Rương Vực Thẳm Huyền Thoại", "#C084FC", 90, "minecraft:totem_of_undying", "1.4"),
    ]
    for tier, label, color, xp_amt, part, pitch in crate_meta:
        emit(
            f"open_crate_{tier}",
            [
                f"advancement revoke @s only {NS}:event/fishing_crate_{tier}",
                f"loot give @s loot {NS}:fishing_v2/crate_{tier}_rewards",
                f"xp add @s {xp_amt} points",
                "scoreboard players add @s tm.fish_crates 1",
                f"playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.85 {pitch}",
                f"particle {part} ~ ~1.1 ~ 0.45 0.45 0.45 0.12 20 force @a[distance=..28]",
                f'tellraw @s [{{"text":"🎁 [MỞ RƯƠNG] ","color":"gold","bold":true}},{{"text":"Đã mở {label}","color":"{color}","bold":true}},{{"text":" (+{xp_amt} XP & chiến lợi phẩm vào túi đồ)!","color":"green"}}]',
            ],
        )

    # 11. Fishing Journal Right-Click & Trigger Handlers
    emit(
        "open_journal",
        [
            f"advancement revoke @s only {NS}:event/fishing_journal_use",
            "execute if score @s tm.fish_ui_cd matches 1.. run return 0",
            "scoreboard players set @s tm.fish_ui_cd 1",
            "scoreboard players enable @s tm_fish",
            "playsound minecraft:item.book.page_turn player @s ~ ~ ~ 0.9 1.1",
            f"dialog show @s {NS}:fishing_journal",
        ],
    )

    emit(
        "tick_1s",
        [
            "# 1-second fishing_v2 housekeeping (enable trigger & clear journal cooldown)",
            "execute unless score #fishing_v2 tm.cfg matches 1 run return 0",
            "scoreboard players enable @a tm_fish",
            "execute as @a[scores={tm.fish_ui_cd=1..}] run scoreboard players remove @s tm.fish_ui_cd 1",
        ],
    )

    emit(
        "handle_trigger",
        [
            "# /trigger tm_fish dispatcher for Sổ Tay Kỷ Lục Câu Cá",
            f"execute if score @s tm_fish matches 1 run function {NS}:fishing_v2/show_record",
            f"execute if score @s tm_fish matches 2 run function {NS}:fishing_v2/show_biomes",
            f"execute if score @s tm_fish matches 3 run function {NS}:fishing_v2/show_tips",
            "scoreboard players set @s tm_fish 0",
            "scoreboard players enable @s tm_fish",
        ],
    )

    emit(
        "show_record",
        [
            "scoreboard players add @s tm.fish_total 0",
            "scoreboard players add @s tm.fish_best_cm 0",
            "scoreboard players add @s tm.fish_epic 0",
            "scoreboard players add @s tm.fish_crates 0",
            'tellraw @s [{"text":"━━━━━━━━━ 🏆 KỶ LỤC CÂU CÁ CÁ NHÂN ━━━━━━━━━","color":"gold","bold":true}]',
            'tellraw @s [{"text":"• Tổng số cá đã câu (V2): ","color":"gray"},{"score":{"name":"@s","objective":"tm.fish_total"},"color":"aqua","bold":true},{"text":" con","color":"gray"}]',
            'tellraw @s [{"text":"• Kỷ lục kích thước lớn nhất: ","color":"gray"},{"score":{"name":"@s","objective":"tm.fish_best_cm"},"color":"yellow","bold":true},{"text":" cm","color":"yellow"}]',
            'tellraw @s [{"text":"• Số cá Sử Thi / Huyền Thoại: ","color":"gray"},{"score":{"name":"@s","objective":"tm.fish_epic"},"color":"light_purple","bold":true},{"text":" con","color":"gray"}]',
            'tellraw @s [{"text":"• Số Rương Kho Báu đã mở: ","color":"gray"},{"score":{"name":"@s","objective":"tm.fish_crates"},"color":"green","bold":true},{"text":" rương","color":"gray"}]',
        ],
    )

    emit(
        "show_biomes",
        [
            'tellraw @s [{"text":"━━━━━━━━━ 🗺 8 VÙNG CÂU × 28 LOÀI CÁ ━━━━━━━━━","color":"aqua","bold":true}]',
            'tellraw @s [{"text":"1. Sông/Nước Ngọt: ","color":"green"},{"text":"Cá Hồi Nâu, Hồi Cầu Vồng, Vược Miệng Nhỏ, Cá Trê","color":"gray"}]',
            'tellraw @s [{"text":"2. Đại Dương: ","color":"blue"},{"text":"Cá Ngừ, Cá Bơn Đại Tây Dương, Hồi Hồng, Cá Quỷ Vực Thẳm","color":"gray"}]',
            'tellraw @s [{"text":"3. Rừng Rậm/Đầm Lầy: ","color":"dark_green"},{"text":"Hải Tượng Long, Cá Hổ Piranha, Cá Sấu Hỏa Tiễn","color":"gray"}]',
            'tellraw @s [{"text":"4. Vùng Băng Giá: ","color":"aqua"},{"text":"Cá Tuyết Băng Giá, Măng Sông Băng, Hồi Cực Quang, Hồi Hồng","color":"gray"}]',
            'tellraw @s [{"text":"5. Hang Ngầm (Y ≤ 48): ","color":"light_purple"},{"text":"Cá Mù Hang Sâu, Chép Thạch Anh Tím, Lươn Sculk","color":"gray"}]',
            'tellraw @s [{"text":"6. Đêm Khuya (13k–23k): ","color":"#818CF8"},{"text":"Cá Koi Ánh Trăng, Đuối Tinh Quang, Đèn Lồng Nửa Đêm","color":"gray"}]',
            'tellraw @s [{"text":"7. Bão Sấm Sét: ","color":"yellow"},{"text":"Nhồng Sấm Sét, Cá Cờ Cuồng Phong, Cá Quỷ Vực Thẳm","color":"gray"}]',
            'tellraw @s [{"text":"8. Biển Lava Nether: ","color":"gold"},{"text":"6 loài Cá Địa Ngục (dùng Cần Câu Dung Nham) · The End giữ 12 Cá Stellarity!","color":"gray"}]',
        ],
    )

    emit(
        "show_tips",
        [
            'tellraw @s [{"text":"━━━━━━━━━ 🎁 MẸO CANH TÂM & 3 BẬC RƯƠNG ━━━━━━━━━","color":"light_purple","bold":true}]',
            'tellraw @s [{"text":"• Thanh Căng Dây ActionBar: ","color":"gold"},{"text":"Khi phao đang nổi, giật cần đúng lúc dấu ★ sáng vàng để nhận +1 Phẩm chất, +25% chiều dài cm và +20% tỉ lệ vớt Rương!","color":"gray"}]',
            'tellraw @s [{"text":"• Rương Thường / Hiếm / Vực Thẳm: ","color":"aqua"},{"text":"Giữ Chuột Phải để mở ngay trong tay — rơi khoáng sản, sách phù phép, Mảnh Netherite & Cần Câu Đặc Biệt!","color":"gray"}]',
        ],
    )

    return fn_count


def main() -> int:
    generate_rp_assets()
    build_fish_and_pool_loot_tables()
    build_crates_and_journal_items()
    build_predicates_dialogs_advancements()
    fn_count = build_functions()
    print(
        f"[Wave E] Generated 12 new fish species (28 total), 8 catch pools, 3 crate reward pools, "
        f"3 crates + fishing_journal (RP+DP), {fn_count} mcfunctions, and updated fishing_catch.json."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
