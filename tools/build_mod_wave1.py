#!/usr/bin/env python3
"""
Trip Monogatari (Paper 26.3 · 100% Datapack-First · Zero-Shader)
Mod Recreation Wave 1 Builder:
  1. Archer's Paradox (4 Special Arrows: frost, lightning, blaze, piercing + 3x3 recipes + zero-tick hit + Boss 0.5x)
  2. Better Tridents (End Void Loyalty rescue + balanced 3x3 recipe)
  3. More Totems of Undying (3 native MC 26.3 death_protection Totems: void, inferno, gale + recipes + Void rescue / Inferno nova)
  4. XP Tome (dupe-proof handheld XP storage, cap 1395 XP = Lv 30, Shift+Right-click withdraw 100 XP)
  5. 4 Survival QoL Modules:
       - EasierSleeping (gamerule players_sleeping_percentage 35)
       - UniversalBoneMeal (zero-tick item_used_on_block for sugar_cane, cactus, nether_wart, vine)
       - Clumps (1s XP orb cluster merger, capped at 32000s)
       - MoreDragonEggs (2nd+ Ender Dragon kill grants extra Dragon Egg; zero Stellarity loot overwrite)

Zero Java changes. Zero Stellarity/Incendium overrides.
"""
from __future__ import annotations

import json
from pathlib import Path
from PIL import Image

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
    tex_dir = RP / "textures" / "item" / "mod_wave1"
    tex_dir.mkdir(parents=True, exist_ok=True)

    arrow_grid = [
        "...........OOOO.",
        "..........OCWWO.",
        ".........OCWWWO.",
        "..........OCWWO.",
        ".........OSOCOO.",
        "........OS..OO..",
        ".......OS.......",
        "......OS........",
        ".....OS.........",
        "....OS..........",
        "...FSF..........",
        "..FLLF..........",
        ".FLFF...........",
        ".FF.............",
        "................",
        "................",
    ]
    arrow_specs = {
        "frost_arrow": {
            "O": (14, 52, 78, 255), "C": (56, 189, 248, 255), "W": (224, 247, 255, 255),
            "S": (122, 148, 172, 255), "F": (14, 116, 144, 255), "L": (165, 243, 252, 255),
        },
        "lightning_arrow": {
            "O": (66, 44, 12, 255), "C": (250, 204, 21, 255), "W": (240, 253, 255, 255),
            "S": (180, 108, 62, 255), "F": (29, 78, 216, 255), "L": (125, 211, 252, 255),
        },
        "blaze_arrow": {
            "O": (54, 18, 12, 255), "C": (249, 115, 22, 255), "W": (254, 240, 138, 255),
            "S": (68, 48, 44, 255), "F": (153, 27, 27, 255), "L": (251, 146, 60, 255),
        },
        "piercing_arrow": {
            "O": (42, 26, 64, 255), "C": (192, 132, 252, 255), "W": (252, 248, 255, 255),
            "S": (190, 198, 216, 255), "F": (88, 28, 135, 255), "L": (233, 213, 255, 255),
        },
    }
    for name, pal in arrow_specs.items():
        p = tex_dir / f"{name}.png"
        if not p.exists():
            paint_16(arrow_grid, pal).save(p)

    totem_grid = [
        "....OOOOOOOO....",
        "...OLLLLLLLL0...".replace("0", "O"),
        "..OLBBBBBBBBLO..",
        "..OLBEBLBLBELO..",
        "..OLBBBBBBBBLO..",
        "OOOLBBDLLDBBLOOO",
        "OLLLBBDDDDDBLLLO",
        ".OOLLBBBBBBLLOO.",
        "...OOBBGGGBOO...",
        "....OBBGGGBO....",
        "....OBBBBBBO....",
        "....OBB..BBO....",
        "....OBO..OBO....",
        "....OOO..OOO....",
        "................",
        "................",
    ]
    totem_specs = {
        "totem_of_void": {
            "O": (18, 10, 32, 255), "B": (67, 56, 152, 255), "L": (167, 139, 250, 255),
            "D": (46, 26, 92, 255), "E": (232, 121, 249, 255), "G": (216, 180, 254, 255),
        },
        "totem_of_inferno": {
            "O": (26, 12, 10, 255), "B": (124, 45, 18, 255), "L": (249, 115, 22, 255),
            "D": (69, 26, 16, 255), "E": (254, 240, 138, 255), "G": (251, 146, 60, 255),
        },
        "totem_of_gale": {
            "O": (18, 42, 46, 255), "B": (94, 234, 212, 255), "L": (236, 254, 255, 255),
            "D": (45, 148, 142, 255), "E": (56, 189, 248, 255), "G": (204, 251, 241, 255),
        },
    }
    for name, pal in totem_specs.items():
        p = tex_dir / f"{name}.png"
        if not p.exists():
            paint_16(totem_grid, pal).save(p)

    xp_tome_grid = [
        "....OOOOOOOOO...",
        "...OBBBGGGBBBO..",
        "..OBBBGGGGGBBBO.",
        "..OBGEEEEEEGBBO.",
        "..OBGEWWWWGEBBO.",
        "..OBGEWLLWGEBBO.",
        "..OBGEWLLWGEBBO.",
        "..OBGEWWWWGEBBO.",
        "..OBGEEEEEEGBBO.",
        "..OBBBGGGGGBBBO.",
        "..OBBBBBBBBBBOO.",
        "..OLLLLLLLLLLPO.",
        "..OPPPPPPPPPPOO.",
        "...OOOOOOOOOOO..",
        "................",
        "................",
    ]
    xp_tome_pal = {
        "O": (18, 30, 22, 255), "B": (22, 101, 52, 255), "G": (234, 179, 8, 255),
        "E": (74, 222, 128, 255), "L": (187, 247, 208, 255), "W": (240, 255, 244, 255),
        "P": (245, 238, 210, 255),
    }
    paint_16(xp_tome_grid, xp_tome_pal).save(tex_dir / "xp_tome.png")

    all_ids = list(arrow_specs.keys()) + list(totem_specs.keys()) + ["xp_tome"]
    for iid in all_ids:
        write_json(RP / "models" / "item" / "mod_wave1" / f"{iid}.json", {
            "parent": "minecraft:item/generated",
            "textures": {"layer0": f"{NS}:item/mod_wave1/{iid}"},
        })
        write_json(RP / "items" / "mod_wave1" / f"{iid}.json", {
            "model": {"type": "minecraft:model", "model": f"{NS}:item/mod_wave1/{iid}"},
        })


