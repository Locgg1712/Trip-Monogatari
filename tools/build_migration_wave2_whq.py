#!/usr/bin/env python3
"""
Migration Wave 2A Builder — WHQ Equipment Bàn Tế Rèn 3D Forging, Template Duplication
& Set Bonus / Weapon / Tool / Geode Procs (MC 26.3 Datapack).

Replaces:
  - SmithingEquipmentListener.java (332 lines) -> 100% Datapack World-Space Altar Crafting
  - EquipmentSetBonusListener.java (~80% of 501 lines) -> Datapack zero-tick advancements & 1s loop
    (Java retains ONLY the proven 8-line EntityRegainHealthEvent -10% Soul Decay heal reduction!)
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


def build_whq_altar() -> None:
    """World-Space Altar Forging for all 23 WHQ items + 3 Template Duplications (protects Stellarity & locks branches)."""
    # Helper to verify a dropped base item is strictly plain vanilla (NOT Stellarity, NOT already WHQ/Boss custom item)
    write_fn(
        "whq/altar/mark_vanilla_base.mcfunction",
        [
            "# Tag dropped item as tm.whq_plain ONLY if it has NO custom_data and NO custom item_model (blocks Stellarity & cross-branch!)",
            "execute unless data entity @s Item.components.\"minecraft:custom_data\" unless data entity @s Item.components.\"minecraft:item_model\" run tag @s add tm.whq_plain",
        ],
    )

    # Enhanced component merge preserving enchantments, custom_name, and durability damage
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

    # 3 Template Duplications: 1 Template + 1 Catalyst + 7 Diamonds -> 2 Templates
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

    # 23 Equipment Upgrades: Plain Vanilla Base + Branch Template + Branch Core -> WHQ Item (100% enchants/name/damage preserved!)
    for branch, base_id, out_id, vi_name, color in WHQ_RECIPES:
        check_lines.append(
            f'execute if score #altar_crafted tm.misc matches 0 '
            f'if entity @e[type=item,distance=..1.6,tag=tm.whq_plain,nbt={{Item:{{id:"{base_id}"}}}}] '
            f'if entity @e[type=item,distance=..1.6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:whq_template":"{branch}"}}}}}}}}] '
            f'if entity @e[type=item,distance=..1.6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:whq_core":"{branch}"}}}}}}}}] '
            f'run function {NS}:whq/altar/craft_{out_id}'
        )
        write_fn(
            f"whq/altar/craft_{out_id}.mcfunction",
            [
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
                "tag @e[type=item,distance=..2.5,tag=tm.altar_old] remove tm.altar_old",
                "particle minecraft:totem_of_undying ~ ~0.6 ~ 0.55 0.55 0.55 0.14 40 force",
                "particle minecraft:end_rod ~ ~0.5 ~ 0.45 0.45 0.45 0.1 20 force",
                "playsound minecraft:block.smithing_table.use player @a[distance=..24] ~ ~ ~ 1.3 0.9",
                "playsound minecraft:ui.toast.challenge_complete player @a[distance=..24] ~ ~ ~ 0.85 1.15",
                f'tellraw @a[distance=..18] [{{"text":"✦ [BÀN TẾ WHQ] ","color":"gold","bold":true}},{{"text":"Đã nâng cấp thành công ","color":"gray"}},{{"text":"{vi_name}","color":"{color}","bold":true}},{{"text":" (giữ 100% Phù Phép & khóa nhánh)!","color":"green"}}]',
            ],
        )

    check_lines.append("tag @e[type=item,distance=..2.0,tag=tm.whq_plain] remove tm.whq_plain")
    write_fn("whq/altar/check_items.mcfunction", check_lines)


def build_whq_combat_and_sets() -> None:
    """Zero-tick advancements + 1s predicates for WHQ 4/4 Set Bonuses, 11 Weapons/Tools & Geode Template drop."""
    # Hostile mob entity type tag for Resonant Sense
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

    # Full 4/4 set predicates & individual piece predicates
    for branch in ("warden", "hell", "quartz"):
        write_json(
            DP / "predicate" / "whq" / f"full_{branch}.json",
            {
                "type": "minecraft:entity_properties",
                "entity": "this",
                "predicate": {
                    "equipment": {
                        "head": {"predicates": {"minecraft:custom_data": {f"{NS}:whq_set": branch}}},
                        "chest": {"predicates": {"minecraft:custom_data": {f"{NS}:whq_set": branch}}},
                        "legs": {"predicates": {"minecraft:custom_data": {f"{NS}:whq_set": branch}}},
                        "feet": {"predicates": {"minecraft:custom_data": {f"{NS}:whq_set": branch}}},
                    }
                },
            },
        )
    for branch, slot_key, name in [
        ("hell", "feet", "boots_hell"),
        ("quartz", "feet", "boots_quartz"),
        ("hell", "head", "helm_hell"),
        ("hell", "chest", "chest_hell"),
        ("quartz", "head", "helm_quartz"),
        ("quartz", "chest", "chest_quartz"),
    ]:
        write_json(
            DP / "predicate" / "whq" / f"{name}.json",
            {
                "type": "minecraft:entity_properties",
                "entity": "this",
                "predicate": {
                    "equipment": {
                        slot_key: {"predicates": {"minecraft:custom_data": {f"{NS}:whq_set": branch}}}
                    }
                },
            },
        )

    # 1s Periodic WHQ tick (Boots speed, Warden Resonant Sense, Tool/Geode mining counters, Soul Decay DoT)
    write_fn(
        "whq/combat/tick_1s.mcfunction",
        [
            "execute store result score #now tm.misc run time query gametime",
            "# Hell Boots in Nether -> Speed I",
            f"execute if predicate {NS}:whq/boots_hell if predicate {NS}:dim/is_nether run effect give @s minecraft:speed 2 0 true",
            "# Quartz Boots out of combat >= 4s (80t) -> Speed I",
            "scoreboard players operation #dt tm.misc = #now tm.misc",
            "scoreboard players operation #dt tm.misc -= @s tm.last_hurt",
            f"execute if predicate {NS}:whq/boots_quartz if score #dt tm.misc matches 80.. run effect give @s minecraft:speed 2 0 true",
            "# Warden 4/4 Resonant Sense (13.5b hostile scan, 8s CD)",
            f"execute if predicate {NS}:whq/full_warden if score #now tm.misc >= @s tm.rs_cd run function {NS}:whq/combat/resonant_sense",
            "# Quartz 4/4 Crystal Charge expiry (6s = 120t)",
            "execute if score @s tm.cc_stacks matches 1.. if score #now tm.misc >= @s tm.cc_exp run scoreboard players set @s tm.cc_stacks 0",
            "# Tool & Amethyst Geode mining hooks (zero loot table overwrite!)",
            f"execute if score @s tm.m_amethyst matches 1.. run function {NS}:whq/combat/on_mine_amethyst",
            f"execute if score @s tm.m_sculk matches 1.. run function {NS}:whq/combat/on_mine_sculk",
            f"execute if score @s tm.m_hell_ore matches 1.. run function {NS}:whq/combat/on_mine_hell",
            f"execute if score @s tm.m_quartz_ore matches 1.. run function {NS}:whq/combat/on_mine_quartz",
            # Tick nearby Soul Decay DoT targets
            f"execute as @e[type=#trip_monogatari:hostile_mobs,tag=tm.whq.soul_decay,distance=..24] at @s run function {NS}:whq/combat/tick_soul_decay",
        ],
    )

    write_fn(
        "whq/combat/resonant_sense.mcfunction",
        [
            "execute unless entity @e[type=#trip_monogatari:hostile_mobs,distance=..13.5] run return 0",
            "scoreboard players operation @s tm.rs_cd = #now tm.misc",
            "scoreboard players add @s tm.rs_cd 160",
            "execute at @n[type=#trip_monogatari:hostile_mobs,distance=..13.5] run particle minecraft:sculk_soul ~ ~1.2 ~ 0.35 0.45 0.35 0.02 8 force",
            "playsound minecraft:block.sculk_sensor.clicking player @s ~ ~ ~ 0.55 1.35",
            "scoreboard players set @s tm.hud_alert_cd 2",
            'title @s actionbar [{"text":"✦ Resonant Sense: ","color":"#22D3EE","bold":true},{"text":"Phát hiện rung động quái vật gần đây!","color":"aqua"}]',
        ],
    )

    write_fn(
        "whq/combat/tick_soul_decay.mcfunction",
        [
            "scoreboard players remove @s tm.sd_ticks 1",
            "particle minecraft:soul ~ ~1.0 ~ 0.3 0.4 0.3 0.02 4",
            "execute unless entity @s[tag=trip_boss] run damage @s 0.5 trip_monogatari:rpg_magic",
            "execute if entity @s[tag=trip_boss] run damage @s 0.25 trip_monogatari:rpg_magic",
            "execute if score @s tm.sd_ticks matches ..0 run tag @s remove tm.whq.soul_decay",
        ],
    )

    # Mining hooks (Amethyst Geode 1.5% -> 15/1000, 30s CD = 600t; Pickaxes 10s CD = 200t)
    write_fn(
        "whq/combat/on_mine_amethyst.mcfunction",
        [
            "scoreboard players set @s tm.m_amethyst 0",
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
        "whq/combat/on_mine_sculk.mcfunction",
        [
            "scoreboard players set @s tm.m_sculk 0",
            f'execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"sculk_pickaxe"}}] run return 0',
            "execute if score #now tm.misc < @s tm.pick_cd run return 0",
            "execute store result score #roll tm.misc run random value 1..100",
            "execute unless score #roll tm.misc matches ..10 run return 0",
            "scoreboard players operation @s tm.pick_cd = #now tm.misc",
            "scoreboard players add @s tm.pick_cd 200",
            "give @s minecraft:echo_shard 1",
            "playsound minecraft:block.sculk_charge.spread player @s ~ ~ ~ 0.8 1.3",
        ],
    )
    write_fn(
        "whq/combat/on_mine_hell.mcfunction",
        [
            "scoreboard players set @s tm.m_hell_ore 0",
            f'execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"hell_pickaxe"}}] run return 0',
            "playsound minecraft:block.anvil.place player @s ~ ~ ~ 0.35 1.7",
        ],
    )
    write_fn(
        "whq/combat/on_mine_quartz.mcfunction",
        [
            "scoreboard players set @s tm.m_quartz_ore 0",
            f'execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"prism_pickaxe"}}] run return 0',
            "execute if score #now tm.misc < @s tm.pick_cd run return 0",
            "execute store result score #roll tm.misc run random value 1..100",
            "execute unless score #roll tm.misc matches ..15 run return 0",
            "scoreboard players operation @s tm.pick_cd = #now tm.misc",
            "scoreboard players add @s tm.pick_cd 200",
            "give @s minecraft:amethyst_shard 1",
            "playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.85 1.4",
        ],
    )

    # Zero-tick Combat Advancements: player_hurt_entity, entity_hurt_player, player_killed_entity
    write_json(
        DP / "advancement" / "event" / "whq_on_hit.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "hit": {
                    "trigger": "minecraft:player_hurt_entity",
                    "conditions": {
                        "damage": {"blocked": False}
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
    write_json(
        DP / "advancement" / "event" / "whq_on_kill.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "killed": {
                    "trigger": "minecraft:player_killed_entity",
                    "conditions": {},
                }
            },
            "rewards": {"function": f"{NS}:whq/combat/on_kill"},
        },
    )

    # on_hit dispatcher (Set bonuses + 8 combat weapons; revokes AFTER /damage to guarantee zero re-entrant loops!)
    write_fn(
        "whq/combat/on_hit.mcfunction",
        [
            "execute store result score #now tm.misc run time query gametime",
            "tag @s add tm.atk_tmp",
            # Set bonuses
            f"execute if predicate {NS}:whq/full_warden if score #now tm.misc >= @s tm.ed_cd run function {NS}:whq/combat/proc_echo_disruption",
            f"execute if predicate {NS}:whq/full_hell if score #now tm.misc >= @s tm.sd_cd run function {NS}:whq/combat/proc_soul_decay",
            f"execute if predicate {NS}:whq/full_quartz if score @s tm.cc_stacks matches 3.. if score #now tm.misc >= @s tm.pp_cd run function {NS}:whq/combat/proc_prismatic_pulse",
            # Branch weapon procs
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"echo_greatsword"}}] run function {NS}:whq/combat/wp_echo_greatsword',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"sonic_hammer"}}] run function {NS}:whq/combat/wp_sonic_hammer',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"witherblade"}}] run function {NS}:whq/combat/wp_witherblade',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"soul_reaper"}}] run function {NS}:whq/combat/wp_soul_reaper',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"infernal_axe"}}] run function {NS}:whq/combat/wp_infernal_axe',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"prismatic_sword"}}] run function {NS}:whq/combat/wp_prismatic_sword',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"crystal_rapier"}}] if predicate {NS}:whq/full_quartz run function {NS}:whq/combat/wp_crystal_rapier',
            f'execute if items entity @s weapon.* *[minecraft:custom_data~{{"{NS}:whq_weapon":"quartz_bow"}}] run function {NS}:whq/combat/wp_quartz_bow',
            "tag @s remove tm.atk_tmp",
            f"advancement revoke @s only {NS}:event/whq_on_hit",
        ],
    )

    write_fn(
        "whq/combat/proc_echo_disruption.mcfunction",
        [
            "execute store result score #roll tm.misc run random value 1..100",
            "execute unless score #roll tm.misc matches ..15 run return 0",
            "scoreboard players operation @s tm.ed_cd = #now tm.misc",
            "scoreboard players add @s tm.ed_cd 160",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run effect give @s minecraft:slowness 2 0 true",
            f"execute at @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] run particle minecraft:sculk_charge_pop ~ ~1 ~ 0.3 0.3 0.3 0.05 8",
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
        "whq/combat/proc_prismatic_pulse.mcfunction",
        [
            "scoreboard players set @s tm.cc_stacks 0",
            "scoreboard players operation @s tm.pp_cd = #now tm.misc",
            "scoreboard players add @s tm.pp_cd 240",
            f"execute as @e[type=!#{NS}:invalid_targets,type=!player,distance=..3.5] at @s run damage @s 2.0 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute as @e[type=!#{NS}:invalid_targets,type=!player,distance=..3.5] run effect give @s minecraft:slowness 2 0 true",
            "particle minecraft:end_rod ~ ~1.0 ~ 1.2 0.4 1.2 0.05 24",
            "playsound minecraft:block.amethyst_cluster.hit player @a[distance=..16] ~ ~ ~ 1.0 1.35",
            "scoreboard players set @s tm.hud_alert_cd 2",
            'title @s actionbar [{"text":"✦ Prismatic Pulse! ","color":"#E879F9","bold":true},{"text":"Xung năng lượng Lăng Kính bùng nổ!","color":"light_purple"}]',
        ],
    )

    write_fn(
        "whq/combat/wp_echo_greatsword.mcfunction",
        [
            "scoreboard players add @s tm.echo_stk 1",
            "scoreboard players set #max_stk tm.misc 4",
            f"execute if predicate {NS}:whq/full_warden run scoreboard players set #max_stk tm.misc 3",
            "execute unless score @s tm.echo_stk >= #max_stk tm.misc run return 0",
            "execute if score #now tm.misc < @s tm.echo_cd run return 0",
            "scoreboard players set @s tm.echo_stk 0",
            "scoreboard players operation @s tm.echo_cd = #now tm.misc",
            "scoreboard players add @s tm.echo_cd 140",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run damage @s 2.5 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute at @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] run particle minecraft:sonic_boom ~ ~1.0 ~ 0 0 0 0 1",
            "playsound minecraft:block.sculk_shrieker.shriek player @a[distance=..16] ~ ~ ~ 0.55 1.5",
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
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,tag=!trip_boss,distance=..5.5] run effect give @s minecraft:slowness 2 1 true",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,tag=!trip_boss,distance=..5.5] run effect give @s minecraft:weakness 2 0 true",
            "playsound minecraft:block.anvil.land player @a[distance=..16] ~ ~ ~ 0.5 0.75",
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
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run damage @s 1.0 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] run effect give @s minecraft:weakness 3 0 true",
            f"execute at @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] run particle minecraft:smoke ~ ~1.0 ~ 0.3 0.3 0.3 0.02 8",
        ],
    )
    write_fn(
        "whq/combat/wp_soul_reaper.mcfunction",
        [
            "execute unless score @s tm.sfrags matches 1.. run return 0",
            "scoreboard players remove @s tm.sfrags 1",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run damage @s 1.5 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute at @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] run particle minecraft:soul ~ ~1.0 ~ 0.3 0.3 0.3 0.02 6",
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
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] run data modify entity @s Fire set value 60s",
            f"execute at @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] run particle minecraft:flame ~ ~1.0 ~ 0.3 0.3 0.3 0.03 10",
        ],
    )
    write_fn(
        "whq/combat/wp_prismatic_sword.mcfunction",
        [
            "scoreboard players add @s tm.pswd_stk 1",
            "execute unless score @s tm.pswd_stk matches 3.. run return 0",
            "execute if score #now tm.misc < @s tm.pswd_cd run return 0",
            "scoreboard players set @s tm.pswd_stk 0",
            "scoreboard players operation @s tm.pswd_cd = #now tm.misc",
            "scoreboard players set #cd_add tm.misc 120",
            f"execute if predicate {NS}:whq/full_quartz run scoreboard players set #cd_add tm.misc 108",
            "scoreboard players operation @s tm.pswd_cd += #cd_add tm.misc",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run damage @s 2.0 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute at @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] run particle minecraft:end_rod ~ ~1.0 ~ 0.35 0.35 0.35 0.03 10",
        ],
    )
    write_fn(
        "whq/combat/wp_crystal_rapier.mcfunction",
        [
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] run effect give @s minecraft:glowing 3 0 true",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run damage @s 0.75 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
        ],
    )
    write_fn(
        "whq/combat/wp_quartz_bow.mcfunction",
        [
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..40] at @s run particle minecraft:end_rod ~ ~1.0 ~ 0.25 0.25 0.25 0.02 6",
        ],
    )

    write_fn(
        "whq/combat/on_hurt.mcfunction",
        [
            f"advancement revoke @s only {NS}:event/whq_on_hurt",
            "execute store result score #now tm.misc run time query gametime",
            "scoreboard players operation @s tm.last_hurt = #now tm.misc",
            # Quartz 4/4 builds Crystal Charge (max 3, 6s = 120t expiry)
            f"execute if predicate {NS}:whq/full_quartz if score @s tm.cc_stacks matches ..2 run scoreboard players add @s tm.cc_stacks 1",
            f"execute if predicate {NS}:whq/full_quartz run scoreboard players operation @s tm.cc_exp = #now tm.misc",
            f"execute if predicate {NS}:whq/full_quartz run scoreboard players add @s tm.cc_exp 120",
            f'execute if predicate {NS}:whq/full_quartz if score @s tm.cc_stacks matches 3 run title @s actionbar [{{"text":"✦ Crystal Charge: 3/3 — Đòn đánh tiếp tạo Prismatic Pulse!","color":"#E879F9","bold":true}}]',
            f"execute if predicate {NS}:whq/full_quartz if score @s tm.cc_stacks matches 3 run scoreboard players set @s tm.hud_alert_cd 2",
        ],
    )

    write_fn(
        "whq/combat/on_kill.mcfunction",
        [
            f"advancement revoke @s only {NS}:event/whq_on_kill",
            f'execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:whq_weapon":"soul_reaper"}}] run return 0',
            "execute store result score #now tm.misc run time query gametime",
            "execute if score #now tm.misc < @s tm.sreap_cd run return 0",
            "scoreboard players operation @s tm.sreap_cd = #now tm.misc",
            "scoreboard players add @s tm.sreap_cd 100",
            "scoreboard players add @s tm.sfrags 1",
            f"execute if predicate {NS}:whq/full_hell run scoreboard players add @s tm.sfrags 1",
            "execute if score @s tm.sfrags matches 4.. run scoreboard players set @s tm.sfrags 3",
            "playsound minecraft:particle.soul_escape player @s ~ ~ ~ 0.9 1.2",
        ],
    )


def main() -> int:
    build_whq_altar()
    build_whq_combat_and_sets()
    print("[Wave 2A] Generated WHQ Altar Forging (23 items + 3 Template Dups) & WHQ Combat/Set Procs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
