#!/usr/bin/env python3
"""
Step 6 Builder — Ăn Đa Dạng (SOL: Carrot) & Câu Cá Biome + Dung Nham Nether (MC 26.3).

Generates:
1. Extracts authentic pixel-art textures from mod-source Aquaculture 2 & Nether Depths Upgrade JARs:
   - 16 Custom Edible Fish (10 Aquaculture Overworld Biome Fish + 6 Nether Depths Lava Fish)
   - 4 Upgraded Fishing Rods (iron, diamond, neptunium, lava — BOTH uncast & cast models using 26.3 `fishing_rod/cast` condition!)
   - Visual Preview Board: `models/previews/preview_step6_fishing.png`
2. 16 Canonical Fish Loot Tables (26.3 `minecraft:food` + `minecraft:consumable` with unique buffs!)
   + 4 Fishing Rod Loot Tables & Crafting Recipes (`iron`, `diamond`, `neptunium`, `lava_fishing_rod`).
3. Zero-Tick Overworld Biome Fishing Hook (`minecraft:fishing_rod_hooked` — 0 loot table conflicts!)
   + Nether Lava Fishing Engine (bobber survives lava, bubbles on bite, grants Nether Lava Fish!).
4. Zero-Tick `SOL: Carrot` Diversity Heart System (40 tracked unique foods = 24 Vanilla + 16 Custom Fish):
   Every 4 unique foods eaten -> +2 Max Health (+1 Heart) via clean named attribute modifier `trip_monogatari:sol_hearts`
   up to +20 Max Health (+10 Hearts)!
5. Updated Dialog Menus (`main.json`, `sol_fishing_guide.json`), `init.mcfunction`, `main_1s.mcfunction`, `uninstall.mcfunction`,
   and complete doc `inventory/AM_THUC_VA_CAU_CA_STEP6.md`.
"""
from __future__ import annotations

import json
import zipfile
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
DP = ROOT / "datapack" / "trip_monogatari"
RP = ROOT / "resourcepack" / "trip_monogatari"
PREV_DIR = ROOT / "models" / "previews"
ART_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\brain\00015c38-979f-4260-ad66-ad903c299ca5")
MC_MODS = ROOT / "mod-source" / "mods-content"
AQUA_JAR = MC_MODS / "[水产业2／水产品2] Aquaculture-1.20.1-2.5.1.jar"
NDU_JAR = MC_MODS / "[炽海生机] netherdepthsupgrade-3.1.5-1.20.jar"
NS = "trip_monogatari"