def build_loot_and_recipes() -> None:
    # 1. Archer's Paradox — 4 Special Arrows
    arrows = [
        ("frost_arrow", "frost", "Mũi Tên Băng Giá", "#38BDF8", "minecraft:blue_ice",
         "Gây Slowness II + Đóng băng 8s (Boss: Slowness I 1s)."),
        ("lightning_arrow", "lightning", "Mũi Tên Sấm Sét", "#FACC15", "minecraft:lightning_rod",
         "CD 4s: Sét lan 2.5b gây 3.0 sát thương kỹ năng (Boss 1.5), không cháy/phá block."),
        ("blaze_arrow", "blaze", "Mũi Tên Hỏa Ngục", "#F97316", "minecraft:blaze_powder",
         "Gây Thiêu Đốt 4s + 1.5 sát thương kỹ năng (Boss: 2s + 0.75)."),
        ("piercing_arrow", "piercing", "Mũi Tên Xuyên Thấu", "#E879F9", "minecraft:phantom_membrane",
         "Gây +2.0 sát thương xuyên & Glowing 5s (Boss: +1.0 & 3s)."),
    ]
    for iid, atype, name, color, mid_ing, desc in arrows:
        comps = {
            "minecraft:item_name": {"text": name, "color": color, "bold": True},
            "minecraft:item_model": f"{NS}:mod_wave1/{iid}",
            "minecraft:rarity": "rare",
            "minecraft:custom_data": {
                f"{NS}:item": iid,
                f"{NS}:arrow_type": atype,
            },
            "minecraft:lore": [
                {"text": "Archer's Paradox • Tên Đặc Biệt Wave 1", "color": "gold", "italic": False},
                {"text": "✦ " + desc, "color": color, "italic": False},
                {"text": "Chế tạo: 8 Mũi Tên + 1 vật liệu lõi ở giữa.", "color": "gray", "italic": True},
            ],
        }
        write_json(DP / "loot_table" / "item" / "mod_wave1" / f"{iid}.json", {
            "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:arrow", "modifier": [
                {"type": "minecraft:set_components", "components": comps},
            ]}]}]
        })
        write_json(DP / "recipe" / f"mod_wave1_{iid}.json", {
            "type": "minecraft:crafting_shaped",
            "category": "equipment",
            "pattern": ["AAA", "AMA", "AAA"],
            "key": {"A": "minecraft:arrow", "M": mid_ing},
            "result": {"id": "minecraft:arrow", "count": 8, "components": comps},
        })

    # 2. Better Tridents — Balanced 3x3 Recipe
    write_json(DP / "recipe" / "mod_wave1_trident.json", {
        "type": "minecraft:crafting_shaped",
        "category": "equipment",
        "pattern": [" P ", "PHP", " D "],
        "key": {
            "P": "minecraft:prismarine_shard",
            "H": "minecraft:heart_of_the_sea",
            "D": "minecraft:diamond",
        },
        "result": {"id": "minecraft:trident", "count": 1},
    })

    # 3. More Totems of Undying — 3 Native MC 26.3 death_protection Totems
    totems = [
        ("totem_of_void", "Bùa Hộ Mệnh Hư Không", "#C084FC",
         {"C": "minecraft:chorus_fruit", "E": "minecraft:ender_pearl", "T": "minecraft:totem_of_undying"},
         ["CEC", "ETE", "CEC"],
         "Chết ở The End (y < 0) sẽ tự dịch về y=76 + Slow Falling 15s!",
         [
             {"type": "minecraft:clear_all_effects"},
             {"type": "minecraft:apply_effects", "effects": [
                 {"id": "minecraft:regeneration", "duration": 200, "amplifier": 1},
                 {"id": "minecraft:absorption", "duration": 100, "amplifier": 1},
                 {"id": "minecraft:resistance", "duration": 100, "amplifier": 1},
                 {"id": "minecraft:slow_falling", "duration": 300, "amplifier": 0},
             ]},
         ]),
        ("totem_of_inferno", "Bùa Hộ Mệnh Hỏa Diệm", "#F97316",
         {"B": "minecraft:blaze_powder", "M": "minecraft:magma_cream", "T": "minecraft:totem_of_undying"},
         ["BMB", "MTM", "BMB"],
         "Kháng Lửa 45s + bùng sóng lửa 4b (3.0 DMG; Boss 1.5, không phá block).",
         [
             {"type": "minecraft:clear_all_effects"},
             {"type": "minecraft:apply_effects", "effects": [
                 {"id": "minecraft:fire_resistance", "duration": 900, "amplifier": 0},
                 {"id": "minecraft:regeneration", "duration": 200, "amplifier": 1},
                 {"id": "minecraft:absorption", "duration": 160, "amplifier": 1},
             ]},
         ]),
        ("totem_of_gale", "Bùa Hộ Mệnh Cuồng Phong", "#5EEAD4",
         {"W": "minecraft:wind_charge", "F": "minecraft:feather", "T": "minecraft:totem_of_undying"},
         ["WFW", "FTF", "WFW"],
         "Speed II + Jump Boost II (10s) + Slow Falling (8s) để thoát hiểm tức thì.",
         [
             {"type": "minecraft:clear_all_effects"},
             {"type": "minecraft:apply_effects", "effects": [
                 {"id": "minecraft:speed", "duration": 200, "amplifier": 1},
                 {"id": "minecraft:jump_boost", "duration": 200, "amplifier": 1},
                 {"id": "minecraft:slow_falling", "duration": 160, "amplifier": 0},
                 {"id": "minecraft:regeneration", "duration": 160, "amplifier": 1},
                 {"id": "minecraft:absorption", "duration": 100, "amplifier": 0},
             ]},
         ]),
    ]
    for tid, name, color, key, pat, desc, death_eff in totems:
        comps = {
            "minecraft:item_name": {"text": name, "color": color, "bold": True},
            "minecraft:item_model": f"{NS}:mod_wave1/{tid}",
            "minecraft:max_stack_size": 1,
            "minecraft:rarity": "epic",
            "minecraft:death_protection": {"death_effects": death_eff},
            "minecraft:custom_data": {f"{NS}:item": tid},
            "minecraft:lore": [
                {"text": "More Totems • Cứu Mạng Chuyên Biệt (Wave 1)", "color": "gold", "italic": False},
                {"text": "✦ " + desc, "color": color, "italic": False},
            ],
        }
        write_json(DP / "loot_table" / "item" / "mod_wave1" / f"{tid}.json", {
            "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:totem_of_undying", "modifier": [
                {"type": "minecraft:set_components", "components": comps},
            ]}]}]
        })
        write_json(DP / "recipe" / f"mod_wave1_{tid}.json", {
            "type": "minecraft:crafting_shaped",
            "category": "equipment",
            "pattern": pat,
            "key": key,
            "result": {"id": "minecraft:totem_of_undying", "count": 1, "components": comps},
        })

    # 4. XP Tome
    xp_comps = {
        "minecraft:item_name": {"text": "Kinh Nghiệm Thư (XP Tome)", "color": "#4ADE80", "bold": True},
        "minecraft:item_model": f"{NS}:mod_wave1/xp_tome",
        "minecraft:max_stack_size": 1,
        "minecraft:rarity": "rare",
        "minecraft:enchantment_glint_override": True,
        "minecraft:damage_resistant": {"types": "#minecraft:is_fire"},
        "minecraft:consumable": {"consume_seconds": 3600.0, "animation": "none", "has_consume_particles": False},
        "minecraft:use_cooldown": {"seconds": 0.3, "cooldown_group": f"{NS}:xp_tome"},
        "minecraft:custom_data": {f"{NS}:item": "xp_tome"},
        "minecraft:lore": [
            {"text": "Kho XP Cầm Tay (Tối đa 1,395 XP = Cấp 30)", "color": "gold", "italic": False},
            {"text": "✦ Chuột Phải (đứng): cất 1 cấp (hoặc XP lẻ).", "color": "#4ADE80", "italic": False},
            {"text": "✦ Shift + Chuột Phải: rút tối đa 100 XP.", "color": "#BAE6FD", "italic": False},
            {"text": "Chế tạo: 4 Ngọc Ender + 1 Quyển Sách.", "color": "gray", "italic": True},
        ],
    }
    write_json(DP / "loot_table" / "item" / "mod_wave1" / "xp_tome.json", {
        "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:flint", "modifier": [
            {"type": "minecraft:set_components", "components": xp_comps},
        ]}]}]
    })
    write_json(DP / "recipe" / "mod_wave1_xp_tome.json", {
        "type": "minecraft:crafting_shaped",
        "category": "misc",
        "pattern": [" E ", "EBE", " E "],
        "key": {"E": "minecraft:ender_pearl", "B": "minecraft:book"},
        "result": {"id": "minecraft:flint", "count": 1, "components": xp_comps},
    })


