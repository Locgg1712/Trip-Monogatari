#!/usr/bin/env python3
"""
Wave D2 Generator — 5 Independent Classes & Extensible Data-Driven Skill Tree (MC 26.3).

Reads `tools/class_skill_tree_schema.json` and generates:
1. Datapack functions under `function/classes/**`:
   - init.mcfunction (scoreboards & trigger enable)
   - tick_1s.mcfunction (trigger poll, death re-apply, boss/milestone SP awards, passive perks)
   - handle_trigger.mcfunction (/trigger tm_class dispatcher for hub, class select, nodes, respec)
   - on_codex_use.mcfunction (zero-tick right-click Sổ Chức Nghiệp -> native MC 26.3 dialog)
   - on_boss_kill.mcfunction (zero-tick boss kill SP grant up to cap 15)
   - on_hit.mcfunction & on_hurt.mcfunction (capped Tier 3 combat perks)
   - select_class.mcfunction, open_tree.mcfunction, show_profile.mcfunction, respec.mcfunction
   - recalc_stats.mcfunction & apply_stats_macro.mcfunction (strictly capped attribute modifiers)
   - nodes/<node_id>.mcfunction (per-node validation, prereq check, SP spend & recalc)
2. Native MC 26.3 Dialogs: `dialog/class_hub.json` + 5 `dialog/class_<id>.json` (3-column tree layout).
3. Physical item `Sổ Chức Nghiệp` (`class_codex`):
   - `loot_table/item/class_codex.json`, `recipe/class_codex.json` (1 Book + 1 Iron Ingot + 1 Feather)
   - `advancement/event/class_codex_use.json`, `class_boss_kill.json`, `class_on_hit.json`, `class_on_hurt.json`
4. Resource Pack 16x16 pixel-art crest-tome icon:
   - `textures/item/class_codex.png`, `models/item/class_codex.json`, `items/class_codex.json`

To expand to 100+ nodes or Tier 4-5 branches later: edit `tools/class_skill_tree_schema.json` and re-run!
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "tools" / "class_skill_tree_schema.json"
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


def generate_class_codex_icon() -> None:
    """Create a crisp 16x16 pixel-art royal crimson & gold crest-tome PNG."""
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()

    palette = {
        ".": (0, 0, 0, 0),
        "O": (38, 18, 22, 255),      # dark outline
        "R": (153, 27, 45, 255),     # crimson leather cover
        "r": (185, 42, 62, 255),     # bright crimson highlight
        "d": (108, 18, 32, 255),     # deep spine shadow
        "G": (245, 194, 66, 255),    # gold trim/clasp
        "g": (196, 138, 28, 255),    # dark gold shadow
        "P": (244, 235, 210, 255),   # parchment pages
        "p": (212, 198, 168, 255),   # shaded pages
        "S": (226, 236, 245, 255),   # silver sword crest
        "s": (148, 163, 184, 255),   # steel crest shadow
        "B": (56, 189, 248, 255),    # cyan jewel accent
    }

    grid = [
        "....OOOOOOOOO...",
        "...OGrrrrrrrGO..",
        "..OdGRrrrrrrGO..",
        "..OdRRrrSrrRGO..",
        "..OdRRrSSSrRGO..",
        "..OdRRrrSrrRGO..",
        "..OdRRrGSGrRGO..",
        "..OdRRrrBrrRGO..",
        "..OdRRrrsrrRGO..",
        "..OdRRRRRRRRGO..",
        "..OdGRrrrrrGGO..",
        "..OgdGGGGGGgGO..",
        "..OOpPPPPPPpO...",
        "...OOpPPPPpO....",
        "....OOOOOOO.....",
        "................",
    ]
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            px[x, y] = palette[ch]

    tex_path = RP / "textures" / "item" / "class_codex.png"
    tex_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(tex_path, format="PNG")

    write_json(
        RP / "models" / "item" / "class_codex.json",
        {
            "parent": "minecraft:item/generated",
            "textures": {"layer0": f"{NS}:item/class_codex"},
        },
    )
    write_json(
        RP / "items" / "class_codex.json",
        {
            "model": {
                "type": "minecraft:model",
                "model": f"{NS}:item/class_codex",
            }
        },
    )


def build_codex_item_and_recipe() -> None:
    components = {
        "minecraft:item_name": {
            "text": "Sổ Chức Nghiệp (5 Phái · Cây Kỹ Năng)",
            "color": "#F59E0B",
            "bold": True,
        },
        "minecraft:item_model": f"{NS}:class_codex",
        "minecraft:max_stack_size": 1,
        "minecraft:rarity": "rare",
        "minecraft:enchantment_glint_override": True,
        "minecraft:damage_resistant": {"types": "#minecraft:is_fire"},
        "minecraft:consumable": {
            "consume_seconds": 3600.0,
            "animation": "none",
            "has_consume_particles": False,
        },
        "minecraft:use_cooldown": {
            "seconds": 0.5,
            "cooldown_group": f"{NS}:class_codex",
        },
        "minecraft:custom_data": {
            f"{NS}:item": "class_codex",
        },
        "minecraft:lore": [
            {
                "text": "Chuột Phải để mở Cây Kỹ Năng 5 Chức Nghiệp!",
                "color": "#FEF08A",
                "italic": False,
            },
            {
                "text": "Độc lập hoàn toàn với 8 Chủng Tộc & 4 Hệ Ngự Thuật.",
                "color": "aqua",
                "italic": False,
            },
            {
                "text": "Nhận +1 Điểm Kỹ Năng khi hạ Boss (tối đa 15 điểm).",
                "color": "green",
                "italic": False,
            },
            {
                "text": "Chế tạo: 1 Sách + 1 Thỏi Sắt + 1 Lông Vũ",
                "color": "gray",
                "italic": True,
            },
        ],
    }

    write_json(
        DP / "loot_table" / "item" / "class_codex.json",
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
                                    "components": components,
                                }
                            ],
                        }
                    ],
                }
            ]
        },
    )

    write_json(
        DP / "recipe" / "class_codex.json",
        {
            "type": "minecraft:crafting_shapeless",
            "category": "equipment",
            "ingredients": [
                "minecraft:book",
                "minecraft:iron_ingot",
                "minecraft:feather",
            ],
            "result": {
                "id": "minecraft:flint",
                "count": 1,
                "components": components,
            },
        },
    )


def build_event_advancements() -> None:
    # 1. Right-click Sổ Chức Nghiệp (using_item on inert flint with long consumable)
    write_json(
        DP / "advancement" / "event" / "class_codex_use.json",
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
                                    f"{NS}:item": "class_codex"
                                }
                            },
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:classes/on_codex_use"},
        },
    )

    # 2. Zero-tick Boss kill SP award (covers vanilla bosses + tagged trip_boss mobs)
    write_json(
        DP / "advancement" / "event" / "class_boss_kill.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "kill_wither": {
                    "trigger": "minecraft:player_killed_entity",
                    "conditions": {
                        "entity": {
                            "type": "minecraft:entity_properties",
                            "entity": "this",
                            "predicate": {"entity_type": "minecraft:wither"},
                        }
                    },
                },
                "kill_dragon": {
                    "trigger": "minecraft:player_killed_entity",
                    "conditions": {
                        "entity": {
                            "type": "minecraft:entity_properties",
                            "entity": "this",
                            "predicate": {"entity_type": "minecraft:ender_dragon"},
                        }
                    },
                },
                "kill_warden": {
                    "trigger": "minecraft:player_killed_entity",
                    "conditions": {
                        "entity": {
                            "type": "minecraft:entity_properties",
                            "entity": "this",
                            "predicate": {"entity_type": "minecraft:warden"},
                        }
                    },
                },
                "kill_trip_boss": {
                    "trigger": "minecraft:player_killed_entity",
                    "conditions": {
                        "entity": {
                            "type": "minecraft:entity_properties",
                            "entity": "this",
                            "predicate": {"nbt": '{Tags:["trip_boss"]}'},
                        }
                    },
                },
            },
            "requirements": [
                ["kill_wither", "kill_dragon", "kill_warden", "kill_trip_boss"]
            ],
            "rewards": {"function": f"{NS}:classes/on_boss_kill"},
        },
    )

    # 3. Zero-tick Class combat on-hit (for Mage Starburst, Assassin Opening/Venom)
    write_json(
        DP / "advancement" / "event" / "class_on_hit.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "hit": {
                    "trigger": "minecraft:player_hurt_entity",
                    "conditions": {"damage": {"blocked": False}},
                }
            },
            "rewards": {"function": f"{NS}:classes/on_hit"},
        },
    )

    # 4. Zero-tick Class combat on-hurt (for Warrior Grit & Paladin Counter)
    write_json(
        DP / "advancement" / "event" / "class_on_hurt.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "hurt": {
                    "trigger": "minecraft:entity_hurt_player",
                    "conditions": {"damage": {"blocked": False}},
                }
            },
            "rewards": {"function": f"{NS}:classes/on_hurt"},
        },
    )


def build_dialogs(schema: dict[str, Any]) -> None:
    classes = schema["classes"]
    sp_cap = schema["skill_point_cap"]

    # Main Class Hub Dialog
    hub_actions = []
    for cls in classes:
        hub_actions.append(
            {
                "label": {
                    "text": f"{cls['icon']} {cls['title_vi']} ({' · '.join(b['title_vi'] for b in cls['branches'])})",
                    "color": cls["color"],
                },
                "action": {
                    "type": "minecraft:run_command",
                    "command": f"trigger tm_class set {10 + cls['num_id']}",
                },
            }
        )

    hub_actions.extend(
        [
            {
                "label": {
                    "text": "🌳 Mở Cây Kỹ Năng Chức Nghiệp Hiện Tại",
                    "color": "green",
                },
                "action": {
                    "type": "minecraft:run_command",
                    "command": "trigger tm_class set 3",
                },
            },
            {
                "label": {
                    "text": "📊 Xem Hồ Sơ & Điểm Kỹ Năng (SP)",
                    "color": "aqua",
                },
                "action": {
                    "type": "minecraft:run_command",
                    "command": "trigger tm_class set 2",
                },
            },
            {
                "label": {
                    "text": "♻ Tẩy Toàn Bộ Điểm & Đổi Chức Nghiệp",
                    "color": "yellow",
                },
                "action": {
                    "type": "minecraft:run_command",
                    "command": "trigger tm_class set 9",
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
        ]
    )

    write_json(
        DP / "dialog" / "class_hub.json",
        {
            "type": "minecraft:multi_action",
            "title": {
                "text": "⚔ Sổ Chức Nghiệp — 5 Phái & Cây Kỹ Năng",
                "color": "gold",
                "bold": True,
            },
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": (
                            f"Chọn 1 trong 5 Chức Nghiệp độc lập (không khóa Chủng Tộc hay Ngự Thuật). "
                            f"Hạ Boss & đạt mốc lớn nhận +1 Điểm Kỹ Năng (tối đa {sp_cap} điểm). "
                            f"Mỗi chức nghiệp có 3 nhánh × 3 tầng (T1: 1đ · T2: 2đ · T3: 3đ) — mọi chỉ số đều kẹp trần cân bằng Boss V3."
                        ),
                        "color": "gray",
                    },
                }
            ],
            "columns": 1,
            "actions": hub_actions,
        },
    )

    # Individual Class Skill Tree Dialogs (3-column visual tree: Row 1=T1, Row 2=T2, Row 3=T3, Row 4=T4)
    for cls in classes:
        branches = cls["branches"]
        branch_summary = "T4 · Chọn 1 chuyên tinh. Tẩy điểm để đổi nhánh và hoàn lại SP.\n" + "\n".join(
            f"• {b['title_vi']} ({b['role_vi']}): "
            + " → ".join(f"{n['title_vi']} [{n['cost']}đ]" for n in b["nodes"])
            for b in branches
        )

        max_tiers = max(len(b["nodes"]) for b in branches)
        tree_actions = []
        for tier_idx in range(max_tiers):
            for b in branches:
                if tier_idx < len(b["nodes"]):
                    n = b["nodes"][tier_idx]
                    tree_actions.append(
                        {
                            "tooltip": {"text": n["desc_vi"]},
                            "label": {
                                "text": f"[T{n['tier']}·{n['cost']}đ] {n['title_vi']} ({b['title_vi']})",
                                "color": b["color"],
                            },
                            "action": {
                                "type": "minecraft:run_command",
                                "command": f"trigger tm_class set {n['code']}",
                            },
                        }
                    )

        tree_actions.extend(
            [
                {
                    "label": {"text": "📊 Xem Điểm & Nút Đã Mở", "color": "aqua"},
                    "action": {
                        "type": "minecraft:run_command",
                        "command": "trigger tm_class set 2",
                    },
                },
                {
                    "label": {"text": "♻ Tẩy Điểm Kỹ Năng", "color": "yellow"},
                    "action": {
                        "type": "minecraft:run_command",
                        "command": "trigger tm_class set 9",
                    },
                },
                {
                    "label": {"text": "⬅ Về Sổ Chức Nghiệp", "color": "gray"},
                    "action": {
                        "type": "minecraft:run_command",
                        "command": "trigger tm_class set 1",
                    },
                },
            ]
        )

        write_json(
            DP / "dialog" / f"class_{cls['id']}.json",
            {
                "type": "minecraft:multi_action",
                "title": {
                    "text": f"{cls['icon']} Cây Kỹ Năng: {cls['title_vi']}",
                    "color": cls["color"],
                    "bold": True,
                },
                "body": [
                    {
                        "type": "minecraft:plain_message",
                        "contents": {
                            "text": f"{cls['summary_vi']}\n{branch_summary}\n(Bấm vào từng nút T1 → T2 → T3 theo cột để nâng cấp.)",
                            "color": "gray",
                        },
                    }
                ],
                "columns": len(branches),
                "actions": tree_actions,
            },
        )


def build_functions(schema: dict[str, Any]) -> int:
    fn_count = 0

    def emit(rel: str, lines: list[str]) -> None:
        nonlocal fn_count
        write_fn(f"classes/{rel}.mcfunction", lines)
        fn_count += 1

    classes = schema["classes"]
    attr_caps: dict[str, dict[str, Any]] = schema["attribute_caps"]
    sp_cap: int = schema["skill_point_cap"]
    starter_sp: int = schema["starter_skill_points"]
    milestones = schema["milestone_sp_sources"]

    # Collect all nodes across all classes
    all_nodes: list[tuple[dict[str, Any], dict[str, Any], dict[str, Any]]] = []
    for cls in classes:
        for branch in cls["branches"]:
            for node in branch["nodes"]:
                all_nodes.append((cls, branch, node))

    # 1. classes/init.mcfunction
    emit(
        "init",
        [
            "# Wave D2: 5 Independent Classes & Data-Driven Skill Tree Init (MC 26.3)",
            "scoreboard objectives add tm_class trigger",
            "scoreboard objectives add tm.class_id dummy",
            "scoreboard objectives add tm.skill_pts dummy",
            "scoreboard objectives add tm.skill_pts_earned dummy",
            "scoreboard objectives add tm.skill_pts_spent dummy",
            "scoreboard objectives add tm.cls_ui_cd dummy",
            "scoreboard objectives add tm.cls_perk_cd dummy",
            "scoreboard objectives add tm.cls_aura_t dummy",
            "scoreboard objectives add tm.cls_kill_cd dummy",
            "scoreboard objectives add tm.cls_bar_t dummy",
            "scoreboard objectives add tm.cls_res_t dummy",
            "execute unless score #classes_d2 tm.cfg matches 0..1 run scoreboard players set #classes_d2 tm.cfg 1",
            "scoreboard players enable @a tm_class",
        ],
    )

    # 2. classes/on_codex_use.mcfunction (zero-tick right-click Sổ Chức Nghiệp)
    emit(
        "on_codex_use",
        [
            f"advancement revoke @s only {NS}:event/class_codex_use",
            "execute if score @s tm.cls_ui_cd matches 1.. run return 0",
            "scoreboard players set @s tm.cls_ui_cd 1",
            "scoreboard players enable @s tm_class",
            "playsound minecraft:item.book.page_turn player @s ~ ~ ~ 0.9 1.1",
            f"execute if score @s tm.class_id matches 1.. run return run function {NS}:classes/open_tree",
            f"dialog show @s {NS}:class_hub",
        ],
    )

    # 3. classes/open_tree.mcfunction
    open_lines = [
        "# Open the player's current class skill tree dialog (or hub if unassigned)",
        "scoreboard players enable @s tm_class",
        f"execute unless score @s tm.class_id matches 1.. run return run dialog show @s {NS}:class_hub",
    ]
    for cls in classes:
        open_lines.append(
            f"execute if score @s tm.class_id matches {cls['num_id']} run dialog show @s {NS}:class_{cls['id']}"
        )
    emit("open_tree", open_lines)

    # 4. classes/handle_trigger.mcfunction
    trig_lines = [
        "# /trigger tm_class dispatcher",
        f"execute if score @s tm_class matches 1 run dialog show @s {NS}:class_hub",
        f"execute if score @s tm_class matches 2 run function {NS}:classes/show_profile",
        f"execute if score @s tm_class matches 3 run function {NS}:classes/open_tree",
        f"execute if score @s tm_class matches 9 run function {NS}:classes/respec",
    ]
    for cls in classes:
        trig_lines.append(
            f"execute if score @s tm_class matches {10 + cls['num_id']} run function {NS}:classes/select_{cls['id']}"
        )
    for cls, _branch, node in all_nodes:
        trig_lines.append(
            f"execute if score @s tm_class matches {node['code']} run function {NS}:classes/nodes/{node['id']}"
        )
    trig_lines += [
        "scoreboard players set @s tm_class 0",
        "scoreboard players enable @s tm_class",
    ]
    emit("handle_trigger", trig_lines)

    # 5. Per-class select functions (decoupled from Race & Element!)
    for cls in classes:
        emit(
            f"select_{cls['id']}",
            [
                f"# Select Class: {cls['title_vi']} (decoupled from 8 Races & 4 Bending Elements)",
                f"execute if score @s tm.class_id matches {cls['num_id']} run return run dialog show @s {NS}:class_{cls['id']}",
                "execute if score @s tm.class_id matches 1.. run tellraw @s [{\"text\":\"[Chức Nghiệp] \",\"color\":\"red\",\"bold\":true},{\"text\":\"Bạn đã có chức nghiệp! Bấm '♻ Tẩy Toàn Bộ Điểm & Đổi Chức Nghiệp' trong Sổ Chức Nghiệp nếu muốn chuyển phái.\",\"color\":\"yellow\"}]",
                "execute if score @s tm.class_id matches 1.. run return 0",
                f"scoreboard players set @s tm.class_id {cls['num_id']}",
                f"execute unless score @s tm.skill_pts_earned matches 1.. run scoreboard players add @s tm.skill_pts {starter_sp}",
                f"execute unless score @s tm.skill_pts_earned matches 1.. run scoreboard players set @s tm.skill_pts_earned {starter_sp}",
                f"execute unless score @s tm.skill_pts_spent matches 0.. run scoreboard players set @s tm.skill_pts_spent 0",
                "playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.15",
                "particle minecraft:enchant ~ ~1.2 ~ 0.5 0.6 0.5 0.2 24 force @a[distance=..32]",
                f'tellraw @s [{{"text":"✦ [Chức Nghiệp] ","color":"gold","bold":true}},{{"text":"Bạn đã gia nhập phái ","color":"gray"}},{{"text":"{cls["icon"]} {cls["title_vi"]}","color":"{cls["color"]}","bold":true}},{{"text":"! (SP hiện có: ","color":"gray"}},{{"score":{{"name":"@s","objective":"tm.skill_pts"}},"color":"green","bold":true}},{{"text":"đ)","color":"gray"}}]',
                f"function {NS}:classes/recalc_stats",
                f"dialog show @s {NS}:class_{cls['id']}",
            ],
        )

    # 6. classes/respec.mcfunction (clean full refund & allow picking a new class)
    respec_lines = [
        "# Full clean respec: refund all spent Skill Points and clear class modifiers",
        "execute unless score @s tm.class_id matches 1.. run tellraw @s [{\"text\":\"[Chức Nghiệp] \",\"color\":\"gray\"},{\"text\":\"Bạn chưa chọn chức nghiệp nào!\",\"color\":\"yellow\"}]",
        "execute unless score @s tm.class_id matches 1.. run return 0",
    ]
    for _cls, _branch, node in all_nodes:
        respec_lines.append(f"tag @s remove tm.cn.{node['id']}")
    respec_lines += [
        "scoreboard players operation @s tm.skill_pts = @s tm.skill_pts_earned",
        "scoreboard players set @s tm.skill_pts_spent 0",
        "scoreboard players set @s tm.class_id 0",
        f"function {NS}:classes/recalc_stats",
        "playsound minecraft:block.beacon.deactivate player @s ~ ~ ~ 0.8 1.25",
        'tellraw @s [{"text":"♻ [Chức Nghiệp] ","color":"yellow","bold":true},{"text":"Đã tẩy toàn bộ Cây Kỹ Năng và hoàn lại ","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"green","bold":true},{"text":" Điểm Kỹ Năng! Bạn có thể chọn phái mới ngay.","color":"gray"}]',
        f"dialog show @s {NS}:class_hub",
    ]
    emit("respec", respec_lines)

    # 7. classes/show_profile.mcfunction
    prof_lines = [
        "scoreboard players add @s tm.skill_pts 0",
        "scoreboard players add @s tm.skill_pts_spent 0",
        "scoreboard players add @s tm.skill_pts_earned 0",
        'tellraw @s [{"text":"━━━━━━━━━ ⚔ HỒ SƠ CHỨC NGHIỆP ━━━━━━━━━","color":"gold","bold":true}]',
        'execute unless score @s tm.class_id matches 1.. run tellraw @s [{"text":"• Chức Nghiệp: ","color":"gray"},{"text":"Chưa chọn (chuột phải Sổ Chức Nghiệp)","color":"yellow"}]',
    ]
    for cls in classes:
        prof_lines.append(
            f'execute if score @s tm.class_id matches {cls["num_id"]} run tellraw @s [{{"text":"• Chức Nghiệp: ","color":"gray"}},{{"text":"{cls["icon"]} {cls["title_vi"]}","color":"{cls["color"]}","bold":true}}]'
        )
    prof_lines += [
        f'tellraw @s [{{"text":"• Điểm Kỹ Năng (SP): ","color":"gray"}},{{"score":{{"name":"@s","objective":"tm.skill_pts"}},"color":"green","bold":true}},{{"text":" khả dụng | Đã dùng: ","color":"gray"}},{{"score":{{"name":"@s","objective":"tm.skill_pts_spent"}},"color":"aqua"}},{{"text":" | Tổng kiếm: ","color":"gray"}},{{"score":{{"name":"@s","objective":"tm.skill_pts_earned"}},"color":"gold"}},{{"text":"/{sp_cap}","color":"dark_gray"}}]',
        'tellraw @s [{"text":"• Nút đã mở khóa:","color":"gray"}]',
    ]
    for cls, branch, node in all_nodes:
        prof_lines.append(
            f'execute if entity @s[tag=tm.cn.{node["id"]}] run tellraw @s [{{"text":"  ✓ [T{node["tier"]}] {node["title_vi"]}","color":"{branch["color"]}"}},{{"text":" — {node["desc_vi"]}","color":"gray"}}]'
        )
    emit("show_profile", prof_lines)

    # 8. Per-node unlock functions: classes/nodes/<node_id>.mcfunction
    node_title_map = {n["id"]: n["title_vi"] for _, _, n in all_nodes}
    for cls, branch, node in all_nodes:
        nid = node["id"]
        cost = node["cost"]
        prereq = node["prereq"]
        lines = [
            f"# Unlock Node: {nid} ({cls['title_vi']} / {branch['title_vi']} T{node['tier']}, cost={cost} SP)",
            f"execute unless score @s tm.class_id matches {cls['num_id']} run tellraw @s [{{\"text\":\"[Chức Nghiệp] \",\"color\":\"red\"}},{{\"text\":\"Nút này thuộc phái {cls['title_vi']}!\",\"color\":\"yellow\"}}]",
            f"execute unless score @s tm.class_id matches {cls['num_id']} run return 0",
            f"execute if entity @s[tag=tm.cn.{nid}] run tellraw @s [{{\"text\":\"[Cây Kỹ Năng] \",\"color\":\"aqua\"}},{{\"text\":\"Bạn đã mở khóa '{node['title_vi']}' rồi! ({node['desc_vi']})\",\"color\":\"gray\"}}]",
            f"execute if entity @s[tag=tm.cn.{nid}] run return 0",
        ]
        if node["tier"] == 4:
            for other in cls["branches"]:
                for peer in other["nodes"]:
                    if peer["tier"] == 4 and peer["id"] != nid:
                        lines.append(
                            f'execute if entity @s[tag=tm.cn.{peer["id"]}] run return run tellraw @s '
                            f'{{"text":"Đã chọn {peer["title_vi"]}. Tẩy điểm để đổi chuyên tinh T4.","color":"yellow"}}'
                        )
        if prereq:
            pre_title = node_title_map.get(prereq, prereq)
            lines += [
                f"execute unless entity @s[tag=tm.cn.{prereq}] run tellraw @s [{{\"text\":\"[Cây Kỹ Năng] \",\"color\":\"red\"}},{{\"text\":\"Cần mở khóa nút T{node['tier'] - 1} '{pre_title}' trước!\",\"color\":\"yellow\"}}]",
                f"execute unless entity @s[tag=tm.cn.{prereq}] run return 0",
            ]
        lines += [
            f"execute unless score @s tm.skill_pts matches {cost}.. run tellraw @s [{{\"text\":\"[Cây Kỹ Năng] \",\"color\":\"red\"}},{{\"text\":\"Cần {cost} Điểm Kỹ Năng (hiện có: \",\"color\":\"yellow\"}},{{\"score\":{{\"name\":\"@s\",\"objective\":\"tm.skill_pts\"}},\"color\":\"gold\"}},{{\"text\":\"đ). Hạ Boss để nhận thêm SP!\",\"color\":\"yellow\"}}]",
            f"execute unless score @s tm.skill_pts matches {cost}.. run return 0",
            f"scoreboard players remove @s tm.skill_pts {cost}",
            f"scoreboard players add @s tm.skill_pts_spent {cost}",
            f"tag @s add tm.cn.{nid}",
            f"function {NS}:classes/recalc_stats",
            "playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.85 1.35",
            "particle minecraft:happy_villager ~ ~1.2 ~ 0.4 0.5 0.4 0.1 16 force @a[distance=..24]",
            f'tellraw @s [{{"text":"✦ [Mở Khóa T{node["tier"]}] ","color":"gold","bold":true}},{{"text":"{node["title_vi"]}","color":"{branch["color"]}","bold":true}},{{"text":" — {node["desc_vi"]} (SP còn: ","color":"gray"}},{{"score":{{"name":"@s","objective":"tm.skill_pts"}},"color":"green","bold":true}},{{"text":"đ)","color":"gray"}}]',
            f"dialog show @s {NS}:class_{cls['id']}",
        ]
        emit(f"nodes/{nid}", lines)

    # 9. classes/recalc_stats.mcfunction & classes/apply_stats_macro.mcfunction
    recalc_lines = [
        "# Recalculate all Class Skill Tree attribute modifiers with strict Boss V3 fairness caps",
    ]
    for skey, scfg in attr_caps.items():
        recalc_lines.append(
            f"attribute @s {scfg['attribute']} modifier remove {scfg['modifier_id']}"
        )

    recalc_lines.append("# Fixed-point accumulators (x1000)")
    for skey in attr_caps:
        recalc_lines.append(f"scoreboard players set #cs_{skey} tm.misc 0")

    for _cls, _branch, node in all_nodes:
        nid = node["id"]
        for eff in node["effects"]:
            if "stat" in eff:
                skey = eff["stat"]
                val_i = int(round(eff["value"] * 1000))
                if val_i >= 0:
                    recalc_lines.append(
                        f"execute if entity @s[tag=tm.cn.{nid}] run scoreboard players add #cs_{skey} tm.misc {val_i}"
                    )
                else:
                    recalc_lines.append(
                        f"execute if entity @s[tag=tm.cn.{nid}] run scoreboard players remove #cs_{skey} tm.misc {abs(val_i)}"
                    )

    recalc_lines.append("# Enforce hard attribute caps")
    for skey, scfg in attr_caps.items():
        max_i = int(round(scfg["max"] * 1000))
        min_i = int(round(scfg["min"] * 1000))
        recalc_lines.append(
            f"execute if score #cs_{skey} tm.misc matches {max_i + 1}.. run scoreboard players set #cs_{skey} tm.misc {max_i}"
        )
        recalc_lines.append(
            f"execute if score #cs_{skey} tm.misc matches ..{min_i - 1} run scoreboard players set #cs_{skey} tm.misc {min_i}"
        )

    init_storage = ",".join(f"{k}:0.0d" for k in attr_caps)
    recalc_lines.append(f"data modify storage {NS}:cls_tmp stats set value {{{init_storage}}}")
    for skey in attr_caps:
        recalc_lines.append(
            f"execute store result storage {NS}:cls_tmp stats.{skey} double 0.001 run scoreboard players get #cs_{skey} tm.misc"
        )
    recalc_lines.append(
        f"function {NS}:classes/apply_stats_macro with storage {NS}:cls_tmp stats"
    )
    emit("recalc_stats", recalc_lines)

    macro_lines = ["# Apply non-zero capped class attribute modifiers via MC 26.3 macro"]
    for skey, scfg in attr_caps.items():
        macro_lines.append(
            f"$execute unless score #cs_{skey} tm.misc matches 0 run attribute @s {scfg['attribute']} modifier add {scfg['modifier_id']} $({skey}) {scfg['operation']}"
        )
    emit("apply_stats_macro", macro_lines)

    # 10. classes/grant_sp.mcfunction (central capped SP award helper)
    emit(
        "grant_sp",
        [
            f"# Grant +1 Skill Point up to strict cap {sp_cap}",
            f"execute if score @s tm.skill_pts_earned matches {sp_cap}.. run return 0",
            "scoreboard players add @s tm.skill_pts 1",
            "scoreboard players add @s tm.skill_pts_earned 1",
            "playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.9 1.4",
            f'tellraw @s [{{"text":"✦ [+1 ĐIỂM KỸ NĂNG] ","color":"gold","bold":true}},{{"text":"Bạn nhận được +1 Điểm Kỹ Năng Chức Nghiệp! (Tổng: ","color":"green"}},{{"score":{{"name":"@s","objective":"tm.skill_pts_earned"}},"color":"yellow","bold":true}},{{"text":"/{sp_cap} · Khả dụng: ","color":"gray"}},{{"score":{{"name":"@s","objective":"tm.skill_pts"}},"color":"aqua","bold":true}},{{"text":"đ)","color":"gray"}}]',
        ],
    )

    # 11. classes/on_boss_kill.mcfunction (zero-tick boss kill SP award)
    emit(
        "on_boss_kill",
        [
            f"advancement revoke @s only {NS}:event/class_boss_kill",
            "execute if score @s tm.cls_kill_cd matches 1.. run return 0",
            "scoreboard players set @s tm.cls_kill_cd 30",
            f"function {NS}:classes/grant_sp",
        ],
    )

    # 12. classes/on_hit.mcfunction (zero-tick capped T3 offensive perks)
    emit(
        "on_hit",
        [
            f"advancement revoke @s only {NS}:event/class_on_hit",
            "execute if score @s tm.cls_perk_cd matches 1.. run return 0",
            "# Mage T3 Tinh Cầu Phá Hủy: 2 magic splash within 3b (4s CD)",
            f"execute if entity @s[tag=tm.cn.mag_as_3] run function {NS}:classes/perk_mage_starburst",
            "# Assassin T3 Ám Sát Khai Cuộc: Speed I (2s) + 2 bonus dmg on nearest foe (4s CD)",
            f"execute if entity @s[tag=tm.cn.asn_le_3] run function {NS}:classes/perk_assassin_opening",
            "# Assassin T2 Độc Dược Linh Hoạt: Poison I (3s) on nearest mob (6s CD)",
            f"execute if entity @s[tag=tm.cn.asn_vs_2] unless score @s tm.cls_perk_cd matches 1.. run function {NS}:classes/perk_assassin_venom",
        ],
    )

    emit(
        "perk_mage_starburst",
        [
            "scoreboard players set @s tm.cls_perk_cd 4",
            f"execute positioned ^ ^1 ^2.5 as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,distance=..3.2,limit=3] at @s run damage @s 2 minecraft:magic",
            "particle minecraft:end_rod ^ ^1.1 ^2.2 0.5 0.4 0.5 0.04 10 force @a[distance=..32]",
            "playsound minecraft:block.amethyst_cluster.hit player @a[distance=..24] ~ ~ ~ 0.6 1.5",
        ],
    )

    emit(
        "perk_assassin_opening",
        [
            "scoreboard players set @s tm.cls_perk_cd 4",
            "effect give @s minecraft:speed 2 0 true",
            f"execute positioned ^ ^1 ^2 as @n[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,distance=..3.2] run damage @s 2 minecraft:player_attack",
            "particle minecraft:crit ^ ^1.1 ^1.8 0.35 0.3 0.35 0.08 8 force @a[distance=..24]",
        ],
    )

    emit(
        "perk_assassin_venom",
        [
            "scoreboard players set @s tm.cls_perk_cd 6",
            f"execute positioned ^ ^1 ^2 as @n[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,distance=..3.2] run effect give @s minecraft:poison 3 0 false",
            "particle minecraft:item_slime ^ ^1.1 ^1.8 0.3 0.25 0.3 0.05 8 force @a[distance=..24]",
        ],
    )

    # 13. classes/on_hurt.mcfunction (zero-tick Warrior Grit & Paladin Counter)
    emit(
        "on_hurt",
        [
            f"advancement revoke @s only {NS}:event/class_on_hurt",
            "execute if score @s tm.cls_perk_cd matches 1.. run return 0",
            "# Warrior T3 Bất Khuất Phản Sinh: Regen I (3s, 12s CD) when HP <= 8",
            "execute if entity @s[tag=tm.cn.war_un_3] store result score #chp tm.misc run data get entity @s Health 1",
            "execute if entity @s[tag=tm.cn.war_un_3] if score #chp tm.misc matches ..8 run effect give @s minecraft:regeneration 3 0 true",
            "execute if entity @s[tag=tm.cn.war_un_3] if score #chp tm.misc matches ..8 run scoreboard players set @s tm.cls_perk_cd 12",
            "execute if entity @s[tag=tm.cn.war_un_3] if score #chp tm.misc matches ..8 run particle minecraft:heart ~ ~1.2 ~ 0.4 0.3 0.4 0.02 5 force @a[distance=..24]",
            "# Paladin T3 Phán Quyết Phản Chấn: 2 magic pulse around 4b (5s CD)",
            f"execute if entity @s[tag=tm.cn.pal_rt_3] unless score @s tm.cls_perk_cd matches 1.. run function {NS}:classes/perk_paladin_counter",
        ],
    )

    emit(
        "perk_paladin_counter",
        [
            "scoreboard players set @s tm.cls_perk_cd 5",
            f"execute as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,distance=..4.0,limit=4] run damage @s 2 minecraft:magic",
            "particle minecraft:wax_on ~ ~1.0 ~ 1.2 0.3 1.2 0.05 14 force @a[distance=..32]",
            "playsound minecraft:block.bell.use player @a[distance=..24] ~ ~ ~ 0.65 1.4",
        ],
    )

    # 14. classes/tick_1s.mcfunction (runs once per second via main.mcfunction)
    tick_lines = [
        "# Wave D2: 1-second class tick (trigger dispatch, respawn sync, milestone SP, passive auras)",
        "execute unless score #classes_d2 tm.cfg matches 1 run return 0",
        "execute as @a at @s run function trip_monogatari:classes/player_tick_1s",
    ]
    emit("tick_1s", tick_lines)

    ptick_lines = [
        "scoreboard players enable @s tm_class",
        f"execute if score @s tm_class matches 1.. run function {NS}:classes/handle_trigger",
        "execute if score @s tm.cls_ui_cd matches 1.. run scoreboard players remove @s tm.cls_ui_cd 1",
        "execute if score @s tm.cls_perk_cd matches 1.. run scoreboard players remove @s tm.cls_perk_cd 1",
        "execute if score @s tm.cls_kill_cd matches 1.. run scoreboard players remove @s tm.cls_kill_cd 1",
        "# Re-apply capped class attributes cleanly after respawn",
        f"execute if score @s tm.deaths matches 1.. if score @s tm.class_id matches 1.. run function {NS}:classes/recalc_stats",
        "# Mage T3 Cộng Hưởng Tinh Thuần: accelerate Element Skill CD (-1s every 4s)",
        "execute if entity @s[tag=tm.cn.mag_re_3] run scoreboard players add @s tm.cls_res_t 1",
        "execute if entity @s[tag=tm.cn.mag_re_3] if score @s tm.cls_res_t matches 4.. run scoreboard players set @s tm.cls_res_t 0",
        "execute if entity @s[tag=tm.cn.mag_re_3] if score @s tm.cls_res_t matches 0 if score @s tm.elem_cd_until matches 20.. run scoreboard players remove @s tm.elem_cd_until 20",
        "# Mage T3 Kết Giới Hộ Mệnh: Absorption I (6s) every 20s",
        "execute if entity @s[tag=tm.cn.mag_wa_3] run scoreboard players add @s tm.cls_bar_t 1",
        "execute if entity @s[tag=tm.cn.mag_wa_3] if score @s tm.cls_bar_t matches 20.. run effect give @s minecraft:absorption 6 0 true",
        "execute if entity @s[tag=tm.cn.mag_wa_3] if score @s tm.cls_bar_t matches 20.. run scoreboard players set @s tm.cls_bar_t 0",
        "# Paladin T2/T3 Team Aura & Cleanse (8b radius)",
        "execute if entity @s[tag=tm.cn.pal_vg_2] run scoreboard players add @s tm.cls_aura_t 1",
        "execute if entity @s[tag=tm.cn.pal_vg_2] if score @s tm.cls_aura_t matches 6 run effect give @a[distance=..8] minecraft:regeneration 3 0 true",
        "execute if entity @s[tag=tm.cn.pal_vg_2] if score @s tm.cls_aura_t matches 6 run particle minecraft:happy_villager ~ ~1.0 ~ 1.5 0.3 1.5 0.02 8 force @a[distance=..24]",
        "execute if entity @s[tag=tm.cn.pal_vg_3] if score @s tm.cls_aura_t matches 8.. run effect clear @a[distance=..8] minecraft:poison",
        "execute if entity @s[tag=tm.cn.pal_vg_3] if score @s tm.cls_aura_t matches 8.. run effect clear @a[distance=..8] minecraft:weakness",
        "execute if entity @s[tag=tm.cn.pal_vg_3] if score @s tm.cls_aura_t matches 8.. run effect clear @a[distance=..8] minecraft:slowness",
        "execute if score @s tm.cls_aura_t matches 8.. run scoreboard players set @s tm.cls_aura_t 0",
        "# Check Boss Trophy & Major Milestone Advancements for automatic +1 SP (co-op safe, capped at 15)",
        f"execute unless score @s tm.skill_pts_earned matches {sp_cap}.. run function {NS}:classes/check_milestones",
    ]
    emit("player_tick_1s", ptick_lines)

    # 15. classes/check_milestones.mcfunction
    ms_lines = [f"# Automatic one-time +1 SP per Boss Trophy / Milestone advancement (cap {sp_cap})"]
    for ms in milestones:
        key = ms["key"]
        adv = ms["advancement"]
        ms_lines.append(
            f"execute if entity @s[advancements={{{adv}=true}},tag=!tm.sp_m.{key}] run function {NS}:classes/grant_sp"
        )
        ms_lines.append(
            f"execute if entity @s[advancements={{{adv}=true}},tag=!tm.sp_m.{key}] run tag @s add tm.sp_m.{key}"
        )
    emit("check_milestones", ms_lines)

    return fn_count


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    generate_class_codex_icon()
    build_codex_item_and_recipe()
    build_event_advancements()
    build_dialogs(schema)
    fn_count = build_functions(schema)

    total_nodes = sum(len(b["nodes"]) for c in schema["classes"] for b in c["branches"])
    print(
        f"[Wave D2] Generated {len(schema['classes'])} classes, {total_nodes} skill nodes, "
        f"{fn_count} mcfunctions, {len(schema['classes']) + 1} dialogs, class_codex item/recipe/icon."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