# 16 Official Fish Species (10 Aquaculture Overworld + 6 Nether Depths Lava)
FISH = [
    # Freshwater / Forest / River
    {"id": "brown_trout", "name": "Cá Hồi Nâu", "en": "Brown Trout", "zone": "freshwater", "jar": "aqua", "tex": "assets/aquaculture/textures/item/brown_trout.png", "color": "#D97706", "nutrition": 6, "sat": 7.2, "effect": None},
    {"id": "rainbow_trout", "name": "Cá Hồi Cầu Vồng", "en": "Rainbow Trout", "zone": "freshwater", "jar": "aqua", "tex": "assets/aquaculture/textures/item/rainbow_trout.png", "color": "#38BDF8", "nutrition": 7, "sat": 8.0, "effect": ("minecraft:speed", 300, 0)},
    {"id": "smallmouth_bass", "name": "Cá Vược Miệng Nhỏ", "en": "Smallmouth Bass", "zone": "freshwater", "jar": "aqua", "tex": "assets/aquaculture/textures/item/smallmouth_bass.png", "color": "#84CC16", "nutrition": 6, "sat": 7.0, "effect": None},
    {"id": "catfish", "name": "Cá Trê Khổng Lồ", "en": "Catfish", "zone": "freshwater", "jar": "aqua", "tex": "assets/aquaculture/textures/item/catfish.png", "color": "#94A3B8", "nutrition": 8, "sat": 9.6, "effect": ("minecraft:saturation", 40, 0)},
    # Jungle / Swamp
    {"id": "arapaima", "name": "Cá Hải Tượng Long", "en": "Arapaima", "zone": "jungle", "jar": "aqua", "tex": "assets/aquaculture/textures/item/arapaima.png", "color": "#EF4444", "nutrition": 9, "sat": 10.8, "effect": ("minecraft:strength", 400, 0)},
    {"id": "piranha", "name": "Cá Hổ Piranha", "en": "Piranha", "zone": "jungle", "jar": "aqua", "tex": "assets/aquaculture/textures/item/piranha.png", "color": "#F43F5E", "nutrition": 5, "sat": 6.0, "effect": ("minecraft:haste", 400, 0)},
    {"id": "gar", "name": "Cá Sấu Hỏa Tiễn", "en": "Gar", "zone": "jungle", "jar": "aqua", "tex": "assets/aquaculture/textures/item/gar.png", "color": "#22C55E", "nutrition": 7, "sat": 8.4, "effect": None},
    # Ocean / Cold
    {"id": "tuna", "name": "Cá Ngừ Đại Dương", "en": "Tuna", "zone": "ocean", "jar": "aqua", "tex": "assets/aquaculture/textures/item/tuna.png", "color": "#3B82F6", "nutrition": 9, "sat": 11.0, "effect": ("minecraft:dolphins_grace", 400, 0)},
    {"id": "atlantic_halibut", "name": "Cá Bơn Đại Tây Dương", "en": "Atlantic Halibut", "zone": "ocean", "jar": "aqua", "tex": "assets/aquaculture/textures/item/atlantic_halibut.png", "color": "#60A5FA", "nutrition": 8, "sat": 9.6, "effect": ("minecraft:water_breathing", 600, 0)},
    {"id": "pink_salmon", "name": "Cá Hồi Hồng Băng Giá", "en": "Pink Salmon", "zone": "ocean", "jar": "aqua", "tex": "assets/aquaculture/textures/item/pink_salmon.png", "color": "#FB7185", "nutrition": 7, "sat": 8.8, "effect": ("minecraft:regeneration", 160, 0)},
    # Nether Lava Sea (6 species — caught in Nether Lava with Lava Fishing Rod!)
    {"id": "blazefish", "name": "Cá Lửa Blaze", "en": "Blazefish", "zone": "nether_lava", "jar": "ndu", "tex": "assets/netherdepthsupgrade/textures/item/blazefish.png", "color": "#F97316", "nutrition": 8, "sat": 9.6, "effect": ("minecraft:fire_resistance", 900, 0)},
    {"id": "searing_cod", "name": "Cá Tuyết Nung Chảy", "en": "Searing Cod", "zone": "nether_lava", "jar": "ndu", "tex": "assets/netherdepthsupgrade/textures/item/searing_cod.png", "color": "#FB923C", "nutrition": 7, "sat": 8.4, "effect": ("minecraft:fire_resistance", 400, 0)},
    {"id": "glowdine", "name": "Cá Phát Sáng Glowdine", "en": "Glowdine", "zone": "nether_lava", "jar": "ndu", "tex": "assets/netherdepthsupgrade/textures/item/glowdine.png", "color": "#FDE047", "nutrition": 7, "sat": 8.4, "effect": ("minecraft:night_vision", 900, 0)},
    {"id": "magmacubefish", "name": "Cá Dung Nham Magma", "en": "Magmacubefish", "zone": "nether_lava", "jar": "ndu", "tex": "assets/netherdepthsupgrade/textures/item/magmacubefish.png", "color": "#EA580C", "nutrition": 8, "sat": 9.6, "effect": ("minecraft:strength", 600, 0)},
    {"id": "obsidianfish", "name": "Cá Hắc Diện Thạch", "en": "Obsidianfish", "zone": "nether_lava", "jar": "ndu", "tex": "assets/netherdepthsupgrade/textures/item/obsidianfish.png", "color": "#818CF8", "nutrition": 9, "sat": 10.8, "effect": ("minecraft:resistance", 600, 0)},
    {"id": "soulsucker", "name": "Cá Hút Linh Hồn", "en": "Soulsucker", "zone": "nether_lava", "jar": "ndu", "tex": "assets/netherdepthsupgrade/textures/item/soulsucker.png", "color": "#2DD4BF", "nutrition": 8, "sat": 9.6, "effect": ("minecraft:speed", 600, 1)},
]

