#!/usr/bin/env python3
"""
Migration Wave 2B Builder — 6-Slot Curios Datapack System (Dialog + data storage + Capped Attributes)
& 100% Datapack Ironclad Counter (Bao Tay Thiết Kỵ) (MC 26.3).

Replaces:
  - CuriosGuiManager.java (399 lines) -> Datapack native MC 26.3 Dialog + mainhand equip/unequip + exact NBT storage + STATUS.md B2 stat caps
  - IroncladCounterState.java (106 lines) + IroncladCounterListener.java (208 lines) -> 100% Datapack zero-tick advancements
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


SLOTS = [
    ("head", "Mũ / Đầu (HEAD)", 21),
    ("necklace", "Dây Chuyền (NECKLACE)", 22),
    ("ring", "Nhẫn (RING)", 23),
    ("belt", "Thắt Lưng (BELT)", 24),
    ("hands", "Găng Tay (HANDS)", 25),
    ("boots", "Giày (BOOTS)", 26),
]

# Complete catalog of all 22 official Curio items (16 Artifacts + 6 Boss Relics) with integer IDs & stats (×100 fixed-point)
# Keys: hp, dmg, armor, speed (%), luck, reach, extra_attrs: [(attr, op, val)]
CURIO_CATALOG = [
    # 16 Artifacts
    (1, "artifact_royal_boss_helm", "head", "Chiến Khôi Đại Đế", {"hp": 400, "armor": 300}, []),
    (2, "artifact_demon_horn_crown", "head", "Vương Miện Sừng Ác Quỷ", {"dmg": 100}, [("minecraft:burning_time", "add_multiplied_base", -0.50)]),
    (3, "artifact_witch_coven_hat", "head", "Mũ Phù Thủy Tam Tỷ", {"hp": 200, "luck": 150}, []),
    (4, "artifact_miner_lantern_hat", "head", "Mũ Thợ Mỏ Dạ Quang", {}, [("minecraft:block_break_speed", "add_multiplied_base", 0.25), ("minecraft:block_interaction_range", "add_value", 1.0)]),
    (5, "artifact_scuba_goggles", "head", "Kính Lặn Biển Sâu", {}, [("minecraft:oxygen_bonus", "add_value", 6.0), ("minecraft:water_movement_efficiency", "add_value", 0.40)]),
    (6, "artifact_seraph_halo", "head", "Hào Quang Thiên Sứ", {}, [("minecraft:gravity", "add_multiplied_base", -0.15), ("minecraft:safe_fall_distance", "add_value", 5.0)]),
    (7, "artifact_crystal_heart", "necklace", "Trái Tim Pha Lê", {"hp": 400}, []),
    (8, "artifact_obsidian_skull", "necklace", "Đầu Lâu Hắc Diện Thạch", {}, [("minecraft:armor_toughness", "add_value", 2.0), ("minecraft:burning_time", "add_multiplied_base", -0.60)]),
    (9, "artifact_lucky_scarf", "necklace", "Khăn Choàng May Mắn", {"luck": 200}, []),
    (10, "artifact_vampiric_ring", "ring", "Nhẫn Huyết Tộc", {"dmg": 80, "hp": 200}, []),
    (11, "artifact_scarab_amulet", "ring", "Bùa Bọ Hung Sa Mạc", {"reach": 45, "speed": 6}, []),
    (12, "artifact_cloud_in_a_bottle", "belt", "Đám Mây Trong Chai", {}, [("minecraft:jump_strength", "add_multiplied_base", 0.22), ("minecraft:safe_fall_distance", "add_value", 4.0)]),
    (13, "artifact_power_glove", "hands", "Găng Tay Cuồng Lực", {"dmg": 120}, [("minecraft:attack_speed", "add_multiplied_base", 0.08)]),
    (14, "artifact_digging_claws", "hands", "Móng Vuốt Đào Hầm", {}, [("minecraft:block_break_speed", "add_multiplied_base", 0.35)]),
    (15, "artifact_running_shoes", "boots", "Giày Lướt Gió Hermes", {"speed": 12}, [("minecraft:step_height", "add_value", 0.5)]),
    (16, "artifact_steadfast_spikes", "boots", "Đinh Giày Vững Chãi", {"armor": 200}, [("minecraft:knockback_resistance", "add_value", 0.35)]),
    # 6 Boss Relics
    (17, "weapon_hullbreaker_abyssal_blade", "necklace", "Lõi Thủy Triều Vực Thẳm", {}, [("minecraft:oxygen_bonus", "add_value", 4.0), ("minecraft:water_movement_efficiency", "add_value", 0.35), ("minecraft:armor_toughness", "add_value", 2.0)]),
    (18, "weapon_morbex_magi_scythe", "ring", "Ấn Ký Gặt Hồn Morbex", {"dmg": 100}, []),
    (19, "weapon_farseer_watcher_claymore", "necklace", "Nhãn Cầu Tiên Tri Farseer", {"reach": 40, "luck": 150}, []),
    (20, "weapon_immortal_lichblade", "belt", "Lõi Linh Hồn Bất Tử", {"hp": 200, "armor": 100}, []),
    (21, "weapon_challenger_royal_greatsword", "ring", "Ấn Tín Đấu Trường Sa Ngã", {"dmg": 100, "armor": 100}, []),
    (22, "weapon_ironclad_counter_gauntlets", "hands", "Bao Tay Thiết Kỵ", {}, []),
]


def build_curios_system() -> None:
    # Trigger dispatcher (/trigger tm_curios)
    write_fn(
        "curios/handle_trigger.mcfunction",
        [
            f"execute unless score @s tm.pid matches 1.. run function {NS}:survival/assign_pid",
            f"execute if score @s tm_curios matches 1 run dialog show @s {NS}:curios",
            f"execute if score @s tm_curios matches 10 run function {NS}:curios/equip_held",
            f"execute if score @s tm_curios matches 21 run function {NS}:curios/unequip_slot {{slot:\"head\",obj:\"tm.cur_head\"}}",
            f"execute if score @s tm_curios matches 22 run function {NS}:curios/unequip_slot {{slot:\"necklace\",obj:\"tm.cur_necklace\"}}",
            f"execute if score @s tm_curios matches 23 run function {NS}:curios/unequip_slot {{slot:\"ring\",obj:\"tm.cur_ring\"}}",
            f"execute if score @s tm_curios matches 24 run function {NS}:curios/unequip_slot {{slot:\"belt\",obj:\"tm.cur_belt\"}}",
            f"execute if score @s tm_curios matches 25 run function {NS}:curios/unequip_slot {{slot:\"hands\",obj:\"tm.cur_hands\"}}",
            f"execute if score @s tm_curios matches 26 run function {NS}:curios/unequip_slot {{slot:\"boots\",obj:\"tm.cur_boots\"}}",
            f"execute if score @s tm_curios matches 30 run function {NS}:curios/show_equipped",
            f"execute if score @s tm_curios matches 40 run function {NS}:curios/recalc_stats",
            "scoreboard players set @s tm_curios 0",
            "scoreboard players enable @s tm_curios",
        ],
    )

    # Equip item currently held in mainhand
    equip_lines = [
        "# Identify held Curio item (strictly rejects Stellarity trinkets & non-Curio items!)",
        "scoreboard players set #cur_id tm.misc 0",
        "scoreboard players set #cur_slot_idx tm.misc 0",
        # Reject any Stellarity item explicitly
        'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"stellarity":1b}] run tellraw @s [{"text":"[Curios] ","color":"red"},{"text":"Không thể gắn Cổ Vật của Stellarity vào 6 ô Curios Trip Monogatari!","color":"yellow"}]',
        'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"stellarity":1b}] run return 0',
    ]
    slot_num_map = {"head": 1, "necklace": 2, "ring": 3, "belt": 4, "hands": 5, "boots": 6}
    for cid, item_id, slot, vi_name, _, _ in CURIO_CATALOG:
        snum = slot_num_map[slot]
        equip_lines.append(
            f'execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:item":"{item_id}"}}] run scoreboard players set #cur_id tm.misc {cid}'
        )
        equip_lines.append(
            f'execute if score #cur_id tm.misc matches {cid} run scoreboard players set #cur_slot_idx tm.misc {snum}'
        )
    equip_lines += [
        "execute if score #cur_id tm.misc matches 0 run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0",
        'execute if score #cur_id tm.misc matches 0 run tellraw @s [{"text":"[Curios] ","color":"red"},{"text":"Vật phẩm trên tay chính không phải Cổ Vật / Di Vật Curios hợp lệ!","color":"yellow"}]',
        "execute if score #cur_id tm.misc matches 0 run return 0",
        # Dispatch to slot handler
        f'execute if score #cur_slot_idx tm.misc matches 1 run function {NS}:curios/equip_into_slot {{slot:"head",obj:"tm.cur_head"}}',
        f'execute if score #cur_slot_idx tm.misc matches 2 run function {NS}:curios/equip_into_slot {{slot:"necklace",obj:"tm.cur_necklace"}}',
        f'execute if score #cur_slot_idx tm.misc matches 3 run function {NS}:curios/equip_into_slot {{slot:"ring",obj:"tm.cur_ring"}}',
        f'execute if score #cur_slot_idx tm.misc matches 4 run function {NS}:curios/equip_into_slot {{slot:"belt",obj:"tm.cur_belt"}}',
        f'execute if score #cur_slot_idx tm.misc matches 5 run function {NS}:curios/equip_into_slot {{slot:"hands",obj:"tm.cur_hands"}}',
        f'execute if score #cur_slot_idx tm.misc matches 6 run function {NS}:curios/equip_into_slot {{slot:"boots",obj:"tm.cur_boots"}}',
    ]
    write_fn("curios/equip_held.mcfunction", equip_lines)

    write_fn(
        "curios/equip_into_slot.mcfunction",
        [
            "# If slot already occupied, safely return old item to player first (zero item loss!)",
            f"$execute if score @s $(obj) matches 1.. run function {NS}:curios/unequip_slot {{slot:\"$(slot)\",obj:\"$(obj)\"}}",
            # Copy exact mainhand ItemStack into storage trip_monogatari:curios
            f"data modify storage {NS}:temp cur_op set value {{}}",
            f"execute store result storage {NS}:temp cur_op.pid int 1 run scoreboard players get @s tm.pid",
            f"$data modify storage {NS}:temp cur_op.slot set value \"$(slot)\"",
            f"data modify storage {NS}:temp cur_op.item set from entity @s SelectedItem",
            f"data modify storage {NS}:temp cur_op.item.count set value 1b",
            f"function {NS}:curios/store_item_macro with storage {NS}:temp cur_op",
            # Consume 1 item from mainhand safely
            "item replace entity @s weapon.mainhand with minecraft:air",
            "$scoreboard players operation @s $(obj) = #cur_id tm.misc",
            f"function {NS}:curios/recalc_stats",
            "playsound minecraft:item.armor.equip_diamond player @s ~ ~ ~ 0.9 1.25",
            '$tellraw @s [{"text":"✦ [Curios] ","color":"aqua","bold":true},{"text":"Đã trang bị Cổ Vật vào ô ","color":"green"},{"text":"$(slot)","color":"gold","bold":true},{"text":"!","color":"green"}]',
        ],
    )

    write_fn(
        "curios/store_item_macro.mcfunction",
        [
            f'$data modify storage {NS}:curios players."p$(pid)"."$(slot)" set from storage {NS}:temp cur_op.item',
        ],
    )

    write_fn(
        "curios/unequip_slot.mcfunction",
        [
            "$execute unless score @s $(obj) matches 1.. run tellraw @s [{\"text\":\"[Curios] \",\"color\":\"yellow\"},{\"text\":\"Ô $(slot) đang trống.\",\"color\":\"gray\"}]",
            "$execute unless score @s $(obj) matches 1.. run return 0",
            f"data modify storage {NS}:temp cur_out set value {{}}",
            f"execute store result storage {NS}:temp cur_out.pid int 1 run scoreboard players get @s tm.pid",
            f"$data modify storage {NS}:temp cur_out.slot set value \"$(slot)\"",
            f"function {NS}:curios/spawn_stored_item with storage {NS}:temp cur_out",
            "$scoreboard players set @s $(obj) 0",
            f"function {NS}:curios/recalc_stats",
            "playsound minecraft:item.armor.equip_leather player @s ~ ~ ~ 0.85 1.1",
            '$tellraw @s [{"text":"✦ [Curios] ","color":"aqua","bold":true},{"text":"Đã tháo vật phẩm khỏi ô ","color":"yellow"},{"text":"$(slot)","color":"gold","bold":true},{"text":" và trả về túi đồ!","color":"green"}]',
        ],
    )

    write_fn(
        "curios/spawn_stored_item.mcfunction",
        [
            'summon minecraft:item ~ ~0.25 ~ {PickupDelay:0s,Tags:["tm.cur_give"],Item:{id:"minecraft:stone",count:1}}',
            f'$data modify entity @n[type=minecraft:item,tag=tm.cur_give,distance=..2] Item set from storage {NS}:curios players."p$(pid)"."$(slot)"',
            "tag @n[type=minecraft:item,tag=tm.cur_give,distance=..2] remove tm.cur_give",
            f'$data remove storage {NS}:curios players."p$(pid)"."$(slot)"',
        ],
    )

    # Recalculate capped stats & Ironclad tag cleanly
    recalc_lines = [
        "# Clear all previous Curios attribute modifiers",
        f"attribute @s minecraft:max_health modifier remove {NS}:curios_hp",
        f"attribute @s minecraft:attack_damage modifier remove {NS}:curios_dmg",
        f"attribute @s minecraft:armor modifier remove {NS}:curios_armor",
        f"attribute @s minecraft:movement_speed modifier remove {NS}:curios_spd",
        f"attribute @s minecraft:luck modifier remove {NS}:curios_luck",
        f"attribute @s minecraft:entity_interaction_range modifier remove {NS}:curios_reach",
        f"attribute @s minecraft:burning_time modifier remove {NS}:curios_burn",
        f"attribute @s minecraft:block_break_speed modifier remove {NS}:curios_mine",
        f"attribute @s minecraft:block_interaction_range modifier remove {NS}:curios_breach",
        f"attribute @s minecraft:oxygen_bonus modifier remove {NS}:curios_oxy",
        f"attribute @s minecraft:water_movement_efficiency modifier remove {NS}:curios_swim",
        f"attribute @s minecraft:gravity modifier remove {NS}:curios_grav",
        f"attribute @s minecraft:safe_fall_distance modifier remove {NS}:curios_fall",
        f"attribute @s minecraft:armor_toughness modifier remove {NS}:curios_tough",
        f"attribute @s minecraft:jump_strength modifier remove {NS}:curios_jump",
        f"attribute @s minecraft:attack_speed modifier remove {NS}:curios_aspd",
        f"attribute @s minecraft:step_height modifier remove {NS}:curios_step",
        f"attribute @s minecraft:knockback_resistance modifier remove {NS}:curios_kb",
        "# Reset accumulators (×100 fixed-point)",
        "scoreboard players set #c_hp tm.misc 0",
        "scoreboard players set #c_dmg tm.misc 0",
        "scoreboard players set #c_arm tm.misc 0",
        "scoreboard players set #c_spd tm.misc 0",
        "scoreboard players set #c_lck tm.misc 0",
        "scoreboard players set #c_rch tm.misc 0",
    ]
    for cid, _, slot, _, stats, extras in CURIO_CATALOG:
        obj = f"tm.cur_{slot}"
        if stats.get("hp"):
            recalc_lines.append(f"execute if score @s {obj} matches {cid} run scoreboard players add #c_hp tm.misc {stats['hp']}")
        if stats.get("dmg"):
            recalc_lines.append(f"execute if score @s {obj} matches {cid} run scoreboard players add #c_dmg tm.misc {stats['dmg']}")
        if stats.get("armor"):
            recalc_lines.append(f"execute if score @s {obj} matches {cid} run scoreboard players add #c_arm tm.misc {stats['armor']}")
        if stats.get("speed"):
            recalc_lines.append(f"execute if score @s {obj} matches {cid} run scoreboard players add #c_spd tm.misc {stats['speed']}")
        if stats.get("luck"):
            recalc_lines.append(f"execute if score @s {obj} matches {cid} run scoreboard players add #c_lck tm.misc {stats['luck']}")
        if stats.get("reach"):
            recalc_lines.append(f"execute if score @s {obj} matches {cid} run scoreboard players add #c_rch tm.misc {stats['reach']}")
        for idx, (attr, op, val) in enumerate(extras):
            suffix_map = {
                "minecraft:burning_time": "curios_burn",
                "minecraft:block_break_speed": "curios_mine",
                "minecraft:block_interaction_range": "curios_breach",
                "minecraft:oxygen_bonus": "curios_oxy",
                "minecraft:water_movement_efficiency": "curios_swim",
                "minecraft:gravity": "curios_grav",
                "minecraft:safe_fall_distance": "curios_fall",
                "minecraft:armor_toughness": "curios_tough",
                "minecraft:jump_strength": "curios_jump",
                "minecraft:attack_speed": "curios_aspd",
                "minecraft:step_height": "curios_step",
                "minecraft:knockback_resistance": "curios_kb",
            }
            mod_id = f"{NS}:{suffix_map[attr]}"
            recalc_lines.append(
                f"execute if score @s {obj} matches {cid} run attribute @s {attr} modifier add {mod_id} {val} {op}"
            )

    # Apply exact STATUS.md B2 caps:
    # max_health: UNCAPPED | attack_damage: UNCAPPED | armor <= 6.0 (600) | speed <= 20% (20) | luck <= 4.0 (400) | reach <= 0.5 (50)
    recalc_lines += [
        "execute if score #c_arm tm.misc matches 601.. run scoreboard players set #c_arm tm.misc 600",
        "execute if score #c_spd tm.misc matches 21.. run scoreboard players set #c_spd tm.misc 20",
        "execute if score #c_lck tm.misc matches 401.. run scoreboard players set #c_lck tm.misc 400",
        "execute if score #c_rch tm.misc matches 51.. run scoreboard players set #c_rch tm.misc 50",
        # Convert fixed-point scores into double storage for macro attribute application
        f"data modify storage {NS}:temp cur_stats set value {{hp:0.0d,dmg:0.0d,arm:0.0d,spd:0.0d,lck:0.0d,rch:0.0d}}",
        f"execute store result storage {NS}:temp cur_stats.hp double 0.01 run scoreboard players get #c_hp tm.misc",
        f"execute store result storage {NS}:temp cur_stats.dmg double 0.01 run scoreboard players get #c_dmg tm.misc",
        f"execute store result storage {NS}:temp cur_stats.arm double 0.01 run scoreboard players get #c_arm tm.misc",
        f"execute store result storage {NS}:temp cur_stats.spd double 0.01 run scoreboard players get #c_spd tm.misc",
        f"execute store result storage {NS}:temp cur_stats.lck double 0.01 run scoreboard players get #c_lck tm.misc",
        f"execute store result storage {NS}:temp cur_stats.rch double 0.01 run scoreboard players get #c_rch tm.misc",
        f"function {NS}:curios/apply_stats_macro with storage {NS}:temp cur_stats",
        # Sync Ironclad Counter tag (if unequipped, clear stacks but preserve CD!)
        "execute if score @s tm.cur_hands matches 22 run tag @s add tm.curio.ironclad_gauntlets",
        "execute unless score @s tm.cur_hands matches 22 if entity @s[tag=tm.curio.ironclad_gauntlets] run scoreboard players set @s tm.ic_stacks 0",
        "execute unless score @s tm.cur_hands matches 22 run tag @s remove tm.curio.ironclad_gauntlets",
    ]
    write_fn("curios/recalc_stats.mcfunction", recalc_lines)

    write_fn(
        "curios/apply_stats_macro.mcfunction",
        [
            f"$execute if score #c_hp tm.misc matches 1.. run attribute @s minecraft:max_health modifier add {NS}:curios_hp $(hp) add_value",
            f"$execute if score #c_dmg tm.misc matches 1.. run attribute @s minecraft:attack_damage modifier add {NS}:curios_dmg $(dmg) add_value",
            f"$execute if score #c_arm tm.misc matches 1.. run attribute @s minecraft:armor modifier add {NS}:curios_armor $(arm) add_value",
            f"$execute if score #c_spd tm.misc matches 1.. run attribute @s minecraft:movement_speed modifier add {NS}:curios_spd $(spd) add_multiplied_base",
            f"$execute if score #c_lck tm.misc matches 1.. run attribute @s minecraft:luck modifier add {NS}:curios_luck $(lck) add_value",
            f"$execute if score #c_rch tm.misc matches 1.. run attribute @s minecraft:entity_interaction_range modifier add {NS}:curios_reach $(rch) add_value",
        ],
    )

    # Show currently equipped 6 slots in chat
    show_lines = [
        'tellraw @s [{"text":"══════ 💍 6 Ô PHỤ KIỆN CURIOS (DATAPACK 26.3) ══════","color":"aqua","bold":true}]',
    ]
    for slot, label, unequip_code in SLOTS:
        obj = f"tm.cur_{slot}"
        show_lines.append(
            f'execute unless score @s {obj} matches 1.. run tellraw @s [{{"text":"  • {label}: ","color":"gold"}},{{"text":"(Trống)","color":"dark_gray"}}]'
        )
        for cid, _, cslot, vi_name, _, _ in CURIO_CATALOG:
            if cslot == slot:
                show_lines.append(
                    f'execute if score @s {obj} matches {cid} run tellraw @s [{{"text":"  • {label}: ","color":"gold"}},{{"text":"{vi_name} ","color":"green","bold":true}},{{"text":"[Tháo]","color":"red","click_event":{{"action":"run_command","command":"/trigger tm_curios set {unequip_code}"}}}}]'
                )
    write_fn("curios/show_equipped.mcfunction", show_lines)

    # Native MC 26.3 Curios Dialog
    actions = [
        {
            "label": {"text": "✦ Đeo Cổ Vật Đang Cầm Tay Chính", "color": "green"},
            "action": {"type": "minecraft:run_command", "command": "trigger tm_curios set 10"},
        },
        {
            "label": {"text": "📋 Xem 6 Ô Đang Đeo & Tháo Nhanh", "color": "aqua"},
            "action": {"type": "minecraft:run_command", "command": "trigger tm_curios set 30"},
        },
    ]
    for slot, label, code in SLOTS:
        actions.append(
            {
                "label": {"text": f"✖ Tháo Ô {label}", "color": "yellow"},
                "action": {"type": "minecraft:run_command", "command": f"trigger tm_curios set {code}"},
            }
        )
    actions += [
        {
            "label": {"text": "♻ Đồng Bộ Lại Chỉ Số", "color": "light_purple"},
            "action": {"type": "minecraft:run_command", "command": "trigger tm_curios set 40"},
        },
        {
            "label": {"text": "⬅ Quay Lại Sổ Tay Chính", "color": "gray"},
            "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 1"},
        },
    ]
    write_json(
        DP / "dialog" / "curios.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "💍 Khoang 6 Ô Cổ Vật Curios (Datapack 26.3)", "color": "aqua", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Cầm Cổ Vật hoặc Di Vật Boss trên tay chính rồi bấm [Đeo Cổ Vật]. Giữ nguyên toàn bộ NBT/Phù Phép, mở trần Máu & Sát thương (trần Giáp +6, Tốc +20%, May +4, Tầm +0.5b), chặn trinket Stellarity.",
                        "color": "gray",
                    },
                }
            ],
            "columns": 2,
            "actions": actions,
        },
    )


def build_ironclad_counter() -> None:
    """100% Datapack Ironclad Counter (Bao Tay Thiết Kỵ — 3 stacks, 1.5s ICD, 10s expiry, 10s CD shockwave)."""
    write_json(
        DP / "advancement" / "event" / "ironclad_charge.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "damaged": {
                    "trigger": "minecraft:entity_hurt_player",
                    "conditions": {
                        "damage": {
                            "type": {
                                "tags": [
                                    {"id": "#minecraft:is_fall", "expected": False},
                                    {"id": "#minecraft:is_fire", "expected": False},
                                    {"id": "#minecraft:is_drowning", "expected": False},
                                    {"id": "#minecraft:bypasses_invulnerability", "expected": False},
                                ]
                            }
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:curios/ironclad/on_charge"},
        },
    )
    write_json(
        DP / "advancement" / "event" / "ironclad_discharge.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "melee": {
                    "trigger": "minecraft:player_hurt_entity",
                    "conditions": {
                        "damage": {
                            "type": {
                                "is_direct": True
                            }
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:curios/ironclad/on_discharge"},
        },
    )

    write_fn(
        "curios/ironclad/on_charge.mcfunction",
        [
            f"advancement revoke @s only {NS}:event/ironclad_charge",
            "execute unless entity @s[tag=tm.curio.ironclad_gauntlets] run return 0",
            "execute store result score #now tm.misc run time query gametime",
            # Check 10s discharge CD & 1.5s (30t) charge ICD
            "execute if score #now tm.misc < @s tm.ic_cd run return 0",
            "execute if score #now tm.misc < @s tm.ic_icd run return 0",
            # Expire stale stacks > 10s (200t)
            "execute if score #now tm.misc >= @s tm.ic_exp run scoreboard players set @s tm.ic_stacks 0",
            "execute if score @s tm.ic_stacks matches ..2 run scoreboard players add @s tm.ic_stacks 1",
            "scoreboard players operation @s tm.ic_icd = #now tm.misc",
            "scoreboard players add @s tm.ic_icd 30",
            "scoreboard players operation @s tm.ic_exp = #now tm.misc",
            "scoreboard players add @s tm.ic_exp 200",
            "playsound minecraft:block.anvil.place player @s ~ ~ ~ 0.4 1.6",
            "scoreboard players set @s tm.hud_alert_cd 2",
            'title @s actionbar [{"text":"✦ Chấn Lực Thiết Kỵ: ","color":"#38BDF8","bold":true},{"score":{"name":"@s","objective":"tm.ic_stacks"},"color":"gold","bold":true},{"text":"/3","color":"gray"}]',
        ],
    )

    write_fn(
        "curios/ironclad/on_discharge.mcfunction",
        [
            f"execute unless entity @s[tag=tm.curio.ironclad_gauntlets] run return run advancement revoke @s only {NS}:event/ironclad_discharge",
            f"execute unless score @s tm.ic_stacks matches 3.. run return run advancement revoke @s only {NS}:event/ironclad_discharge",
            "execute store result score #now tm.misc run time query gametime",
            "execute if score #now tm.misc >= @s tm.ic_exp run scoreboard players set @s tm.ic_stacks 0",
            f"execute unless score @s tm.ic_stacks matches 3.. run return run advancement revoke @s only {NS}:event/ironclad_discharge",
            f"execute if score #now tm.misc < @s tm.ic_cd run return run advancement revoke @s only {NS}:event/ironclad_discharge",
            # Discharge using rpg_proc (bypasses melee hurt-cooldown; revokes AFTER /damage to prevent re-entry!)
            "scoreboard players set @s tm.ic_stacks 0",
            "scoreboard players operation @s tm.ic_cd = #now tm.misc",
            "scoreboard players add @s tm.ic_cd 200",
            "tag @s add tm.atk_tmp",
            f"execute as @n[type=!#{NS}:invalid_targets,type=!player,distance=..5.5] at @s run damage @s 3.0 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            f"execute as @e[type=!#{NS}:invalid_targets,type=!player,distance=..3.5,limit=3] at @s run damage @s 2.0 {NS}:rpg_proc by @p[tag=tm.atk_tmp]",
            "tag @s remove tm.atk_tmp",
            "particle minecraft:sonic_boom ~ ~1.0 ~ 0 0 0 0 1",
            "particle minecraft:electric_spark ~ ~1.0 ~ 1.0 0.4 1.0 0.08 22",
            "playsound minecraft:entity.warden.sonic_boom player @a[distance=..18] ~ ~ ~ 0.65 1.35",
            "scoreboard players set @s tm.hud_alert_cd 2",
            'title @s actionbar [{"text":"⚡ PHẢN CHẤN THIẾT KỴ! ","color":"#38BDF8","bold":true},{"text":"+3.0 Phép & Sóng 3b (CD 10s)","color":"yellow"}]',
            f"advancement revoke @s only {NS}:event/ironclad_discharge",
        ],
    )


def main() -> int:
    build_curios_system()
    build_ironclad_counter()
    print("[Wave 2B] Generated 6-Slot Curios Datapack (Dialog + storage + B2 caps) & Ironclad Counter.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