def build_functions_and_advancements() -> None:
    # Helper predicates
    write_json(DP / "predicate" / "mod_wave1" / "is_sneaking.json", {
        "type": "minecraft:entity_properties",
        "entity": "this",
        "predicate": {"flags": {"is_sneaking": True}},
    })

    # init.mcfunction
    write_fn("mod_wave1/init.mcfunction", [
        "# Mod Recreation Wave 1 — Init (MC 26.3 Datapack-First)",
        "scoreboard objectives add tm.xptome_xp dummy",
        "scoreboard objectives add tm.w1_lit_cd dummy",
        "scoreboard objectives add tm.w1_bm_cd dummy",
        "scoreboard objectives add tm.w1_tmp dummy",
        "execute unless score #dragon_kills tm.misc matches 0.. run scoreboard players set #dragon_kills tm.misc 0",
        "execute unless score #qol_sleep tm.cfg matches 0..1 run scoreboard players set #qol_sleep tm.cfg 1",
        "execute unless score #qol_clumps tm.cfg matches 0..1 run scoreboard players set #qol_clumps tm.cfg 1",
        "# EasierSleeping: 35% players needed to skip night",
        "execute if score #qol_sleep tm.cfg matches 1 run gamerule players_sleeping_percentage 35",
    ])

    # Shared Boss check helper (reuses WHQ predicate)
    # 1. Archer's Paradox — 4 zero-tick projectile advancements
    for atype in ("frost", "lightning", "blaze", "piercing"):
        write_json(DP / "advancement" / "event" / f"wave1_hit_{atype}.json", {
            "parent": f"{NS}:event/root",
            "criteria": {
                "hit": {
                    "trigger": "minecraft:player_hurt_entity",
                    "conditions": {
                        "damage": {
                            "blocked": False,
                            "type": {
                                "tags": [
                                    {"id": "#minecraft:is_projectile", "expected": True},
                                    {"id": "#minecraft:bypasses_invulnerability", "expected": False},
                                ],
                                "direct_entity": {
                                    "entity_type": "minecraft:arrow",
                                    "nbt": f'{{item:{{components:{{"minecraft:custom_data":{{"{NS}:arrow_type":"{atype}"}}}}}}}}',
                                },
                            },
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:mod_wave1/arrow_{atype}"},
        })

    # Frost Arrow
    write_fn("mod_wave1/hit_frost.mcfunction", [
        f"function {NS}:whq/combat/check_is_boss",
        "execute if score #is_boss tm.misc matches 0 run effect give @s minecraft:slowness 3 1 true",
        "execute if score #is_boss tm.misc matches 0 run data modify entity @s TicksFrozen set value 160",
        "execute if score #is_boss tm.misc matches 1 run effect give @s minecraft:slowness 1 0 true",
        "particle minecraft:snowflake ~ ~1.0 ~ 0.35 0.45 0.35 0.04 14",
        "playsound minecraft:block.glass.break player @a[distance=..24] ~ ~ ~ 0.5 1.6",
    ])
    write_fn("mod_wave1/arrow_frost.mcfunction", [
        "tag @s add tm.w1_atk",
        "scoreboard players set #w1_found tm.misc 0",
        f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..64,nbt={{HurtTime:10s}}] at @s run scoreboard players set #w1_found tm.misc 1",
        f"execute if score #w1_found tm.misc matches 1 as @n[type=!#{NS}:invalid_targets,type=!player,distance=..64,nbt={{HurtTime:10s}}] at @s run function {NS}:mod_wave1/hit_frost",
        f"execute if score #w1_found tm.misc matches 0 as @n[type=!#{NS}:invalid_targets,type=!player,distance=..48] at @s run function {NS}:mod_wave1/hit_frost",
        "tag @s remove tm.w1_atk",
        f"advancement revoke @s only {NS}:event/wave1_hit_frost",
    ])

    # Lightning Arrow (4s player CD, zero fire/block/villager grief)
    write_fn("mod_wave1/hit_lightning_aoe.mcfunction", [
        f"function {NS}:whq/combat/check_is_boss",
        f"execute if score #is_boss tm.misc matches 0 run damage @s 3.0 {NS}:rpg_proc by @p[tag=tm.w1_atk]",
        f"execute if score #is_boss tm.misc matches 1 run damage @s 1.5 {NS}:rpg_proc by @p[tag=tm.w1_atk]",
    ])
    write_fn("mod_wave1/hit_lightning.mcfunction", [
        f"execute as @e[type=!#{NS}:invalid_targets,type=!player,type=!minecraft:villager,distance=..2.5] at @s run function {NS}:mod_wave1/hit_lightning_aoe",
        "particle minecraft:electric_spark ~ ~2.0 ~ 0.15 2.0 0.15 0.08 26",
        "particle minecraft:flash ~ ~1.0 ~ 0 0 0 0 1",
        "playsound minecraft:entity.lightning_bolt.thunder weather @a[distance=..32] ~ ~ ~ 0.45 1.35",
        "playsound minecraft:entity.lightning_bolt.impact weather @a[distance=..32] ~ ~ ~ 0.55 1.25",
    ])
    write_fn("mod_wave1/arrow_lightning.mcfunction", [
        "execute store result score #now tm.misc run time query gametime",
        "execute if score #now tm.misc < @s tm.w1_lit_cd run advancement revoke @s only trip_monogatari:event/wave1_hit_lightning",
        "execute if score #now tm.misc < @s tm.w1_lit_cd run return 0",
        "scoreboard players operation @s tm.w1_lit_cd = #now tm.misc",
        "scoreboard players add @s tm.w1_lit_cd 80",
        "tag @s add tm.w1_atk",
        "scoreboard players set #w1_found tm.misc 0",
        f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..64,nbt={{HurtTime:10s}}] at @s run scoreboard players set #w1_found tm.misc 1",
        f"execute if score #w1_found tm.misc matches 1 as @n[type=!#{NS}:invalid_targets,type=!player,distance=..64,nbt={{HurtTime:10s}}] at @s run function {NS}:mod_wave1/hit_lightning",
        f"execute if score #w1_found tm.misc matches 0 as @n[type=!#{NS}:invalid_targets,type=!player,distance=..48] at @s run function {NS}:mod_wave1/hit_lightning",
        "tag @s remove tm.w1_atk",
        f"advancement revoke @s only {NS}:event/wave1_hit_lightning",
    ])

    # Blaze Arrow
    write_fn("mod_wave1/hit_blaze.mcfunction", [
        f"function {NS}:whq/combat/check_is_boss",
        "scoreboard players set #cf tm.misc 0",
        "execute store result score #cf tm.misc run data get entity @s Fire 1",
        "execute if score #is_boss tm.misc matches 0 if score #cf tm.misc matches ..79 run data modify entity @s Fire set value 80s",
        f"execute if score #is_boss tm.misc matches 0 run damage @s 1.5 {NS}:rpg_proc by @p[tag=tm.w1_atk]",
        "execute if score #is_boss tm.misc matches 1 if score #cf tm.misc matches ..39 run data modify entity @s Fire set value 40s",
        f"execute if score #is_boss tm.misc matches 1 run damage @s 0.75 {NS}:rpg_proc by @p[tag=tm.w1_atk]",
        "particle minecraft:flame ~ ~1.0 ~ 0.35 0.45 0.35 0.05 14",
    ])
    write_fn("mod_wave1/arrow_blaze.mcfunction", [
        "tag @s add tm.w1_atk",
        "scoreboard players set #w1_found tm.misc 0",
        f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..64,nbt={{HurtTime:10s}}] at @s run scoreboard players set #w1_found tm.misc 1",
        f"execute if score #w1_found tm.misc matches 1 as @n[type=!#{NS}:invalid_targets,type=!player,distance=..64,nbt={{HurtTime:10s}}] at @s run function {NS}:mod_wave1/hit_blaze",
        f"execute if score #w1_found tm.misc matches 0 as @n[type=!#{NS}:invalid_targets,type=!player,distance=..48] at @s run function {NS}:mod_wave1/hit_blaze",
        "tag @s remove tm.w1_atk",
        f"advancement revoke @s only {NS}:event/wave1_hit_blaze",
    ])

    # Piercing Arrow
    write_fn("mod_wave1/hit_piercing.mcfunction", [
        f"function {NS}:whq/combat/check_is_boss",
        f"execute if score #is_boss tm.misc matches 0 run damage @s 2.0 {NS}:rpg_pierce by @p[tag=tm.w1_atk]",
        "execute if score #is_boss tm.misc matches 0 run effect give @s minecraft:glowing 5 0 true",
        f"execute if score #is_boss tm.misc matches 1 run damage @s 1.0 {NS}:rpg_pierce by @p[tag=tm.w1_atk]",
        "execute if score #is_boss tm.misc matches 1 run effect give @s minecraft:glowing 3 0 true",
        "particle minecraft:end_rod ~ ~1.0 ~ 0.25 0.25 0.25 0.04 10",
    ])
    write_fn("mod_wave1/arrow_piercing.mcfunction", [
        "tag @s add tm.w1_atk",
        "scoreboard players set #w1_found tm.misc 0",
        f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..64,nbt={{HurtTime:10s}}] at @s run scoreboard players set #w1_found tm.misc 1",
        f"execute if score #w1_found tm.misc matches 1 as @n[type=!#{NS}:invalid_targets,type=!player,distance=..64,nbt={{HurtTime:10s}}] at @s run function {NS}:mod_wave1/hit_piercing",
        f"execute if score #w1_found tm.misc matches 0 as @n[type=!#{NS}:invalid_targets,type=!player,distance=..48] at @s run function {NS}:mod_wave1/hit_piercing",
        "tag @s remove tm.w1_atk",
        f"advancement revoke @s only {NS}:event/wave1_hit_piercing",
    ])

    # 2. Better Tridents — End Void Loyalty Rescue (tick_2t)
    write_fn("mod_wave1/rescue_trident.mcfunction", [
        "tag @s add tm.w1_rescued",
        "data modify entity @s DealtDamage set value 1b",
        "tp @s ~ -54 ~",
        "playsound minecraft:item.trident.return player @a[distance=..64] ~ ~ ~ 0.9 1.3",
    ])
    write_fn("mod_wave1/tick_2t.mcfunction", [
        f'execute in minecraft:the_end if entity @p[distance=0..] as @e[type=minecraft:trident,y=-200,dy=145,tag=!tm.w1_rescued] at @s if data entity @s item.components."minecraft:enchantments"."minecraft:loyalty" run function {NS}:mod_wave1/rescue_trident',
    ])

    # 3. More Totems — Void & Inferno hooks
    write_json(DP / "advancement" / "event" / "wave1_totem_void.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "pop": {
                "trigger": "minecraft:used_totem",
                "conditions": {
                    "item": {
                        "items": "minecraft:totem_of_undying",
                        "predicates": {"minecraft:custom_data": {f"{NS}:item": "totem_of_void"}},
                    }
                },
            }
        },
        "rewards": {"function": f"{NS}:mod_wave1/on_totem_void"},
    })
    write_fn("mod_wave1/on_totem_void.mcfunction", [
        f"advancement revoke @s only {NS}:event/wave1_totem_void",
        "execute store result score #py tm.misc run data get entity @s Pos[1] 1",
        f"execute if predicate {NS}:dim/is_end if score #py tm.misc matches ..-1 run tp @s ~ 76 ~",
        f"execute if predicate {NS}:dim/is_end if score #py tm.misc matches ..-1 run effect give @s minecraft:slow_falling 20 0 true",
        f"execute if predicate {NS}:dim/is_end if score #py tm.misc matches ..-1 run particle minecraft:portal ~ ~1 ~ 1.0 1.0 1.0 0.2 35 force",
        f"execute if predicate {NS}:dim/is_end if score #py tm.misc matches ..-1 run playsound minecraft:item.chorus_fruit.teleport player @a[distance=..24] ~ ~ ~ 1.0 1.0",
        f'execute if predicate {NS}:dim/is_end if score #py tm.misc matches ..-1 run title @s actionbar [{{"text":"✦ Bùa Hư Không: ","color":"#C084FC","bold":true}},{{"text":"Đã kéo bạn khỏi Vực Thẳm The End!","color":"light_purple"}}]',
    ])

    write_json(DP / "advancement" / "event" / "wave1_totem_inferno.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "pop": {
                "trigger": "minecraft:used_totem",
                "conditions": {
                    "item": {
                        "items": "minecraft:totem_of_undying",
                        "predicates": {"minecraft:custom_data": {f"{NS}:item": "totem_of_inferno"}},
                    }
                },
            }
        },
        "rewards": {"function": f"{NS}:mod_wave1/on_totem_inferno"},
    })
    write_fn("mod_wave1/totem_inferno_hit.mcfunction", [
        f"function {NS}:whq/combat/check_is_boss",
        f"execute if score #is_boss tm.misc matches 0 run damage @s 3.0 {NS}:rpg_proc by @p[tag=tm.w1_atk]",
        f"execute if score #is_boss tm.misc matches 1 run damage @s 1.5 {NS}:rpg_proc by @p[tag=tm.w1_atk]",
    ])
    write_fn("mod_wave1/on_totem_inferno.mcfunction", [
        f"advancement revoke @s only {NS}:event/wave1_totem_inferno",
        "tag @s add tm.w1_atk",
        f"execute as @e[type=!#{NS}:invalid_targets,type=!player,distance=..4] at @s run function {NS}:mod_wave1/totem_inferno_hit",
        "particle minecraft:flame ~ ~0.6 ~ 1.8 0.35 1.8 0.08 40 force",
        "playsound minecraft:entity.blaze.shoot player @a[distance=..20] ~ ~ ~ 1.0 0.85",
        "tag @s remove tm.w1_atk",
    ])

    # 4. XP Tome (dupe-proof exact level math + partial-point fallback + Shift withdraw 100 XP)
    write_json(DP / "advancement" / "event" / "wave1_xp_tome_use.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "use": {
                "trigger": "minecraft:using_item",
                "conditions": {
                    "item": {
                        "items": "minecraft:flint",
                        "predicates": {"minecraft:custom_data": {f"{NS}:item": "xp_tome"}},
                    }
                },
            }
        },
        "rewards": {"function": f"{NS}:mod_wave1/xp_tome_use"},
    })
    write_fn("mod_wave1/xp_tome_add_macro.mcfunction", [
        "$experience add @s $(amt) points",
    ])
    write_fn("mod_wave1/xp_tome_use.mcfunction", [
        f"advancement revoke @s only {NS}:event/wave1_xp_tome_use",
        f"execute if predicate {NS}:mod_wave1/is_sneaking run function {NS}:mod_wave1/xp_tome_withdraw",
        f"execute unless predicate {NS}:mod_wave1/is_sneaking run function {NS}:mod_wave1/xp_tome_deposit",
    ])
    write_fn("mod_wave1/xp_tome_deposit.mcfunction", [
        "scoreboard players set #rem tm.misc 1395",
        "scoreboard players operation #rem tm.misc -= @s tm.xptome_xp",
        'execute if score #rem tm.misc matches ..0 run title @s actionbar [{"text":"✦ XP Tome: ","color":"#4ADE80","bold":true},{"text":"Đã đầy (1395/1395 XP)!","color":"yellow"}]',
        "execute if score #rem tm.misc matches ..0 run return 0",
        "execute store result score #lvl tm.misc run experience query @s levels",
        "execute store result score #pts tm.misc run experience query @s points",
        "# Exact vanilla level cost for (L-1 -> L)",
        "scoreboard players set #cost tm.misc 0",
        "execute if score #lvl tm.misc matches 1..16 run scoreboard players operation #cost tm.misc = #lvl tm.misc",
        "execute if score #lvl tm.misc matches 1..16 run scoreboard players set #m tm.misc 2",
        "execute if score #lvl tm.misc matches 1..16 run scoreboard players operation #cost tm.misc *= #m tm.misc",
        "execute if score #lvl tm.misc matches 1..16 run scoreboard players add #cost tm.misc 5",
        "execute if score #lvl tm.misc matches 17..31 run scoreboard players operation #cost tm.misc = #lvl tm.misc",
        "execute if score #lvl tm.misc matches 17..31 run scoreboard players set #m tm.misc 5",
        "execute if score #lvl tm.misc matches 17..31 run scoreboard players operation #cost tm.misc *= #m tm.misc",
        "execute if score #lvl tm.misc matches 17..31 run scoreboard players remove #cost tm.misc 43",
        "execute if score #lvl tm.misc matches 32.. run scoreboard players operation #cost tm.misc = #lvl tm.misc",
        "execute if score #lvl tm.misc matches 32.. run scoreboard players set #m tm.misc 9",
        "execute if score #lvl tm.misc matches 32.. run scoreboard players operation #cost tm.misc *= #m tm.misc",
        "execute if score #lvl tm.misc matches 32.. run scoreboard players remove #cost tm.misc 167",
        "# Fast path: deposit 1 full level if it fits inside remaining cap",
        "execute if score #lvl tm.misc matches 1.. if score #cost tm.misc <= #rem tm.misc run experience add @s -1 levels",
        "execute if score #lvl tm.misc matches 1.. if score #cost tm.misc <= #rem tm.misc run scoreboard players operation @s tm.xptome_xp += #cost tm.misc",
        "execute if score #lvl tm.misc matches 1.. if score #cost tm.misc <= #rem tm.misc run playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.65 1.35",
        'execute if score #lvl tm.misc matches 1.. if score #cost tm.misc <= #rem tm.misc run title @s actionbar [{"text":"✦ XP Tome: ","color":"#4ADE80","bold":true},{"score":{"name":"@s","objective":"tm.xptome_xp"},"color":"green"},{"text":"/1395 XP (Cất 1 cấp)","color":"gray"}]',
        "execute if score #lvl tm.misc matches 1.. if score #cost tm.misc <= #rem tm.misc run return 0",
        "# Fallback: deposit partial current-level points safely",
        'execute unless score #pts tm.misc matches 1.. run title @s actionbar [{"text":"✦ XP Tome: ","color":"#4ADE80","bold":true},{"text":"Không còn điểm XP lẻ để cất!","color":"yellow"}]',
        "execute unless score #pts tm.misc matches 1.. run return 0",
        "scoreboard players operation #take tm.misc = #pts tm.misc",
        "execute if score #take tm.misc > #rem tm.misc run scoreboard players operation #take tm.misc = #rem tm.misc",
        "scoreboard players set #neg tm.misc -1",
        "scoreboard players operation #neg tm.misc *= #take tm.misc",
        f"execute store result storage {NS}:mod_wave1 xp.amt int 1 run scoreboard players get #neg tm.misc",
        f"function {NS}:mod_wave1/xp_tome_add_macro with storage {NS}:mod_wave1 xp",
        "scoreboard players operation @s tm.xptome_xp += #take tm.misc",
        "playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.6 1.5",
        'title @s actionbar [{"text":"✦ XP Tome: ","color":"#4ADE80","bold":true},{"score":{"name":"@s","objective":"tm.xptome_xp"},"color":"green"},{"text":"/1395 XP","color":"gray"}]',
    ])
    write_fn("mod_wave1/xp_tome_withdraw.mcfunction", [
        'execute unless score @s tm.xptome_xp matches 1.. run title @s actionbar [{"text":"✦ XP Tome: ","color":"#4ADE80","bold":true},{"text":"Đang trống (0/1395 XP)!","color":"yellow"}]',
        "execute unless score @s tm.xptome_xp matches 1.. run return 0",
        "scoreboard players operation #give tm.misc = @s tm.xptome_xp",
        "execute if score #give tm.misc matches 101.. run scoreboard players set #give tm.misc 100",
        "scoreboard players operation @s tm.xptome_xp -= #give tm.misc",
        f"execute store result storage {NS}:mod_wave1 xp.amt int 1 run scoreboard players get #give tm.misc",
        f"function {NS}:mod_wave1/xp_tome_add_macro with storage {NS}:mod_wave1 xp",
        "playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 0.75 1.15",
        'title @s actionbar [{"text":"✦ XP Tome: ","color":"#4ADE80","bold":true},{"score":{"name":"@s","objective":"tm.xptome_xp"},"color":"green"},{"text":"/1395 XP (Rút +","color":"gray"},{"score":{"name":"#give","objective":"tm.misc"},"color":"aqua"},{"text":" XP)","color":"gray"}]',
    ])

    # 5. UniversalBoneMeal (zero-tick item_used_on_block for sugar_cane, cactus, nether_wart, vine)
    write_json(DP / "advancement" / "event" / "wave1_bone_meal.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "bm": {
                "trigger": "minecraft:item_used_on_block",
                "conditions": {
                    "location": {
                        "type": "minecraft:all_of",
                        "terms": [
                            {
                                "type": "minecraft:match_tool",
                                "predicate": {"items": "minecraft:bone_meal"},
                            },
                            {
                                "type": "minecraft:location_check",
                                "predicate": {
                                    "block": {
                                        "blocks": [
                                            "minecraft:sugar_cane",
                                            "minecraft:cactus",
                                            "minecraft:nether_wart",
                                            "minecraft:vine",
                                        ]
                                    }
                                },
                            },
                        ],
                    }
                },
            }
        },
        "rewards": {"function": f"{NS}:mod_wave1/on_bone_meal"},
    })
    write_fn("mod_wave1/bm_ray.mcfunction", [
        "execute if score #bm_done tm.misc matches 1 run return 0",
        "execute if block ~ ~ ~ minecraft:nether_wart[age=2] run setblock ~ ~ ~ minecraft:nether_wart[age=3] replace",
        "execute if block ~ ~ ~ minecraft:nether_wart[age=2] run scoreboard players set #bm_done tm.misc 1",
        "execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:nether_wart[age=1] run setblock ~ ~ ~ minecraft:nether_wart[age=2] replace",
        "execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:nether_wart[age=1] run scoreboard players set #bm_done tm.misc 1",
        "execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:nether_wart[age=0] run setblock ~ ~ ~ minecraft:nether_wart[age=1] replace",
        "execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:nether_wart[age=0] run scoreboard players set #bm_done tm.misc 1",
        "execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:sugar_cane if block ~ ~1 ~ minecraft:air unless block ~ ~-2 ~ minecraft:sugar_cane store success score #bm_done tm.misc run setblock ~ ~1 ~ minecraft:sugar_cane",
        "execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:cactus if block ~ ~1 ~ minecraft:air unless block ~ ~-2 ~ minecraft:cactus if block ~1 ~1 ~ minecraft:air if block ~-1 ~1 ~ minecraft:air if block ~ ~1 ~1 minecraft:air if block ~ ~1 ~-1 minecraft:air store success score #bm_done tm.misc run setblock ~ ~1 ~ minecraft:cactus",
        "execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:vine if block ~ ~-1 ~ minecraft:air store success score #bm_done tm.misc run setblock ~ ~-1 ~ minecraft:vine",
        "execute if score #bm_done tm.misc matches 1 run particle minecraft:happy_villager ~ ~0.4 ~ 0.3 0.3 0.3 0.02 10",
        "scoreboard players remove #bm_steps tm.misc 1",
        f"execute if score #bm_done tm.misc matches 0 if score #bm_steps tm.misc matches 1.. positioned ^ ^ ^0.5 run function {NS}:mod_wave1/bm_ray",
    ])
    write_fn("mod_wave1/on_bone_meal.mcfunction", [
        f"advancement revoke @s only {NS}:event/wave1_bone_meal",
        "execute store result score #now tm.misc run time query gametime",
        "execute if score #now tm.misc < @s tm.w1_bm_cd run return 0",
        "scoreboard players operation @s tm.w1_bm_cd = #now tm.misc",
        "scoreboard players add @s tm.w1_bm_cd 4",
        "scoreboard players set #bm_done tm.misc 0",
        "scoreboard players set #bm_steps tm.misc 12",
        f"execute anchored eyes positioned ^ ^ ^0.5 run function {NS}:mod_wave1/bm_ray",
        "execute if score #bm_done tm.misc matches 1 if entity @s[gamemode=survival] run clear @s minecraft:bone_meal 1",
    ])

    # 6. Clumps (1s XP orb cluster merger, capped at 32000 short max)
    write_fn("mod_wave1/clump_set_macro.mcfunction", [
        "$data modify entity @s Value set value $(val)s",
    ])
    write_fn("mod_wave1/clump_absorb.mcfunction", [
        "execute store result score #o_val tm.misc run data get entity @s Value 1",
        "scoreboard players operation #cl_sum tm.misc += #o_val tm.misc",
        "kill @s",
    ])
    write_fn("mod_wave1/clump_anchor.mcfunction", [
        "execute unless entity @e[type=minecraft:experience_orb,distance=0.01..2.5] run return 0",
        "execute store result score #cl_sum tm.misc run data get entity @s Value 1",
        f"execute as @e[type=minecraft:experience_orb,distance=0.01..2.5] run function {NS}:mod_wave1/clump_absorb",
        "execute if score #cl_sum tm.misc matches 32001.. run scoreboard players set #cl_sum tm.misc 32000",
        f"execute store result storage {NS}:mod_wave1 cl.val int 1 run scoreboard players get #cl_sum tm.misc",
        f"function {NS}:mod_wave1/clump_set_macro with storage {NS}:mod_wave1 cl",
        "tag @s add tm.clumped",
    ])
    write_fn("mod_wave1/tick_1s.mcfunction", [
        "execute unless score #qol_clumps tm.cfg matches 1 run return 0",
        f"execute as @a at @s if entity @e[type=minecraft:experience_orb,distance=..16] as @n[type=minecraft:experience_orb,distance=..16,tag=!tm.clumped] at @s run function {NS}:mod_wave1/clump_anchor",
    ])

    # 7. MoreDragonEggs (2nd+ dragon kill grants extra egg without touching Stellarity loot)
    write_json(DP / "advancement" / "event" / "wave1_dragon_egg.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "kill": {
                "trigger": "minecraft:player_killed_entity",
                "conditions": {
                    "entity": {
                        "type": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {"entity_type": "minecraft:ender_dragon"},
                    }
                },
            }
        },
        "rewards": {"function": f"{NS}:mod_wave1/on_dragon_kill"},
    })
    write_fn("mod_wave1/on_dragon_kill.mcfunction", [
        f"advancement revoke @s only {NS}:event/wave1_dragon_egg",
        "scoreboard players add #dragon_kills tm.misc 1",
        "execute if score #dragon_kills tm.misc matches 2.. run give @s minecraft:dragon_egg 1",
        'execute if score #dragon_kills tm.misc matches 2.. run tellraw @s [{"text":"✦ [More Dragon Eggs] ","color":"light_purple","bold":true},{"text":"Bạn nhận thêm 1 Trứng Rồng từ lần hạ gục Ender Dragon!","color":"aqua"}]',
    ])


def main() -> int:
    build_rp_assets()
    build_loot_and_recipes()
    build_functions_and_advancements()
    print("[MOD-WAVE1] Built 8 custom 16x16 RP icons, 8 loot tables, 9 recipes, Archer's Paradox, BetterTridents, More Totems, XP Tome & 4 QoL modules.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