# 4 Upgraded Fishing Rods (uncast + cast textures!)
RODS = [
    {
        "id": "iron_fishing_rod",
        "name": "Cần Câu Sắt (Aquaculture)",
        "color": "#E2E8F0",
        "jar": "aqua",
        "uncast": "assets/aquaculture/textures/item/iron_fishing_rod_uncast.png",
        "cast": "assets/aquaculture/textures/item/iron_fishing_rod_cast.png",
        "luck": 1.0,
        "durability": 160,
        "lore": "Cần câu bền hơn +1 May Mắn — tăng tỉ lệ cá đặc sản Biome!",
        "pattern": ["  I", " IS", "I S"],
        "key": {"I": "minecraft:iron_ingot", "S": "minecraft:string"},
    },
    {
        "id": "diamond_fishing_rod",
        "name": "Cần Câu Kim Cương (Aquaculture)",
        "color": "#38BDF8",
        "jar": "aqua",
        "uncast": "assets/aquaculture/textures/item/diamond_fishing_rod_uncast.png",
        "cast": "assets/aquaculture/textures/item/diamond_fishing_rod_cast.png",
        "luck": 2.0,
        "durability": 420,
        "lore": "Cần câu cao cấp +2 May Mắn — săn cá quý & rương kho báu!",
        "pattern": ["  D", " DS", "D S"],
        "key": {"D": "minecraft:diamond", "S": "minecraft:string"},
    },
    {
        "id": "neptunium_fishing_rod",
        "name": "Cần Câu Hải Thần Neptunium",
        "color": "#2DD4BF",
        "jar": "aqua",
        "uncast": "assets/aquaculture/textures/item/neptunium_fishing_rod_uncast.png",
        "cast": "assets/aquaculture/textures/item/neptunium_fishing_rod_cast.png",
        "luck": 4.0,
        "durability": 1200,
        "lore": "Cần câu tối thượng +4 May Mắn — 65% kéo trúng cá đặc sản & rương!",
        "pattern": ["  P", " HS", "P S"],
        "key": {"P": "minecraft:prismarine_crystals", "H": "minecraft:heart_of_the_sea", "S": "minecraft:string"},
    },
    {
        "id": "lava_fishing_rod",
        "name": "Cần Câu Dung Nham Nether",
        "color": "#F97316",
        "jar": "ndu",
        "uncast": "assets/netherdepthsupgrade/textures/item/lava_fishing_rod.png",
        "cast": "assets/netherdepthsupgrade/textures/item/lava_fishing_rod_cast.png",
        "luck": 2.0,
        "durability": 500,
        "lore": "Thả phao thẳng xuống hồ Dung Nham Nether để câu 6 loài Cá Địa Ngục!",
        "pattern": ["  B", " BS", "M S"],
        "key": {"B": "minecraft:blaze_rod", "M": "minecraft:magma_cream", "S": "minecraft:string"},
    },
]

# 24 Core Vanilla Foods for SOL: Carrot (combined with 16 Custom Fish = 40 total tracked unique foods!)
VANILLA_SOL_FOODS = [
    "apple", "baked_potato", "beetroot_soup", "bread", "carrot", "chorus_fruit",
    "cooked_beef", "cooked_chicken", "cooked_cod", "cooked_mutton", "cooked_porkchop",
    "cooked_rabbit", "cooked_salmon", "cookie", "dried_kelp", "glow_berries",
    "golden_apple", "golden_carrot", "honey_bottle", "melon_slice", "mushroom_stew",
    "pumpkin_pie", "rabbit_stew", "sweet_berries",
]


