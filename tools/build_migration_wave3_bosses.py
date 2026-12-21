#!/usr/bin/env python3
"""
Migration Wave 3 Builder — 20 Boss DropTables + Dynamic Boss HP Scaling (V1 + Solo 0.75x)
+ Altar Rank I-III + Blighted Marrow Plague/Purify + Training Dummy Live DPS (MC 26.3 Datapack).

Replaces:
  - 66 MythicMobs `loot give <trigger.name>` drop lines -> 20 canonical MC 26.3 Boss Loot Tables & co-op drop functions
  - BossCombatListener dynamic HP scaling -> Datapack 40-entry diminishing-return table (4 tiers x 10 players + Solo 0.75x)
  - BossMechanicsListener Altar Rank I-III -> Datapack native `attack_damage` add_multiplied_base (+4%/+8%/+12%)
  - BossMechanicsListener Plague/Milk/Purify & TRIP_DUMMY DPS -> 100% Datapack
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"
MM_DROPS = ROOT / "plugin-config" / "MythicMobs" / "DropTables" / "trip_boss_drops.yml"
NS = "trip_monogatari"


def write_json(path: Path, data: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_fn(rel_path: str, lines: list[str]) -> None:
    p = DP / "function" / rel_path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


# Exact 20 Boss DropTables matching trip_boss_drops.yml & STATUS.md A5 (zero gameplay balance changes!)
# (mm_drop_id, slug, vi_name, [(loot_table_id, chance), ...])
BOSS_DROPS = [
    ("TRIP_DROP_REDSTONE_GOLEM", "redstone_golem", "Redstone Golem", [
        ("item/boss_trophy/redstone_golem", 1.0),
        ("item/weapon/redstone_fuse_hammer", 0.25),
        ("item/eye/corrupted_eye", 1.0),
    ]),
    ("TRIP_DROP_MEGA_KNIGHT", "mega_knight", "Mega Knight", [
        ("item/boss_trophy/mega_knight", 1.0),
        ("item/weapon/ironclad_counter_gauntlets", 0.25),
        ("item/eye/corrupted_eye", 1.0),
    ]),
    ("TRIP_DROP_MASTER_SAMURAI", "master_samurai", "Shogun", [
        ("item/boss_trophy/master_samurai", 1.0),
        ("item/weapon/shogun_muramasa", 0.25),
        ("item/eye/magical_eye", 1.0),
    ]),
    ("TRIP_DROP_ROYAL_GUARD", "royal_guard", "Royal Guard", [
        ("item/boss_trophy/royal_guard", 1.0),
        ("item/weapon/royal_guard_tyr_shield", 0.25),
    ]),
    ("TRIP_DROP_THE_IMMORTAL", "the_immortal", "The Immortal", [
        ("item/boss_trophy/the_immortal", 1.0),
        ("item/weapon/immortal_lichblade", 0.25),
        ("item/weapon/medusa_aegis_shield", 0.20),
        ("item/eye/undead_eye", 1.0),
    ]),
    ("TRIP_DROP_VOID_WORM", "void_worm", "Void Worm", [
        ("item/boss_trophy/void_worm", 1.0),
        ("item/weapon/astral_void_blade", 0.25),
        ("item/weapon/freya_celestial_bow", 0.20),
    ]),
    ("TRIP_DROP_WARPED_MOSCO", "warped_mosco", "Warped Mosco", [
        ("item/boss_trophy/warped_mosco", 1.0),
        ("item/weapon/hemolymph_bloodedge", 0.25),
        ("item/eye/cursed_eye", 1.0),
    ]),
    ("TRIP_DROP_FORSAKEN", "forsaken", "The Forsaken", [
        ("item/boss_trophy/forsaken", 1.0),
        ("item/weapon/forsaken_sculk_scythe", 0.25),
        ("item/eye/wither_eye", 1.0),
    ]),
    ("TRIP_DROP_TREMORZILLA", "tremorzilla", "Tremorzilla", [
        ("item/boss_trophy/tremorzilla", 1.0),
        ("item/weapon/tremor_creation_splitter", 0.25),
        ("item/eye/exotic_eye", 1.0),
    ]),
    ("TRIP_DROP_HULLBREAKER", "hullbreaker", "Hullbreaker", [
        ("item/boss_trophy/hullbreaker", 1.0),
        ("item/weapon/hullbreaker_abyssal_blade", 0.25),
        ("item/weapon/aegir_ocean_trident", 0.20),
        ("item/eye/guardian_eye", 1.0),
    ]),
    ("TRIP_DROP_LUXTRUCTOSAURUS", "luxtructosaurus", "Luxtructosaurus", [
        ("item/boss_trophy/luxtructosaurus", 1.0),
        ("item/weapon/lux_sunbreak_greatsword", 0.25),
        ("item/weapon/holy_well_aegis", 0.20),
        ("item/eye/nether_eye", 1.0),
    ]),
    ("TRIP_DROP_BLAZING_DEVIL", "blazing_devil", "Blazing Devil", [
        ("item/boss_trophy/blazing_devil", 1.0),
        ("item/weapon/blazing_demon_greataxe", 0.25),
        ("item/eye/nether_eye", 1.0),
    ]),
    ("TRIP_DROP_GRIMGAR_BUGBEAR", "grimgar_bugbear", "Grimgar", [
        ("item/boss_trophy/grimgar_bugbear", 1.0),
        ("item/weapon/grimgar_demonic_cleaver", 0.25),
        ("item/eye/evil_eye", 1.0),
    ]),
    ("TRIP_DROP_BLIGHTED_MARROW", "blighted_marrow", "Blighted Marrow", [
        ("item/boss_trophy/blighted_marrow", 1.0),
        ("item/weapon/marrow_plague_longsword", 0.25),
        ("item/weapon/medusa_aegis_shield", 0.20),
        ("item/eye/undead_eye", 1.0),
    ]),
    ("TRIP_DROP_MORBEX_FEARED", "morbex_feared", "Morbex", [
        ("item/boss_trophy/morbex_feared", 1.0),
        ("item/weapon/morbex_magi_scythe", 0.25),
        ("item/eye/undead_eye", 1.0),
    ]),
    ("TRIP_DROP_FAIR_CHALLENGER", "fair_challenger", "Fair Challenger", [
        ("item/boss_trophy/fair_challenger", 1.0),
        ("item/weapon/challenger_royal_greatsword", 0.25),
        ("item/weapon/holy_well_aegis", 0.15),
        ("item/eye/cold_eye", 1.0),
    ]),
    ("TRIP_DROP_MAGNETRON", "magnetron", "Magnetron", [
        ("item/boss_trophy/magnetron", 1.0),
        ("item/weapon/magnetron_mjolnir", 0.25),
        ("item/eye/lost_eye", 1.0),
    ]),
    ("TRIP_DROP_FARSEER", "farseer", "Farseer", [
        ("item/boss_trophy/farseer", 1.0),
        ("item/weapon/farseer_watcher_claymore", 0.25),
        ("item/weapon/freya_celestial_bow", 0.20),
        ("item/eye/cryptic_eye", 1.0),
    ]),
    ("TRIP_DROP_MIMIC", "mimic", "Mimic", [
        ("item/boss_trophy/mimic", 1.0),
        ("item/weapon/mimic_vampiric_needle", 0.25),
        ("item/artifact/random_artifact", 1.0),
        ("item/eye/rogue_eye", 1.0),
    ]),
    ("TRIP_DROP_WITCH_SISTER", "witch_sister", "Tam Tỷ Phù Thủy", [
        ("item/boss_trophy/witch_sister", 1.0),
        ("item/weapon/witch_coven_loki_staff", 0.25),
        ("item/eye/witch_eye", 1.0),
    ]),
]


def build_20_boss_drops() -> None:
    """Generate 20 canonical MC 26.3 Boss Drop Loot Tables + co-op functions + thin MythicMobs DropTable delegate."""
    mm_lines = [
        "# Trip Monogatari 20 Boss DropTables [MIGRATED TO DATAPACK — Wave 3]",
        "# All loot pools, chances & 450 EXP live in datapack/trip_monogatari/data/trip_monogatari/loot_table/boss_drop/*",
        "# Fixes <trigger.name> single-player/environmental death bug by distributing to participating survival players within 48b.",
        "",
    ]
    for mm_id, slug, vi_name, entries in BOSS_DROPS:
        pools = []
        for lt_id, chance in entries:
            pool: dict = {
                "rolls": 1,
                "entries": [
                    {
                        "type": "minecraft:loot_table",
                        "value": f"{NS}:{lt_id}",
                    }
                ],
            }
            if chance < 0.999:
                pool["condition"] = {
                    "type": "minecraft:random_chance",
                    "chance": chance,
                }
            pools.append(pool)
        write_json(DP / "loot_table" / "boss_drop" / f"{slug}.json", {"pools": pools})

        # Co-op safe drop function (runs at dying boss location in boss's dimension)
        write_fn(
            f"boss_system/drops/{slug}.mcfunction",
            [
                f"# Canonical Datapack Boss Drop — {vi_name} (co-op safe, 450 EXP)",
                f"execute as @a[distance=..48,gamemode=survival] run loot give @s loot {NS}:boss_drop/{slug}",
                "execute as @a[distance=..48,gamemode=survival] run xp add @s 450 points",
                # Fallback spawn on ground if killed without a survival player nearby (e.g., Creative QA test)
                f"execute unless entity @a[distance=..48,gamemode=survival] run loot spawn ~ ~0.5 ~ loot {NS}:boss_drop/{slug}",
                "playsound minecraft:ui.toast.challenge_complete player @a[distance=..48] ~ ~ ~ 0.9 1.15",
                "particle minecraft:totem_of_undying ~ ~1.2 ~ 0.8 0.8 0.8 0.18 45 force",
                f'tellraw @a[distance=..48] [{{"text":"✦ [CHIẾN LỢI PHẨM BOSS] ","color":"gold","bold":true}},{{"text":"Đã phát phần thưởng & 450 EXP hạ gục ","color":"gray"}},{{"text":"{vi_name}","color":"yellow","bold":true}},{{"text":"!","color":"green"}}]',
            ],
        )

        mm_lines += [
            f"{mm_id}:",
            "  Drops:",
            f'    - cmd{{cmd="execute at <caster.uuid> run function {NS}:boss_system/drops/{slug}"}} 1',
            "",
        ]

    MM_DROPS.write_text("\n".join(mm_lines).rstrip() + "\n", encoding="utf-8")


def build_boss_hp_scaling() -> None:
    """Datapack Dynamic Boss HP Scaling (STATUS.md B3 diminishing curve + World Boss Solo x0.75 HP)."""
    write_json(
        DP / "tags" / "entity_type" / "boss_entity_types.json",
        {
            "values": [
                "minecraft:iron_golem",
                "minecraft:vindicator",
                "minecraft:wither_skeleton",
                "minecraft:blaze",
                "minecraft:ravager",
                "minecraft:elder_guardian",
                "minecraft:evoker",
                "minecraft:witch",
                "minecraft:zombie",
            ]
        },
    )

    # Precompute exact ×1000 fixed-point multipliers for 4 tiers x N=1..10
    tier_params = {
        "mini": (0.35, 0.70, 1.00),
        "dungeon": (0.50, 0.72, 1.00),
        "raid": (0.55, 0.72, 1.00),
        "world": (0.65, 0.75, 0.75),  # STATUS.md F: World Boss Solo Factor N=1 -> 0.75x HP!
    }

    write_fn(
        "boss_system/scaling/tick_5s.mcfunction",
        [
            f"execute as @e[type=#{NS}:boss_entity_types,tag=trip_boss] at @s run function {NS}:boss_system/scaling/update_one",
        ],
    )

    update_lines = [
        "# Record initial base max_health once on first tick",
        "execute unless score @s tm.boss_base_hp matches 1.. store result score @s tm.boss_base_hp run attribute @s minecraft:max_health base get 1",
        "# Count nearby survival players within 48b and enforce high-water mark (1..10)",
        "scoreboard players set #near_p tm.misc 0",
        "execute as @a[distance=..48,gamemode=survival] run scoreboard players add #near_p tm.misc 1",
        "execute if score #near_p tm.misc matches 0 run scoreboard players set #near_p tm.misc 1",
        "execute if score #near_p tm.misc matches 11.. run scoreboard players set #near_p tm.misc 10",
        "execute unless score @s tm.boss_peak matches 1.. run scoreboard players operation @s tm.boss_peak = #near_p tm.misc",
        "execute if score #near_p tm.misc > @s tm.boss_peak run scoreboard players operation @s tm.boss_peak = #near_p tm.misc",
        # Skip if already scaled to current peak
        "execute if score @s tm.boss_scaled_n = @s tm.boss_peak run return 0",
        "scoreboard players operation @s tm.boss_scaled_n = @s tm.boss_peak",
        # Compute multiplier (×1000) from tier tag
        "scoreboard players set #mult tm.misc 1000",
        f"execute if entity @s[tag=tm.tier.mini] run function {NS}:boss_system/scaling/lut_mini",
        f"execute if entity @s[tag=tm.tier.dungeon] run function {NS}:boss_system/scaling/lut_dungeon",
        f"execute if entity @s[tag=tm.tier.raid] run function {NS}:boss_system/scaling/lut_raid",
        f"execute if entity @s[tag=tm.tier.world] run function {NS}:boss_system/scaling/lut_world",
        # Preserve current HP percentage before updating max_health
        "execute store result score #cur_hp tm.misc run data get entity @s Health 100",
        "execute store result score #old_max tm.misc run attribute @s minecraft:max_health base get 1",
        "execute if score #old_max tm.misc matches ..0 run scoreboard players set #old_max tm.misc 1",
        "scoreboard players operation #hp_pct tm.misc = #cur_hp tm.misc",
        "scoreboard players operation #hp_pct tm.misc /= #old_max tm.misc",
        # new_max = base_hp * mult / 1000
        "scoreboard players set #c1000 tm.misc 1000",
        "scoreboard players operation #new_max tm.misc = @s tm.boss_base_hp",
        "scoreboard players operation #new_max tm.misc *= #mult tm.misc",
        "scoreboard players operation #new_max tm.misc /= #c1000 tm.misc",
        # new_hp = new_max * hp_pct / 100 (clamped >= 1)
        "scoreboard players set #c100 tm.misc 100",
        "scoreboard players operation #new_hp tm.misc = #new_max tm.misc",
        "scoreboard players operation #new_hp tm.misc *= #hp_pct tm.misc",
        "scoreboard players operation #new_hp tm.misc /= #c100 tm.misc",
        "execute if score #new_hp tm.misc matches ..0 run scoreboard players set #new_hp tm.misc 1",
        f"data modify storage {NS}:temp boss_scale set value {{}}",
        f"execute store result storage {NS}:temp boss_scale.max int 1 run scoreboard players get #new_max tm.misc",
        f"execute store result storage {NS}:temp boss_scale.hp float 1.0 run scoreboard players get #new_hp tm.misc",
        f"function {NS}:boss_system/scaling/apply_macro with storage {NS}:temp boss_scale",
    ]
    write_fn("boss_system/scaling/update_one.mcfunction", update_lines)

    write_fn(
        "boss_system/scaling/apply_macro.mcfunction",
        [
            "$attribute @s minecraft:max_health base set $(max)",
            "$data modify entity @s Health set value $(hp)f",
        ],
    )

    for tier, (a, b, solo_mult) in tier_params.items():
        lut_lines = []
        for n in range(1, 11):
            mult = solo_mult if n == 1 else (1.0 + a * math.pow(n - 1, b))
            m1000 = int(round(mult * 1000))
            lut_lines.append(f"execute if score @s tm.boss_peak matches {n} run scoreboard players set #mult tm.misc {m1000}")
        write_fn(f"boss_system/scaling/lut_{tier}.mcfunction", lut_lines)


def build_altar_rank() -> None:
    """Altar Rank I-III (+4%/+8%/+12% native attack_damage) in pure Datapack + Dialog."""
    for rank in (1, 2, 3):
        bonus = round(rank * 0.04, 2)
        roman = ["", "I", "II", "III"][rank]
        write_json(
            DP / "item_modifier" / f"altar_rank_{rank}.json",
            {
                "type": "minecraft:sequence",
                "functions": [
                    {
                        "type": "minecraft:set_custom_data",
                        "tag": {f"{NS}:altar_rank": rank},
                    },
                    {
                        "type": "minecraft:set_attributes",
                        "replace": False,
                        "modifiers": [
                            {
                                "id": f"{NS}:altar_rank_bonus",
                                "attribute": "minecraft:attack_damage",
                                "amount": bonus,
                                "operation": "add_multiplied_base",
                                "slot": "mainhand",
                            }
                        ],
                    },
                    {
                        "type": "minecraft:set_lore",
                        "entity": "this",
                        "mode": "append",
                        "lore": [
                            {
                                "text": f"✦ Rank Bàn Tế {roman} (+{int(bonus * 100)}% Sát Thương)",
                                "color": "gold",
                                "italic": False,
                            }
                        ],
                    },
                ],
            },
        )

    # Decrement offhand stack by exactly 1 (never wipes stacks of 2..64 Boss Trophies!)
    write_json(
        DP / "item_modifier" / "consume_one.json",
        {
            "type": "minecraft:set_count",
            "count": -1,
            "add": True,
        },
    )

    write_fn(
        "boss_system/altar_rank/handle_trigger.mcfunction",
        [
            f"execute if score @s tm_rank matches 1 run dialog show @s {NS}:altar_rank",
            f"execute if score @s tm_rank matches 2 run function {NS}:boss_system/altar_rank/upgrade",
            "scoreboard players set @s tm_rank 0",
            "scoreboard players enable @s tm_rank",
        ],
    )

    write_fn(
        "boss_system/altar_rank/upgrade.mcfunction",
        [
            # Strictly require Boss item in mainhand (NOT an Artifact) and Boss Trophy in offhand
            f'execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:is_boss_weapon":true}}] run tellraw @s [{{"text":"[Rank Bàn Tế] ","color":"red"}},{{"text":"Tay chính phải cầm Vũ Khí / Pháp Khí / Di Vật Boss!","color":"yellow"}}]',
            f'execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:is_boss_weapon":true}}] run return 0',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:is_artifact":true}}] run tellraw @s [{{"text":"[Rank Bàn Tế] ","color":"red"}},{{"text":"16 Cổ Vật (Artifacts) không áp dụng nâng Rank Bàn Tế!","color":"yellow"}}]',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:is_artifact":true}}] run return 0',
            f'execute unless items entity @s weapon.offhand *[minecraft:custom_data~{{"{NS}:boss_trophy":true}}] run tellraw @s [{{"text":"[Rank Bàn Tế] ","color":"red"}},{{"text":"Tay phụ phải cầm 1 Chiến Lợi Phẩm Boss (Boss Trophy) để làm nguyên liệu nâng Rank!","color":"yellow"}}]',
            f'execute unless items entity @s weapon.offhand *[minecraft:custom_data~{{"{NS}:boss_trophy":true}}] run return 0',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:altar_rank":3}}] run tellraw @s [{{"text":"[Rank Bàn Tế] ","color":"gold"}},{{"text":"Trang bị này đã đạt mức tối đa Rank III (+12% DMG)!","color":"yellow"}}]',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:altar_rank":3}}] run return 0',
            # Determine next rank (0->1, 1->2, 2->3)
            "scoreboard players set #next_r tm.misc 1",
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:altar_rank":1}}] run scoreboard players set #next_r tm.misc 2',
            f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:altar_rank":2}}] run scoreboard players set #next_r tm.misc 3',
            f"execute if score #next_r tm.misc matches 1 run item modify entity @s weapon.mainhand {NS}:altar_rank_1",
            f"execute if score #next_r tm.misc matches 2 run item modify entity @s weapon.mainhand {NS}:altar_rank_2",
            f"execute if score #next_r tm.misc matches 3 run item modify entity @s weapon.mainhand {NS}:altar_rank_3",
            # Consume exactly 1 Trophy from offhand (preserves remaining stack!)
            f"item modify entity @s weapon.offhand {NS}:consume_one",
            "playsound minecraft:block.anvil.use player @s ~ ~ ~ 0.9 1.25",
            "playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.8 1.3",
            "particle minecraft:enchant ~ ~1.2 ~ 0.5 0.5 0.5 0.1 30",
            'tellraw @s [{"text":"✦ [Rank Bàn Tế] ","color":"gold","bold":true},{"text":"Đã nâng trang bị lên Rank ","color":"green"},{"score":{"name":"#next_r","objective":"tm.misc"},"color":"aqua","bold":true},{"text":"/3 (+4% DMG/cấp)!","color":"green"}]',
        ],
    )

    write_json(
        DP / "dialog" / "altar_rank.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "⚒ Nâng Cấp Rank Bàn Tế I–III (Datapack 26.3)", "color": "gold", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Cầm Vũ Khí / Pháp Khí / Di Vật Boss ở tay chính và 1 Chiến Lợi Phẩm Boss (Trophy) ở tay phụ để nâng tối đa Rank III (+4% sát thương mỗi cấp, không áp dụng cho 16 Cổ Vật).",
                        "color": "gray",
                    },
                }
            ],
            "columns": 1,
            "actions": [
                {
                    "label": {"text": "⚒ Nâng Rank Trang Bị Đang Cầm (+4% DMG)", "color": "green"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_rank set 2"},
                },
                {
                    "label": {"text": "⬅ Quay Lại Bàn Tế Rèn", "color": "gray"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 50"},
                },
            ],
        },
    )


def build_plague_and_dummy() -> None:
    """Blighted Marrow 5-stack Plague + Milk/Purify Cleanse & TRIP_DUMMY Live 5s DPS Meter."""
    write_json(
        DP / "advancement" / "event" / "milk_cleanse_plague.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "drank_milk": {
                    "trigger": "minecraft:consume_item",
                    "conditions": {"item": {"items": "minecraft:milk_bucket"}},
                }
            },
            "rewards": {"function": f"{NS}:boss_system/plague/cleanse"},
        },
    )
    write_fn(
        "boss_system/plague/apply_stack.mcfunction",
        [
            "# Invoked by Blighted Marrow melee/skills -> increments Datapack Plague stacks (1..5, 12s = 240t expiry)",
            "execute store result score #now tm.misc run time query gametime",
            "execute if score #now tm.misc >= @s tm.plague_exp run scoreboard players set @s tm.plague 0",
            "execute if score @s tm.plague matches ..4 run scoreboard players add @s tm.plague 1",
            "scoreboard players operation @s tm.plague_exp = #now tm.misc",
            "scoreboard players add @s tm.plague_exp 240",
            "scoreboard players set @s tm.hud_alert_cd 2",
            'title @s actionbar [{"text":"☣ Ôn Dịch: ","color":"green","bold":true},{"score":{"name":"@s","objective":"tm.plague"},"color":"red","bold":true},{"text":"/5 (Uống Sữa hoặc đứng Vùng Thanh Tẩy để xóa!)","color":"yellow"}]',
        ],
    )
    write_fn(
        "boss_system/plague/cleanse.mcfunction",
        [
            f"advancement revoke @s only {NS}:event/milk_cleanse_plague",
            "execute unless score @s tm.plague matches 1.. run return 0",
            "scoreboard players set @s tm.plague 0",
            "effect clear @s minecraft:poison",
            "effect clear @s minecraft:wither",
            "effect clear @s minecraft:weakness",
            "particle minecraft:end_rod ~ ~1.0 ~ 0.4 0.6 0.4 0.05 18",
            "playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 0.7 1.5",
            'title @s actionbar [{"text":"✦ Đã thanh tẩy toàn bộ tầng Ôn Dịch!","color":"green","bold":true}]',
            "scoreboard players set @s tm.hud_alert_cd 2",
        ],
    )
    write_fn(
        "boss_system/plague/tick_1s.mcfunction",
        [
            "execute unless score @s tm.plague matches 1.. run return 0",
            "execute store result score #now tm.misc run time query gametime",
            "execute if score #now tm.misc >= @s tm.plague_exp run scoreboard players set @s tm.plague 0",
            "execute if entity @e[type=minecraft:shulker,tag=trip_purify_beacon,distance=..3.5] run function trip_monogatari:boss_system/plague/cleanse",
            "execute if score @s tm.plague matches 1..2 run effect give @s minecraft:poison 2 0 true",
            "execute if score @s tm.plague matches 3..4 run effect give @s minecraft:poison 2 1 true",
            "execute if score @s tm.plague matches 5.. run effect give @s minecraft:weakness 3 0 true",
            "execute if score @s tm.plague matches 5.. run effect give @s minecraft:wither 3 0 true",
        ],
    )

    # Training Dummy (/trigger tm_dummy: 1=spawn, 2=clear)
    write_fn(
        "boss_system/dummy/handle_trigger.mcfunction",
        [
            f"execute if score @s tm_dummy matches 1 at @s run function {NS}:boss_system/dummy/spawn",
            f"execute if score @s tm_dummy matches 2 at @s run function {NS}:boss_system/dummy/clear",
            "scoreboard players set @s tm_dummy 0",
            "scoreboard players enable @s tm_dummy",
        ],
    )
    write_fn(
        "boss_system/dummy/spawn.mcfunction",
        [
            'summon minecraft:iron_golem ^ ^ ^2.5 {NoAI:1b,Silent:1b,PersistenceRequired:1b,Tags:["trip_dummy"],CustomName:{"text":"[TRIP_DUMMY] Hình Nhân Đo DPS","color":"gold","bold":true},CustomNameVisible:1b,attributes:[{id:"minecraft:max_health",base:100000.0d},{id:"minecraft:knockback_resistance",base:1.0d}]}',
            "execute as @n[type=minecraft:iron_golem,tag=trip_dummy,distance=..6] run data modify entity @s Health set value 100000.0f",
            'tellraw @s [{"text":"✦ [TRIP_DUMMY] ","color":"gold","bold":true},{"text":"Đã triệu hồi Hình Nhân Đo DPS! Đánh thử để xem DPS trượt 5s — gõ /trigger tm_dummy set 2 để dọn.","color":"green"}]',
        ],
    )
    write_fn(
        "boss_system/dummy/clear.mcfunction",
        [
            "kill @e[type=minecraft:iron_golem,tag=trip_dummy,distance=..32]",
            'tellraw @s [{"text":"✦ [TRIP_DUMMY] ","color":"gold"},{"text":"Đã dọn sạch Hình Nhân Đo DPS gần đây.","color":"yellow"}]',
        ],
    )
    write_fn(
        "boss_system/dummy/tick_1s.mcfunction",
        [
            f"execute as @e[type=minecraft:iron_golem,tag=trip_dummy] at @s run function {NS}:boss_system/dummy/measure_one",
        ],
    )
    write_fn(
        "boss_system/dummy/measure_one.mcfunction",
        [
            # Shift 5-second ring buffer
            "scoreboard players operation @s tm.d_h5 = @s tm.d_h4",
            "scoreboard players operation @s tm.d_h4 = @s tm.d_h3",
            "scoreboard players operation @s tm.d_h3 = @s tm.d_h2",
            "scoreboard players operation @s tm.d_h2 = @s tm.d_h1",
            # Read damage taken in last 1s (100000 - Health)
            "execute store result score #hp tm.misc run data get entity @s Health 1",
            "scoreboard players set #dmg1s tm.misc 100000",
            "scoreboard players operation #dmg1s tm.misc -= #hp tm.misc",
            "execute if score #dmg1s tm.misc matches ..-1 run scoreboard players set #dmg1s tm.misc 0",
            "scoreboard players operation @s tm.d_h1 = #dmg1s tm.misc",
            # Heal dummy back to 100,000 HP
            "execute if score #dmg1s tm.misc matches 1.. run data modify entity @s Health set value 100000.0f",
            # Rolling 5s sum & DPS
            "scoreboard players operation #sum5 tm.misc = @s tm.d_h1",
            "scoreboard players operation #sum5 tm.misc += @s tm.d_h2",
            "scoreboard players operation #sum5 tm.misc += @s tm.d_h3",
            "scoreboard players operation #sum5 tm.misc += @s tm.d_h4",
            "scoreboard players operation #sum5 tm.misc += @s tm.d_h5",
            "execute unless score #sum5 tm.misc matches 1.. run return 0",
            "scoreboard players set #c5 tm.misc 5",
            "scoreboard players operation #dps tm.misc = #sum5 tm.misc",
            "scoreboard players operation #dps tm.misc /= #c5 tm.misc",
            "execute if score #dps tm.misc matches ..0 run scoreboard players set #dps tm.misc 1",
            "scoreboard players set #ttk tm.misc 2500",
            "scoreboard players operation #ttk tm.misc /= #dps tm.misc",
            "scoreboard players set @a[distance=..12] tm.hud_alert_cd 2",
            'title @a[distance=..12] actionbar [{"text":"⚔ DPS (5s): ","color":"gold","bold":true},{"score":{"name":"#dps","objective":"tm.misc"},"color":"green","bold":true},{"text":"/s  |  Tổng 5s: ","color":"gray"},{"score":{"name":"#sum5","objective":"tm.misc"},"color":"aqua"},{"text":"  |  TTK T4 (2500 HP): ~","color":"gray"},{"score":{"name":"#ttk","objective":"tm.misc"},"color":"yellow"},{"text":"s","color":"yellow"}]',
        ],
    )


def tag_boss_mobs_in_mm() -> None:
    """Idempotently attach `trip_boss` + tier tags (`tm.tier.*`) on ~onSpawn for all 22 TRIP_BOSS_* mobs."""
    mm_mobs_dir = ROOT / "plugin-config" / "MythicMobs" / "Mobs"
    tier_map = {
        "TRIP_BOSS_MIMIC": "mini",
        "TRIP_BOSS_ROYAL_GUARD": "mini",
        "TRIP_BOSS_WITCH_KAIDAIA": "mini",
        "TRIP_BOSS_WITCH_MALIFICAIA": "mini",
        "TRIP_BOSS_WITCH_SYLVANAIA": "mini",
        "TRIP_BOSS_FAIR_CHALLENGER": "mini",
        "TRIP_BOSS_FARSEER": "mini",
        "TRIP_BOSS_MAGNETRON": "mini",
        "TRIP_BOSS_THE_IMMORTAL": "dungeon",
        "TRIP_BOSS_GRIMGAR": "dungeon",
        "TRIP_BOSS_MORBEX": "dungeon",
        "TRIP_BOSS_BLIGHTED_MARROW": "dungeon",
        "TRIP_BOSS_BLAZING_DEVIL": "dungeon",
        "TRIP_BOSS_THE_FORSAKEN": "dungeon",
        "TRIP_BOSS_MEGA_KNIGHT": "raid",
        "TRIP_BOSS_REDSTONE_GOLEM": "raid",
        "TRIP_BOSS_SHOGUN": "raid",
        "TRIP_BOSS_WARPED_MOSCO": "world",
        "TRIP_BOSS_HULLBREAKER": "world",
        "TRIP_BOSS_TREMORZILLA": "world",
        "TRIP_BOSS_VOID_WORM": "world",
        "TRIP_BOSS_LUXTRUCTOSAURUS": "world",
    }
    for yml_path in sorted(mm_mobs_dir.glob("*.yml")):
        lines = yml_path.read_text(encoding="utf-8").splitlines()
        out: list[str] = []
        current_mob: str | None = None
        i = 0
        while i < len(lines):
            line = lines[i]
            if line and not line.startswith(" ") and not line.startswith("#") and line.endswith(":"):
                current_mob = line[:-1].strip()
            out.append(line)
            if line.strip() == "Skills:" and current_mob in tier_map:
                tier = tier_map[current_mob]
                tag_boss_line = '    - command{c="tag <caster.uuid> add trip_boss"} @Self ~onSpawn'
                tag_tier_line = f'    - command{{c="tag <caster.uuid> add tm.tier.{tier}"}} @Self ~onSpawn'
                # Look ahead to avoid duplicate insertion
                window = "\n".join(lines[i + 1 : i + 6])
                if "add trip_boss" not in window:
                    out.append(tag_boss_line)
                if f"add tm.tier.{tier}" not in window:
                    out.append(tag_tier_line)
            i += 1
        yml_path.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")


def build_party_rewards() -> None:
    """Paper selects the contributor and UTC tier. The datapack owns payment."""
    for tier, xp in (("full", 300), ("half", 150), ("quarter", 75)):
        write_fn(f"boss_system/party/{tier}.mcfunction", [
            "execute unless entity @s[gamemode=!spectator,gamemode=!creative] run return 0",
            f"experience add @s {xp} points",
            f'tellraw @s {{"text":"✦ [Thưởng tổ đội] Bạn nhận {xp} EXP từ đóng góp cá nhân.","color":"aqua"}}',
        ])


def main() -> int:
    build_party_rewards()
    build_20_boss_drops()
    build_boss_hp_scaling()
    build_altar_rank()
    build_plague_and_dummy()
    tag_boss_mobs_in_mm()
    print("[Wave 3] Generated 20 Boss DropTables + Dynamic HP Scaling + Altar Rank I-III + Plague + Dummy DPS + MM Tags.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
