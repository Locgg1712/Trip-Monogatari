#!/usr/bin/env python3
"""
Trip Monogatari (Paper 26.3 · 100% Datapack-First · Zero-Shader)
Mod Recreation Wave 2 Builder:
  1. Biome Creeper & Enderman Variants (4 Creeper + 4 Enderman, one-time scan, 45% convert, boss-safe, zero End overwrite)
  2. Nature's Compass (native MC 26.3 dialog, 16 biomes, 4-point locate triangulation for non-OP players)
  3. Traveler's Titles (20 region banners: 17 Overworld + Nether + End + Spirit Realm, /trigger tm_titles toggle)
  4. Scuba Gear & Deeper Oceans (4-piece native MC 26.3 equipment/scuba.json, abyssal pressure, underwater salvage)

Zero Java changes. Zero Stellarity/Incendium/Terralith/vanilla loot table overwrites.
"""
from __future__ import annotations

import json
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
RP = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari"
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"
NS = "trip_monogatari"


def write_json(path: Path, data: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def write_fn(rel: str, lines: list[str]) -> None:
    p = DP / "function" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")


def paint_16(rows: list[str], palette: dict[str, tuple[int, int, int, int]]) -> Image.Image:
    assert len(rows) == 16 and all(len(r) == 16 for r in rows), "Sprite must be 16x16"
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = im.load()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in palette:
                px[x, y] = palette[ch]
    return im


def build_rp_assets() -> None:
    tex_dir = RP / "textures" / "item" / "mod_wave2"
    tex_dir.mkdir(parents=True, exist_ok=True)

    # 1. Nature's Compass (emerald leaf rim, wood bezel, gold needle)
    natures_compass = [
        ".....OOOOOO.....",
        "...OOGGLLGGOO...",
        "..OGGBBBBBBGGO..",
        ".OGBWWCCCCWWBGO.",
        ".OGBWCWWWWCWBGO.",
        "OGBWCWWYYWWCWBGO",
        "OGBWCWYRRYYCWBGO",
        "OGBWCWWRRWWCWBGO",
        "OGBWCWWEEWWCWBGO",
        "OGBWCWEEEEWCWBGO",
        "OGBWCWWWWWWCWBGO",
        ".OGBWCWWWWCWBGO.",
        ".OGBWWCCCCWWBGO.",
        "..OGGBBBBBBGGO..",
        "...OOGGLLGGOO...",
        ".....OOOOOO.....",
    ]
    paint_16(natures_compass, {
        "O": (18, 34, 22, 255),
        "G": (22, 101, 52, 255),
        "L": (74, 222, 128, 255),
        "B": (120, 74, 42, 255),
        "C": (180, 128, 72, 255),
        "W": (238, 232, 206, 255),
        "Y": (250, 204, 21, 255),
        "R": (220, 38, 38, 255),
        "E": (16, 185, 129, 255),
    }).save(tex_dir / "natures_compass.png")

    # 2. Scuba Helmet (brass diving dome with glowing cyan glass visor)
    scuba_helmet = [
        "................",
        "....OOOOOOOO....",
        "...OBYYYYYYBO...",
        "..OBYBBBBBBYBO..",
        "..OBBCCCCCCBBO..",
        ".OBBCLLWWLLCBBO.",
        ".OBBCLLWWLLCBBO.",
        ".OBBCBBBBBBCBBO.",
        ".OBBCCCCCCCCBBO.",
        "..OBBBBBBBBBBO..",
        "..ODDDYGGYDDDO..",
        "...OODDDDDDOO...",
        ".....OOOOOO.....",
        "................",
        "................",
        "................",
    ]
    paint_16(scuba_helmet, {
        "O": (16, 22, 32, 255),
        "B": (180, 134, 28, 255),
        "Y": (250, 204, 21, 255),
        "C": (14, 116, 144, 255),
        "L": (56, 189, 248, 255),
        "W": (224, 247, 255, 255),
        "D": (30, 41, 59, 255),
        "G": (148, 163, 184, 255),
    }).save(tex_dir / "scuba_helmet.png")

    # 3. Scuba Chestplate (navy wetsuit + yellow twin oxygen tanks & straps)
    scuba_chestplate = [
        "................",
        "..OOO......OOO..",
        ".ONNNO....ONNNO.",
        ".ONYNNOOOONNYNO.",
        "ONNYNNNNNNNNYNNO",
        "ONNYNNCCCCNNYNNO",
        "ONNYNNCWWCNNYYNO".replace("YYNO", "YNNO"),
        "OOONNNCCCCNNNOOO",
        "...ONNYNNYNNO...",
        "...ONNYYYYNNO...",
        "...ONNNNNNNNO...",
        "...ONNYNNYNNO...",
        "...ONNCCCCNNO...",
        "...ONNNNNNNNO...",
        "....OOOOOOOO....",
        "................",
    ]
    paint_16(scuba_chestplate, {
        "O": (12, 18, 28, 255),
        "N": (30, 58, 95, 255),
        "Y": (250, 204, 21, 255),
        "C": (14, 165, 233, 255),
        "W": (186, 230, 253, 255),
    }).save(tex_dir / "scuba_chestplate.png")

    # 4. Scuba Leggings (dark neoprene trousers + yellow pressure stripes)
    scuba_leggings = [
        "................",
        "...OOOOOOOOOO...",
        "...OYYYYYYYYO...",
        "...ONNNCCNNNO...",
        "...ONNNNNNNNO...",
        "...ONYN..NYNO...",
        "...ONYN..NYNO...",
        "...ONYN..NYNO...",
        "...ONNN..NNNO...",
        "...ONYN..NYNO...",
        "...ONYN..NYNO...",
        "...ONNN..NNNO...",
        "...OCCC..CCCO...",
        "...OOOO..OOOO...",
        "................",
        "................",
    ]
    paint_16(scuba_leggings, {
        "O": (12, 18, 28, 255),
        "N": (30, 48, 78, 255),
        "Y": (250, 204, 21, 255),
        "C": (14, 165, 233, 255),
    }).save(tex_dir / "scuba_leggings.png")

    # 5. Scuba Boots (teal/yellow diving flippers)
    scuba_boots = [
        "................",
        "................",
        "................",
        "...OOOO..OOOO...",
        "...ONNO..ONNO...",
        "...OYYO..OYYO...",
        "..OCNNO..ONNCO..",
        ".OCCNNO..ONNCCO.",
        "OCCCCCO..OCCCCCO",
        "OCLLCPO..OPCLCCO",
        "OCCCCCO..OCCCCCO",
        ".OOOOOO..OOOOOO.",
        "................",
        "................",
        "................",
        "................",
    ]
    paint_16(scuba_boots, {
        "O": (12, 24, 34, 255),
        "N": (30, 58, 95, 255),
        "Y": (250, 204, 21, 255),
        "C": (14, 116, 144, 255),
        "L": (45, 212, 191, 255),
        "P": (153, 246, 228, 255),
    }).save(tex_dir / "scuba_boots.png")

    item_ids = ["natures_compass", "scuba_helmet", "scuba_chestplate", "scuba_leggings", "scuba_boots"]
    for iid in item_ids:
        write_json(RP / "models" / "item" / "mod_wave2" / f"{iid}.json", {
            "parent": "minecraft:item/generated",
            "textures": {"layer0": f"{NS}:item/mod_wave2/{iid}"},
        })
        write_json(RP / "items" / "mod_wave2" / f"{iid}.json", {
            "model": {"type": "minecraft:model", "model": f"{NS}:item/mod_wave2/{iid}"},
        })

    # Native MC 26.3 equipment/scuba.json (Zero-OptiFine, Zero-Shader)
    write_json(RP / "equipment" / "scuba.json", {
        "layers": {
            "humanoid": [{"texture": f"{NS}:scuba"}],
            "humanoid_leggings": [{"texture": f"{NS}:scuba"}],
        }
    })
    build_scuba_armor_textures()


def build_scuba_armor_textures() -> None:
    """Generate crisp 64x32 RGBA vanilla-UV armor layer textures for the Scuba set."""
    hum_dir = RP / "textures" / "entity" / "equipment" / "humanoid"
    leg_dir = RP / "textures" / "entity" / "equipment" / "humanoid_leggings"
    hum_dir.mkdir(parents=True, exist_ok=True)
    leg_dir.mkdir(parents=True, exist_ok=True)

    brass = (202, 152, 34, 255)
    yellow = (250, 204, 21, 255)
    brass_dk = (128, 92, 20, 255)
    navy = (28, 54, 88, 255)
    navy_dk = (18, 34, 58, 255)
    teal = (14, 116, 144, 255)
    cyan = (56, 189, 248, 255)
    visor_hi = (224, 247, 255, 255)
    steel = (148, 163, 184, 255)

    # Layer 1: Helmet + Chestplate (with twin oxygen tanks on back) + Arms + Flippers
    l1 = Image.new("RGBA", (64, 32), (0, 0, 0, 0))
    d1 = ImageDraw.Draw(l1)
    # Helmet
    d1.rectangle([8, 0, 23, 7], fill=brass, outline=brass_dk)
    d1.rectangle([0, 8, 31, 15], fill=brass, outline=brass_dk)
    d1.rectangle([9, 10, 14, 13], fill=cyan, outline=teal)
    d1.line([10, 11, 11, 11], fill=visor_hi)
    d1.rectangle([26, 10, 29, 13], fill=steel, outline=navy_dk)  # rear air valve
    d1.line([8, 15, 31, 15], fill=navy_dk)
    # Chestplate body
    d1.rectangle([20, 16, 35, 19], fill=navy_dk)
    d1.rectangle([16, 20, 39, 31], fill=navy, outline=navy_dk)
    d1.line([21, 20, 21, 30], fill=yellow)  # front left strap
    d1.line([26, 20, 26, 30], fill=yellow)  # front right strap
    d1.rectangle([22, 23, 25, 25], fill=cyan, outline=teal)  # chest gauge
    d1.rectangle([20, 28, 27, 29], fill=yellow)  # waist band
    # Twin oxygen cylinders on back (x=32..39, y=20..31)
    d1.rectangle([33, 21, 35, 29], fill=yellow, outline=brass_dk)
    d1.rectangle([36, 21, 38, 29], fill=yellow, outline=brass_dk)
    d1.rectangle([33, 20, 38, 21], fill=steel)
    d1.line([33, 25, 38, 25], fill=navy_dk)
    # Sleeves / shoulders
    d1.rectangle([44, 16, 47, 19], fill=navy)
    d1.rectangle([40, 20, 55, 27], fill=navy, outline=navy_dk)
    d1.line([40, 23, 55, 23], fill=yellow)
    # Flippers (boots lower leg region)
    d1.rectangle([4, 16, 11, 19], fill=teal)
    d1.rectangle([0, 26, 15, 31], fill=teal, outline=navy_dk)
    d1.line([0, 26, 15, 26], fill=yellow)
    d1.line([4, 29, 7, 29], fill=cyan)
    l1.save(hum_dir / "scuba.png")

    # Layer 2: Leggings (belt + dark neoprene with yellow pressure stripes)
    l2 = Image.new("RGBA", (64, 32), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(l2)
    d2.rectangle([16, 28, 39, 31], fill=navy_dk)
    d2.line([16, 28, 39, 28], fill=yellow)
    d2.rectangle([0, 16, 11, 19], fill=navy_dk)
    d2.rectangle([0, 20, 15, 29], fill=navy, outline=navy_dk)
    d2.line([1, 20, 1, 28], fill=yellow)
    d2.line([9, 20, 9, 28], fill=yellow)
    d2.line([4, 25, 7, 25], fill=teal)
    l2.save(leg_dir / "scuba.png")


def build_biome_tags_and_predicates() -> None:
    biome_tag_dir = DP / "tags" / "worldgen" / "biome"
    write_json(biome_tag_dir / "w2_arid.json", {
        "values": [
            "minecraft:desert", "minecraft:badlands", "minecraft:eroded_badlands",
            "minecraft:wooded_badlands", "minecraft:savanna", "minecraft:savanna_plateau",
            "minecraft:windswept_savanna",
            {"id": "terralith:red_oasis", "required": False},
            {"id": "terralith:desert_canyon", "required": False},
            {"id": "terralith:desert_spires", "required": False},
            {"id": "terralith:brushland", "required": False},
            {"id": "terralith:arid_highlands", "required": False},
        ]
    })
    write_json(biome_tag_dir / "w2_lush.json", {
        "values": [
            "minecraft:jungle", "minecraft:sparse_jungle", "minecraft:bamboo_jungle",
            "minecraft:swamp", "minecraft:mangrove_swamp", "minecraft:lush_caves",
            {"id": "terralith:tropical_jungle", "required": False},
            {"id": "terralith:amethyst_rainforest", "required": False},
            {"id": "terralith:orchid_swamp", "required": False},
        ]
    })
    write_json(biome_tag_dir / "w2_plains.json", {
        "values": [
            "minecraft:plains", "minecraft:sunflower_plains", "minecraft:meadow",
            {"id": "terralith:blooming_plateau", "required": False},
            {"id": "terralith:steppe", "required": False},
            {"id": "terralith:shrubland", "required": False},
        ]
    })
    write_json(biome_tag_dir / "w2_forest.json", {
        "values": [
            "minecraft:forest", "minecraft:flower_forest", "minecraft:birch_forest",
            "minecraft:old_growth_birch_forest", "minecraft:pale_garden",
            {"id": "terralith:alpha_islands", "required": False},
            {"id": "terralith:blooming_valley", "required": False},
            {"id": "terralith:moonlight_grove", "required": False},
        ]
    })
    write_json(biome_tag_dir / "w2_swamp.json", {
        "values": [
            "minecraft:swamp", "minecraft:mangrove_swamp",
            {"id": "terralith:orchid_swamp", "required": False},
            {"id": "terralith:ice_marsh", "required": False},
        ]
    })
    write_json(biome_tag_dir / "w2_peaks.json", {
        "values": [
            "minecraft:jagged_peaks", "minecraft:frozen_peaks", "minecraft:stony_peaks",
            "minecraft:snowy_slopes", "minecraft:windswept_hills", "minecraft:windswept_gravelly_hills",
            {"id": "terralith:rocky_mountains", "required": False},
            {"id": "terralith:scarlet_mountains", "required": False},
            {"id": "terralith:emerald_peaks", "required": False},
        ]
    })

    pred_dir = DP / "predicate" / "mod_wave2"
    write_json(pred_dir / "biome_arid.json", {
        "type": "minecraft:location_check", "predicate": {"biomes": f"#{NS}:w2_arid"}
    })
    write_json(pred_dir / "biome_lush.json", {
        "type": "minecraft:location_check", "predicate": {"biomes": f"#{NS}:w2_lush"}
    })
    write_json(pred_dir / "dim_spirit_realm.json", {
        "type": "minecraft:location_check", "predicate": {"dimension": f"{NS}:spirit_realm"}
    })
    write_json(pred_dir / "in_deep_ocean.json", {
        "type": "minecraft:location_check", "predicate": {"biomes": "#minecraft:is_deep_ocean"}
    })
    write_json(pred_dir / "in_ocean.json", {
        "type": "minecraft:location_check", "predicate": {"biomes": "#minecraft:is_ocean"}
    })
    write_json(pred_dir / "has_conduit.json", {
        "type": "minecraft:entity_properties", "entity": "this",
        "predicate": {"effects": {"minecraft:conduit_power": {}}}
    })

    # 17 Overworld Region Predicates for Traveler's Titles
    reg_preds = {
        "reg_deep_dark": "minecraft:deep_dark",
        "reg_lush_caves": "minecraft:lush_caves",
        "reg_cherry": "minecraft:cherry_grove",
        "reg_mushroom": "minecraft:mushroom_fields",
        "reg_dark_forest": "minecraft:dark_forest",
        "reg_swamp": f"#{NS}:w2_swamp",
        "reg_badlands": "#minecraft:is_badlands",
        "reg_desert": "minecraft:desert",
        "reg_jungle": "#minecraft:is_jungle",
        "reg_savanna": "#minecraft:is_savanna",
        "reg_peaks": f"#{NS}:w2_peaks",
        "reg_snowy": f"#{NS}:temp_cold",
        "reg_taiga": "#minecraft:is_taiga",
        "reg_deep_ocean": "#minecraft:is_deep_ocean",
        "reg_ocean": "#minecraft:is_ocean",
        "reg_forest": f"#{NS}:w2_forest",
        "reg_plains": f"#{NS}:w2_plains",
    }
    for pname, bval in reg_preds.items():
        write_json(pred_dir / f"{pname}.json", {
            "type": "minecraft:location_check", "predicate": {"biomes": bval}
        })


def build_module1_mobs() -> None:
    lt_root = DP / "loot_table" / "entities" / "mod_wave2"

    # 4 Creeper loot tables
    creeper_loots = {
        "creeper_desert": [
            {"type": "minecraft:item", "name": "minecraft:gunpowder", "weight": 3,
             "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 3}}]},
            {"type": "minecraft:item", "name": "minecraft:sandstone", "weight": 2,
             "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 2}}]},
            {"type": "minecraft:item", "name": "minecraft:gold_nugget", "weight": 1,
             "modifier": [{"type": "minecraft:set_count", "count": {"min": 2, "max": 5}}]},
        ],
        "creeper_snow": [
            {"type": "minecraft:item", "name": "minecraft:gunpowder", "weight": 3,
             "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 3}}]},
            {"type": "minecraft:item", "name": "minecraft:snowball", "weight": 2,
             "modifier": [{"type": "minecraft:set_count", "count": {"min": 2, "max": 4}}]},
            {"type": "minecraft:item", "name": "minecraft:packed_ice", "weight": 1},
        ],
        "creeper_jungle": [
            {"type": "minecraft:item", "name": "minecraft:gunpowder", "weight": 3,
             "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 3}}]},
            {"type": "minecraft:item", "name": "minecraft:moss_block", "weight": 2},
            {"type": "minecraft:item", "name": "minecraft:spore_blossom", "weight": 1},
        ],
        "creeper_cave": [
            {"type": "minecraft:item", "name": "minecraft:gunpowder", "weight": 3,
             "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 3}}]},
            {"type": "minecraft:item", "name": "minecraft:raw_iron", "weight": 2,
             "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 2}}]},
            {"type": "minecraft:item", "name": "minecraft:coal", "weight": 2,
             "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 3}}]},
            {"type": "minecraft:item", "name": "minecraft:amethyst_shard", "weight": 1},
        ],
    }
    for cid, entries in creeper_loots.items():
        write_json(lt_root / f"{cid}.json", {"type": "minecraft:entity", "pools": [{"rolls": 2, "entries": entries}]})

    # 4 Enderman loot tables (guaranteed ender pearl pool + themed bonus pool)
    enderman_bonus = {
        "enderman_desert": [
            {"type": "minecraft:empty", "weight": 4},
            {"type": "minecraft:item", "name": "minecraft:gold_ingot", "weight": 1},
        ],
        "enderman_snow": [
            {"type": "minecraft:empty", "weight": 3},
            {"type": "minecraft:item", "name": "minecraft:packed_ice", "weight": 2},
        ],
        "enderman_nether": [
            {"type": "minecraft:empty", "weight": 13},
            {"type": "minecraft:item", "name": "minecraft:blaze_powder", "weight": 7},
        ],
        "enderman_cave": [
            {"type": "minecraft:empty", "weight": 22},
            {"type": "minecraft:item", "name": "minecraft:echo_shard", "weight": 3},
        ],
    }
    for eid, bonus in enderman_bonus.items():
        write_json(lt_root / f"{eid}.json", {
            "type": "minecraft:entity",
            "pools": [
                {"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:ender_pearl",
                 "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 2}}]}]},
                {"rolls": 1, "entries": bonus},
            ]
        })

    # Creeper conversion functions (all ExplosionRadius:2b for grief safety)
    creeper_specs = [
        ("desert", "Creeper Sa Mạc", "#EAB308", 24,
         [f"attribute @s minecraft:movement_speed modifier add {NS}:w2_spd 0.10 add_multiplied_base"]),
        ("snow", "Creeper Băng Tuyết", "#38BDF8", 24, []),
        ("jungle", "Creeper Bào Tử", "#4ADE80", 22, []),
        ("cave", "Creeper Hang Động", "#94A3B8", 28,
         ["attribute @s minecraft:armor base set 4.0"]),
    ]
    for kind, name, color, hp, extra in creeper_specs:
        write_fn(f"mod_wave2/mobs/conv_creeper_{kind}.mcfunction", [
            "tag @s add tm.w2_creeper",
            f"tag @s add tm.w2_cr_{kind}",
            f'data modify entity @s CustomName set value {{"text":"{name}","color":"{color}","bold":true}}',
            "data modify entity @s ExplosionRadius set value 2b",
            f'data modify entity @s DeathLootTable set value "{NS}:entities/mod_wave2/creeper_{kind}"',
            f"attribute @s minecraft:max_health base set {float(hp)}",
            f"data modify entity @s Health set value {float(hp)}f",
            *extra,
        ])

    # Enderman conversion functions (carrying biome blocks)
    enderman_specs = [
        ("desert", "Enderman Bão Cát", "#F59E0B", 46, 8.0, "minecraft:chiseled_sandstone", []),
        ("snow", "Enderman Băng Giá", "#67E8F9", 48, 8.0, "minecraft:blue_ice", []),
        ("nether", "Enderman Địa Ngục", "#F97316", 52, 9.0, "minecraft:shroomlight",
         ["effect give @s minecraft:fire_resistance infinite 0 true"]),
        ("cave", "Enderman Hư Ảnh Hang Sâu", "#2DD4BF", 50, 8.5, "minecraft:sculk", []),
    ]
    for kind, name, color, hp, dmg, block, extra in enderman_specs:
        write_fn(f"mod_wave2/mobs/conv_enderman_{kind}.mcfunction", [
            "tag @s add tm.w2_enderman",
            f"tag @s add tm.w2_end_{kind}",
            f'data modify entity @s CustomName set value {{"text":"{name}","color":"{color}","bold":true}}',
            f'data modify entity @s DeathLootTable set value "{NS}:entities/mod_wave2/enderman_{kind}"',
            f'data modify entity @s carriedBlockState set value {{Name:"{block}"}}',
            f"attribute @s minecraft:max_health base set {float(hp)}",
            f"data modify entity @s Health set value {float(hp)}f",
            f"attribute @s minecraft:attack_damage base set {dmg}",
            *extra,
        ])

    # One-time scanners (45% convert chance so vanilla mobs coexist)
    write_fn("mod_wave2/mobs/scan_creeper.mcfunction", [
        "tag @s add tm.w2_checked",
        "execute store result score #w2_roll tm.misc run random value 1..100",
        "execute if score #w2_roll tm.misc matches 46.. run return 0",
        f"execute unless predicate {NS}:dim/is_overworld run return 0",
        f"execute if predicate {NS}:mod_wave2/biome_arid run return run function {NS}:mod_wave2/mobs/conv_creeper_desert",
        f"execute if predicate {NS}:biome/temp_cold run return run function {NS}:mod_wave2/mobs/conv_creeper_snow",
        f"execute if predicate {NS}:mod_wave2/biome_lush run return run function {NS}:mod_wave2/mobs/conv_creeper_jungle",
        "execute store result score #w2_y tm.misc run data get entity @s Pos[1] 1",
        f"execute if score #w2_y tm.misc matches ..32 run return run function {NS}:mod_wave2/mobs/conv_creeper_cave",
    ])
    write_fn("mod_wave2/mobs/scan_enderman.mcfunction", [
        "tag @s add tm.w2_checked",
        f"execute if predicate {NS}:dim/is_end run return 0",
        "execute store result score #w2_roll tm.misc run random value 1..100",
        "execute if score #w2_roll tm.misc matches 46.. run return 0",
        f"execute if predicate {NS}:dim/is_nether run return run function {NS}:mod_wave2/mobs/conv_enderman_nether",
        f"execute unless predicate {NS}:dim/is_overworld run return 0",
        f"execute if predicate {NS}:mod_wave2/biome_arid run return run function {NS}:mod_wave2/mobs/conv_enderman_desert",
        f"execute if predicate {NS}:biome/temp_cold run return run function {NS}:mod_wave2/mobs/conv_enderman_snow",
        "execute store result score #w2_y tm.misc run data get entity @s Pos[1] 1",
        f"execute if score #w2_y tm.misc matches ..16 run return run function {NS}:mod_wave2/mobs/conv_enderman_cave",
    ])

    # Creeper ambient & proximity aura (player-bounded 20b)
    write_fn("mod_wave2/mobs/tick_creeper_1s.mcfunction", [
        "execute if score @s tm.w2_mob_cd matches 1.. run scoreboard players remove @s tm.w2_mob_cd 1",
        "execute if entity @s[tag=tm.w2_cr_desert] run particle minecraft:ash ~ ~1.0 ~ 0.3 0.45 0.3 0.02 3",
        "execute if entity @s[tag=tm.w2_cr_snow] run particle minecraft:snowflake ~ ~1.0 ~ 0.3 0.45 0.3 0.02 3",
        "execute if entity @s[tag=tm.w2_cr_jungle] run particle minecraft:spore_blossom_air ~ ~1.0 ~ 0.35 0.45 0.35 0.02 3",
        "execute if entity @s[tag=tm.w2_cr_cave] run particle minecraft:ash ~ ~0.9 ~ 0.25 0.4 0.25 0.01 3",
        "execute if score @s tm.w2_mob_cd matches 1.. run return 0",
        "execute if entity @s[tag=tm.w2_cr_desert] if entity @a[gamemode=survival,distance=..3.5] run effect give @a[gamemode=survival,distance=..3.5] minecraft:blindness 2 0 true",
        "execute if entity @s[tag=tm.w2_cr_desert] if entity @a[gamemode=survival,distance=..3.5] run effect give @a[gamemode=survival,distance=..3.5] minecraft:slowness 3 0 true",
        "execute if entity @s[tag=tm.w2_cr_desert] if entity @a[gamemode=survival,distance=..3.5] run scoreboard players set @s tm.w2_mob_cd 6",
        "execute if entity @s[tag=tm.w2_cr_snow] if entity @a[gamemode=survival,distance=..3.5] run effect give @a[gamemode=survival,distance=..3.5] minecraft:slowness 2 0 true",
        "execute if entity @s[tag=tm.w2_cr_snow] if entity @a[gamemode=survival,distance=..3.5] as @a[gamemode=survival,distance=..3.5] run data modify entity @s TicksFrozen set value 80",
        "execute if entity @s[tag=tm.w2_cr_snow] if entity @a[gamemode=survival,distance=..3.5] run scoreboard players set @s tm.w2_mob_cd 4",
        "execute if entity @s[tag=tm.w2_cr_jungle] if entity @a[gamemode=survival,distance=..3.5] run effect give @a[gamemode=survival,distance=..3.5] minecraft:poison 3 0 true",
        "execute if entity @s[tag=tm.w2_cr_jungle] if entity @a[gamemode=survival,distance=..3.5] run scoreboard players set @s tm.w2_mob_cd 5",
    ])
    write_fn("mod_wave2/mobs/tick_enderman_1s.mcfunction", [
        "execute if entity @s[tag=tm.w2_end_desert] run particle minecraft:cloud ~ ~1.5 ~ 0.35 0.6 0.35 0.01 2",
        "execute if entity @s[tag=tm.w2_end_snow] run particle minecraft:snowflake ~ ~1.5 ~ 0.35 0.6 0.35 0.02 3",
        "execute if entity @s[tag=tm.w2_end_nether] run particle minecraft:flame ~ ~1.4 ~ 0.3 0.55 0.3 0.02 3",
        "execute if entity @s[tag=tm.w2_end_cave] run particle minecraft:sculk_charge_pop ~ ~1.4 ~ 0.3 0.55 0.3 0.01 2",
    ])

    # 4 Zero-tick Enderman hit advancements (MC 26.3 damage.type.source_entity)
    enderman_hits = {
        "desert": [
            "effect give @s minecraft:hunger 5 0 true",
            "particle minecraft:ash ~ ~1.0 ~ 0.35 0.4 0.35 0.05 10",
        ],
        "snow": [
            "effect give @s minecraft:slowness 3 1 true",
            "data modify entity @s TicksFrozen set value 100",
            "particle minecraft:snowflake ~ ~1.0 ~ 0.35 0.45 0.35 0.04 12",
        ],
        "nether": [
            "scoreboard players set #cf tm.misc 0",
            "execute store result score #cf tm.misc run data get entity @s Fire 1",
            "execute if score #cf tm.misc matches ..59 run data modify entity @s Fire set value 60s",
            "particle minecraft:flame ~ ~1.0 ~ 0.35 0.45 0.35 0.04 12",
        ],
        "cave": [
            "effect give @s minecraft:darkness 3 0 true",
            "playsound minecraft:block.sculk_charge_pop hostile @s ~ ~ ~ 0.8 0.9",
            "particle minecraft:sculk_charge_pop ~ ~1.0 ~ 0.3 0.4 0.3 0.02 8",
        ],
    }
    for kind, lines in enderman_hits.items():
        write_json(DP / "advancement" / "event" / f"wave2_enderman_hit_{kind}.json", {
            "parent": f"{NS}:event/root",
            "criteria": {
                "hit": {
                    "trigger": "minecraft:entity_hurt_player",
                    "conditions": {
                        "damage": {
                            "blocked": False,
                            "type": {
                                "source_entity": {
                                    "entity_type": "minecraft:enderman",
                                    "nbt": f'{{Tags:["tm.w2_end_{kind}"]}}',
                                }
                            },
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:mod_wave2/mobs/on_enderman_hit_{kind}"},
        })
        write_fn(f"mod_wave2/mobs/on_enderman_hit_{kind}.mcfunction", [
            f"advancement revoke @s only {NS}:event/wave2_enderman_hit_{kind}",
            *lines,
        ])


COMPASS_BIOMES = [
    (1, "ow", "minecraft:cherry_grove", "Rừng Hoa Anh Đào", "#F9A8D4"),
    (2, "ow", "#minecraft:is_jungle", "Rừng Rậm Nhiệt Đới", "#4ADE80"),
    (3, "ow", "minecraft:desert", "Sa Mạc", "#FACC15"),
    (4, "ow", "#minecraft:is_badlands", "Đất Đỏ Badlands", "#FB923C"),
    (5, "ow", f"#{NS}:temp_cold", "Miền Tuyết & Băng", "#7DD3FC"),
    (6, "ow", "minecraft:mushroom_fields", "Đảo Nấm", "#E879F9"),
    (7, "ow", "minecraft:lush_caves", "Hang Xanh Lush Caves", "#86EFAC"),
    (8, "ow", "minecraft:deep_dark", "Deep Dark", "#22D3EE"),
    (9, "ow", "minecraft:mangrove_swamp", "Đầm Lầy Đước", "#34D399"),
    (10, "ow", "minecraft:dark_forest", "Rừng Tối Dark Forest", "#A78BFA"),
    (11, "ow", "minecraft:warm_ocean", "Biển San Hô Ấm", "#2DD4BF"),
    (12, "ow", "#minecraft:is_deep_ocean", "Đại Dương Sâu", "#38BDF8"),
    (13, "nether", "minecraft:crimson_forest", "Rừng Đỏ Crimson", "#F87171"),
    (14, "nether", "minecraft:warped_forest", "Rừng Xanh Warped", "#2DD4BF"),
    (15, "nether", "minecraft:soul_sand_valley", "Thung Lũng Linh Hồn", "#67E8F9"),
    (16, "nether", "minecraft:basalt_deltas", "Đồng Bằng Basalt", "#94A3B8"),
]


def build_module2_compass() -> None:
    comps = {
        "minecraft:item_name": {"text": "La Bàn Thiên Nhiên (Nature's Compass)", "color": "#4ADE80", "bold": True},
        "minecraft:item_model": f"{NS}:mod_wave2/natures_compass",
        "minecraft:max_stack_size": 1,
        "minecraft:rarity": "rare",
        "minecraft:consumable": {"consume_seconds": 3600.0, "animation": "none", "has_consume_particles": False},
        "minecraft:use_cooldown": {"seconds": 1.0, "cooldown_group": f"{NS}:natures_compass"},
        "minecraft:custom_data": {f"{NS}:item": "natures_compass"},
        "minecraft:lore": [
            {"text": "Nature's Compass • Dò 16 Quần Xã (Wave 2)", "color": "gold", "italic": False},
            {"text": "✦ Chuột Phải: mở bảng chọn 12 biome Overworld & 4 biome Nether.", "color": "#4ADE80", "italic": False},
            {"text": "✦ Chỉ hướng 8 chiều + khoảng cách + tia hạt dẫn đường (CD 10s).", "color": "#BAE6FD", "italic": False},
            {"text": "Chế tạo: 4 Gỗ + 4 Mầm Cây + 1 La Bàn.", "color": "gray", "italic": True},
        ],
    }
    write_json(DP / "loot_table" / "item" / "mod_wave2" / "natures_compass.json", {
        "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:flint", "modifier": [
            {"type": "minecraft:set_components", "components": comps},
        ]}]}]
    })
    write_json(DP / "recipe" / "mod_wave2_natures_compass.json", {
        "type": "minecraft:crafting_shaped",
        "category": "equipment",
        "pattern": ["LSL", "SCS", "LSL"],
        "key": {"L": "#minecraft:logs", "S": "#minecraft:saplings", "C": "minecraft:compass"},
        "result": {"id": "minecraft:flint", "count": 1, "components": comps},
    })

    write_json(DP / "advancement" / "event" / "wave2_compass_use.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "use": {
                "trigger": "minecraft:using_item",
                "conditions": {
                    "item": {
                        "items": "minecraft:flint",
                        "predicates": {"minecraft:custom_data": {f"{NS}:item": "natures_compass"}},
                    }
                },
            }
        },
        "rewards": {"function": f"{NS}:mod_wave2/compass/use"},
    })
    write_fn("mod_wave2/compass/use.mcfunction", [
        f"advancement revoke @s only {NS}:event/wave2_compass_use",
        "scoreboard players enable @s tm_compass",
        f"dialog show @s {NS}:natures_compass",
    ])

    actions = []
    for cid, dim, _target, label, color in COMPASS_BIOMES:
        prefix = "🌿 " if dim == "ow" else "🔥 "
        actions.append({
            "label": {"text": f"{prefix}{label}", "color": color},
            "action": {"type": "minecraft:run_command", "command": f"trigger tm_compass set {cid}"},
        })
    write_json(DP / "dialog" / "natures_compass.json", {
        "type": "minecraft:multi_action",
        "title": {"text": "🧭 La Bàn Thiên Nhiên — Chọn Quần Xã", "color": "#4ADE80", "bold": True},
        "body": [{
            "type": "minecraft:plain_message",
            "contents": {
                "text": "Chọn quần xã muốn dò tìm (12 Overworld · 4 Nether).\nCầm La Bàn Thiên Nhiên trên tay chính hoặc tay phụ. Hồi chiêu 10s giữa các lần quét.",
                "color": "gray",
            },
        }],
        "columns": 2,
        "actions": actions,
    })

    write_fn("mod_wave2/compass/emit_result_macro.mcfunction", [
        '$tellraw @s [{"text":"🧭 La Bàn: ","color":"#4ADE80","bold":true},{"text":"$(name)","color":"$(color)","bold":true},{"text":" cách khoảng ","color":"gray"},{"score":{"name":"#d0","objective":"tm.misc"},"color":"aqua"},{"text":" block về hướng ","color":"gray"},{"text":"$(dir)","color":"gold","bold":true},{"text":".","color":"gray"}]',
    ])
    write_fn("mod_wave2/compass/emit_not_found_macro.mcfunction", [
        '$tellraw @s [{"text":"🧭 La Bàn: ","color":"#4ADE80","bold":true},{"text":"Không tìm thấy $(name) trong bán kính 6,400 block!","color":"red"}]',
    ])
    write_fn("mod_wave2/compass/emit_inside_macro.mcfunction", [
        '$tellraw @s [{"text":"🧭 La Bàn: ","color":"#4ADE80","bold":true},{"text":"Bạn đang ở ngay trong / sát bên ","color":"gray"},{"text":"$(name)","color":"$(color)","bold":true},{"text":" (<20 block)!","color":"green"}]',
    ])

    write_fn("mod_wave2/compass/emit_result.mcfunction", [
        "scoreboard players set #dir_x tm.misc 0",
        "scoreboard players set #dir_z tm.misc 0",
        "execute if score #dE tm.misc < #d0 tm.misc run scoreboard players set #dir_x tm.misc 1",
        "execute if score #dE tm.misc > #d0 tm.misc run scoreboard players set #dir_x tm.misc -1",
        "execute if score #dS tm.misc < #d0 tm.misc run scoreboard players set #dir_z tm.misc 1",
        "execute if score #dS tm.misc > #d0 tm.misc run scoreboard players set #dir_z tm.misc -1",
        # 8-way direction label + 5 guiding particles extending 2..6 blocks in that direction
        f'execute if score #dir_x tm.misc matches 0 if score #dir_z tm.misc matches -1 run data modify storage {NS}:mod_wave2 comp.dir set value "Bắc (Z-)"',
        f'execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches -1 run data modify storage {NS}:mod_wave2 comp.dir set value "Đông Bắc (+X, -Z)"',
        f'execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches 0 run data modify storage {NS}:mod_wave2 comp.dir set value "Đông (+X)"',
        f'execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches 1 run data modify storage {NS}:mod_wave2 comp.dir set value "Đông Nam (+X, +Z)"',
        f'execute if score #dir_x tm.misc matches 0 if score #dir_z tm.misc matches 1 run data modify storage {NS}:mod_wave2 comp.dir set value "Nam (+Z)"',
        f'execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches 1 run data modify storage {NS}:mod_wave2 comp.dir set value "Tây Nam (-X, +Z)"',
        f'execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches 0 run data modify storage {NS}:mod_wave2 comp.dir set value "Tây (-X)"',
        f'execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches -1 run data modify storage {NS}:mod_wave2 comp.dir set value "Tây Bắc (-X, -Z)"',
        f'execute if score #dir_x tm.misc matches 0 if score #dir_z tm.misc matches 0 run data modify storage {NS}:mod_wave2 comp.dir set value "Ngay quanh đây"',
        # Guiding particle rays (dx, dz in {-1, 0, 1})
        *[
            f"execute if score #dir_x tm.misc matches {dx} if score #dir_z tm.misc matches {dz} run particle minecraft:end_rod ~{dx*2} ~1.2 ~{dz*2} 0.05 0.05 0.05 0.01 1"
            for dx in (-1, 0, 1) for dz in (-1, 0, 1) if not (dx == 0 and dz == 0)
        ],
        *[
            f"execute if score #dir_x tm.misc matches {dx} if score #dir_z tm.misc matches {dz} run particle minecraft:happy_villager ~{dx*4} ~1.2 ~{dz*4} 0.08 0.08 0.08 0.01 2"
            for dx in (-1, 0, 1) for dz in (-1, 0, 1) if not (dx == 0 and dz == 0)
        ],
        *[
            f"execute if score #dir_x tm.misc matches {dx} if score #dir_z tm.misc matches {dz} run particle minecraft:end_rod ~{dx*6} ~1.2 ~{dz*6} 0.05 0.05 0.05 0.01 1"
            for dx in (-1, 0, 1) for dz in (-1, 0, 1) if not (dx == 0 and dz == 0)
        ],
        "playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.8 1.25",
        f"function {NS}:mod_wave2/compass/emit_result_macro with storage {NS}:mod_wave2 comp",
    ])

    for cid, dim, target, label, color in COMPASS_BIOMES:
        write_fn(f"mod_wave2/compass/loc_{cid}.mcfunction", [
            f'data modify storage {NS}:mod_wave2 comp set value {{name:"{label}",color:"{color}",dir:""}}',
            "scoreboard players set #c_ok tm.misc 0",
            "scoreboard players set #d0 tm.misc 0",
            f"execute store success score #c_ok tm.misc store result score #d0 tm.misc run locate biome {target}",
            "execute if score #c_ok tm.misc matches 0 run scoreboard players set @s tm.w2_comp_cd 3",
            f"execute if score #c_ok tm.misc matches 0 run return run function {NS}:mod_wave2/compass/emit_not_found_macro with storage {NS}:mod_wave2 comp",
            "scoreboard players set @s tm.w2_comp_cd 10",
            "execute if score #d0 tm.misc matches ..19 run playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.8 1.45",
            f"execute if score #d0 tm.misc matches ..19 run return run function {NS}:mod_wave2/compass/emit_inside_macro with storage {NS}:mod_wave2 comp",
            "scoreboard players operation #dE tm.misc = #d0 tm.misc",
            "scoreboard players operation #dS tm.misc = #d0 tm.misc",
            f"execute positioned ~16 ~ ~ store result score #dE tm.misc run locate biome {target}",
            f"execute positioned ~ ~ ~16 store result score #dS tm.misc run locate biome {target}",
            f"function {NS}:mod_wave2/compass/emit_result",
        ])

    handle_lines = [
        "scoreboard players operation #c_id tm.misc = @s tm_compass",
        "scoreboard players set @s tm_compass 0",
        "scoreboard players enable @s tm_compass",
        # Must hold Nature's Compass
        "scoreboard players set #has_comp tm.misc 0",
        f'execute if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{{"{NS}:item":"natures_compass"}}] run scoreboard players set #has_comp tm.misc 1',
        f'execute if items entity @s weapon.offhand minecraft:flint[minecraft:custom_data~{{"{NS}:item":"natures_compass"}}] run scoreboard players set #has_comp tm.misc 1',
        'execute if score #has_comp tm.misc matches 0 run return run tellraw @s [{"text":"🧭 La Bàn: ","color":"#4ADE80","bold":true},{"text":"Bạn cần cầm La Bàn Thiên Nhiên trên tay chính hoặc tay phụ!","color":"red"}]',
        # Cooldown check
        'execute if score @s tm.w2_comp_cd matches 1.. run return run tellraw @s [{"text":"🧭 La Bàn: ","color":"#4ADE80","bold":true},{"text":"Đang hồi chiêu (còn ","color":"yellow"},{"score":{"name":"@s","objective":"tm.w2_comp_cd"},"color":"gold"},{"text":"s).","color":"yellow"}]',
        # Dimension guard
        f'execute if score #c_id tm.misc matches 1..12 unless predicate {NS}:dim/is_overworld run return run tellraw @s [{{"text":"🧭 La Bàn: ","color":"#4ADE80","bold":true}},{{"text":"Quần xã này nằm ở Overworld — hãy quay về Overworld để dò!","color":"red"}}]',
        f'execute if score #c_id tm.misc matches 13..16 unless predicate {NS}:dim/is_nether run return run tellraw @s [{{"text":"🧭 La Bàn: ","color":"#4ADE80","bold":true}},{{"text":"Quần xã này nằm ở The Nether — hãy vào Nether để dò!","color":"red"}}]',
    ]
    for cid, _dim, _target, _label, _color in COMPASS_BIOMES:
        handle_lines.append(f"execute if score #c_id tm.misc matches {cid} run return run function {NS}:mod_wave2/compass/loc_{cid}")
    write_fn("mod_wave2/compass/handle_trigger.mcfunction", handle_lines)


REGIONS = [
    (1, "reg_deep_dark", "Deep Dark", "Vực Thẳm Tĩnh Lặng", "#22D3EE"),
    (2, "reg_lush_caves", "Lush Caves", "Hang Động Sinh Mệnh", "#86EFAC"),
    (3, "reg_cherry", "Cherry Grove", "Đồi Hoa Anh Đào", "#F9A8D4"),
    (4, "reg_mushroom", "Mushroom Fields", "Đảo Nấm Huyền Bí", "#E879F9"),
    (5, "reg_dark_forest", "Dark Forest", "Khu Rừng U Ám", "#A78BFA"),
    (6, "reg_swamp", "Swamplands", "Đầm Lầy Cổ Xưa", "#34D399"),
    (7, "reg_badlands", "Badlands", "Cao Nguyên Đất Đỏ", "#FB923C"),
    (8, "reg_desert", "Great Desert", "Đại Sa Mạc", "#FACC15"),
    (9, "reg_jungle", "Tropical Jungle", "Rừng Rậm Nhiệt Đới", "#4ADE80"),
    (10, "reg_savanna", "Savanna Plains", "Thảo Nguyên Hoang Dã", "#FDE047"),
    (11, "reg_peaks", "High Peaks", "Đỉnh Núi Hùng Vĩ", "#E2E8F0"),
    (12, "reg_snowy", "Frozen Frontier", "Biên Cương Băng Giá", "#7DD3FC"),
    (13, "reg_taiga", "Taiga Wilderness", "Rừng Thông Phương Bắc", "#6EE7B7"),
    (14, "reg_deep_ocean", "Abyssal Ocean", "Đại Dương Sâu Thẳm", "#38BDF8"),
    (15, "reg_ocean", "Open Ocean", "Biển Khơi Mênh Mông", "#67E8F9"),
    (16, "reg_forest", "Enchanted Woods", "Rừng Cây Yên Bình", "#4ADE80"),
    (17, "reg_plains", "Sunlit Plains", "Đồng Bằng Rộng Lớn", "#BEF264"),
]
DIM_REGIONS = [
    (21, "The Nether", "Địa Ngục Rực Lửa", "#F97316"),
    (22, "The End", "Cõi Hư Không Stellarity", "#C084FC"),
    (23, "Spirit Realm", "Linh Giới Tứ Nguyên Tố", "#5EEAD4"),
]


def build_module3_titles() -> None:
    write_fn("mod_wave2/titles/handle_trigger.mcfunction", [
        "scoreboard players set @s tm_titles 0",
        "scoreboard players enable @s tm_titles",
        "scoreboard players set #was_off tm.misc 0",
        "execute if entity @s[tag=tm.titles_off] run scoreboard players set #was_off tm.misc 1",
        "execute if score #was_off tm.misc matches 1 run tag @s remove tm.titles_off",
        'execute if score #was_off tm.misc matches 1 run return run tellraw @s [{"text":"🗺 Traveler\'s Titles: ","color":"gold","bold":true},{"text":"Đã BẬT bảng tên vùng đất.","color":"green"}]',
        "tag @s add tm.titles_off",
        'tellraw @s [{"text":"🗺 Traveler\'s Titles: ","color":"gold","bold":true},{"text":"Đã TẮT bảng tên vùng đất (gõ lại /trigger tm_titles để bật).","color":"yellow"}]',
    ])

    show_lines = [
        "title @s times 10 45 15",
        "playsound minecraft:ui.toast.in player @s ~ ~ ~ 0.35 1.1",
    ]
    for rid, _pred, en_name, vi_sub, color in REGIONS:
        show_lines.append(
            f'execute if score #cur_reg tm.misc matches {rid} run title @s title {{"text":"{en_name}","color":"{color}","bold":true}}'
        )
        show_lines.append(
            f'execute if score #cur_reg tm.misc matches {rid} run title @s subtitle {{"text":"— {vi_sub} —","color":"gray","italic":true}}'
        )
    for rid, en_name, vi_sub, color in DIM_REGIONS:
        show_lines.append(
            f'execute if score #cur_reg tm.misc matches {rid} run title @s title {{"text":"{en_name}","color":"{color}","bold":true}}'
        )
        show_lines.append(
            f'execute if score #cur_reg tm.misc matches {rid} run title @s subtitle {{"text":"— {vi_sub} —","color":"gray","italic":true}}'
        )
    write_fn("mod_wave2/titles/show_region.mcfunction", show_lines)

    check_lines = [
        "execute unless score #w2_titles tm.cfg matches 1 run return 0",
        "execute if entity @s[tag=tm.titles_off] run return 0",
        "execute if score @s tm.w2_title_cd matches 1.. run return 0",
        "execute if entity @e[type=minecraft:marker,tag=tm.dp_boss_root,distance=..56] run return 0",
        "scoreboard players set #cur_reg tm.misc 0",
        f"execute if predicate {NS}:mod_wave2/dim_spirit_realm run scoreboard players set #cur_reg tm.misc 23",
        f"execute if score #cur_reg tm.misc matches 0 if predicate {NS}:dim/is_nether run scoreboard players set #cur_reg tm.misc 21",
        f"execute if score #cur_reg tm.misc matches 0 if predicate {NS}:dim/is_end run scoreboard players set #cur_reg tm.misc 22",
    ]
    for rid, pred, _en, _vi, _col in REGIONS:
        check_lines.append(
            f"execute if score #cur_reg tm.misc matches 0 if predicate {NS}:dim/is_overworld if predicate {NS}:mod_wave2/{pred} run scoreboard players set #cur_reg tm.misc {rid}"
        )
    check_lines += [
        "execute if score #cur_reg tm.misc matches 0 run return 0",
        "execute if score #cur_reg tm.misc = @s tm.w2_region run return 0",
        "scoreboard players operation @s tm.w2_region = #cur_reg tm.misc",
        "scoreboard players set @s tm.w2_title_cd 12",
        f"function {NS}:mod_wave2/titles/show_region",
    ]
    write_fn("mod_wave2/titles/check_player.mcfunction", check_lines)


def build_module4_scuba_oceans() -> None:
    pieces = [
        (
            "helmet", "head", "minecraft:iron_helmet", "Mũ Lặn Đồng Thau",
            2.0,
            [{"id": f"{NS}:scuba_oxygen", "attribute": "minecraft:oxygen_bonus", "amount": 4.0, "operation": "add_value", "slot": "head"}],
            [{"id": f"{NS}:scuba_oxygen", "type": "minecraft:oxygen_bonus", "amount": 4.0, "operation": "add_value", "slot": "head"}],
            ["CCC", "CGC", "K K"],
            {"C": "minecraft:copper_ingot", "G": "minecraft:glass_pane", "K": "minecraft:dried_kelp"},
            "Nhìn Rõ Dưới Nước (Night Vision) + +4 Oxygen Bonus.",
        ),
        (
            "chestplate", "chest", "minecraft:iron_chestplate", "Áo Lặn Bình Dưỡng Khí",
            5.0, [], [],
            ["C C", "INI", "CCC"],
            {"C": "minecraft:copper_ingot", "I": "minecraft:iron_ingot", "N": "minecraft:nautilus_shell"},
            "Hô Hấp Dưới Nước + Đào Nhanh (Haste I) khi lặn.",
        ),
        (
            "leggings", "legs", "minecraft:iron_leggings", "Quần Lặn Áp Suất",
            4.0, [], [],
            ["CCC", "K K", "L L"],
            {"C": "minecraft:copper_ingot", "K": "minecraft:dried_kelp_block", "L": "minecraft:leather"},
            "Kháng hoàn toàn Áp Suất Đáy Biển (Abyssal Pressure).",
        ),
        (
            "boots", "feet", "minecraft:iron_boots", "Chân Vịt Lặn Sâu",
            3.0,
            [{"id": f"{NS}:scuba_swim", "attribute": "minecraft:water_movement_efficiency", "amount": 0.60, "operation": "add_value", "slot": "feet"}],
            [{"id": f"{NS}:scuba_swim", "type": "minecraft:water_movement_efficiency", "amount": 0.60, "operation": "add_value", "slot": "feet"}],
            ["K K", "C C", "L L"],
            {"K": "minecraft:dried_kelp", "C": "minecraft:copper_ingot", "L": "minecraft:leather"},
            "+60% tốc độ di chuyển dưới nước.",
        ),
    ]
    for piece, slot, base_id, vi_name, armor, lt_extra, rec_extra, pat, key, perk in pieces:
        iid = f"scuba_{piece}"
        lore = [
            {"text": "Scuba Gear • Bộ Lặn Biển Sâu (14 Giáp • Wave 2)", "color": "gold", "italic": False},
            {"text": "✦ " + perk, "color": "#5EEAD4", "italic": False},
            {"text": "✦ 2/4+: Trục vớt kho báu đáy biển (22%) • 4/4: Dolphin's Grace + Haste II.", "color": "gray", "italic": False},
        ]
        lt_mods = [
            {"id": f"{NS}:{iid}_armor", "attribute": "minecraft:armor", "amount": armor, "operation": "add_value", "slot": slot},
            *lt_extra,
        ]
        rec_mods = [
            {"id": f"{NS}:{iid}_armor", "type": "minecraft:armor", "amount": armor, "operation": "add_value", "slot": slot},
            *rec_extra,
        ]
        base_comps = {
            "minecraft:item_name": {"text": vi_name, "color": "#38BDF8", "bold": True},
            "minecraft:item_model": f"{NS}:mod_wave2/{iid}",
            "minecraft:max_stack_size": 1,
            "minecraft:rarity": "uncommon",
            "minecraft:equippable": {"slot": slot, "asset_id": f"{NS}:scuba"},
            "minecraft:custom_data": {
                f"{NS}:item": iid,
                f"{NS}:scuba_set": True,
                f"{NS}:scuba_slot": piece,
            },
        }
        write_json(DP / "loot_table" / "item" / "mod_wave2" / f"{iid}.json", {
            "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": base_id, "modifier": [
                {"type": "minecraft:set_components", "components": base_comps},
                {"type": "minecraft:set_lore", "entity": "this", "mode": "replace_all", "lore": lore},
                {"type": "minecraft:set_attributes", "modifiers": lt_mods},
            ]}]}]
        })
        write_json(DP / "recipe" / f"mod_wave2_{iid}.json", {
            "type": "minecraft:crafting_shaped",
            "category": "equipment",
            "pattern": pat,
            "key": key,
            "result": {
                "id": base_id,
                "count": 1,
                "components": {
                    **base_comps,
                    "minecraft:lore": lore,
                    "minecraft:attribute_modifiers": rec_mods,
                },
            },
        })

    # Abyssal Salvage loot table (never touches vanilla chests or Stellarity!)
    write_json(DP / "loot_table" / "mod_wave2" / "abyssal_salvage.json", {
        "pools": [{
            "rolls": 1,
            "entries": [
                {"type": "minecraft:item", "name": "minecraft:prismarine_shard", "weight": 26,
                 "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 3}}]},
                {"type": "minecraft:item", "name": "minecraft:prismarine_crystals", "weight": 22,
                 "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 2}}]},
                {"type": "minecraft:item", "name": "minecraft:raw_iron", "weight": 14,
                 "modifier": [{"type": "minecraft:set_count", "count": {"min": 1, "max": 3}}]},
                {"type": "minecraft:item", "name": "minecraft:lapis_lazuli", "weight": 12,
                 "modifier": [{"type": "minecraft:set_count", "count": {"min": 2, "max": 4}}]},
                {"type": "minecraft:item", "name": "minecraft:nautilus_shell", "weight": 10},
                {"type": "minecraft:item", "name": "minecraft:gold_ingot", "weight": 8},
                {"type": "minecraft:item", "name": "minecraft:emerald", "weight": 4},
                {"type": "minecraft:item", "name": "minecraft:diamond", "weight": 2},
                {"type": "minecraft:item", "name": "minecraft:heart_of_the_sea", "weight": 2},
            ],
        }]
    })

    # Scuba underwater synergy (1s)
    write_fn("mod_wave2/oceans/scuba_player_1s.mcfunction", [
        f"execute unless predicate {NS}:player/in_water run return 0",
        "scoreboard players set #scuba_n tm.misc 0",
        f'execute if items entity @s armor.head *[minecraft:custom_data~{{"{NS}:scuba_set":true}}] run scoreboard players add #scuba_n tm.misc 1',
        f'execute if items entity @s armor.chest *[minecraft:custom_data~{{"{NS}:scuba_set":true}}] run scoreboard players add #scuba_n tm.misc 1',
        f'execute if items entity @s armor.legs *[minecraft:custom_data~{{"{NS}:scuba_set":true}}] run scoreboard players add #scuba_n tm.misc 1',
        f'execute if items entity @s armor.feet *[minecraft:custom_data~{{"{NS}:scuba_set":true}}] run scoreboard players add #scuba_n tm.misc 1',
        "execute if score #scuba_n tm.misc matches 0 run return 0",
        f'execute if items entity @s armor.head *[minecraft:custom_data~{{"{NS}:item":"scuba_helmet"}}] run effect give @s minecraft:night_vision 15 0 true',
        f'execute if items entity @s armor.chest *[minecraft:custom_data~{{"{NS}:item":"scuba_chestplate"}}] run effect give @s minecraft:water_breathing 4 0 true',
        f'execute if items entity @s armor.chest *[minecraft:custom_data~{{"{NS}:item":"scuba_chestplate"}}] run effect give @s minecraft:haste 4 0 true',
        "execute if score #scuba_n tm.misc matches 4 run effect give @s minecraft:dolphins_grace 4 0 true",
        "execute if score #scuba_n tm.misc matches 4 run effect give @s minecraft:haste 4 1 true",
        "execute if score #scuba_n tm.misc matches 4 run particle minecraft:bubble ~ ~1.2 ~ 0.35 0.35 0.35 0.05 5",
    ])

    # Deeper Oceans Abyssal Pressure (2s)
    write_fn("mod_wave2/oceans/pressure_player_2s.mcfunction", [
        "execute unless score #w2_oceans tm.cfg matches 1 run return 0",
        f"execute unless predicate {NS}:dim/is_overworld run return 0",
        f"execute unless predicate {NS}:player/in_water run return 0",
        f"execute unless predicate {NS}:mod_wave2/in_deep_ocean run return 0",
        "execute store result score #py tm.misc run data get entity @s Pos[1] 1",
        "execute if score #py tm.misc matches 46.. run return 0",
        f'execute if items entity @s armor.legs *[minecraft:custom_data~{{"{NS}:item":"scuba_leggings"}}] run return 0',
        f"execute if predicate {NS}:mod_wave2/has_conduit run return 0",
        "effect give @s minecraft:mining_fatigue 4 0 true",
        "execute if score @s tm.w2_press_hint_cd matches 1.. run return 0",
        "scoreboard players set @s tm.w2_press_hint_cd 30",
        "playsound minecraft:ambient.underwater.enter player @s ~ ~ ~ 0.45 0.6",
        'tellraw @s [{"text":"🌊 Áp Suất Đáy Biển: ","color":"#38BDF8","bold":true},{"text":"Bạn đang lặn sâu (Y≤45)! Hãy mặc Quần Lặn Áp Suất (Scuba Gear) hoặc bật Conduit để hóa giải Mining Fatigue.","color":"gray"}]',
    ])

    # Sunken Abyssal Salvage (1s, resets mined counters every cycle)
    write_fn("mod_wave2/oceans/salvage_check_1s.mcfunction", [
        "scoreboard players set #w2_mined tm.misc 0",
        "execute if score @s tm.w2_m_gravel matches 1.. run scoreboard players set #w2_mined tm.misc 1",
        "execute if score @s tm.w2_m_magma matches 1.. run scoreboard players set #w2_mined tm.misc 1",
        "execute if score @s tm.w2_m_sand matches 1.. run scoreboard players set #w2_mined tm.misc 1",
        "execute if score #w2_mined tm.misc matches 0 run return 0",
        # Reset immediately so surface mining never carries over
        "scoreboard players set @s tm.w2_m_gravel 0",
        "scoreboard players set @s tm.w2_m_magma 0",
        "scoreboard players set @s tm.w2_m_sand 0",
        "execute unless score #w2_oceans tm.cfg matches 1 run return 0",
        "execute if score @s tm.w2_salvage_cd matches 1.. run return 0",
        f"execute unless predicate {NS}:dim/is_overworld run return 0",
        f"execute unless predicate {NS}:player/in_water run return 0",
        f"execute unless predicate {NS}:mod_wave2/in_ocean run return 0",
        "execute store result score #py tm.misc run data get entity @s Pos[1] 1",
        "execute if score #py tm.misc matches 46.. run return 0",
        "scoreboard players set #scuba_n tm.misc 0",
        f'execute if items entity @s armor.head *[minecraft:custom_data~{{"{NS}:scuba_set":true}}] run scoreboard players add #scuba_n tm.misc 1',
        f'execute if items entity @s armor.chest *[minecraft:custom_data~{{"{NS}:scuba_set":true}}] run scoreboard players add #scuba_n tm.misc 1',
        f'execute if items entity @s armor.legs *[minecraft:custom_data~{{"{NS}:scuba_set":true}}] run scoreboard players add #scuba_n tm.misc 1',
        f'execute if items entity @s armor.feet *[minecraft:custom_data~{{"{NS}:scuba_set":true}}] run scoreboard players add #scuba_n tm.misc 1',
        "execute if score #scuba_n tm.misc matches ..1 run return 0",
        "execute store result score #w2_roll tm.misc run random value 1..100",
        "execute if score #w2_roll tm.misc matches 23.. run return 0",
        "scoreboard players set @s tm.w2_salvage_cd 20",
        f"loot spawn ~ ~0.4 ~ loot {NS}:mod_wave2/abyssal_salvage",
        "particle minecraft:bubble_pop ~ ~0.6 ~ 0.35 0.35 0.35 0.05 14",
        "playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.8 1.25",
        'tellraw @s [{"text":"⚓ Trục Vớt Đáy Biển: ","color":"#5EEAD4","bold":true},{"text":"Bộ Scuba giúp bạn tìm thấy kho báu chìm!","color":"aqua"}]',
    ])


def build_core_hooks() -> None:
    write_fn("mod_wave2/init.mcfunction", [
        "# Mod Recreation Wave 2 — Init (MC 26.3 Datapack-First)",
        "scoreboard objectives add tm.w2_mob_cd dummy",
        "scoreboard objectives add tm.w2_comp_cd dummy",
        "scoreboard objectives add tm.w2_title_cd dummy",
        "scoreboard objectives add tm.w2_region dummy",
        "scoreboard objectives add tm.w2_press_hint_cd dummy",
        "scoreboard objectives add tm.w2_salvage_cd dummy",
        "scoreboard objectives add tm.w2_m_gravel minecraft.mined:minecraft.gravel",
        "scoreboard objectives add tm.w2_m_magma minecraft.mined:minecraft.magma_block",
        "scoreboard objectives add tm.w2_m_sand minecraft.mined:minecraft.sand",
        "execute unless score #w2_mobs tm.cfg matches 0..1 run scoreboard players set #w2_mobs tm.cfg 1",
        "execute unless score #w2_titles tm.cfg matches 0..1 run scoreboard players set #w2_titles tm.cfg 1",
        "execute unless score #w2_oceans tm.cfg matches 0..1 run scoreboard players set #w2_oceans tm.cfg 1",
    ])

    write_fn("mod_wave2/player_tick_1s.mcfunction", [
        "execute if score @s tm.w2_comp_cd matches 1.. run scoreboard players remove @s tm.w2_comp_cd 1",
        "execute if score @s tm.w2_title_cd matches 1.. run scoreboard players remove @s tm.w2_title_cd 1",
        "execute if score @s tm.w2_press_hint_cd matches 1.. run scoreboard players remove @s tm.w2_press_hint_cd 1",
        "execute if score @s tm.w2_salvage_cd matches 1.. run scoreboard players remove @s tm.w2_salvage_cd 1",
        f"function {NS}:mod_wave2/oceans/scuba_player_1s",
        f"function {NS}:mod_wave2/oceans/salvage_check_1s",
        f"execute if score #w2_mobs tm.cfg matches 1 as @e[type=minecraft:creeper,tag=tm.w2_creeper,distance=..20] at @s run function {NS}:mod_wave2/mobs/tick_creeper_1s",
        f"execute if score #w2_mobs tm.cfg matches 1 as @e[type=minecraft:enderman,tag=tm.w2_enderman,distance=..20] at @s run function {NS}:mod_wave2/mobs/tick_enderman_1s",
    ])

    write_fn("mod_wave2/tick_1s.mcfunction", [
        f"execute as @a at @s run function {NS}:mod_wave2/player_tick_1s",
    ])

    write_fn("mod_wave2/tick_2s.mcfunction", [
        f"execute if score #w2_mobs tm.cfg matches 1 as @a at @s as @e[type=minecraft:creeper,tag=!tm.w2_checked,tag=!trip_boss,tag=!smithed.entity,distance=..48] at @s run function {NS}:mod_wave2/mobs/scan_creeper",
        f"execute if score #w2_mobs tm.cfg matches 1 as @a at @s as @e[type=minecraft:enderman,tag=!tm.w2_checked,tag=!trip_boss,tag=!smithed.entity,distance=..48] at @s run function {NS}:mod_wave2/mobs/scan_enderman",
        f"execute as @a at @s run function {NS}:mod_wave2/titles/check_player",
        f"execute as @a[gamemode=survival] at @s run function {NS}:mod_wave2/oceans/pressure_player_2s",
    ])


def main() -> int:
    build_rp_assets()
    build_biome_tags_and_predicates()
    build_module1_mobs()
    build_module2_compass()
    build_module3_titles()
    build_module4_scuba_oceans()
    build_core_hooks()
    print("[MOD-WAVE2] Built 5 custom 16x16 RP icons, scuba equipment/*.json + 64x32 armor textures, 4 Creeper & 4 Enderman variants, Nature's Compass (16 biomes), Traveler's Titles (20 regions), and Scuba Gear + Deeper Oceans.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
