#!/usr/bin/env python3
"""
Migration Wave 2A Builder — WHQ Equipment Balance V2 (MC 26.3 Datapack-First).

Owns:
  - World-Space Altar Forging for all 23 WHQ items + 3 Template Duplications
  - Armor Set Bonuses (2/4 & 4/4) for Warden / Hell / Quartz with anti-swap sync
    (Java retains ONLY the registered 8-line EntityRegainHealthEvent -10% Soul Decay heal hook!)
  - All 11 Weapons & Tools V2 mechanics:
      * Warden: Echo Greatsword, Sonic Hammer, Sculk Pickaxe (Echo Resonance 10 blocks -> 1 Echo Shard / 30s)
      * Hell: Witherblade, Soul Reaper, Infernal Axe, Hell Pickaxe (Infernal Auto-Smelt vanilla Furnace)
      * Quartz: Prismatic Sword, Crystal Rapier (standalone), Quartz Bow (_technical/quartz_crystal_mark),
                Prism Pickaxe (15% Amethyst Shard / 10s, no Silk Touch, no Fortune mult)
  - Amethyst Geode 1.5% Prismatic Smithing Template discovery (30s CD)
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"
NS = "trip_monogatari"


def write_json(path: Path, data: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_fn(rel_path: str, lines: list[str]) -> None:
    p = DP / "function" / rel_path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


# (branch, base_minecraft_id, output_whq_item_id, vi_name, color)
WHQ_RECIPES = [
    # WARDEN (7)
    ("warden", "minecraft:netherite_helmet", "warden_helmet", "Mũ Cộng Hưởng Warden", "#22D3EE"),
    ("warden", "minecraft:netherite_chestplate", "warden_chestplate", "Áo Giáp Cộng Hưởng Warden", "#22D3EE"),
    ("warden", "minecraft:netherite_leggings", "warden_leggings", "Quần Cộng Hưởng Warden", "#22D3EE"),
    ("warden", "minecraft:netherite_boots", "warden_boots", "Giày Cộng Hưởng Warden", "#22D3EE"),
    ("warden", "minecraft:netherite_sword", "echo_greatsword", "Đại Kiếm Cộng Hưởng Echo", "#22D3EE"),
    ("warden", "minecraft:netherite_axe", "sonic_hammer", "Chiến Búa Sóng Âm Sonic", "#22D3EE"),
    ("warden", "minecraft:netherite_pickaxe", "sculk_pickaxe", "Cuốc Cộng Hưởng Sculk", "#22D3EE"),
    # HELL (8)
    ("hell", "minecraft:netherite_helmet", "hell_helmet", "Mũ Linh Hồn Địa Ngục", "#F97316"),
    ("hell", "minecraft:netherite_chestplate", "hell_chestplate", "Áo Giáp Linh Hồn Địa Ngục", "#F97316"),
    ("hell", "minecraft:netherite_leggings", "hell_leggings", "Quần Linh Hồn Địa Ngục", "#F97316"),
    ("hell", "minecraft:netherite_boots", "hell_boots", "Giày Linh Hồn Địa Ngục", "#F97316"),
    ("hell", "minecraft:netherite_sword", "witherblade", "Hắc Kiếm Witherblade", "#F97316"),
    ("hell", "minecraft:netherite_hoe", "soul_reaper", "Lưỡi Hái Thu Hồn Soul Reaper", "#F97316"),
    ("hell", "minecraft:netherite_axe", "infernal_axe", "Chiến Phủ Địa Ngục Infernal", "#F97316"),
    ("hell", "minecraft:netherite_pickaxe", "hell_pickaxe", "Cuốc Hỏa Ngục Hellforged", "#F97316"),
    # QUARTZ (8)
    ("quartz", "minecraft:netherite_helmet", "quartz_helmet", "Mũ Lăng Kính Quartz", "#E879F9"),
    ("quartz", "minecraft:netherite_chestplate", "quartz_chestplate", "Áo Giáp Lăng Kính Quartz", "#E879F9"),
    ("quartz", "minecraft:netherite_leggings", "quartz_leggings", "Quần Lăng Kính Quartz", "#E879F9"),
    ("quartz", "minecraft:netherite_boots", "quartz_boots", "Giày Lăng Kính Quartz", "#E879F9"),
    ("quartz", "minecraft:netherite_sword", "prismatic_sword", "Kiếm Lăng Kính Prismatic", "#E879F9"),
    ("quartz", "minecraft:diamond_sword", "crystal_rapier", "Liễu Kiếm Tinh Thể Crystal", "#E879F9"),
    ("quartz", "minecraft:bow", "quartz_bow", "Cung Lăng Kính Quartz", "#E879F9"),
    ("quartz", "minecraft:netherite_pickaxe", "prism_pickaxe", "Cuốc Tinh Thể Prism", "#E879F9"),
]

TEMPLATE_DUPS = [
    ("warden", "echo_smithing_template", "minecraft:sculk_catalyst", "Echo Smithing Template", "#22D3EE"),
    ("hell", "wither_smithing_template", "minecraft:wither_skeleton_skull", "Wither Smithing Template", "#F97316"),
    ("quartz", "prismatic_smithing_template", "minecraft:amethyst_block", "Prismatic Smithing Template", "#E879F9"),
]

AUTO_SMELT_MAP = [
    ("raw_iron", "iron_ingot"),
    ("raw_gold", "gold_ingot"),
    ("raw_copper", "copper_ingot"),
    ("ancient_debris", "netherite_scrap"),
    ("cobblestone", "stone"),
    ("cobbled_deepslate", "deepslate"),
    ("netherrack", "nether_brick"),
    ("basalt", "smooth_basalt"),
    ("sandstone", "smooth_sandstone"),
    ("red_sandstone", "smooth_red_sandstone"),
    ("quartz_block", "smooth_quartz"),
    ("stone_bricks", "cracked_stone_bricks"),
    ("deepslate_bricks", "cracked_deepslate_bricks"),
    ("deepslate_tiles", "cracked_deepslate_tiles"),
    ("nether_bricks", "cracked_nether_bricks"),
    ("polished_blackstone_bricks", "cracked_polished_blackstone_bricks"),
    ("wet_sponge", "sponge"),
]


def build_whq_altar() -> None:
    """World-Space Altar Forging for all 23 WHQ items + 3 Template Duplications (protects Stellarity & locks branches)."""
    write_fn(
        "whq/altar/mark_vanilla_base.mcfunction",
        [
            "# Tag dropped item as tm.whq_plain ONLY if it has NO custom_data and NO custom item_model (blocks Stellarity & cross-branch!)",
            "execute unless data entity @s Item.components.\"minecraft:custom_data\" unless data entity @s Item.components.\"minecraft:item_model\" run tag @s add tm.whq_plain",
        ],
    )

    write_fn(
        "whq/altar/post_spawn_merge.mcfunction",
        [
            f"execute if score #has_ench tm.misc matches 1 run data modify entity @s Item.components.\"minecraft:enchantments\" set from storage {NS}:altar saved_enchants",
            f"execute if score #has_name tm.misc matches 1 run data modify entity @s Item.components.\"minecraft:custom_name\" set from storage {NS}:altar saved_name",
            f"execute if score #has_dmg tm.misc matches 1 run data modify entity @s Item.components.\"minecraft:damage\" set from storage {NS}:altar saved_dmg",
        ],
    )

    check_lines = [
        "# WHQ World-Space Altar Forging (3 Branches x 23 Equipment + 3 Template Duplications)",
        "# Tag eligible plain-vanilla base items on altar (strictly excludes Stellarity & custom items)",
        f"execute as @e[type=item,distance=..1.6] run function {NS}:whq/altar/mark_vanilla_base",
    ]

    for branch, tpl_id, catalyst, vi_name, color in TEMPLATE_DUPS:
        check_lines.append(
            f'execute if score #altar_crafted tm.misc matches 0 '
            f'if entity @e[type=item,distance=..1.6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:whq_template":"{branch}"}}}}}}}}] '
            f'if entity @e[type=item,distance=..1.6,nbt={{Item:{{id:"{catalyst}"}}}}] '
            f'if entity @e[type=item,distance=..1.6,nbt={{Item:{{id:"minecraft:diamond"}}}}] '
            f'run function {NS}:whq/altar/dup_{branch}'
        )
        write_fn(
            f"whq/altar/dup_{branch}.mcfunction",
            [
                "# Verify at least 7 diamonds on altar before consuming (per-entity sum)",
                "scoreboard players set #dia_cnt tm.misc 0",
                f'execute as @e[type=item,distance=..1.6,nbt={{Item:{{id:"minecraft:diamond"}}}}] run function {NS}:whq/altar/add_dia_count',
                "execute unless score #dia_cnt tm.misc matches 7.. run return 0",
                "scoreboard players set #altar_crafted tm.misc 1",
                f'execute as @n[type=item,distance=..1.6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:whq_template":"{branch}"}}}}}}}}] run function {NS}:altar/consume_one',
                f'execute as @n[type=item,distance=..1.6,nbt={{Item:{{id:"{catalyst}"}}}}] run function {NS}:altar/consume_one',
                "scoreboard players set #need_dia tm.misc 7",
                f"function {NS}:whq/altar/consume_diamonds_step",
                f"loot spawn ~ ~0.35 ~ loot {NS}:item/whq/{tpl_id}",
                f"loot spawn ~ ~0.35 ~ loot {NS}:item/whq/{tpl_id}",
                "particle minecraft:end_rod ~ ~0.55 ~ 0.45 0.45 0.45 0.08 24 force",
                "playsound minecraft:block.smithing_table.use player @a[distance=..20] ~ ~ ~ 1.1 1.15",
                f'tellraw @a[distance=..16] [{{"text":"✦ [BÀN TẾ WHQ] ","color":"gold","bold":true}},{{"text":"Đã nhân bản thành công 2× ","color":"gray"}},{{"text":"{vi_name}","color":"{color}","bold":true}},{{"text":"!","color":"green"}}]',
            ],
        )

    write_fn(
        "whq/altar/add_dia_count.mcfunction",
        [
            "execute store result score #tmp_c tm.misc run data get entity @s Item.count 1",
            "scoreboard players operation #dia_cnt tm.misc += #tmp_c tm.misc",
        ],
    )

    write_fn(
        "whq/altar/consume_diamonds_step.mcfunction",
        [
            "execute unless score #need_dia tm.misc matches 1.. run return 0",
            'execute as @n[type=item,distance=..1.6,nbt={Item:{id:"minecraft:diamond"}}] run function trip_monogatari:altar/consume_one',
            "scoreboard players remove #need_dia tm.misc 1",
            'execute if score #need_dia tm.misc matches 1.. if entity @e[type=item,distance=..1.6,nbt={Item:{id:"minecraft:diamond"}}] run function trip_monogatari:whq/altar/consume_diamonds_step',
        ],
    )

    for branch, base_id, out_id, vi_name, color in WHQ_RECIPES:
        check_lines.append(
            f'execute if score #altar_crafted tm.misc matches 0 '
            f'if entity @e[type=item,distance=..1.6,tag=tm.whq_plain,nbt={{Item:{{id:"{base_id}"}}}}] '
            f'if entity @e[type=item,distance=..1.6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:whq_template":"{branch}"}}}}}}}}] '
            f'if entity @e[type=item,distance=..1.6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:whq_core":"{branch}"}}}}}}}}] '
            f'run function {NS}:whq/altar/craft_{out_id}'
        )
        craft_lines = [
            "scoreboard players set #altar_crafted tm.misc 1",
            f"data remove storage {NS}:altar saved_enchants",
            f"data remove storage {NS}:altar saved_name",
            f"data remove storage {NS}:altar saved_dmg",
            f'execute store success score #has_ench tm.misc run data modify storage {NS}:altar saved_enchants set from entity @n[type=item,distance=..1.6,tag=tm.whq_plain,nbt={{Item:{{id:"{base_id}"}}}}] Item.components."minecraft:enchantments"',
            f'execute store success score #has_name tm.misc run data modify storage {NS}:altar saved_name set from entity @n[type=item,distance=..1.6,tag=tm.whq_plain,nbt={{Item:{{id:"{base_id}"}}}}] Item.components."minecraft:custom_name"',
            f'execute store success score #has_dmg tm.misc run data modify storage {NS}:altar saved_dmg set from entity @n[type=item,distance=..1.6,tag=tm.whq_plain,nbt={{Item:{{id:"{base_id}"}}}}] Item.components."minecraft:damage"',
            "tag @e[type=item,distance=..2.2] add tm.altar_old",
            f'execute as @n[type=item,distance=..1.6,tag=tm.whq_plain,nbt={{Item:{{id:"{base_id}"}}}}] run function {NS}:altar/consume_one',
            f'execute as @n[type=item,distance=..1.6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:whq_template":"{branch}"}}}}}}}}] run function {NS}:altar/consume_one',
            f'execute as @n[type=item,distance=..1.6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:whq_core":"{branch}"}}}}}}}}] run function {NS}:altar/consume_one',
            f"loot spawn ~ ~0.35 ~ loot {NS}:item/whq/{out_id}",
            f"execute as @n[type=item,distance=..1.5,tag=!tm.altar_old] run function {NS}:whq/altar/post_spawn_merge",
        ]
        if out_id == "quartz_bow":
            craft_lines.append(
                f'execute as @n[type=item,distance=..1.5,tag=!tm.altar_old] run data modify entity @s Item.components."minecraft:enchantments"."{NS}:_technical/quartz_crystal_mark" set value 1'
            )
        craft_lines.extend([
            "tag @e[type=item,distance=..2.5,tag=tm.altar_old] remove tm.altar_old",
            "particle minecraft:totem_of_undying ~ ~0.6 ~ 0.55 0.55 0.55 0.14 40 force",
            "particle minecraft:end_rod ~ ~0.5 ~ 0.45 0.45 0.45 0.1 20 force",
            "playsound minecraft:block.smithing_table.use player @a[distance=..24] ~ ~ ~ 1.3 0.9",
            "playsound minecraft:ui.toast.challenge_complete player @a[distance=..24] ~ ~ ~ 0.85 1.15",
            f'tellraw @a[distance=..18] [{{"text":"✦ [BÀN TẾ WHQ] ","color":"gold","bold":true}},{{"text":"Đã nâng cấp thành công ","color":"gray"}},{{"text":"{vi_name}","color":"{color}","bold":true}},{{"text":" (giữ 100% Phù Phép & khóa nhánh)!","color":"green"}}]',
        ])
        write_fn(f"whq/altar/craft_{out_id}.mcfunction", craft_lines)

    check_lines.append("tag @e[type=item,distance=..2.0,tag=tm.whq_plain] remove tm.whq_plain")
    write_fn("whq/altar/check_items.mcfunction", check_lines)


def build_whq_predicates_and_enchants() -> None:
    """MC 26.3 predicates, item modifier, and Quartz Bow technical enchantment."""
    write_json(
        DP / "tags" / "entity_type" / "hostile_mobs.json",
        {
            "values": [
                "minecraft:zombie", "minecraft:husk", "minecraft:drowned", "minecraft:zombie_villager",
                "minecraft:skeleton", "minecraft:stray", "minecraft:bogged", "minecraft:wither_skeleton",
                "minecraft:creeper", "minecraft:spider", "minecraft:cave_spider", "minecraft:enderman",
                "minecraft:witch", "minecraft:pillager", "minecraft:vindicator", "minecraft:evoker",
                "minecraft:ravager", "minecraft:blaze", "minecraft:ghast", "minecraft:magma_cube",
                "minecraft:slime", "minecraft:piglin_brute", "minecraft:hoglin", "minecraft:zoglin",
                "minecraft:phantom", "minecraft:guardian", "minecraft:elder_guardian", "minecraft:shulker",
                "minecraft:silverfish", "minecraft:endermite", "minecraft:vex", "minecraft:warden",
                "minecraft:breeze", "minecraft:iron_golem",
            ]
        },
    )

    # Full 4/4 predicates
    for branch in ("warden", "hell", "quartz"):
        write_json(
            DP / "predicate" / "whq" / f"full_{branch}.json",
            {
                "type": "minecraft:entity_properties",
                "entity": "this",
                "predicate": {
                    "equipment": {
                        slot: {"predicates": {"minecraft:custom_data": {f"{NS}:whq_set": branch}}}
                        for slot in ("head", "chest", "legs", "feet")
                    }
                },
            },
        )
        # Single-slot armor predicates for exact 2/4 and 4/4 counting
        for slot in ("head", "chest", "legs", "feet"):
            write_json(
                DP / "predicate" / "whq" / f"{branch}_{slot}.json",
                {
                    "type": "minecraft:entity_properties",
                    "entity": "this",
                    "predicate": {
                        "equipment": {
                            slot: {"predicates": {"minecraft:custom_data": {f"{NS}:whq_set": branch}}}
                        }
                    },
                },
            )

    # Keep boots_hell / boots_quartz aliases for compatibility
    for branch in ("hell", "quartz"):
        write_json(
            DP / "predicate" / "whq" / f"boots_{branch}.json",
            {
                "type": "minecraft:entity_properties",
                "entity": "this",
                "predicate": {
                    "equipment": {
                        "feet": {"predicates": {"minecraft:custom_data": {f"{NS}:whq_set": branch}}}
                    }
                },
            },
        )

    # Silk Touch check (mainhand)
    write_json(
        DP / "predicate" / "whq" / "holding_silk_touch.json",
        {
            "type": "minecraft:entity_properties",
            "entity": "this",
            "predicate": {
                "equipment": {
                    "mainhand": {
                        "predicates": {
                            "minecraft:enchantments": [
                                {"enchantments": "minecraft:silk_touch"}
                            ]
                        }
                    }
                }
            },
        },
    )

    # Holding Quartz Bow (mainhand OR offhand)
    write_json(
        DP / "predicate" / "whq" / "holding_quartz_bow.json",
        {
            "type": "minecraft:any_of",
            "terms": [
                {
                    "type": "minecraft:entity_properties",
                    "entity": "this",
                    "predicate": {
                        "equipment": {
                            "mainhand": {"predicates": {"minecraft:custom_data": {f"{NS}:whq_weapon": "quartz_bow"}}}
                        }
                    },
                },
                {
                    "type": "minecraft:entity_properties",
                    "entity": "this",
                    "predicate": {
                        "equipment": {
                            "offhand": {"predicates": {"minecraft:custom_data": {f"{NS}:whq_weapon": "quartz_bow"}}}
                        }
                    },
                },
            ],
        },
    )

    # Legacy migration predicate: holding quartz_bow in mainhand WITHOUT _technical/quartz_crystal_mark
    write_json(
        DP / "predicate" / "whq" / "quartz_bow_needs_mark.json",
        {
            "type": "minecraft:all_of",
            "terms": [
                {
                    "type": "minecraft:entity_properties",
                    "entity": "this",
                    "predicate": {
                        "equipment": {
                            "mainhand": {"predicates": {"minecraft:custom_data": {f"{NS}:whq_weapon": "quartz_bow"}}}
                        }
                    },
                },
                {
                    "type": "minecraft:inverted",
                    "term": {
                        "type": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {
                            "equipment": {
                                "mainhand": {
                                    "predicates": {
                                        "minecraft:enchantments": [
                                            {"enchantments": f"{NS}:_technical/quartz_crystal_mark"}
                                        ]
                                    }
                                }
                            }
                        },
                    },
                },
            ],
        },
    )

    write_json(
        DP / "item_modifier" / "whq" / "ensure_quartz_bow_mark.json",
        {
            "type": "minecraft:set_enchantments",
            "enchantments": {f"{NS}:_technical/quartz_crystal_mark": 1},
            "add": True,
        },
    )

    # Vanilla boss entity type predicate (paired with @s[tag=trip_boss] in mcfunctions)
    write_json(
        DP / "predicate" / "whq" / "is_vanilla_boss.json",
        {
            "type": "minecraft:any_of",
            "terms": [
                {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"entity_type": "minecraft:ender_dragon"}},
                {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"entity_type": "minecraft:wither"}},
                {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"entity_type": "minecraft:warden"}},
            ],
        },
    )

    # Technical enchantment for Quartz Bow Crystal Mark (mirrors _technical/freya_starfall.json)
    write_json(
        DP / "enchantment" / "_technical" / "quartz_crystal_mark.json",
        {
            "description": {"text": "Dấu Ấn Tinh Thể", "color": "#E879F9"},
            "supported_items": ["minecraft:bow"],
            "weight": 1,
            "max_level": 1,
            "min_cost": {"base": 0, "per_level_above_first": 0},
            "max_cost": {"base": 0, "per_level_above_first": 0},
            "anvil_cost": 4,
            "slots": ["mainhand", "offhand"],
            "effects": {
                "minecraft:post_attack": [
                    {
                        "enchanted": "attacker",
                        "affected": "victim",
                        "effect": {
                            "type": "minecraft:run_function",
                            "function": f"{NS}:whq/combat/quartz_bow_mark_victim",
                        },
                        "requirements": {
                            "type": "minecraft:damage_source_properties",
                            "predicate": {
                                "tags": [
                                    {"id": "#minecraft:is_projectile", "expected": True},
                                    {"id": "#minecraft:bypasses_invulnerability", "expected": False},
                                ]
                            },
                        },
                    }
                ]
            },
        },
    )


def build_whq_combat_and_sets() -> None:
    """WHQ Balance V2: 2/4 & 4/4 sets, anti-swap sync, 11 weapons/tools, and Geode discovery."""
    # Helper: compute #is_boss tm.misc (0 or 1) for current @s target
    write_fn(
        "whq/combat/check_is_boss.mcfunction",
        [
            "scoreboard players set #is_boss tm.misc 0",
            "execute if entity @s[tag=trip_boss] run scoreboard players set #is_boss tm.misc 1",
            f"execute if predicate {NS}:whq/is_vanilla_boss run scoreboard players set #is_boss tm.misc 1",
        ],
    )

    # Set counter & immediate anti-swap sync
    sync_lines = [
        "# Count worn WHQ armor pieces per branch (prevents cross-branch stacking & swap exploits)",
        "scoreboard players set @s tm.whq_w 0",
        "scoreboard players set @s tm.whq_h 0",
        "scoreboard players set @s tm.whq_q 0",
    ]
    for branch, obj in (("warden", "tm.whq_w"), ("hell", "tm.whq_h"), ("quartz", "tm.whq_q")):
        for slot in ("head", "chest", "legs", "feet"):
            sync_lines.append(f"execute if predicate {NS}:whq/{branch}_{slot} run scoreboard players add @s {obj} 1")
    sync_lines.extend([
        "# Hell 2/4 Infernal Resistance: -15% Burning duration via native attribute",
        f"execute if score @s tm.whq_h matches 2.. unless entity @s[tag=tm.whq.hell2_burn] run attribute @s minecraft:burning_time modifier add {NS}:whq_hell2_burn -0.15 add_multiplied_base",
        "execute if score @s tm.whq_h matches 2.. unless entity @s[tag=tm.whq.hell2_burn] run tag @s add tm.whq.hell2_burn",
        f"execute if score @s tm.whq_h matches ..1 if entity @s[tag=tm.whq.hell2_burn] run attribute @s minecraft:burning_time modifier remove {NS}:whq_hell2_burn",
        "execute if score @s tm.whq_h matches ..1 if entity @s[tag=tm.whq.hell2_burn] run tag @s remove tm.whq.hell2_burn",
        "# Quartz anti-swap Crystal Charge clamp (0 if <2/4, max 2 if 2..3/4, max 3 if 4/4)",
        "execute if score @s tm.whq_q matches ..1 run scoreboard players set @s tm.cc_stacks 0",
        "execute if score @s tm.whq_q matches 2..3 if score @s tm.cc_stacks matches 3.. run scoreboard players set @s tm.cc_stacks 2",
    ])
    write_fn("whq/combat/sync_sets.mcfunction", sync_lines)

    # Death, expiry & ownership hygiene
    write_fn(
        "whq/combat/check_resets.mcfunction",
        [
            "# Reset timed combat stacks on death (cooldowns persist across death/relog/dimension!)",
            "execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.cc_stacks 0",
            "execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.echo_stk 0",
            "execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.sfrags 0",
            "execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.pswd_stk 0",
            "execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.rap_stk 0",
            "execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.whq_wither_seen 0",
            "execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.whq_deaths 0",
            "# Timed stack expiries",
            "execute if score @s tm.cc_stacks matches 1.. if score #now tm.misc >= @s tm.cc_exp run scoreboard players set @s tm.cc_stacks 0",
            "execute if score @s tm.echo_stk matches 1.. if score #now tm.misc >= @s tm.echo_exp run scoreboard players set @s tm.echo_stk 0",
            "execute if score @s tm.sfrags matches 1.. if score #now tm.misc >= @s tm.sfrags_exp run scoreboard players set @s tm.sfrags 0",
            "execute if score @s tm.pswd_stk matches 1.. if score #now tm.misc >= @s tm.pswd_exp run scoreboard players set @s tm.pswd_stk 0",
            "execute if score @s tm.rap_stk matches 1.. if score #now tm.misc >= @s tm.rap_exp run scoreboard players set @s tm.rap_stk 0",
            "# Clear weapon stacks if player no longer carries that weapon (anti-transfer/anti-dupe)",
            f'execute if score @s tm.sfrags matches 1.. unless items entity @s container.* *[minecraft:custom_data~{{"{NS}:whq_weapon":"soul_reaper"}}] run scoreboard players set @s tm.sfrags 0',
            f'execute if score @s tm.pswd_stk matches 1.. unless items entity @s container.* *[minecraft:custom_data~{{"{NS}:whq_weapon":"prismatic_sword"}}] run scoreboard players set @s tm.pswd_stk 0',
            f'execute if score @s tm.rap_stk matches 1.. unless items entity @s container.* *[minecraft:custom_data~{{"{NS}:whq_weapon":"crystal_rapier"}}] run scoreboard players set @s tm.rap_stk 0',
        ],
    )

    # Hell 2/4 Wither -10% duration reduction
    write_fn(
        "whq/combat/apply_wither_macro.mcfunction",
        [
            "effect clear @s minecraft:wither",
            "$effect give @s minecraft:wither $(secs) $(amp) false",
        ],
    )
    write_fn(
        "whq/combat/hell_wither_reduce.mcfunction",
        [
            'execute unless data entity @s active_effects[{id:"minecraft:wither"}] run scoreboard players set @s tm.whq_wither_seen 0',
            'execute unless data entity @s active_effects[{id:"minecraft:wither"}] run return 0',
            'execute store result score #w_dur tm.misc run data get entity @s active_effects[{id:"minecraft:wither"}].duration 1',
            "execute unless score #w_dur tm.misc matches 40.. run return 0",
            "execute unless score #w_dur tm.misc > @s tm.whq_wither_seen run return 0",
            'execute store result score #w_amp tm.misc run data get entity @s active_effects[{id:"minecraft:wither"}].amplifier 1',
            "scoreboard players set #c90 tm.misc 90",
            "scoreboard players set #c100 tm.misc 100",
            "scoreboard players set #c20 tm.misc 20",
            "scoreboard players operation #new_t tm.misc = #w_dur tm.misc",
            "scoreboard players operation #new_t tm.misc *= #c90 tm.misc",
            "scoreboard players operation #new_t tm.misc /= #c100 tm.misc",
            "scoreboard players operation #new_s tm.misc = #new_t tm.misc",
            "scoreboard players operation #new_s tm.misc /= #c20 tm.misc",
            "execute if score #new_s tm.misc matches ..0 run scoreboard players set #new_s tm.misc 1",
            "scoreboard players operation @s tm.whq_wither_seen = #new_s tm.misc",
            "scoreboard players operation @s tm.whq_wither_seen *= #c20 tm.misc",
            f"execute store result storage {NS}:whq wither.secs int 1 run scoreboard players get #new_s tm.misc",
            f"execute store result storage {NS}:whq wither.amp int 1 run scoreboard players get #w_amp tm.misc",
            f"function {NS}:whq/combat/apply_wither_macro with storage {NS}:whq wither",
        ],
    )

    # 1s per-player WHQ tick
    write_fn(
        "whq/combat/tick_1s.mcfunction",
        [
            "execute store result score #now tm.misc run time query gametime",
            f"function {NS}:whq/combat/sync_sets",
            f"function {NS}:whq/combat/check_resets",
            "# Seamless upgrade for legacy pre-V2 Quartz Bows missing technical mark enchantment",
            f"execute if predicate {NS}:whq/quartz_bow_needs_mark run item modify entity @s weapon.mainhand {NS}:whq/ensure_quartz_bow_mark",
            "# Hell 2/4 Wither -10% duration",
            f"execute if score @s tm.whq_h matches 2.. run function {NS}:whq/combat/hell_wither_reduce",
            "# Hell Boots in Nether -> Speed I",
            f"execute if predicate {NS}:whq/boots_hell if predicate {NS}:dim/is_nether run effect give @s minecraft:speed 2 0 true",
            "# Quartz Boots out of combat >= 4s (80t) -> Speed I",
            "scoreboard players operation #dt tm.misc = #now tm.misc",
            "scoreboard players operation #dt tm.misc -= @s tm.last_hurt",
            f"execute if predicate {NS}:whq/boots_quartz if score #dt tm.misc matches 80.. run effect give @s minecraft:speed 2 0 true",
            "# Warden 2/4 Echo Awareness (9b hostile scan, 12s shared CD; never players/PvP)",
            f"execute if score @s tm.whq_w matches 2..3 if score #now tm.misc >= @s tm.rs_cd run function {NS}:whq/combat/echo_awareness",
            "# Warden 4/4 Resonant Sense (13.5b hostile scan, 8s shared CD)",
            f"execute if score @s tm.whq_w matches 4 if score #now tm.misc >= @s tm.rs_cd run function {NS}:whq/combat/resonant_sense",
            "# Mining hooks (zero loot table overwrite!)",
            f"execute if score @s tm.m_sculk matches 1.. run function {NS}:whq/combat/on_mine_sculk",
            f"execute if score @s tm.m_sculk_vein matches 1.. run function {NS}:whq/combat/on_mine_sculk",
            f"execute if score @s tm.m_sculk_sensor matches 1.. run function {NS}:whq/combat/on_mine_sculk",
            f"execute if score @s tm.m_sculk_csensor matches 1.. run function {NS}:whq/combat/on_mine_sculk",
            f"execute if score @s tm.m_sculk_cat matches 1.. run function {NS}:whq/combat/on_mine_sculk",
            f"execute if score @s tm.m_sculk_shr matches 1.. run function {NS}:whq/combat/on_mine_sculk",
            f"execute if score @s tm.m_hell_ore matches 1.. run scoreboard players set @s tm.m_hell_ore 0",
            f"function {NS}:whq/combat/on_mine_amethyst_all",
        ],
    )

    # Global 1s Soul Decay DoT tick (fixes multi-player double-tick bug!)
    write_fn(
        "whq/combat/tick_global_1s.mcfunction",
        [
            "# Tick Soul Decay ONCE per second per target globally (prevents N-player multiplier)",
            f"execute as @e[type=!#{NS}:invalid_targets,tag=tm.whq.soul_decay] at @s run function {NS}:whq/combat/tick_soul_decay",
        ],
    )

    write_fn(
        "whq/combat/tick_soul_decay.mcfunction",
        [
            "scoreboard players remove @s tm.sd_ticks 1",
            "particle minecraft:soul ~ ~1.0 ~ 0.3 0.4 0.3 0.02 4",
            f"function {NS}:whq/combat/check_is_boss",
            f"execute if score #is_boss tm.misc matches 0 run damage @s 0.5 {NS}:rpg_magic",
            f"execute if score #is_boss tm.misc matches 1 run damage @s 0.25 {NS}:rpg_magic",
            "execute if score @s tm.sd_ticks matches ..0 run tag @s remove tm.whq.soul_decay",
        ],
    )

    # 4-tick Hell Pickaxe Infernal Auto-Smelt scanner
    write_fn(
        "whq/combat/tick_4t.mcfunction",
        [
            f'execute as @a if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"hell_pickaxe"}}] unless predicate {NS}:whq/holding_silk_touch at @s run function {NS}:whq/combat/hell_autosmelt_scan',
        ],
    )
    write_fn(
        "whq/combat/hell_autosmelt_scan.mcfunction",
        [
            f"execute as @e[type=minecraft:item,distance=..5.5,tag=!tm.whq_smelted] at @s run function {NS}:whq/combat/autosmelt_item",
        ],
    )
    smelt_lines = [
        "# Hell Pickaxe Infernal Auto-Smelt V2: freshly mined drops only, preserves Fortune count, 0 bonus XP, leaves on ground if full",
        "execute if data entity @s Thrower run return 0",
        "execute store result score #item_age tm.misc run data get entity @s Age 1",
        "execute unless score #item_age tm.misc matches ..8 run return 0",
        "tag @s add tm.whq_smelted",
        "tag @s add tm.no_smelt",
        "scoreboard players set #did_smelt tm.misc 0",
    ]
    for src, dst in AUTO_SMELT_MAP:
        smelt_lines.append(
            f'execute if items entity @s contents minecraft:{src} store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:{dst}"'
        )
    smelt_lines.extend([
        "execute if score #did_smelt tm.misc matches 1 run particle minecraft:flame ~ ~0.2 ~ 0.15 0.15 0.15 0.01 4",
        "execute if score #did_smelt tm.misc matches 1 run playsound minecraft:block.fire.extinguish block @a[distance=..16] ~ ~ ~ 0.25 1.8",
    ])
    write_fn("whq/combat/autosmelt_item.mcfunction", smelt_lines)

    # Warden 2/4 Echo Awareness (9b, 12s CD, no wallhack, no PvP players)
    write_fn(
        "whq/combat/echo_awareness.mcfunction",
        [
            f"execute unless entity @e[type=#{NS}:hostile_mobs,distance=..9] run return 0",
            "scoreboard players operation @s tm.rs_cd = #now tm.misc",
            "scoreboard players add @s tm.rs_cd 240",
            "particle minecraft:sculk_soul ~ ~1.0 ~ 0.45 0.35 0.45 0.02 6 force @s",
            "playsound minecraft:block.sculk_sensor.clicking player @s ~ ~ ~ 0.4 1.15",
            "scoreboard players set @s tm.hud_alert_cd 2",
            'title @s actionbar [{"text":"✦ Echo Awareness: ","color":"#22D3EE","bold":true},{"text":"Cảm nhận quái thù địch trong 9m!","color":"aqua"}]',
        ],
    )

    # Warden 4/4 Resonant Sense (13.5b, 8s CD)
    write_fn(
        "whq/combat/resonant_sense.mcfunction",
        [
            f"execute unless entity @e[type=#{NS}:hostile_mobs,distance=..13.5] run return 0",
            "scoreboard players operation @s tm.rs_cd = #now tm.misc",
            "scoreboard players add @s tm.rs_cd 160",
            f"execute at @n[type=#{NS}:hostile_mobs,distance=..13.5] run particle minecraft:sculk_soul ~ ~1.2 ~ 0.35 0.45 0.35 0.02 8 force",
            "playsound minecraft:block.sculk_sensor.clicking player @s ~ ~ ~ 0.55 1.35",
            "scoreboard players set @s tm.hud_alert_cd 2",
            'title @s actionbar [{"text":"✦ Resonant Sense: ","color":"#22D3EE","bold":true},{"text":"Phát hiện rung động quái vật gần đây!","color":"aqua"}]',
        ],
    )

    # Mining hooks: Sculk Pickaxe (Echo Resonance V2: 10 valid blocks -> 1 Echo Shard, 30s CD, works with Silk Touch)
    write_fn(
        "whq/combat/on_mine_sculk.mcfunction",
        [
            "# Sum all 6 valid Sculk block mined counters and clear unconditionally",
            "scoreboard players set #sculk_delta tm.misc 0",
            "scoreboard players operation #sculk_delta tm.misc += @s tm.m_sculk",
            "scoreboard players operation #sculk_delta tm.misc += @s tm.m_sculk_vein",
            "scoreboard players operation #sculk_delta tm.misc += @s tm.m_sculk_sensor",
            "scoreboard players operation #sculk_delta tm.misc += @s tm.m_sculk_csensor",
            "scoreboard players operation #sculk_delta tm.misc += @s tm.m_sculk_cat",
            "scoreboard players operation #sculk_delta tm.misc += @s tm.m_sculk_shr",
            "scoreboard players set @s tm.m_sculk 0",
            "scoreboard players set @s tm.m_sculk_vein 0",
            "scoreboard players set @s tm.m_sculk_sensor 0",
            "scoreboard players set @s tm.m_sculk_csensor 0",
            "scoreboard players set @s tm.m_sculk_cat 0",
            "scoreboard players set @s tm.m_sculk_shr 0",
            f'execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"sculk_pickaxe"}}] run return 0',
            "execute if score #now tm.misc < @s tm.sculk_cd run return 0",
            "scoreboard players operation @s tm.sculk_res += #sculk_delta tm.misc",
            "execute if score @s tm.sculk_res matches 1..9 run scoreboard players set @s tm.hud_alert_cd 2",
            'execute if score @s tm.sculk_res matches 1..9 run title @s actionbar [{"text":"✦ Echo Resonance: ","color":"#22D3EE","bold":true},{"score":{"name":"@s","objective":"tm.sculk_res"},"color":"aqua"},{"text":"/10 Sculk","color":"gray"}]',
            "execute unless score @s tm.sculk_res matches 10.. run return 0",
            "scoreboard players set @s tm.sculk_res 0",
            "scoreboard players operation @s tm.sculk_cd = #now tm.misc",
            "scoreboard players add @s tm.sculk_cd 600",
            "give @s minecraft:echo_shard 1",
            "playsound minecraft:block.sculk_charge.spread player @s ~ ~ ~ 0.8 1.3",
            "scoreboard players set @s tm.hud_alert_cd 2",
            'title @s actionbar [{"text":"✦ Echo Resonance: ","color":"#22D3EE","bold":true},{"text":"+1 Echo Shard! (CD 30s)","color":"green"}]',
        ],
    )

    # Mining hooks: Amethyst Geode Template (1.5%, 30s CD) + Prism Pickaxe (15% Amethyst Shard, 10s CD, no Silk Touch)
    write_fn(
        "whq/combat/on_mine_amethyst_all.mcfunction",
        [
            "scoreboard players operation #am_clust tm.misc = @s tm.m_amethyst",
            "scoreboard players set @s tm.m_amethyst 0",
            "scoreboard players operation #am_total tm.misc = #am_clust tm.misc",
            "scoreboard players operation #am_total tm.misc += @s tm.m_ameth_lbud",
            "scoreboard players operation #am_total tm.misc += @s tm.m_ameth_mbud",
            "scoreboard players operation #am_total tm.misc += @s tm.m_ameth_sbud",
            "scoreboard players operation #am_total tm.misc += @s tm.m_ameth_blk",
            "scoreboard players set @s tm.m_ameth_lbud 0",
            "scoreboard players set @s tm.m_ameth_mbud 0",
            "scoreboard players set @s tm.m_ameth_sbud 0",
            "scoreboard players set @s tm.m_ameth_blk 0",
            f"execute if score #am_clust tm.misc matches 1.. run function {NS}:whq/combat/on_mine_amethyst",
            f"execute if score #am_total tm.misc matches 1.. run function {NS}:whq/combat/on_mine_prism",
        ],
    )
    write_fn(
        "whq/combat/on_mine_amethyst.mcfunction",
        [
            "execute if score #now tm.misc < @s tm.geode_cd run return 0",
            "execute store result score #roll tm.misc run random value 1..1000",
            "execute unless score #roll tm.misc matches ..15 run return 0",
            "scoreboard players operation @s tm.geode_cd = #now tm.misc",
            "scoreboard players add @s tm.geode_cd 600",
            f"loot give @s loot {NS}:item/whq/prismatic_smithing_template",
            "playsound minecraft:block.amethyst_cluster.break player @s ~ ~ ~ 1.0 1.4",
            'tellraw @s [{"text":"✦ [Hốc Thạch Anh] ","color":"light_purple","bold":true},{"text":"Bạn đã phát hiện một mảnh ","color":"gray"},{"text":"Prismatic Smithing Template","color":"#E879F9","bold":true},{"text":" ẩn trong tinh thể!","color":"green"}]',
        ],
    )
    write_fn(
        "whq/combat/on_mine_prism.mcfunction",
        [
            f'execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"prism_pickaxe"}}] run return 0',
            f"execute if predicate {NS}:whq/holding_silk_touch run return 0",
            "execute if score #now tm.misc < @s tm.prism_cd run return 0",
            "execute store result score #roll tm.misc run random value 1..100",
            "execute unless score #roll tm.misc matches ..15 run return 0",
            "scoreboard players operation @s tm.prism_cd = #now tm.misc",
            "scoreboard players add @s tm.prism_cd 200",
            "give @s minecraft:amethyst_shard 1",
            "playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.85 1.4",
        ],
    )

    # Zero-tick Combat Advancements
    # whq_on_hit: strictly direct melee attacks (no bows, thorns, potions, or DoTs!)
    write_json(
        DP / "advancement" / "event" / "whq_on_hit.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "hit": {
                    "trigger": "minecraft:player_hurt_entity",
                    "conditions": {
                        "damage": {
                            "blocked": False,
                            "type": {
                                "is_direct": True,
                                "tags": [
                                    {"id": f"#{NS}:melee", "expected": True},
                                    {"id": "#minecraft:bypasses_invulnerability", "expected": False},
                                ],
                            },
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:whq/combat/on_hit"},
        },
    )
    write_json(
        DP / "advancement" / "event" / "whq_on_hurt.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "hurt": {
                    "trigger": "minecraft:entity_hurt_player",
                    "conditions": {
                        "damage": {"blocked": False}
                    },
                }
            },
            "rewards": {"function": f"{NS}:whq/combat/on_hurt"},
        },
    )
    # whq_on_kill: strictly non-Boss hostile mob kills
    write_json(
        DP / "advancement" / "event" / "whq_on_kill.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "killed": {
                    "trigger": "minecraft:player_killed_entity",
                    "conditions": {
                        "entity": {
                            "type": "minecraft:all_of",
                            "terms": [
                                {
                                    "type": "minecraft:entity_properties",
                                    "entity": "this",
                                    "predicate": {"entity_type": f"#{NS}:hostile_mobs"},
                                },
                                {
                                    "type": "minecraft:inverted",
                                    "term": {
                                        "type": "minecraft:entity_properties",
                                        "entity": "this",
                                        "predicate": {"entity_type": "minecraft:ender_dragon"},
                                    },
                                },
                                {
                                    "type": "minecraft:inverted",
                                    "term": {
                                        "type": "minecraft:entity_properties",
                                        "entity": "this",
                                        "predicate": {"entity_type": "minecraft:wither"},
                                    },
                                },
                                {
                                    "type": "minecraft:inverted",
                                    "term": {
                                        "type": "minecraft:entity_properties",
                                        "entity": "this",
                                        "predicate": {"entity_type": "minecraft:warden"},
                                    },
                                },
                                {
                                    "type": "minecraft:inverted",
                                    "term": {
                                        "type": "minecraft:entity_properties",
                                        "entity": "this",
                                        "predicate": {"nbt": '{Tags:["trip_boss"]}'},
                                    },
                                },
                            ],
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:whq/combat/on_kill"},
        },
    )

    # on_hit dispatcher (direct melee only; revokes AFTER /damage to guarantee zero re-entrant loops!)
    write_fn(
        "whq/combat/on_hit.mcfunction",
        [
            "execute store result score #now tm.misc run time query gametime",
            f"function {NS}:whq/combat/sync_sets",
            "scoreboard players operation @s tm.last_hurt = #now tm.misc",
            "tag @s add tm.atk_tmp",
            # Set bonuses (strictly 4/4)
            f"execute if score @s tm.whq_w matches 4 if score #now tm.misc >= @s tm.ed_cd run function {NS}:whq/combat/proc_echo_disruption",
            f"execute if score @s tm.whq_h matches 4 if score #now tm.misc >= @s tm.sd_cd run function {NS}:whq/combat/proc_soul_decay",
            f"execute if score @s tm.whq_q matches 4 if score @s tm.cc_stacks matches 3.. if score #now tm.misc >= @s tm.pp_cd run function {NS}:whq/combat/proc_prismatic_pulse",
            # Melee weapon procs (Quartz Bow uses _technical/quartz_crystal_mark)
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"echo_greatsword"}}] run function {NS}:whq/combat/wp_echo_greatsword',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"sonic_hammer"}}] run function {NS}:whq/combat/wp_sonic_hammer',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"witherblade"}}] run function {NS}:whq/combat/wp_witherblade',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"soul_reaper"}}] run function {NS}:whq/combat/wp_soul_reaper',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"infernal_axe"}}] run function {NS}:whq/combat/wp_infernal_axe',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"prismatic_sword"}}] run function {NS}:whq/combat/wp_prismatic_sword',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"crystal_rapier"}}] run function {NS}:whq/combat/wp_crystal_rapier',
            "tag @s remove tm.atk_tmp",
            f"advancement revoke @s only {NS}:event/whq_on_hit",
        ],
    )

    # Set Bonus procs + Boss-safe target helpers
    write_fn(
        "whq/combat/apply_echo_disruption.mcfunction",
        [
            f"function {NS}:whq/combat/check_is_boss",
            "execute if score #is_boss tm.misc matches 0 run effect give @s minecraft:slowness 2 0 true",
            "execute if score #is_boss tm.misc matches 1 run effect give @s minecraft:slowness 1 0 true",
            "particle minecraft:sculk_charge_pop ~ ~1 ~ 0.3 0.3 0.3 0.05 8",
        ],
    )
    write_fn(
        "whq/combat/proc_echo_disruption.mcfunction",
        [
            "execute store result score #roll tm.misc run random value 1..100",
            "execute unless score #roll tm.misc matches ..15 run return 0",
            "scoreboard players operation @s tm.ed_cd = #now tm.misc",
            "scoreboard players add @s tm.ed_cd 160",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run function {NS}:whq/combat/apply_echo_disruption",
        ],
    )

    write_fn(
        "whq/combat/proc_soul_decay.mcfunction",
        [
            "execute store result score #roll tm.misc run random value 1..100",
            "execute unless score #roll tm.misc matches ..20 run return 0",
            "scoreboard players operation @s tm.sd_cd = #now tm.misc",
            "scoreboard players add @s tm.sd_cd 160",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] run tag @s add tm.whq.soul_decay",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] run scoreboard players set @s tm.sd_ticks 4",
            f"execute at @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] run particle minecraft:soul ~ ~1 ~ 0.35 0.4 0.35 0.02 10",
        ],
    )

    write_fn(
        "whq/combat/apply_prismatic_pulse.mcfunction",
        [
            f"function {NS}:whq/combat/check_is_boss",
            f"execute if score #is_boss tm.misc matches 0 run damage @s 2.0 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute if score #is_boss tm.misc matches 0 run effect give @s minecraft:slowness 2 0 true",
            f"execute if score #is_boss tm.misc matches 1 run damage @s 1.0 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute if score #is_boss tm.misc matches 1 run effect give @s minecraft:slowness 1 0 true",
        ],
    )
    write_fn(
        "whq/combat/proc_prismatic_pulse.mcfunction",
        [
            "scoreboard players set @s tm.cc_stacks 0",
            "scoreboard players operation @s tm.pp_cd = #now tm.misc",
            "scoreboard players add @s tm.pp_cd 240",
            f"execute as @e[type=!#{NS}:invalid_targets,type=!player,distance=..3.5] at @s run function {NS}:whq/combat/apply_prismatic_pulse",
            "particle minecraft:end_rod ~ ~1.0 ~ 1.2 0.4 1.2 0.05 24",
            "playsound minecraft:block.amethyst_cluster.hit player @a[distance=..16] ~ ~ ~ 1.0 1.35",
            "scoreboard players set @s tm.hud_alert_cd 2",
            'title @s actionbar [{"text":"✦ Prismatic Pulse! ","color":"#E879F9","bold":true},{"text":"Xung năng lượng Lăng Kính bùng nổ!","color":"light_purple"}]',
        ],
    )

    # Weapon: Echo Greatsword (4th hit, 3rd with Warden 4/4, +2.5 / +1.25 Boss, 7s CD)
    write_fn(
        "whq/combat/hit_echo_greatsword.mcfunction",
        [
            f"function {NS}:whq/combat/check_is_boss",
            f"execute if score #is_boss tm.misc matches 0 run damage @s 2.5 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute if score #is_boss tm.misc matches 1 run damage @s 1.25 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            "particle minecraft:sonic_boom ~ ~1.0 ~ 0 0 0 0 1",
        ],
    )
    write_fn(
        "whq/combat/wp_echo_greatsword.mcfunction",
        [
            "execute if score @s tm.echo_stk matches 1.. if score #now tm.misc >= @s tm.echo_exp run scoreboard players set @s tm.echo_stk 0",
            "scoreboard players operation @s tm.echo_exp = #now tm.misc",
            "scoreboard players add @s tm.echo_exp 160",
            "scoreboard players set #max_stk tm.misc 4",
            "execute if score @s tm.whq_w matches 4 run scoreboard players set #max_stk tm.misc 3",
            "scoreboard players operation #echo_cap tm.misc = #max_stk tm.misc",
            "scoreboard players remove #echo_cap tm.misc 1",
            "execute if score #now tm.misc < @s tm.echo_cd if score @s tm.echo_stk >= #max_stk tm.misc run scoreboard players operation @s tm.echo_stk = #echo_cap tm.misc",
            "execute if score #now tm.misc < @s tm.echo_cd run return 0",
            "scoreboard players add @s tm.echo_stk 1",
            "execute unless score @s tm.echo_stk >= #max_stk tm.misc run return 0",
            "scoreboard players set @s tm.echo_stk 0",
            "scoreboard players operation @s tm.echo_cd = #now tm.misc",
            "scoreboard players add @s tm.echo_cd 140",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run function {NS}:whq/combat/hit_echo_greatsword",
            "playsound minecraft:block.sculk_shrieker.shriek player @a[distance=..16] ~ ~ ~ 0.55 1.5",
        ],
    )

    # Weapon: Sonic Hammer (20%, Slowness II + Weakness normal / Slowness I + Weakness 1s Boss, 6s CD)
    write_fn(
        "whq/combat/hit_sonic_hammer.mcfunction",
        [
            f"function {NS}:whq/combat/check_is_boss",
            "execute if score #is_boss tm.misc matches 0 run effect give @s minecraft:slowness 2 1 true",
            "execute if score #is_boss tm.misc matches 0 run effect give @s minecraft:weakness 2 0 true",
            "execute if score #is_boss tm.misc matches 1 run effect give @s minecraft:slowness 1 0 true",
            "execute if score #is_boss tm.misc matches 1 run effect give @s minecraft:weakness 1 0 true",
        ],
    )
    write_fn(
        "whq/combat/wp_sonic_hammer.mcfunction",
        [
            "execute if score #now tm.misc < @s tm.shammer_cd run return 0",
            "execute store result score #roll tm.misc run random value 1..100",
            "execute unless score #roll tm.misc matches ..20 run return 0",
            "scoreboard players operation @s tm.shammer_cd = #now tm.misc",
            "scoreboard players add @s tm.shammer_cd 120",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run function {NS}:whq/combat/hit_sonic_hammer",
            "playsound minecraft:block.anvil.land player @a[distance=..16] ~ ~ ~ 0.5 0.75",
        ],
    )

    # Weapon: Witherblade (15%, +1.0 / +0.5 Boss, Weakness 3s / 1s without overwriting existing, 8s CD)
    write_fn(
        "whq/combat/hit_witherblade.mcfunction",
        [
            f"function {NS}:whq/combat/check_is_boss",
            f"execute if score #is_boss tm.misc matches 0 run damage @s 1.0 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f'execute if score #is_boss tm.misc matches 0 unless data entity @s active_effects[{{id:"minecraft:weakness"}}] run effect give @s minecraft:weakness 3 0 true',
            f"execute if score #is_boss tm.misc matches 1 run damage @s 0.5 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f'execute if score #is_boss tm.misc matches 1 unless data entity @s active_effects[{{id:"minecraft:weakness"}}] run effect give @s minecraft:weakness 1 0 true',
            "particle minecraft:smoke ~ ~1.0 ~ 0.3 0.3 0.3 0.02 8",
        ],
    )
    write_fn(
        "whq/combat/wp_witherblade.mcfunction",
        [
            "execute if score #now tm.misc < @s tm.wblade_cd run return 0",
            "execute store result score #roll tm.misc run random value 1..100",
            "execute unless score #roll tm.misc matches ..15 run return 0",
            "scoreboard players operation @s tm.wblade_cd = #now tm.misc",
            "scoreboard players add @s tm.wblade_cd 160",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run function {NS}:whq/combat/hit_witherblade",
        ],
    )

    # Weapon: Soul Reaper (consumes ALL 1..3 stacks in one hit: +1.5/stack normal, +0.75/stack Boss)
    write_fn(
        "whq/combat/hit_soul_reaper.mcfunction",
        [
            f"function {NS}:whq/combat/check_is_boss",
            f"execute if score #is_boss tm.misc matches 0 if score #sr_use tm.misc matches 1 run damage @s 1.5 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute if score #is_boss tm.misc matches 0 if score #sr_use tm.misc matches 2 run damage @s 3.0 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute if score #is_boss tm.misc matches 0 if score #sr_use tm.misc matches 3 run damage @s 4.5 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute if score #is_boss tm.misc matches 1 if score #sr_use tm.misc matches 1 run damage @s 0.75 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute if score #is_boss tm.misc matches 1 if score #sr_use tm.misc matches 2 run damage @s 1.5 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute if score #is_boss tm.misc matches 1 if score #sr_use tm.misc matches 3 run damage @s 2.25 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            "particle minecraft:soul ~ ~1.0 ~ 0.3 0.3 0.3 0.02 6",
        ],
    )
    write_fn(
        "whq/combat/wp_soul_reaper.mcfunction",
        [
            "execute unless score @s tm.sfrags matches 1.. run return 0",
            "scoreboard players operation #sr_use tm.misc = @s tm.sfrags",
            "scoreboard players set @s tm.sfrags 0",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run function {NS}:whq/combat/hit_soul_reaper",
        ],
    )

    # Weapon: Infernal Axe (15%, Burning 3s normal / 1.5s Boss, no overwrite of longer burn, 7s CD)
    write_fn(
        "whq/combat/hit_infernal_axe.mcfunction",
        [
            f"function {NS}:whq/combat/check_is_boss",
            "scoreboard players set #cur_fire tm.misc 0",
            "execute store result score #cur_fire tm.misc run data get entity @s Fire 1",
            "execute if score #is_boss tm.misc matches 0 if score #cur_fire tm.misc matches ..59 run data modify entity @s Fire set value 60s",
            "execute if score #is_boss tm.misc matches 1 if score #cur_fire tm.misc matches ..29 run data modify entity @s Fire set value 30s",
            "particle minecraft:flame ~ ~1.0 ~ 0.3 0.3 0.3 0.03 10",
        ],
    )
    write_fn(
        "whq/combat/wp_infernal_axe.mcfunction",
        [
            "execute if score #now tm.misc < @s tm.iaxe_cd run return 0",
            "execute store result score #roll tm.misc run random value 1..100",
            "execute unless score #roll tm.misc matches ..15 run return 0",
            "scoreboard players operation @s tm.iaxe_cd = #now tm.misc",
            "scoreboard players add @s tm.iaxe_cd 140",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run function {NS}:whq/combat/hit_infernal_axe",
        ],
    )

    # Weapon: Prismatic Sword (every 3 hits, +2.0 / +1.0 Boss, 6s CD / 5.4s with Quartz 4/4)
    write_fn(
        "whq/combat/hit_prismatic_sword.mcfunction",
        [
            f"function {NS}:whq/combat/check_is_boss",
            f"execute if score #is_boss tm.misc matches 0 run damage @s 2.0 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute if score #is_boss tm.misc matches 1 run damage @s 1.0 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            "particle minecraft:end_rod ~ ~1.0 ~ 0.35 0.35 0.35 0.03 10",
        ],
    )
    write_fn(
        "whq/combat/wp_prismatic_sword.mcfunction",
        [
            "execute if score @s tm.pswd_stk matches 1.. if score #now tm.misc >= @s tm.pswd_exp run scoreboard players set @s tm.pswd_stk 0",
            "scoreboard players operation @s tm.pswd_exp = #now tm.misc",
            "scoreboard players add @s tm.pswd_exp 160",
            "execute if score #now tm.misc < @s tm.pswd_cd if score @s tm.pswd_stk matches 3.. run scoreboard players set @s tm.pswd_stk 2",
            "execute if score #now tm.misc < @s tm.pswd_cd run return 0",
            "scoreboard players add @s tm.pswd_stk 1",
            "execute unless score @s tm.pswd_stk matches 3.. run return 0",
            "scoreboard players set @s tm.pswd_stk 0",
            "scoreboard players operation @s tm.pswd_cd = #now tm.misc",
            "scoreboard players set #cd_add tm.misc 120",
            "execute if score @s tm.whq_q matches 4 run scoreboard players set #cd_add tm.misc 108",
            "scoreboard players operation @s tm.pswd_cd += #cd_add tm.misc",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run function {NS}:whq/combat/hit_prismatic_sword",
        ],
    )

    # Weapon: Crystal Rapier (STANDALONE V2! every 4 hits, +0.75 / +0.4 Boss + Glowing 3s / 2s, 8s CD)
    write_fn(
        "whq/combat/hit_crystal_rapier.mcfunction",
        [
            f"function {NS}:whq/combat/check_is_boss",
            f"execute if score #is_boss tm.misc matches 0 run damage @s 0.75 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute if score #is_boss tm.misc matches 0 run effect give @s minecraft:glowing 3 0 true",
            f"execute if score #is_boss tm.misc matches 1 run damage @s 0.4 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute if score #is_boss tm.misc matches 1 run effect give @s minecraft:glowing 2 0 true",
            "particle minecraft:end_rod ~ ~1.0 ~ 0.25 0.25 0.25 0.02 6",
        ],
    )
    write_fn(
        "whq/combat/wp_crystal_rapier.mcfunction",
        [
            "execute if score @s tm.rap_stk matches 1.. if score #now tm.misc >= @s tm.rap_exp run scoreboard players set @s tm.rap_stk 0",
            "scoreboard players operation @s tm.rap_exp = #now tm.misc",
            "scoreboard players add @s tm.rap_exp 160",
            "execute if score #now tm.misc < @s tm.rap_cd if score @s tm.rap_stk matches 4.. run scoreboard players set @s tm.rap_stk 3",
            "execute if score #now tm.misc < @s tm.rap_cd run return 0",
            "scoreboard players add @s tm.rap_stk 1",
            "execute unless score @s tm.rap_stk matches 4.. run return 0",
            "scoreboard players set @s tm.rap_stk 0",
            "scoreboard players operation @s tm.rap_cd = #now tm.misc",
            "scoreboard players add @s tm.rap_cd 160",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run function {NS}:whq/combat/hit_crystal_rapier",
        ],
    )

    # Weapon: Quartz Bow Crystal Mark V2 (triggered via _technical/quartz_crystal_mark on victim)
    write_fn(
        "whq/combat/quartz_bow_mark_victim.mcfunction",
        [
            f"execute if entity @s[type=#{NS}:invalid_targets] run return 0",
            "execute store result score #now tm.misc run time query gametime",
            "# Per-target cooldown blocks stacking during CD (prevents multi-player Boss burst spam)",
            "execute if score #now tm.misc < @s tm.qmark_cd run return 0",
            "execute if score @s tm.qmark matches 1.. if score #now tm.misc >= @s tm.qmark_exp run scoreboard players set @s tm.qmark 0",
            "scoreboard players add @s tm.qmark 1",
            "scoreboard players operation @s tm.qmark_exp = #now tm.misc",
            "scoreboard players add @s tm.qmark_exp 120",
            "particle minecraft:end_rod ~ ~1.1 ~ 0.25 0.35 0.25 0.02 6",
            "playsound minecraft:block.amethyst_block.chime player @a[distance=..24] ~ ~ ~ 0.7 1.5",
            "execute unless score @s tm.qmark matches 3.. run return 0",
            "# Crystal Burst at 3 Marks (8s per-target CD; Boss 0.5x, zero stun/knockback)",
            "scoreboard players set @s tm.qmark 0",
            "scoreboard players operation @s tm.qmark_cd = #now tm.misc",
            "scoreboard players add @s tm.qmark_cd 160",
            f"function {NS}:whq/combat/check_is_boss",
            f"execute if score #is_boss tm.misc matches 0 if entity @p[distance=..80,predicate={NS}:whq/holding_quartz_bow] run damage @s 2.5 {NS}:rpg_proc by @n[type=player,distance=..80,predicate={NS}:whq/holding_quartz_bow]",
            f"execute if score #is_boss tm.misc matches 0 unless entity @p[distance=..80,predicate={NS}:whq/holding_quartz_bow] run damage @s 2.5 {NS}:rpg_proc",
            f"execute if score #is_boss tm.misc matches 1 if entity @p[distance=..80,predicate={NS}:whq/holding_quartz_bow] run damage @s 1.25 {NS}:rpg_proc by @n[type=player,distance=..80,predicate={NS}:whq/holding_quartz_bow]",
            f"execute if score #is_boss tm.misc matches 1 unless entity @p[distance=..80,predicate={NS}:whq/holding_quartz_bow] run damage @s 1.25 {NS}:rpg_proc",
            "particle minecraft:end_rod ~ ~1.0 ~ 0.45 0.55 0.45 0.08 18",
            "particle minecraft:crit ~ ~1.0 ~ 0.4 0.4 0.4 0.1 10",
            "playsound minecraft:block.amethyst_cluster.break player @a[distance=..24] ~ ~ ~ 1.0 1.3",
        ],
    )

    # on_hurt handler (Quartz 2/4 cap 2, 4/4 cap 3, 1s anti-spam ICD, 6s expiry)
    write_fn(
        "whq/combat/on_hurt.mcfunction",
        [
            f"advancement revoke @s only {NS}:event/whq_on_hurt",
            "execute store result score #now tm.misc run time query gametime",
            f"function {NS}:whq/combat/sync_sets",
            "scoreboard players operation @s tm.last_hurt = #now tm.misc",
            f"execute if score @s tm.whq_h matches 2.. run function {NS}:whq/combat/hell_wither_reduce",
            "execute unless score @s tm.whq_q matches 2.. run return 0",
            "execute if score #now tm.misc < @s tm.cc_icd run return 0",
            "scoreboard players set #cc_cap tm.misc 2",
            "execute if score @s tm.whq_q matches 4 run scoreboard players set #cc_cap tm.misc 3",
            "scoreboard players operation @s tm.cc_icd = #now tm.misc",
            "scoreboard players add @s tm.cc_icd 20",
            "scoreboard players operation @s tm.cc_exp = #now tm.misc",
            "scoreboard players add @s tm.cc_exp 120",
            "execute if score @s tm.cc_stacks < #cc_cap tm.misc run scoreboard players add @s tm.cc_stacks 1",
            'execute if score @s tm.whq_q matches 4 if score @s tm.cc_stacks matches 3 run title @s actionbar [{"text":"✦ Crystal Charge: 3/3 — Đòn đánh tiếp tạo Prismatic Pulse!","color":"#E879F9","bold":true}]',
            "execute if score @s tm.whq_q matches 4 if score @s tm.cc_stacks matches 3 run scoreboard players set @s tm.hud_alert_cd 2",
        ],
    )

    # on_kill handler (Soul Reaper: strictly +1 per valid non-Boss hostile kill, cap 3, 5s CD, 20s expiry)
    write_fn(
        "whq/combat/on_kill.mcfunction",
        [
            f"advancement revoke @s only {NS}:event/whq_on_kill",
            f'execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"soul_reaper"}}] run return 0',
            "execute store result score #now tm.misc run time query gametime",
            "execute if score #now tm.misc < @s tm.sreap_cd run return 0",
            "scoreboard players operation @s tm.sreap_cd = #now tm.misc",
            "scoreboard players add @s tm.sreap_cd 100",
            "scoreboard players operation @s tm.sfrags_exp = #now tm.misc",
            "scoreboard players add @s tm.sfrags_exp 400",
            "execute if score @s tm.sfrags matches ..2 run scoreboard players add @s tm.sfrags 1",
            "playsound minecraft:particle.soul_escape player @s ~ ~ ~ 0.9 1.2",
        ],
    )


def main() -> int:
    build_whq_altar()
    build_whq_predicates_and_enchants()
    build_whq_combat_and_sets()
    print("[WHQ-V2] Generated WHQ Altar Forging, Predicates, Quartz Bow Tech Enchant & Balance V2 Combat/Set/Tool Procs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