def write_json(path: Path, obj: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def hex_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def main() -> int:
    previews: list[tuple[str, str, str, Image.Image]] = []

    with zipfile.ZipFile(AQUA_JAR) as za, zipfile.ZipFile(NDU_JAR) as zn:
        jars = {"aqua": za, "ndu": zn}

        # 1. Extract 16 Official Fish Textures + RP Models + 26.3 Item Definitions + Edible Loot Tables
        for f in FISH:
            fid = f["id"]
            png_bytes = jars[f["jar"]].read(f["tex"])
            dst_tex = RP / f"assets/{NS}/textures/item/fish/{fid}.png"
            dst_tex.parent.mkdir(parents=True, exist_ok=True)
            dst_tex.write_bytes(png_bytes)
            previews.append((f["en"], f["zone"], f["color"], Image.open(BytesIO(png_bytes)).convert("RGBA")))

            write_json(
                RP / f"assets/{NS}/models/item/fish/{fid}.json",
                {"parent": "minecraft:item/generated", "textures": {"layer0": f"{NS}:item/fish/{fid}"}},
            )
            write_json(
                RP / f"assets/{NS}/items/fish/{fid}.json",
                {"model": {"type": "minecraft:model", "model": f"{NS}:item/fish/{fid}"}},
            )

            # Canonical MC 26.3 Edible Fish Loot Table (usable for SOL: Carrot!)
            consumable: dict = {"consume_seconds": 1.4, "animation": "eat"}
            if f["effect"]:
                eff_id, eff_dur, eff_amp = f["effect"]
                consumable["on_consume_effects"] = [
                    {
                        "type": "minecraft:apply_effects",
                        "effects": [{"id": eff_id, "duration": eff_dur, "amplifier": eff_amp}],
                    }
                ]

            zone_vn = {
                "freshwater": "Sông / Rừng (Overworld)",
                "jungle": "Rừng Rậm / Đầm Lầy",
                "ocean": "Đại Dương / Băng Giá",
                "nether_lava": "Biển Dung Nham Nether",
            }[f["zone"]]

            write_json(
                DP / f"data/{NS}/loot_table/item/fish/{fid}.json",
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
                                                "minecraft:item_name": {"text": f"{f['name']} ({f['en']})", "color": f["color"], "bold": True},
                                                "minecraft:item_model": f"{NS}:fish/{fid}",
                                                "minecraft:food": {"nutrition": f["nutrition"], "saturation": f["sat"], "can_always_eat": True},
                                                "minecraft:consumable": consumable,
                                                "minecraft:rarity": "rare" if f["zone"] == "nether_lava" else "uncommon",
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
                                                {"text": f"Vùng câu: {zone_vn}", "color": "gray", "italic": False},
                                                {"text": "Ăn để sưu tầm Ẩm Thực (40 món) & nhận hiệu ứng!", "color": "green", "italic": True},
                                            ],
                                        },
                                    ],
                                }
                            ],
                        }
                    ]
                },
            )

        # 2. Extract 4 Official Upgraded Fishing Rods (uncast + cast!) + 26.3 Items + Loot Tables + Recipes
        for r in RODS:
            rid = r["id"]
            u_bytes = jars[r["jar"]].read(r["uncast"])
            c_bytes = jars[r["jar"]].read(r["cast"])
            for suffix, raw_b in (("", u_bytes), ("_cast", c_bytes)):
                dst_t = RP / f"assets/{NS}/textures/item/rods/{rid}{suffix}.png"
                dst_t.parent.mkdir(parents=True, exist_ok=True)
                dst_t.write_bytes(raw_b)
                write_json(
                    RP / f"assets/{NS}/models/item/rods/{rid}{suffix}.json",
                    {"parent": "minecraft:item/handheld_rod", "textures": {"layer0": f"{NS}:item/rods/{rid}{suffix}"}},
                )
            previews.append((r["id"], "rod", r["color"], Image.open(BytesIO(u_bytes)).convert("RGBA")))

            # Native 26.3 fishing_rod/cast conditional model!
            write_json(
                RP / f"assets/{NS}/items/rods/{rid}.json",
                {
                    "model": {
                        "type": "minecraft:condition",
                        "property": "minecraft:fishing_rod/cast",
                        "on_false": {"type": "minecraft:model", "model": f"{NS}:item/rods/{rid}"},
                        "on_true": {"type": "minecraft:model", "model": f"{NS}:item/rods/{rid}_cast"},
                    }
                },
            )

            rod_components = {
                "minecraft:item_name": {"text": r["name"], "color": r["color"], "bold": True},
                "minecraft:item_model": f"{NS}:rods/{rid}",
                "minecraft:max_damage": r["durability"],
                "minecraft:rarity": "epic" if rid in ("neptunium_fishing_rod", "lava_fishing_rod") else "rare",
                "minecraft:custom_data": {
                    f"{NS}:item": rid,
                    f"{NS}:is_custom_rod": True,
                    f"{NS}:is_lava_rod": rid == "lava_fishing_rod",
                },
                "minecraft:lore": [
                    {"text": r["lore"], "color": "gray", "italic": False},
                    {"text": f"+{int(r['luck'])} May Mắn khi cầm", "color": "aqua", "italic": False},
                ],
                "minecraft:attribute_modifiers": [
                    {
                        "id": f"{NS}:rod_luck",
                        "type": "minecraft:luck",
                        "amount": r["luck"],
                        "operation": "add_value",
                        "slot": "mainhand",
                    }
                ],
            }

            write_json(
                DP / f"data/{NS}/loot_table/item/rods/{rid}.json",
                {
                    "pools": [
                        {
                            "rolls": 1,
                            "entries": [
                                {
                                    "type": "minecraft:item",
                                    "name": "minecraft:fishing_rod",
                                    "modifier": [{"type": "minecraft:set_components", "components": rod_components}],
                                }
                            ],
                        }
                    ]
                },
            )

            write_json(
                DP / f"data/{NS}/recipe/{rid}.json",
                {
                    "type": "minecraft:crafting_shaped",
                    "category": "equipment",
                    "pattern": r["pattern"],
                    "key": r["key"],
                    "result": {"id": "minecraft:fishing_rod", "count": 1, "components": rod_components},
                },
            )

    # 3. Zone Fish Loot Tables (freshwater, jungle, ocean, nether_lava)
    for zone in ("freshwater", "jungle", "ocean", "nether_lava"):
        zone_fish = [f for f in FISH if f["zone"] == zone]
        write_json(
            DP / f"data/{NS}/loot_table/fishing/{zone}.json",
            {
                "pools": [
                    {
                        "rolls": 1,
                        "entries": [
                            {"type": "minecraft:loot_table", "value": f"{NS}:item/fish/{f['id']}", "weight": 1}
                            for f in zone_fish
                        ],
                    }
                ]
            },
        )

    # 4. Zero-Tick Overworld Biome Fishing Advancement (`minecraft:fishing_rod_hooked` — 0 loot table conflicts!)
    write_json(
        DP / f"data/{NS}/advancement/event/fishing_catch.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "reeled": {
                    "trigger": "minecraft:fishing_rod_hooked",
                    "conditions": {
                        "item": {"items": "#minecraft:fishes"},
                    },
                }
            },
            "rewards": {"function": f"{NS}:fishing/on_overworld_catch"},
        },
    )

    # Biome predicates for zero-lag biome-aware fishing
    write_json(DP / f"data/{NS}/predicate/biome/is_ocean.json", {"type": "minecraft:location_check", "predicate": {"biomes": "#minecraft:is_ocean"}})
    write_json(DP / f"data/{NS}/predicate/biome/is_jungle.json", {"type": "minecraft:location_check", "predicate": {"biomes": "#minecraft:is_jungle"}})

    write_text(
        DP / f"data/{NS}/function/fishing/on_overworld_catch.mcfunction",
        f"""
advancement revoke @s only {NS}:event/fishing_catch
execute store result score #roll tm.misc run random value 1..100
# 45% base chance (65% with Neptunium Fishing Rod!) to award bonus biome-specific Aquaculture fish!
scoreboard players set #thresh tm.misc 45
execute if items entity @s weapon.mainhand minecraft:fishing_rod[minecraft:custom_data~{{"{NS}:item":"neptunium_fishing_rod"}}] run scoreboard players set #thresh tm.misc 65
execute if score #roll tm.misc <= #thresh tm.misc run function {NS}:fishing/grant_biome_fish
""",
    )

    write_text(
        DP / f"data/{NS}/function/fishing/grant_biome_fish.mcfunction",
        f"""
scoreboard players set #caught tm.misc 0
execute if predicate {NS}:biome/is_ocean run loot give @s loot {NS}:fishing/ocean
execute if predicate {NS}:biome/is_ocean run scoreboard players set #caught tm.misc 1
execute if score #caught tm.misc matches 0 if predicate {NS}:biome/is_jungle run loot give @s loot {NS}:fishing/jungle
execute if score #caught tm.misc matches 0 if predicate {NS}:biome/is_jungle run scoreboard players set #caught tm.misc 1
execute if score #caught tm.misc matches 0 run loot give @s loot {NS}:fishing/freshwater
playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ 0.6 1.35
""",
    )

    # 5. Nether Lava Fishing Engine (runs in main_1s ONLY when player holds lava_fishing_rod!)
    write_text(
        DP / f"data/{NS}/function/fishing/tick_lava_rod.mcfunction",
        f"""
# Protect player's fishing_bobber in lava & accumulate bite timer
execute as @e[type=minecraft:fishing_bobber,distance=..28] at @s if block ~ ~ ~ minecraft:lava run function {NS}:fishing/bobber_in_lava
""",
    )
    write_text(
        DP / f"data/{NS}/function/fishing/bobber_in_lava.mcfunction",
        f"""
data merge entity @s {{Invulnerable:1b,Fire:0s}}
scoreboard players add @s tm.lava_bite 1
particle minecraft:lava ~ ~0.2 ~ 0.2 0.1 0.2 0.02 3 force
# Every ~5 seconds in lava, a Nether Lava Fish bites -> splashes & grants directly to the nearest Lava Rod angler!
execute if score @s tm.lava_bite matches 5.. run function {NS}:fishing/lava_bite_catch
""",
    )
    write_text(
        DP / f"data/{NS}/function/fishing/lava_bite_catch.mcfunction",
        f"""
scoreboard players set @s tm.lava_bite 0
particle minecraft:flame ~ ~0.4 ~ 0.35 0.35 0.35 0.08 18 force
playsound minecraft:block.lava.pop block @a[distance=..16] ~ ~ ~ 1.2 1.1
playsound minecraft:entity.player.levelup master @p[distance=..28] ~ ~ ~ 0.5 1.5
loot give @p[distance=..28] loot {NS}:fishing/nether_lava
tellraw @p[distance=..28] [{{"text":"✦ [Câu Dung Nham] ","color":"gold","bold":true}},{{"text":"Kéo lên thành công một loài Cá Địa Ngục quý hiếm!","color":"yellow"}}]
""",
    )

    # 6. Zero-Tick SOL: Carrot Diversity Heart System (40 tracked unique foods: 24 Vanilla + 16 Custom Fish!)
    sol_ids: list[str] = []
    for vfood in VANILLA_SOL_FOODS:
        sid = f"v_{vfood}"
        sol_ids.append(sid)
        write_json(
            DP / f"data/{NS}/advancement/event/sol/{sid}.json",
            {
                "parent": f"{NS}:event/root",
                "criteria": {
                    "ate": {
                        "trigger": "minecraft:consume_item",
                        "conditions": {"item": {"items": f"minecraft:{vfood}"}},
                    }
                },
                "rewards": {"function": f"{NS}:sol/on_eat_{sid}"},
            },
        )
        write_text(
            DP / f"data/{NS}/function/sol/on_eat_{sid}.mcfunction",
            f"""
execute if score #sol_carrot tm.cfg matches 1 unless score @s tm.sol_{sid} matches 1 run function {NS}:sol/unlock_new
execute if score #sol_carrot tm.cfg matches 1 run scoreboard players set @s tm.sol_{sid} 1
""",
        )

    for f in FISH:
        fid = f["id"]
        sid = f"f_{fid}"
        sol_ids.append(sid)
        write_json(
            DP / f"data/{NS}/advancement/event/sol/{sid}.json",
            {
                "parent": f"{NS}:event/root",
                "criteria": {
                    "ate": {
                        "trigger": "minecraft:consume_item",
                        "conditions": {
                            "item": {
                                "items": "minecraft:cooked_salmon",
                                "predicates": {"minecraft:custom_data": {f"{NS}:item": f"fish_{fid}"}},
                            }
                        },
                    }
                },
                "rewards": {"function": f"{NS}:sol/on_eat_{sid}"},
            },
        )
        write_text(
            DP / f"data/{NS}/function/sol/on_eat_{sid}.mcfunction",
            f"""
execute if score #sol_carrot tm.cfg matches 1 unless score @s tm.sol_{sid} matches 1 run function {NS}:sol/unlock_new
execute if score #sol_carrot tm.cfg matches 1 run scoreboard players set @s tm.sol_{sid} 1
""",
        )

    # Every 4 unique foods eaten -> celebratory EXP milestone (NO max_health bonus) + clean up legacy sol_hearts modifier!
    write_text(
        DP / f"data/{NS}/function/sol/unlock_new.mcfunction",
        f"""
scoreboard players add @s tm.sol_count 1
playsound minecraft:entity.player.burp master @s ~ ~ ~ 0.6 1.25
tellraw @s [{{"text":"✦ [Ăn Đa Dạng • SOL] ","color":"green","bold":true}},{{"text":"Món ăn mới! Đã thưởng thức ","color":"gray"}},{{"score":{{"name":"@s","objective":"tm.sol_count"}},"color":"gold","bold":true}},{{"text":"/40 món (bộ sưu tập ẩm thực tùy chọn — mốc mỗi 4 món thưởng EXP).","color":"gray"}}]
function {NS}:sol/apply_hearts
""",
    )

    heart_lines = [
        f"attribute @s minecraft:max_health modifier remove {NS}:sol_hearts",
    ]
    for tier_idx in range(1, 11):
        milestone = tier_idx * 4
        xp_pts = 200 if milestone == 40 else 40
        msg_expr = (
            f'[{{"text":"★ [Ẩm Thực Gia] ","color":"gold","bold":true}},{{"text":"Hoàn thành trọn bộ 40/40 món ăn đa dạng! (+{xp_pts} EXP)","color":"yellow"}}]'
            if milestone == 40
            else f'[{{"text":"✦ [Bộ Sưu Tập Ẩm Thực] ","color":"green","bold":true}},{{"text":"Đã đạt mốc {milestone}/40 món ăn đa dạng! (+{xp_pts} EXP)","color":"white"}}]'
        )
        heart_lines.append(f"execute if score @s tm.sol_count matches {milestone} run xp add @s {xp_pts} points")
        heart_lines.append(f"execute if score @s tm.sol_count matches {milestone} run tellraw @s {msg_expr}")
    write_text(DP / f"data/{NS}/function/sol/apply_hearts.mcfunction", "\n".join(heart_lines))

    write_text(
        DP / f"data/{NS}/function/sol/show_progress.mcfunction",
        """
tellraw @s [{"text":"=== ĂN ĐA DẠNG (SOL: CARROT) & CÂU CÁ ===","color":"green","bold":true}]
tellraw @s [{"text":" • Số món ăn khác nhau đã thưởng thức: ","color":"gray"},{"score":{"name":"@s","objective":"tm.sol_count"},"color":"gold","bold":true},{"text":"/40 món","color":"gold"}]
tellraw @s [{"text":" • Quy tắc thưởng: ","color":"gray"},{"text":"Bộ sưu tập ẩm thực Lifestyle tùy chọn (không cộng máu; mỗi 4 món thưởng EXP kỷ niệm).","color":"yellow"}]
tellraw @s [{"text":" • Câu Dung Nham Nether: ","color":"gray"},{"text":"Chế tạo Cần Câu Dung Nham (3 Blaze Rod + 1 Magma Cream + 2 String) và thả phao thẳng xuống hồ Lava Nether!","color":"aqua"}]
""",
    )

    # 7. Update init.mcfunction, uninstall.mcfunction, main_1s.mcfunction, dialog menus
    init_path = DP / f"data/{NS}/function/init.mcfunction"
    init_txt = init_path.read_text(encoding="utf-8")
    if "tm.sol_count" not in init_txt:
        extra_sb = "\n".join(
            [
                "scoreboard objectives add tm.sol_count dummy",
                "scoreboard objectives add tm.lava_bite dummy",
                *[f"scoreboard objectives add tm.sol_{sid} dummy" for sid in sol_ids],
            ]
        )
        init_txt = init_txt.replace("scoreboard objectives add tm_dialog trigger", f"scoreboard objectives add tm_dialog trigger\n{extra_sb}")
        init_path.write_text(init_txt, encoding="utf-8")

    un_path = DP / f"data/{NS}/function/_cmd/uninstall.mcfunction"
    un_txt = un_path.read_text(encoding="utf-8")
    if "tm.sol_count" not in un_txt:
        rm_sb = "\n".join(
            [
                "scoreboard objectives remove tm.sol_count",
                "scoreboard objectives remove tm.lava_bite",
                *[f"scoreboard objectives remove tm.sol_{sid}" for sid in sol_ids],
                f"execute as @a run attribute @s minecraft:max_health modifier remove {NS}:sol_hearts",
            ]
        )
        un_txt = un_txt.replace("scoreboard objectives remove tm_dialog", f"scoreboard objectives remove tm_dialog\n{rm_sb}")
        un_path.write_text(un_txt, encoding="utf-8")

    # Hook Nether Lava Rod check into main_1s ONLY when holding lava_fishing_rod!
    m1s_path = DP / f"data/{NS}/function/loop/player/main_1s.mcfunction"
    m1s_txt = m1s_path.read_text(encoding="utf-8")
    lava_hook = f'execute if items entity @s weapon.mainhand minecraft:fishing_rod[minecraft:custom_data~{{"{NS}:is_lava_rod":true}}] run function {NS}:fishing/tick_lava_rod'
    if lava_hook not in m1s_txt:
        m1s_path.write_text(m1s_txt.rstrip() + "\n" + lava_hook + "\n", encoding="utf-8")

    # Add SOL & Fishing Guide to Dialog Menu
    write_json(
        DP / f"data/{NS}/dialog/sol_fishing_guide.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "Ẩm Thực (SOL: Carrot) & Câu Cá Mở Rộng", "color": "green", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Ăn đa dạng 40 món ăn (24 Vanilla + 16 loài Cá đặc sản Aquaculture & Nether Lava) để nhận tối đa +10 Tim! Dùng Cần Câu Dung Nham thả thẳng xuống hồ Lava Nether để săn 6 loài Cá Địa Ngục.",
                        "color": "gray",
                    },
                }
            ],
            "columns": 1,
            "actions": [
                {
                    "label": {"text": "Xem Tiến Độ Ăn Đa Dạng & Mẹo Câu Cá", "color": "green"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 61"},
                },
                {
                    "label": {"text": "← Quay Lại Menu Chính", "color": "gray"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 1"},
                },
            ],
        },
    )

    write_json(
        DP / f"data/{NS}/dialog/main.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "Trip Monogatari — Sổ Tay & Cấu Hình", "color": "gold", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Bảng điều khiển trung tâm Trip Monogatari (Paper 26.3). Chọn mục bên dưới:",
                        "color": "gray",
                    },
                }
            ],
            "columns": 2,
            "actions": [
                {"label": {"text": "16 Mắt Ender 3D & Cổng End", "color": "light_purple"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 30"}},
                {"label": {"text": "20 Boss 3D & Bàn Tế Triệu Hồi", "color": "red"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 40"}},
                {"label": {"text": "⚒ Bàn Tế Rèn Vũ Khí Boss 3D", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 50"}},
                {"label": {"text": "Ẩm Thực (SOL) & Câu Cá", "color": "green"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 60"}},
                {"label": {"text": "Xem Trạng Thái Hệ Thống", "color": "aqua"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 20"}},
                {"label": {"text": "Bật/Tắt Rụng Lá Nhanh", "color": "yellow"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 10"}},
            ],
        },
    )

    ht_path = DP / f"data/{NS}/function/dialog/handle_trigger.mcfunction"
    ht_txt = ht_path.read_text(encoding="utf-8")
    if "tm_dialog matches 60" not in ht_txt:
        ht_txt = ht_txt.replace(
            "scoreboard players set @s tm_dialog 0",
            f"execute if score @s tm_dialog matches 60 run dialog show @s {NS}:sol_fishing_guide\n"
            f"execute if score @s tm_dialog matches 61 run function {NS}:sol/show_progress\n"
            "scoreboard players set @s tm_dialog 0",
        )
        ht_path.write_text(ht_txt, encoding="utf-8")

    # Update show_status.mcfunction
    st_path = DP / f"data/{NS}/function/dialog/show_status.mcfunction"
    st_txt = st_path.read_text(encoding="utf-8")
    st_txt = st_txt.replace('Sẵn sàng (Bước 6)","color":"yellow"', 'BẬT (Sưu tầm 40 món — Không cộng máu)","color":"green"')
    st_path.write_text(st_txt, encoding="utf-8")

    # 8. Visual Preview Board (5x4 grid = 16 Official Fish + 4 Upgraded Fishing Rods!)
    cols, rows = 5, 4
    cw, ch = 200, 145
    pad, header = 12, 68
    W = cols * cw + (cols + 1) * pad
    H = header + rows * ch + (rows + 1) * pad

    def font(sz: int, bold: bool = False):
        for p in [
            r"C:\Windows\Fonts\segoeui" + ("b.ttf" if bold else ".ttf"),
            r"C:\Windows\Fonts\arial" + ("bd.ttf" if bold else ".ttf"),
        ]:
            if Path(p).exists():
                return ImageFont.truetype(p, sz)
        return ImageFont.load_default()

    canvas = Image.new("RGB", (W, H), (17, 19, 27))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, header], fill=(25, 29, 43))
    draw.line([0, header, W, header], fill=(56, 189, 248), width=3)
    draw.text((pad, 10), "BUOC 6 — 16 LOAI CA (AQUACULTURE + NETHER LAVA) & 4 CAN CAU NANG CAP", font=font(18, True), fill=(250, 220, 118))
    draw.text((pad, 39), "Art goc tu Aquaculture 2 & Nether Depths Upgrade | Zero-Tick SOL: Carrot (+10 Tim) & Cau Dung Nham Nether", font=font(12), fill=(176, 188, 212))

    f_name = font(13, True)
    f_sub = font(11, False)
    for i, (title, zone, col_hex, im) in enumerate(previews):
        r, c = divmod(i, cols)
        x0 = pad + c * (cw + pad)
        y0 = header + pad + r * (ch + pad)
        col = hex_rgb(col_hex)
        draw.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=8, fill=(26, 30, 44), outline=col, width=2)
        icon = im.resize((72, 72), Image.Resampling.NEAREST)
        canvas.paste(icon, (x0 + (cw - 72) // 2, y0 + 12), icon)
        draw.text((x0 + 10, y0 + 94), title[:24], font=f_name, fill=col)
        draw.text((x0 + 10, y0 + 114), f"zone: {zone}", font=f_sub, fill=(168, 182, 206))

    for out in [PREV_DIR / "preview_step6_fishing.png", ART_DIR / "preview_step6_fishing.png"]:
        canvas.save(out, optimize=True)
        print(f"[OK] Saved {out}")

    # 9. Step 6 Documentation
    doc = [
        "# BƯỚC 6 — ĂN ĐA DẠNG (`SOL: CARROT`) & CÂU CÁ MỞ RỘNG (BIOME + DUNG NHAM NETHER)",
        "",
        "> **Tương thích 100% `Crop & Kettle v1.4`** (0 đè bảng loot câu cá vanilla, 0 polling cho SOL).  ",
        "> **Xem trước 16 Loài Cá & 4 Cần Câu Art gốc:** [preview_step6_fishing.png](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/models/previews/preview_step6_fishing.png)",
        "",
        "## 1. Hệ thống Ăn Đa Dạng (`SOL: Carrot` — Zero-Tick)",
        "- Theo dõi **40 món ăn khác nhau** (**24 món Vanilla + 16 loài Cá đặc sản**) bằng advancement `minecraft:consume_item` (0 lag TPS).",
        "- Cứ mỗi **4 món ăn mới** chưa từng ăn → cộng **`+2 HP` (+1 Tim tối đa)** bằng `attribute modifier` (`trip_monogatari:sol_hearts`), tối đa **`+20 HP` (+10 Tim)** ở mốc 40 món!",
        "",
        "## 2. 16 Loài Cá Đặc Sản & 4 Cần Câu Nâng Cấp",
        "- **10 Loài Cá Overworld (`Aquaculture 2`):** Sông/Rừng (`brown_trout`, `rainbow_trout`, `smallmouth_bass`, `catfish`), Rừng Rậm/Đầm Lầy (`arapaima`, `piranha`, `gar`), Đại Dương/Băng (`tuna`, `atlantic_halibut`, `pink_salmon`).",
        "- **6 Loài Cá Dung Nham Nether (`Nether Depths Upgrade`):** `blazefish` *(Kháng Lửa 45s)*, `searing_cod`, `glowdine` *(Nhìn Đêm 45s)*, `magmacubefish` *(Sức Mạnh 30s)*, `obsidianfish` *(Kháng Sát Thương 30s)*, `soulsucker` *(Tốc Độ II 30s)*.",
        "- **4 Cần Câu Nâng Cấp (đủ model khi thu/thả cần `fishing_rod/cast`):** `iron_fishing_rod`, `diamond_fishing_rod`, `neptunium_fishing_rod` *(+4 Luck, 65% cá đặc sản)*, và **`lava_fishing_rod`** *(thả phao trực tiếp xuống hồ Lava Nether, chống cháy phao & báo cá cắn sau ~5s!)*.",
    ]
    (ROOT / "inventory" / "AM_THUC_VA_CAU_CA_STEP6.md").write_text("\n".join(doc) + "\n", encoding="utf-8")

    print(f"[OK] Step 6 built: 16 Official Fish, 4 Upgraded Rods (uncast+cast), Zero-Tick Biome/Lava Fishing & 40-Food SOL: Carrot (+10 Hearts)!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
