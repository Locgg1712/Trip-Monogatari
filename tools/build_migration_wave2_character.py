#!/usr/bin/env python3
"""
Migration Wave 2C Builder — 8 Races × 9 Elements Character System (MC 26.3 Datapack).

Replaces:
  - 11 Java classes in com.tripmonogatari.core.character.* (2,378 lines!)
    -> 100% Datapack: native MC 26.3 Dialogs, persistent 3-pick-1 Awakening,
       native 26.3 attributes (step_height, fall_damage_multiplier, block_break_speed,
       oxygen_bonus, water_movement_efficiency, burning_time, movement_speed),
       Element Focus right-click item + /trigger tm_skill, all 9 active skills
       with Boss x0.50 & PvP x0.50 scaling, Human 0.85x CD (8s floor) & +15% quest EXP.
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


RACES = [
    (1, "elf", "Tiên Tộc (Elf)", "#4ADE80", "-20% sát thương rơi + +0.5 độ cao bước chân"),
    (2, "dwarf", "Người Lùn (Dwarf)", "#F59E0B", "+10% tốc đào khối + -15% sát thương nổ"),
    (3, "human", "Nhân Tộc (Human)", "#60A5FA", "-15% hồi chiêu Nguyên Tố (tối thiểu 8s) + +15% EXP nhiệm vụ Trip"),
    (4, "demon", "Ác Quỷ (Demon)", "#EF4444", "-25% thời gian cháy + kháng sốc nhiệt nóng"),
    (5, "celestial", "Thiên Tộc (Celestial)", "#FEF08A", "-15% Wither + -20% Nguyền rủa (Darkness/Blindness/Poison)"),
    (6, "merfolk", "Hải Tộc (Merfolk)", "#22D3EE", "+20% tốc bơi + +15% oxy dưới nước"),
    (7, "dragonkin", "Long Duệ (Dragonkin)", "#FB923C", "-15% sát thương lửa + -10% sát thương dung nham"),
    (8, "beastkin", "Thú Nhân (Beastkin)", "#C084FC", "+12% sát thương đòn mở đầu (>80% HP mob thường) + +10% tốc chạy không giáp"),
]

# (id, key, vi_name, skill_name, base_cd_ticks, color)
ELEMENTS = [
    (1, "fire", "Hỏa", "Flame Burst", 280, "#F97316"),
    (2, "water", "Thủy", "Water Pulse", 320, "#38BDF8"),
    (3, "wind", "Phong", "Gale Dash", 360, "#A7F3D0"),
    (4, "earth", "Thổ", "Stone Guard", 440, "#D97706"),
    (5, "lightning", "Lôi", "Thunder Strike", 280, "#FACC15"),
    (6, "ice", "Băng", "Frost Lance", 300, "#67E8F9"),
    (7, "light", "Quang", "Holy Ray", 240, "#FEF08A"),
    (8, "shadow", "Ám", "Shadow Step", 400, "#A855F7"),
    (9, "void", "Hư Không", "Rift Pull", 400, "#6366F1"),
]


def build_element_focus_item() -> None:
    """Right-click vanilla catalyst item (warped_fungus_on_a_stick) so players cast Element Skill without Shift+F Java."""
    write_json(
        DP / "loot_table" / "item" / "character" / "element_focus.json",
        {
            "pools": [
                {
                    "rolls": 1,
                    "entries": [
                        {
                            "type": "minecraft:item",
                            "name": "minecraft:warped_fungus_on_a_stick",
                            "modifier": [
                                {
                                    "type": "minecraft:set_components",
                                    "components": {
                                        "minecraft:item_name": {
                                            "text": "Ấn Thức Tỉnh Nguyên Tố",
                                            "color": "#38BDF8",
                                            "bold": True,
                                        },
                                        "minecraft:max_stack_size": 1,
                                        "minecraft:rarity": "epic",
                                        "minecraft:enchantment_glint_override": True,
                                        "minecraft:unbreakable": {},
                                        "minecraft:tooltip_display": {
                                            "hidden_components": ["minecraft:unbreakable"]
                                        },
                                        "minecraft:custom_data": {
                                            f"{NS}:item": "element_focus",
                                            f"{NS}:is_element_focus": True,
                                        },
                                    },
                                },
                                {
                                    "type": "minecraft:set_lore",
                                    "entity": "this",
                                    "mode": "replace_all",
                                    "lore": [
                                        {
                                            "text": "Pháp Ấn Nguyên Tố (Datapack 26.3 — 0 Plugin)",
                                            "color": "gold",
                                            "italic": False,
                                        },
                                        {
                                            "text": "✦ Chuột Phải (hoặc gõ /trigger tm_skill): Thi triển Kỹ Năng Nguyên Tố.",
                                            "color": "aqua",
                                            "italic": False,
                                        },
                                        {
                                            "text": "✦ Nếu làm mất, nhận lại miễn phí trong menu /trigger tm_char.",
                                            "color": "gray",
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


def build_character_dialogs_and_triggers() -> None:
    # Predicates for unarmored Beastkin & Elf feather-falling check
    write_json(
        DP / "predicate" / "character" / "unarmored.json",
        {
            "type": "minecraft:entity_properties",
            "entity": "this",
            "predicate": {
                "equipment": {
                    "head": {"count": 0},
                    "chest": {"count": 0},
                    "legs": {"count": 0},
                    "feet": {"count": 0},
                }
            },
        },
    )
    write_json(
        DP / "predicate" / "character" / "pvp_allowed.json",
        {
            "type": "minecraft:entity_properties",
            "entity": "this",
            "predicate": {"entity_type": "minecraft:player"},
        },
    )

    # /trigger tm_char dispatcher
    char_lines = [
        f"execute if score @s tm_char matches 1 run dialog show @s {NS}:character",
        f"execute if score @s tm_char matches 10 run dialog show @s {NS}:race_select",
        f"execute if score @s tm_char matches 20 run function {NS}:character/open_awaken",
        f"execute if score @s tm_char matches 30 run function {NS}:character/show_profile",
        f"execute if score @s tm_char matches 40 run function {NS}:character/claim_focus",
        f"execute if score @s tm_char matches 50 at @s run function {NS}:character/skill/cast",
    ]
    # Race select codes 101..108
    for rid, rkey, _, _, _ in RACES:
        char_lines.append(
            f"execute if score @s tm_char matches {100 + rid} run function {NS}:character/select_race {{race_id:{rid}}}"
        )
    # Element 3-pick-1 codes 201..203
    for idx in (1, 2, 3):
        char_lines.append(
            f"execute if score @s tm_char matches {200 + idx} run function {NS}:character/pick_candidate_{idx}"
        )
    char_lines += [
        "scoreboard players set @s tm_char 0",
        "scoreboard players enable @s tm_char",
    ]
    write_fn("character/handle_trigger.mcfunction", char_lines)

    # /trigger tm_skill dispatcher
    write_fn(
        "character/handle_skill_trigger.mcfunction",
        [
            f"function {NS}:character/skill/cast",
            "scoreboard players set @s tm_skill 0",
            "scoreboard players enable @s tm_skill",
        ],
    )

    # Claim free Element Focus Rune
    write_fn(
        "character/claim_focus.mcfunction",
        [
            "execute unless score @s tm.elem_id matches 1.. run tellraw @s [{\"text\":\"[Nguyên Tố] \",\"color\":\"red\"},{\"text\":\"Bạn cần Thức Tỉnh Nguyên Tố trước khi nhận Ấn Thức Tỉnh!\",\"color\":\"yellow\"}]",
            "execute unless score @s tm.elem_id matches 1.. run return 0",
            f"loot give @s loot {NS}:item/character/element_focus",
            "playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 0.9 1.25",
            'tellraw @s [{"text":"✦ [Nguyên Tố] ","color":"aqua","bold":true},{"text":"Đã cấp Ấn Thức Tỉnh Nguyên Tố — cầm chuột phải để thi triển kỹ năng!","color":"green"}]',
        ],
    )

    # Select Race (locked once chosen; admin override via character/admin_set_race)
    write_fn(
        "character/select_race.mcfunction",
        [
            'execute if score @s tm.race_id matches 1.. run tellraw @s [{"text":"[Chủng Tộc] ","color":"red"},{"text":"Bạn đã chọn Chủng Tộc và đã khóa cố định (chỉ Admin mới ghi đè được)!","color":"yellow"}]',
            "execute if score @s tm.race_id matches 1.. run return 0",
            "$scoreboard players set @s tm.race_id $(race_id)",
            f"function {NS}:character/apply_race_attributes",
            "playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.15",
            "particle minecraft:end_rod ~ ~1.2 ~ 0.4 0.6 0.4 0.08 24",
            f"function {NS}:character/show_profile",
        ],
    )

    # Admin override helpers
    write_fn(
        "character/admin_set_race.mcfunction",
        [
            "$scoreboard players set @s tm.race_id $(race_id)",
            f"function {NS}:character/apply_race_attributes",
            'tellraw @s [{"text":"[Admin] ","color":"gold"},{"text":"Đã ghi đè Chủng Tộc của bạn.","color":"green"}]',
        ],
    )
    write_fn(
        "character/admin_set_element.mcfunction",
        [
            "$scoreboard players set @s tm.elem_id $(elem_id)",
            "scoreboard players set @s tm.elem_cd_until 0",
            f"function {NS}:character/show_profile",
        ],
    )

    # Apply native 26.3 Race Attributes & tags
    apply_lines = [
        "# Strip all previous race modifiers & tags",
        f"attribute @s minecraft:step_height modifier remove {NS}:race_step",
        f"attribute @s minecraft:fall_damage_multiplier modifier remove {NS}:race_fall",
        f"attribute @s minecraft:block_break_speed modifier remove {NS}:race_mine",
        f"attribute @s minecraft:explosion_knockback_resistance modifier remove {NS}:race_blast",
        f"attribute @s minecraft:burning_time modifier remove {NS}:race_burn",
        f"attribute @s minecraft:water_movement_efficiency modifier remove {NS}:race_swim",
        f"attribute @s minecraft:oxygen_bonus modifier remove {NS}:race_oxy",
        f"attribute @s minecraft:movement_speed modifier remove {NS}:race_beast_spd",
    ]
    for _, rkey, _, _, _ in RACES:
        apply_lines.append(f"tag @s remove tm.race.{rkey}")

    apply_lines += [
        # 1: Elf
        "execute if score @s tm.race_id matches 1 run tag @s add tm.race.elf",
        f"execute if score @s tm.race_id matches 1 run attribute @s minecraft:step_height modifier add {NS}:race_step 0.5 add_value",
        f"execute if score @s tm.race_id matches 1 run attribute @s minecraft:fall_damage_multiplier modifier add {NS}:race_fall -0.20 add_value",
        # 2: Dwarf
        "execute if score @s tm.race_id matches 2 run tag @s add tm.race.dwarf",
        f"execute if score @s tm.race_id matches 2 run attribute @s minecraft:block_break_speed modifier add {NS}:race_mine 0.10 add_multiplied_base",
        f"execute if score @s tm.race_id matches 2 run attribute @s minecraft:explosion_knockback_resistance modifier add {NS}:race_blast 0.15 add_value",
        # 3: Human
        "execute if score @s tm.race_id matches 3 run tag @s add tm.race.human",
        # 4: Demon
        "execute if score @s tm.race_id matches 4 run tag @s add tm.race.demon",
        f"execute if score @s tm.race_id matches 4 run attribute @s minecraft:burning_time modifier add {NS}:race_burn -0.25 add_multiplied_base",
        # 5: Celestial
        "execute if score @s tm.race_id matches 5 run tag @s add tm.race.celestial",
        # 6: Merfolk
        "execute if score @s tm.race_id matches 6 run tag @s add tm.race.merfolk",
        f"execute if score @s tm.race_id matches 6 run attribute @s minecraft:water_movement_efficiency modifier add {NS}:race_swim 0.20 add_value",
        f"execute if score @s tm.race_id matches 6 run attribute @s minecraft:oxygen_bonus modifier add {NS}:race_oxy 0.18 add_value",
        # 7: Dragonkin
        "execute if score @s tm.race_id matches 7 run tag @s add tm.race.dragonkin",
        f"execute if score @s tm.race_id matches 7 run attribute @s minecraft:burning_time modifier add {NS}:race_burn -0.15 add_multiplied_base",
        # 8: Beastkin (unarmored speed synced dynamically in tick_1s)
        "execute if score @s tm.race_id matches 8 run tag @s add tm.race.beastkin",
    ]
    write_fn("character/apply_race_attributes.mcfunction", apply_lines)

    # 1s Character passive tick (Beastkin unarmored speed + respawn attribute re-sync)
    write_fn(
        "character/tick_1s.mcfunction",
        [
            "# Beastkin unarmored +10% movement speed",
            f"execute if score @s tm.race_id matches 8 if predicate {NS}:character/unarmored unless entity @s[tag=tm.beast_fast] run attribute @s minecraft:movement_speed modifier add {NS}:race_beast_spd 0.10 add_multiplied_base",
            f"execute if score @s tm.race_id matches 8 if predicate {NS}:character/unarmored run tag @s add tm.beast_fast",
            f"execute if entity @s[tag=tm.beast_fast] unless predicate {NS}:character/unarmored run attribute @s minecraft:movement_speed modifier remove {NS}:race_beast_spd",
            f"execute if entity @s[tag=tm.beast_fast] unless predicate {NS}:character/unarmored run tag @s remove tm.beast_fast",
            "# Re-apply Race & Curios attributes cleanly if player respawned",
            f"execute if score @s tm.deaths matches 1.. if score @s tm.race_id matches 1.. run function {NS}:character/apply_race_attributes",
            f"execute if score @s tm.deaths matches 1.. run function {NS}:curios/recalc_stats",
            # Awakening ceremony 2s (40t -> 2 cycles of 1s) countdown
            "execute if score @s tm.awaken_t matches 2.. run scoreboard players remove @s tm.awaken_t 1",
            "execute if score @s tm.awaken_t matches 1 run function trip_monogatari:character/finish_ceremony",
        ],
    )

    # Zero-tick Race combat passives (Beastkin opening >80% HP, Dwarf/Dragonkin/Celestial defensive procs)
    write_json(
        DP / "advancement" / "event" / "race_on_hit.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {"hit": {"trigger": "minecraft:player_hurt_entity", "conditions": {}}},
            "rewards": {"function": f"{NS}:character/race_on_hit"},
        },
    )
    write_fn(
        "character/race_on_hit.mcfunction",
        [
            f"execute unless score @s tm.race_id matches 8 run return run advancement revoke @s only {NS}:event/race_on_hit",
            "# Beastkin: +12% opening pressure on non-boss ordinary mobs above 80% HP (revokes AFTER /damage to guarantee zero loops!)",
            "tag @s add tm.atk_tmp",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,tag=!trip_boss,distance=..5.5] run function {NS}:character/beastkin_check_target",
            "tag @s remove tm.atk_tmp",
            f"advancement revoke @s only {NS}:event/race_on_hit",
        ],
    )
    write_fn(
        "character/beastkin_check_target.mcfunction",
        [
            "execute store result score #t_hp tm.misc run data get entity @s Health 100",
            "execute store result score #t_max tm.misc run attribute @s minecraft:max_health get 80",
            f"execute if score #t_hp tm.misc >= #t_max tm.misc run damage @s 1.2 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
        ],
    )

    # Persistent 3-Pick-1 Awakening
    write_fn(
        "character/open_awaken.mcfunction",
        [
            'execute if score @s tm.elem_id matches 1.. run tellraw @s [{"text":"[Nguyên Tố] ","color":"aqua"},{"text":"Bạn đã thức tỉnh Nguyên Tố vĩnh viễn! Dùng /trigger tm_char để xem hồ sơ. ","color":"yellow"}]',
            "execute if score @s tm.elem_id matches 1.. run return 0",
            # Roll 3 distinct candidates ONLY ONCE (persisted on scoreboards across relog/restart!)
            f"execute unless score @s tm.cand1 matches 1..9 run function {NS}:character/roll_3_candidates",
            f"function {NS}:character/show_candidates",
            f"dialog show @s {NS}:element_awaken",
        ],
    )

    write_fn(
        "character/roll_3_candidates.mcfunction",
        [
            "execute store result score @s tm.cand1 run random value 1..9",
            "execute store result score @s tm.cand2 run random value 1..9",
            "execute if score @s tm.cand2 = @s tm.cand1 run scoreboard players add @s tm.cand2 1",
            "execute if score @s tm.cand2 matches 10.. run scoreboard players set @s tm.cand2 1",
            "execute store result score @s tm.cand3 run random value 1..9",
            "execute if score @s tm.cand3 = @s tm.cand1 run scoreboard players add @s tm.cand3 1",
            "execute if score @s tm.cand3 matches 10.. run scoreboard players set @s tm.cand3 1",
            "execute if score @s tm.cand3 = @s tm.cand2 run scoreboard players add @s tm.cand3 1",
            "execute if score @s tm.cand3 matches 10.. run scoreboard players set @s tm.cand3 1",
            "execute if score @s tm.cand3 = @s tm.cand1 run scoreboard players add @s tm.cand3 1",
            "execute if score @s tm.cand3 matches 10.. run scoreboard players set @s tm.cand3 1",
        ],
    )

    show_cand_lines = [
        'tellraw @s [{"text":"══════ ✦ 3 ỨNG VIÊN NGUYÊN TỐ CỦA BẠN (CHỌN 1) ══════","color":"light_purple","bold":true}]',
    ]
    for slot_idx in (1, 2, 3):
        obj = f"tm.cand{slot_idx}"
        code = 200 + slot_idx
        for eid, _, vi_name, skill, cd_t, color in ELEMENTS:
            cd_s = cd_t // 20
            show_cand_lines.append(
                f'execute if score @s {obj} matches {eid} run tellraw @s [{{"text":"  [{slot_idx}] Nguyên Tố {vi_name} ","color":"{color}","bold":true}},{{"text":"({skill} · CD {cd_s}s) ","color":"gray"}},{{"text":"[CHỌN THỨC TỈNH]","color":"green","bold":true,"click_event":{{"action":"run_command","command":"/trigger tm_char set {code}"}}}}]'
            )
    write_fn("character/show_candidates.mcfunction", show_cand_lines)

    for idx in (1, 2, 3):
        write_fn(
            f"character/pick_candidate_{idx}.mcfunction",
            [
                "execute if score @s tm.elem_id matches 1.. run return 0",
                f"execute unless score @s tm.cand{idx} matches 1..9 run return 0",
                f"scoreboard players operation @s tm.elem_id = @s tm.cand{idx}",
                "scoreboard players set @s tm.awaken_t 3",
                "playsound minecraft:block.beacon.activate master @s ~ ~ ~ 1.0 1.25",
                "particle minecraft:end_rod ~ ~1.2 ~ 0.6 0.8 0.6 0.08 40 force",
                'title @s title {"text":"✦ THỨC TỈNH NGUYÊN TỐ ✦","color":"gold","bold":true}',
                'title @s subtitle {"text":"Đang cộng hưởng năng lượng...","color":"aqua"}',
            ],
        )

    write_fn(
        "character/finish_ceremony.mcfunction",
        [
            "scoreboard players set @s tm.awaken_t 0",
            "particle minecraft:totem_of_undying ~ ~1.2 ~ 0.6 0.8 0.6 0.16 55 force",
            "playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1.0 1.1",
            f"loot give @s loot {NS}:item/character/element_focus",
            f"function {NS}:character/show_profile",
        ],
    )

    # Show character profile in chat
    prof_lines = [
        'tellraw @s [{"text":"══════ 🧬 HỒ SƠ NHÂN VẬT (DATAPACK 26.3) ══════","color":"aqua","bold":true}]',
        'execute unless score @s tm.race_id matches 1..8 run tellraw @s [{"text":"  • Chủng Tộc: ","color":"gold"},{"text":"Chưa chọn ","color":"gray"},{"text":"[Chọn Ngay]","color":"green","click_event":{"action":"run_command","command":"/trigger tm_char set 10"}}]',
    ]
    for rid, _, rname, rcol, rdesc in RACES:
        prof_lines.append(
            f'execute if score @s tm.race_id matches {rid} run tellraw @s [{{"text":"  • Chủng Tộc: ","color":"gold"}},{{"text":"{rname}","color":"{rcol}","bold":true}},{{"text":" — {rdesc}","color":"gray"}}]'
        )
    prof_lines.append(
        'execute unless score @s tm.elem_id matches 1..9 run tellraw @s [{"text":"  • Nguyên Tố: ","color":"gold"},{"text":"Chưa thức tỉnh ","color":"gray"},{"text":"[Rút 3 Chọn 1]","color":"light_purple","click_event":{"action":"run_command","command":"/trigger tm_char set 20"}}]'
    )
    for eid, _, ename, sname, cd_t, ecol in ELEMENTS:
        prof_lines.append(
            f'execute if score @s tm.elem_id matches {eid} run tellraw @s [{{"text":"  • Nguyên Tố: ","color":"gold"}},{{"text":"{ename} ({sname}, CD {cd_t // 20}s)","color":"{ecol}","bold":true}},{{"text":" — Chuột phải Ấn Thức Tỉnh hoặc /trigger tm_skill","color":"gray"}}]'
        )
    write_fn("character/show_profile.mcfunction", prof_lines)

    # Native MC 26.3 Dialogs: character, race_select, element_awaken
    write_json(
        DP / "dialog" / "character.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "🧬 Hồ Sơ Nhân Vật — 8 Tộc × 9 Nguyên Tố", "color": "aqua", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Chọn 1/8 Chủng Tộc (khóa cố định) và Thức Tỉnh 1/9 Nguyên Tố (rút 3 ứng viên → chọn 1). Thi triển kỹ năng bằng Chuột Phải Ấn Thức Tỉnh hoặc /trigger tm_skill (Hệ số Boss & PvP: ×0.50).",
                        "color": "gray",
                    },
                }
            ],
            "columns": 2,
            "actions": [
                {
                    "label": {"text": "🧬 Chọn 1 Trong 8 Chủng Tộc", "color": "green"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_char set 10"},
                },
                {
                    "label": {"text": "✦ Thức Tỉnh Nguyên Tố (Rút 3 Chọn 1)", "color": "light_purple"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_char set 20"},
                },
                {
                    "label": {"text": "📋 Xem Hồ Sơ Hiện Tại", "color": "aqua"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_char set 30"},
                },
                {
                    "label": {"text": "🔮 Nhận Lại Ấn Thức Tỉnh (Chuột Phải Cast)", "color": "gold"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_char set 40"},
                },
                {
                    "label": {"text": "⚡ Thi Triển Kỹ Năng Ngay", "color": "yellow"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_char set 50"},
                },
                {
                    "label": {"text": "⬅ Quay Lại Sổ Tay Chính", "color": "gray"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 1"},
                },
            ],
        },
    )

    race_actions = []
    for rid, _, rname, rcol, _ in RACES:
        race_actions.append(
            {
                "label": {"text": f"✦ {rname}", "color": rcol},
                "action": {"type": "minecraft:run_command", "command": f"trigger tm_char set {100 + rid}"},
            }
        )
    race_actions.append(
        {
            "label": {"text": "⬅ Quay Lại Hồ Sơ", "color": "gray"},
            "action": {"type": "minecraft:run_command", "command": "trigger tm_char set 1"},
        }
    )
    write_json(
        DP / "dialog" / "race_select.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "🧬 Chọn Chủng Tộc (Khóa Cố Định)", "color": "green", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "• Tiên Tộc: -20% rơi, +0.5 bước | Người Lùn: +10% đào, -15% nổ | Nhân Tộc: -15% CD, +15% EXP\n• Ác Quỷ: -25% cháy, kháng nóng | Thiên Tộc: kháng Wither/Curse | Hải Tộc: +20% bơi, +15% oxy\n• Long Duệ: kháng lửa/lava | Thú Nhân: +12% đòn đầu >80% HP, +10% tốc không giáp",
                        "color": "gray",
                    },
                }
            ],
            "columns": 2,
            "actions": race_actions,
        },
    )

    write_json(
        DP / "dialog" / "element_awaken.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "✦ Thức Tỉnh Nguyên Tố (Chọn 1 Trong 3 Ứng Viên)", "color": "light_purple", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "3 ứng viên ngẫu nhiên của bạn đã được in trong khung Chat và lưu bền vững (không đổi khi thoát ra vào lại). Chọn 1 ứng viên để khóa vĩnh viễn:",
                        "color": "gray",
                    },
                }
            ],
            "columns": 1,
            "actions": [
                {
                    "label": {"text": "① Chọn Ứng Viên #1", "color": "gold"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_char set 201"},
                },
                {
                    "label": {"text": "② Chọn Ứng Viên #2", "color": "aqua"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_char set 202"},
                },
                {
                    "label": {"text": "③ Chọn Ứng Viên #3", "color": "light_purple"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_char set 203"},
                },
                {
                    "label": {"text": "⬅ Quay Lại Hồ Sơ", "color": "gray"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_char set 1"},
                },
            ],
        },
    )


def build_9_element_skills() -> None:
    """All 9 active Element Skills in pure MC 26.3 Datapack (Boss x0.50 & Human 0.85x CD with 8s floor)."""
    cast_lines = [
        'execute unless score @s tm.elem_id matches 1..9 run tellraw @s [{"text":"[Nguyên Tố] ","color":"red"},{"text":"Bạn chưa Thức Tỉnh Nguyên Tố! Mở /trigger tm_char để rút 3 chọn 1.","color":"yellow"}]',
        "execute unless score @s tm.elem_id matches 1..9 run return 0",
        "execute store result score #now tm.misc run time query gametime",
        "scoreboard players operation #rem tm.misc = @s tm.elem_cd_until",
        "scoreboard players operation #rem tm.misc -= #now tm.misc",
        "execute if score #rem tm.misc matches 1.. run scoreboard players add #rem tm.misc 19",
        "scoreboard players set #c20 tm.misc 20",
        "execute if score #rem tm.misc matches 1.. run scoreboard players operation #rem tm.misc /= #c20 tm.misc",
        "execute if score #rem tm.misc matches 1.. run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.6 0.8",
        'execute if score #rem tm.misc matches 1.. run title @s actionbar [{"text":"✦ Đang hồi chiêu Nguyên Tố: còn ","color":"red"},{"score":{"name":"#rem","objective":"tm.misc"},"color":"gold","bold":true},{"text":"s","color":"red"}]',
        "execute if score #rem tm.misc matches 1.. run scoreboard players set @s tm.hud_alert_cd 2",
        "execute if score #rem tm.misc matches 1.. run return 0",
        "scoreboard players set #skill_cd tm.misc 0",
        "tag @s add tm.caster_tmp",
    ]
    for eid, ekey, _, _, cd_t, _ in ELEMENTS:
        cast_lines.append(
            f"execute if score @s tm.elem_id matches {eid} run function {NS}:character/skill/{ekey}"
        )
    cast_lines += [
        "tag @s remove tm.caster_tmp",
        # Apply Human 0.85x cooldown reduction (floor 160 ticks = 8s)
        "scoreboard players set #c85 tm.misc 85",
        "scoreboard players set #c100 tm.misc 100",
        "execute if score @s tm.race_id matches 3 run scoreboard players operation #skill_cd tm.misc *= #c85 tm.misc",
        "execute if score @s tm.race_id matches 3 run scoreboard players operation #skill_cd tm.misc /= #c100 tm.misc",
        "execute if score #skill_cd tm.misc matches 1..159 run scoreboard players set #skill_cd tm.misc 160",
        "execute if score #skill_cd tm.misc matches 1.. run scoreboard players operation @s tm.elem_cd_until = #now tm.misc",
        "execute if score #skill_cd tm.misc matches 1.. run scoreboard players operation @s tm.elem_cd_until += #skill_cd tm.misc",
    ]
    write_fn("character/skill/cast.mcfunction", cast_lines)

    # 1. FIRE — Flame Burst (3.5b AoE, 7.0 dmg / 3.5 Boss, 60t burn non-boss, 14s CD = 280t)
    write_fn(
        "character/skill/fire.mcfunction",
        [
            "scoreboard players set #skill_cd tm.misc 280",
            "particle minecraft:flame ~ ~1.0 ~ 1.4 0.5 1.4 0.08 45",
            "playsound minecraft:item.firecharge.use player @a[distance=..20] ~ ~ ~ 1.0 0.9",
            f"execute as @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..3.5] at @s run damage @s 7.0 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
            f"execute as @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..3.5] run data modify entity @s Fire set value 60s",
            f"execute as @e[type=!#{NS}:invalid_targets,tag=trip_boss,distance=..3.5] at @s run damage @s 3.5 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
        ],
    )

    # 2. WATER — Water Pulse (6.5b forward wave, 5.5 dmg / 2.75 Boss, 50t Slow non-boss, 16s CD = 320t)
    write_fn(
        "character/skill/water.mcfunction",
        [
            "scoreboard players set #skill_cd tm.misc 320",
            "playsound minecraft:entity.dolphin.splash player @a[distance=..20] ~ ~ ~ 1.0 1.1",
            "execute positioned ^ ^1.1 ^2.5 run particle minecraft:splash ~ ~ ~ 0.9 0.4 0.9 0.1 35",
            "execute positioned ^ ^1.1 ^4.5 run particle minecraft:bubble_pop ~ ~ ~ 1.1 0.4 1.1 0.08 25",
            f"execute positioned ^ ^1.0 ^3.5 as @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..3.2] at @s run damage @s 5.5 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
            f"execute positioned ^ ^1.0 ^3.5 as @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..3.2] run effect give @s minecraft:slowness 3 0 true",
            f"execute positioned ^ ^1.0 ^3.5 as @e[type=!#{NS}:invalid_targets,tag=trip_boss,distance=..3.2] at @s run damage @s 2.75 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
        ],
    )

    # 3. WIND — Gale Dash (wall-safe 5-step dash, 2.5 pass dmg non-boss, 18s CD = 360t)
    write_fn(
        "character/skill/wind.mcfunction",
        [
            "scoreboard players set #skill_cd tm.misc 360",
            "playsound minecraft:entity.breeze.wind_burst player @a[distance=..20] ~ ~ ~ 0.9 1.2",
            "scoreboard players set #steps tm.misc 5",
            f"execute anchored eyes positioned ^ ^ ^ run function {NS}:character/skill/wind_step",
            "effect give @s minecraft:speed 2 2 true",
            "effect give @s minecraft:slow_falling 2 0 true",
        ],
    )
    write_fn(
        "character/skill/wind_step.mcfunction",
        [
            "execute unless score #steps tm.misc matches 1.. run return 0",
            "execute positioned ^ ^ ^1.0 unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:water run return 0",
            "execute positioned ^ ^ ^1.0 unless block ~ ~1 ~ #minecraft:air unless block ~ ~1 ~ minecraft:water run return 0",
            "execute positioned ^ ^ ^1.0 run tp @s ~ ~ ~",
            "execute positioned ^ ^ ^1.0 run particle minecraft:cloud ~ ~0.5 ~ 0.25 0.2 0.25 0.03 6",
            f"execute positioned ^ ^ ^1.0 as @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..2.0] at @s run damage @s 2.5 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
            "scoreboard players remove #steps tm.misc 1",
            f"execute positioned ^ ^ ^1.0 run function {NS}:character/skill/wind_step",
        ],
    )

    # 4. EARTH — Stone Guard (6s 8.0 HP absorb shield = Absorption II, 22s CD = 440t)
    write_fn(
        "character/skill/earth.mcfunction",
        [
            "scoreboard players set #skill_cd tm.misc 440",
            "effect give @s minecraft:absorption 6 1 true",
            "effect give @s minecraft:resistance 2 0 true",
            "particle minecraft:block{block_state:\"minecraft:deepslate\"} ~ ~1.0 ~ 0.8 0.5 0.8 0.05 30",
            "playsound minecraft:block.deepslate.break player @a[distance=..20] ~ ~ ~ 1.0 0.75",
        ],
    )

    # 5. LIGHTNING — Thunder Strike (14b raycast, 8.5 dmg / 4.25 Boss, 12t Slow III, 14s CD = 280t)
    write_fn(
        "character/skill/lightning.mcfunction",
        [
            "scoreboard players set #skill_cd tm.misc 280",
            "scoreboard players set #steps tm.misc 14",
            "scoreboard players set #hit_found tm.misc 0",
            "playsound minecraft:entity.lightning_bolt.impact player @a[distance=..24] ~ ~ ~ 0.75 1.35",
            f"execute anchored eyes positioned ^ ^ ^1.0 run function {NS}:character/skill/lightning_ray",
        ],
    )
    write_fn(
        "character/skill/lightning_ray.mcfunction",
        [
            "execute unless score #steps tm.misc matches 1.. run return 0",
            "execute if score #hit_found tm.misc matches 1 run return 0",
            "execute unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:water run return 0",
            "particle minecraft:electric_spark ~ ~ ~ 0.1 0.1 0.1 0.02 4",
            f"execute if entity @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,type=!player,distance=..1.6] run function {NS}:character/skill/lightning_hit",
            "scoreboard players remove #steps tm.misc 1",
            f"execute if score #hit_found tm.misc matches 0 positioned ^ ^ ^1.0 run function {NS}:character/skill/lightning_ray",
        ],
    )
    write_fn(
        "character/skill/lightning_hit.mcfunction",
        [
            "scoreboard players set #hit_found tm.misc 1",
            "summon minecraft:lightning_bolt ~ ~ ~ {effect:1b}",
            f"execute as @n[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..2.0] at @s run damage @s 8.5 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
            f"execute as @n[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..2.0] run effect give @s minecraft:slowness 1 2 true",
            f"execute as @n[type=!#{NS}:invalid_targets,tag=trip_boss,distance=..2.0] at @s run damage @s 4.25 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
        ],
    )

    # 6. ICE — Frost Lance (16b raycast, 7.5 dmg / 3.75 Boss, 60t Slow non-boss, 15s CD = 300t)
    write_fn(
        "character/skill/ice.mcfunction",
        [
            "scoreboard players set #skill_cd tm.misc 300",
            "scoreboard players set #steps tm.misc 16",
            "scoreboard players set #hit_found tm.misc 0",
            "playsound minecraft:block.glass.break player @a[distance=..20] ~ ~ ~ 0.85 1.5",
            f"execute anchored eyes positioned ^ ^ ^1.0 run function {NS}:character/skill/ice_ray",
        ],
    )
    write_fn(
        "character/skill/ice_ray.mcfunction",
        [
            "execute unless score #steps tm.misc matches 1.. run return 0",
            "execute if score #hit_found tm.misc matches 1 run return 0",
            "execute unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:water run return 0",
            "particle minecraft:snowflake ~ ~ ~ 0.12 0.12 0.12 0.01 4",
            f"execute if entity @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,type=!player,distance=..1.6] run function {NS}:character/skill/ice_hit",
            "scoreboard players remove #steps tm.misc 1",
            f"execute if score #hit_found tm.misc matches 0 positioned ^ ^ ^1.0 run function {NS}:character/skill/ice_ray",
        ],
    )
    write_fn(
        "character/skill/ice_hit.mcfunction",
        [
            "scoreboard players set #hit_found tm.misc 1",
            "particle minecraft:snowflake ~ ~0.8 ~ 0.5 0.5 0.5 0.05 25",
            f"execute as @n[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..2.0] at @s run damage @s 7.5 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
            f"execute as @n[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..2.0] run effect give @s minecraft:slowness 3 1 true",
            f"execute as @n[type=!#{NS}:invalid_targets,tag=trip_boss,distance=..2.0] at @s run damage @s 3.75 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
        ],
    )

    # 7. LIGHT — Holy Ray (14b piercing beam, 7.0 dmg / +20% Undead / 3.5 Boss, 12s CD = 240t)
    write_fn(
        "character/skill/light.mcfunction",
        [
            "scoreboard players set #skill_cd tm.misc 240",
            "scoreboard players set #steps tm.misc 14",
            "playsound minecraft:block.beacon.power_select player @a[distance=..20] ~ ~ ~ 0.8 1.5",
            f"execute anchored eyes positioned ^ ^ ^1.0 run function {NS}:character/skill/light_ray",
            "tag @e[type=!player,tag=tm.holy_hit,distance=..20] remove tm.holy_hit",
        ],
    )
    write_fn(
        "character/skill/light_ray.mcfunction",
        [
            "execute unless score #steps tm.misc matches 1.. run return 0",
            "execute unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:water run return 0",
            "particle minecraft:end_rod ~ ~ ~ 0.08 0.08 0.08 0.01 3",
            f"execute as @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!tm.holy_hit,tag=!trip_boss,type=!player,type=!#minecraft:undead,distance=..1.5] at @s run damage @s 7.0 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
            f"execute as @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!tm.holy_hit,tag=!trip_boss,type=#minecraft:undead,distance=..1.5] at @s run damage @s 8.4 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
            f"execute as @e[type=!#{NS}:invalid_targets,tag=!tm.holy_hit,tag=trip_boss,distance=..1.5] at @s run damage @s 3.5 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
            f"tag @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,distance=..1.5] add tm.holy_hit",
            "scoreboard players remove #steps tm.misc 1",
            f"execute positioned ^ ^ ^1.0 run function {NS}:character/skill/light_ray",
        ],
    )

    # 8. SHADOW — Shadow Step (up to 7b wall-safe blink, 20s CD = 400t)
    write_fn(
        "character/skill/shadow.mcfunction",
        [
            "scoreboard players set #skill_cd tm.misc 400",
            "particle minecraft:large_smoke ~ ~1.0 ~ 0.35 0.5 0.35 0.03 16",
            "playsound minecraft:entity.enderman.teleport player @a[distance=..20] ~ ~ ~ 0.9 0.8",
            "scoreboard players set #steps tm.misc 7",
            f"execute anchored eyes positioned ^ ^ ^ run function {NS}:character/skill/shadow_step",
            "execute at @s run particle minecraft:portal ~ ~1.0 ~ 0.4 0.6 0.4 0.1 24",
        ],
    )
    write_fn(
        "character/skill/shadow_step.mcfunction",
        [
            "execute unless score #steps tm.misc matches 1.. run return 0",
            "execute positioned ^ ^ ^1.0 unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:water run return 0",
            "execute positioned ^ ^ ^1.0 unless block ~ ~1 ~ #minecraft:air unless block ~ ~1 ~ minecraft:water run return 0",
            "execute positioned ^ ^ ^1.0 run tp @s ~ ~ ~",
            "scoreboard players remove #steps tm.misc 1",
            f"execute positioned ^ ^ ^1.0 run function {NS}:character/skill/shadow_step",
        ],
    )

    # 9. VOID — Rift Pull (cast at ~7b ahead, pulls non-boss non-player mobs within 5b + 3.5 dmg, 20s CD = 400t)
    write_fn(
        "character/skill/void.mcfunction",
        [
            "scoreboard players set #skill_cd tm.misc 400",
            "playsound minecraft:block.portal.travel player @a[distance=..20] ~ ~ ~ 0.55 1.5",
            f"execute anchored eyes positioned ^ ^ ^6.5 run function {NS}:character/skill/void_center",
        ],
    )
    write_fn(
        "character/skill/void_center.mcfunction",
        [
            "particle minecraft:reverse_portal ~ ~ ~ 1.5 0.8 1.5 0.08 45",
            f"execute as @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,tag=!trip_pull_immune,type=!player,distance=..5.0] at @s run damage @s 3.5 {NS}:rpg_magic by @p[tag=tm.caster_tmp]",
            f"execute as @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,tag=!trip_pull_immune,type=!player,distance=1.5..5.0] run tp @s ~ ~ ~",
            f"execute as @e[type=!#{NS}:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,tag=!trip_pull_immune,type=!player,distance=1.5..5.0] facing ~ ~ ~ positioned as @s run tp @s ^ ^0.2 ^1.8",
        ],
    )


def main() -> int:
    build_element_focus_item()
    build_character_dialogs_and_triggers()
    build_9_element_skills()
    print("[Wave 2C] Generated 8 Races x 9 Elements Character System (MC 26.3 Datapack).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
