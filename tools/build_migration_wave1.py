#!/usr/bin/env python3
"""
Migration Wave 1 Builder — EndPortalGuard + Thirst/Temp Unified HUD + Waystones (MC 26.3 Datapack).

Replaces:
  - EndPortalGuardListener.java (54 lines) -> 100% Datapack
  - ThirstTempTask.java (139 lines)        -> 100% Datapack + Unified ActionBar HUD
  - WaystoneManager.java (156 lines)       -> 100% Datapack + native MC 26.3 Dialog + macro /tp

Idempotent: safe to re-run at any time. Always run `python tests/validate.py` afterward.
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


def build_shared_pid() -> None:
    """Assign each player a persistent numeric ID (tm.pid) for multiplayer-safe data storage indexing."""
    write_fn(
        "survival/assign_pid.mcfunction",
        [
            "# Assign unique persistent numeric player ID for multiplayer-safe data storage",
            "scoreboard players add #next_pid tm.misc 1",
            "scoreboard players operation @s tm.pid = #next_pid tm.misc",
        ],
    )


def build_end_portal_guard() -> None:
    """Wave 1A: Zero-tick End Portal vanilla Eye of Ender blocker (supplements proactive interaction hitboxes)."""
    write_json(
        DP / "advancement" / "event" / "vanilla_ender_eye_portal.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "used_vanilla_eye": {
                    "trigger": "minecraft:item_used_on_block",
                    "conditions": {
                        "location": {
                            "type": "minecraft:all_of",
                            "terms": [
                                {
                                    "type": "minecraft:location_check",
                                    "predicate": {
                                        "block": {
                                            "blocks": "minecraft:end_portal_frame"
                                        }
                                    },
                                },
                                {
                                    "type": "minecraft:match_tool",
                                    "predicate": {
                                        "items": "minecraft:ender_eye"
                                    },
                                },
                            ],
                        }
                    },
                }
            },
            "rewards": {
                "function": f"{NS}:end_remastered/portal/block_vanilla_eye"
            },
        },
    )

    write_fn(
        "end_remastered/portal/block_vanilla_eye.mcfunction",
        [
            f"advancement revoke @s only {NS}:event/vanilla_ender_eye_portal",
            "execute unless score #end_remastered tm.cfg matches 1 run return 0",
            "# Do not interfere if Stellarity End Portal is already open or animating",
            "execute if entity @e[type=minecraft:marker,tag=stellarity.end_portal,distance=..10] run return 0",
            "execute if entity @e[type=minecraft:marker,tag=stellarity.end_portal_animation,distance=..10] run return 0",
            "# Strip any eye=true frame inserted by vanilla ender_eye and clear accidental vanilla portal",
            "fill ~-6 ~-3 ~-6 ~6 ~3 ~6 minecraft:end_portal_frame[eye=false,facing=north] replace minecraft:end_portal_frame[eye=true,facing=north]",
            "fill ~-6 ~-3 ~-6 ~6 ~3 ~6 minecraft:end_portal_frame[eye=false,facing=south] replace minecraft:end_portal_frame[eye=true,facing=south]",
            "fill ~-6 ~-3 ~-6 ~6 ~3 ~6 minecraft:end_portal_frame[eye=false,facing=east] replace minecraft:end_portal_frame[eye=true,facing=east]",
            "fill ~-6 ~-3 ~-6 ~6 ~3 ~6 minecraft:end_portal_frame[eye=false,facing=west] replace minecraft:end_portal_frame[eye=true,facing=west]",
            "fill ~-5 ~-2 ~-5 ~5 ~2 ~5 minecraft:air replace minecraft:end_portal",
            "# Refund consumed vanilla eye, warn player, and attach 3D interaction slots immediately",
            "give @s minecraft:ender_eye 1",
            "playsound minecraft:block.note_block.bass master @s ~ ~ ~ 0.9 0.7",
            'tellraw @s [{"text":"[Cổng The End] ","color":"red","bold":true},{"text":"Mắt Ender thường đã bị khóa! Hãy sưu tầm & lắp đủ 12/16 Mắt Ender 3D — gõ ","color":"yellow"},{"text":"/trigger tm_dialog","color":"gold","underlined":true,"click_event":{"action":"run_command","command":"/trigger tm_dialog set 30"}},{"text":" để xem hướng dẫn.","color":"yellow"}]',
            f"function {NS}:end_remastered/portal/scan_nearby",
        ],
    )


def build_thirst_temp_and_hud() -> None:
    """Wave 1B: Thirst & Temperature + Unified ActionBar HUD (MC 26.3 Datapack)."""
    # Predicates (MC 26.3 schema: "type": ...)
    write_json(
        DP / "predicate" / "dim" / "is_end.json",
        {
            "type": "minecraft:location_check",
            "predicate": {"dimension": "minecraft:the_end"},
        },
    )
    write_json(
        DP / "predicate" / "player" / "in_water.json",
        {
            "type": "minecraft:location_check",
            "predicate": {
                "fluid": {"fluids": "#minecraft:water"}
            },
        },
    )
    write_json(
        DP / "predicate" / "player" / "is_raining.json",
        {
            "type": "minecraft:weather_check",
            "raining": True,
        },
    )
    write_json(
        DP / "predicate" / "player" / "has_fire_res.json",
        {
            "type": "minecraft:entity_properties",
            "entity": "this",
            "predicate": {
                "effects": {"minecraft:fire_resistance": {}}
            },
        },
    )

    # Biome temperature tags (optional Terralith entries marked required: false so pure Vanilla never fails!)
    biome_tags = {
        "temp_hot": [
            "minecraft:desert",
            "minecraft:badlands",
            "minecraft:eroded_badlands",
            "minecraft:wooded_badlands",
            "minecraft:savanna",
            "minecraft:savanna_plateau",
            "minecraft:windswept_savanna",
            {"id": "terralith:red_oasis", "required": False},
            {"id": "terralith:desert_canyon", "required": False},
            {"id": "terralith:desert_spires", "required": False},
            {"id": "terralith:volcanic_crater", "required": False},
            {"id": "terralith:volcanic_peaks", "required": False},
            {"id": "terralith:caldera", "required": False},
        ],
        "temp_warm": [
            "minecraft:jungle",
            "minecraft:sparse_jungle",
            "minecraft:bamboo_jungle",
            "minecraft:mangrove_swamp",
            "minecraft:swamp",
            "minecraft:warm_ocean",
            {"id": "terralith:tropical_jungle", "required": False},
            {"id": "terralith:hot_shrubland", "required": False},
        ],
        "temp_cold": [
            "minecraft:snowy_plains",
            "minecraft:ice_spikes",
            "minecraft:snowy_taiga",
            "minecraft:snowy_beach",
            "minecraft:snowy_slopes",
            "minecraft:jagged_peaks",
            "minecraft:frozen_peaks",
            "minecraft:grove",
            "minecraft:frozen_ocean",
            "minecraft:deep_frozen_ocean",
            "minecraft:frozen_river",
            {"id": "terralith:glacial_chasm", "required": False},
            {"id": "terralith:ice_marsh", "required": False},
            {"id": "terralith:siberian_taiga", "required": False},
            {"id": "terralith:frozen_cliffs", "required": False},
        ],
        "temp_cool": [
            "minecraft:taiga",
            "minecraft:old_growth_pine_taiga",
            "minecraft:old_growth_spruce_taiga",
            "minecraft:windswept_hills",
            "minecraft:windswept_gravelly_hills",
            "minecraft:windswept_forest",
            "minecraft:stony_peaks",
            "minecraft:cold_ocean",
            "minecraft:deep_cold_ocean",
        ],
    }
    for tag_name, values in biome_tags.items():
        write_json(DP / "tags" / "worldgen" / "biome" / f"{tag_name}.json", {"values": values})
        write_json(
            DP / "predicate" / "biome" / f"{tag_name}.json",
            {
                "type": "minecraft:location_check",
                "predicate": {"biomes": f"#{NS}:{tag_name}"},
            },
        )

    # Zero-tick Hydration Advancements
    write_json(
        DP / "advancement" / "event" / "thirst_drink.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "drank": {
                    "trigger": "minecraft:consume_item",
                    "conditions": {
                        "item": {
                            "items": [
                                "minecraft:potion",
                                "minecraft:milk_bucket",
                                "minecraft:honey_bottle",
                            ]
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:survival/thirst_temp/on_drink"},
        },
    )
    write_json(
        DP / "advancement" / "event" / "thirst_fruit.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "ate_fruit": {
                    "trigger": "minecraft:consume_item",
                    "conditions": {
                        "item": {
                            "items": [
                                "minecraft:melon_slice",
                                "minecraft:sweet_berries",
                                "minecraft:glow_berries",
                                "minecraft:apple",
                            ]
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:survival/thirst_temp/on_fruit"},
        },
    )

    write_fn(
        "survival/thirst_temp/on_drink.mcfunction",
        [
            f"advancement revoke @s only {NS}:event/thirst_drink",
            "execute unless score #thirst_temp tm.cfg matches 1 run return 0",
            "scoreboard players add @s tm.thirst 8",
            "execute if score @s tm.thirst matches 21.. run scoreboard players set @s tm.thirst 20",
            "playsound minecraft:entity.generic.drink player @s ~ ~ ~ 0.6 1.2",
        ],
    )
    write_fn(
        "survival/thirst_temp/on_fruit.mcfunction",
        [
            f"advancement revoke @s only {NS}:event/thirst_fruit",
            "execute unless score #thirst_temp tm.cfg matches 1 run return 0",
            "scoreboard players add @s tm.thirst 2",
            "execute if score @s tm.thirst matches 21.. run scoreboard players set @s tm.thirst 20",
        ],
    )

    # 2-second Thirst & Temperature tick (Survival/Adventure only)
    write_fn(
        "survival/thirst_temp/tick_2s.mcfunction",
        [
            "execute unless score #thirst_temp tm.cfg matches 1 run return 0",
            "# Initialize thirst on first join or reset after death",
            "execute unless entity @s[tag=tm.thirst_init] run scoreboard players set @s tm.thirst 20",
            "tag @s add tm.thirst_init",
            "execute if score @s tm.deaths matches 1.. run scoreboard players set @s tm.thirst 20",
            "execute if score @s tm.deaths matches 1.. run scoreboard players set @s tm.thirst_drain 0",
            "execute if score @s tm.deaths matches 1.. run scoreboard players set @s tm.deaths 0",
            "# Decrement alert suppression timer if active",
            "execute if score @s tm.hud_alert_cd matches 1.. run scoreboard players remove @s tm.hud_alert_cd 1",
            "# Only drain / apply debuffs in Survival or Adventure",
            "execute if entity @s[gamemode=creative] run return 0",
            "execute if entity @s[gamemode=spectator] run return 0",
            "# Compute ambient temperature (Celsius)",
            "scoreboard players set @s tm.temp 22",
            f"execute if predicate {NS}:dim/is_nether run scoreboard players set @s tm.temp 48",
            f"execute if predicate {NS}:dim/is_end run scoreboard players set @s tm.temp 2",
            f"execute if predicate {NS}:dim/is_overworld if predicate {NS}:biome/temp_hot run scoreboard players set @s tm.temp 40",
            f"execute if predicate {NS}:dim/is_overworld if predicate {NS}:biome/temp_warm run scoreboard players set @s tm.temp 30",
            f"execute if predicate {NS}:dim/is_overworld if predicate {NS}:biome/temp_cold run scoreboard players set @s tm.temp -10",
            f"execute if predicate {NS}:dim/is_overworld if predicate {NS}:biome/temp_cool run scoreboard players set @s tm.temp 10",
            f"execute if predicate {NS}:player/in_water run scoreboard players remove @s tm.temp 8",
            f"execute if predicate {NS}:dim/is_overworld if predicate {NS}:player/is_raining run scoreboard players remove @s tm.temp 4",
            "# Drain thirst every ~44s (22 ticks of 2s clock); 2x drain in heat >= 38C",
            "scoreboard players add @s tm.thirst_drain 1",
            "execute if score @s tm.thirst_drain matches 22.. if score @s tm.temp matches 38.. run scoreboard players remove @s tm.thirst 2",
            "execute if score @s tm.thirst_drain matches 22.. if score @s tm.temp matches ..37 run scoreboard players remove @s tm.thirst 1",
            "execute if score @s tm.thirst_drain matches 22.. run scoreboard players set @s tm.thirst_drain 0",
            "execute if score @s tm.thirst matches ..-1 run scoreboard players set @s tm.thirst 0",
            "# Debuffs: Dehydration (<=3), Extreme Heat (>=46C unless Demon or Fire Resistance), Extreme Cold (<=-8C)",
            "execute if score @s tm.thirst matches ..3 run effect give @s minecraft:slowness 4 0 true",
            f"execute if score @s tm.temp matches 46.. unless entity @s[tag=tm.race.demon] unless predicate {NS}:player/has_fire_res run effect give @s minecraft:weakness 4 0 true",
            "execute if score @s tm.temp matches ..-8 run effect give @s minecraft:slowness 4 0 true",
            "execute if score @s tm.temp matches ..-8 if score #tick_4s tm.clock matches 0 run damage @s 1 minecraft:freeze",
            "# Render Unified ActionBar HUD (when no transient combat/boss alert is active)",
            f"execute unless score @s tm.hud_alert_cd matches 1.. unless entity @s[tag=tm.hud_off] run function {NS}:survival/hud/render_actionbar",
        ],
    )

    write_fn(
        "survival/hud/render_actionbar.mcfunction",
        [
            "# Unified ActionBar HUD combining Temperature, Thirst & Element Skill cooldown",
            "# Update remaining element skill CD in seconds if character system is awakened",
            "execute if score @s tm.elem_id matches 1.. run function trip_monogatari:survival/hud/calc_elem_cd",
            "execute unless score @s tm.elem_id matches 1.. run title @s actionbar [{\"text\":\"☀ \",\"color\":\"gold\"},{\"score\":{\"name\":\"@s\",\"objective\":\"tm.temp\"},\"color\":\"yellow\"},{\"text\":\"°C  |  💧 \",\"color\":\"gray\"},{\"score\":{\"name\":\"@s\",\"objective\":\"tm.thirst\"},\"color\":\"aqua\"},{\"text\":\"/20\",\"color\":\"dark_aqua\"}]",
            "execute if score @s tm.elem_id matches 1.. if score @s tm.elem_cd_sec matches 1.. run title @s actionbar [{\"text\":\"☀ \",\"color\":\"gold\"},{\"score\":{\"name\":\"@s\",\"objective\":\"tm.temp\"},\"color\":\"yellow\"},{\"text\":\"°C | 💧 \",\"color\":\"gray\"},{\"score\":{\"name\":\"@s\",\"objective\":\"tm.thirst\"},\"color\":\"aqua\"},{\"text\":\"/20 | ✦ CD: \",\"color\":\"gray\"},{\"score\":{\"name\":\"@s\",\"objective\":\"tm.elem_cd_sec\"},\"color\":\"red\"},{\"text\":\"s\",\"color\":\"red\"}]",
            "execute if score @s tm.elem_id matches 1.. unless score @s tm.elem_cd_sec matches 1.. run title @s actionbar [{\"text\":\"☀ \",\"color\":\"gold\"},{\"score\":{\"name\":\"@s\",\"objective\":\"tm.temp\"},\"color\":\"yellow\"},{\"text\":\"°C | 💧 \",\"color\":\"gray\"},{\"score\":{\"name\":\"@s\",\"objective\":\"tm.thirst\"},\"color\":\"aqua\"},{\"text\":\"/20 | \",\"color\":\"gray\"},{\"text\":\"✦ Kỹ Năng Sẵn Sàng\",\"color\":\"green\"}]",
        ],
    )

    write_fn(
        "survival/hud/calc_elem_cd.mcfunction",
        [
            "execute store result score #now tm.misc run time query gametime",
            "scoreboard players operation @s tm.elem_cd_sec = @s tm.elem_cd_until",
            "scoreboard players operation @s tm.elem_cd_sec -= #now tm.misc",
            "execute if score @s tm.elem_cd_sec matches ..0 run scoreboard players set @s tm.elem_cd_sec 0",
            "execute if score @s tm.elem_cd_sec matches 1.. run scoreboard players add @s tm.elem_cd_sec 19",
            "scoreboard players set #c20 tm.misc 20",
            "execute if score @s tm.elem_cd_sec matches 1.. run scoreboard players operation @s tm.elem_cd_sec /= #c20 tm.misc",
        ],
    )


def build_waystones() -> None:
    """Wave 1C: 16-Slot Waystones (data storage + macro cross-dim /tp + native 26.3 Dialog)."""
    # Zero-tick Compass on Lodestone bind advancement
    write_json(
        DP / "advancement" / "event" / "waystone_bind_compass.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "bind_lodestone": {
                    "trigger": "minecraft:item_used_on_block",
                    "conditions": {
                        "location": {
                            "type": "minecraft:all_of",
                            "terms": [
                                {
                                    "type": "minecraft:location_check",
                                    "predicate": {
                                        "block": {"blocks": "minecraft:lodestone"}
                                    },
                                },
                                {
                                    "type": "minecraft:match_tool",
                                    "predicate": {"items": "minecraft:compass"},
                                },
                            ],
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:survival/waystones/on_compass_bind"},
        },
    )

    write_fn(
        "survival/waystones/on_compass_bind.mcfunction",
        [
            f"advancement revoke @s only {NS}:event/waystone_bind_compass",
            "execute unless score #waystones tm.cfg matches 1 run return 0",
            f"function {NS}:survival/waystones/save_here",
        ],
    )

    # Trigger dispatcher (/trigger tm_waystone)
    dispatch_lines = [
        "execute unless score #waystones tm.cfg matches 1 run tellraw @s [{\"text\":\"[Waystone] \",\"color\":\"red\"},{\"text\":\"Hệ thống Waystone đang tắt.\",\"color\":\"gray\"}]",
        "execute unless score #waystones tm.cfg matches 1 run scoreboard players set @s tm_waystone 0",
        "execute unless score #waystones tm.cfg matches 1 run scoreboard players enable @s tm_waystone",
        "execute unless score #waystones tm.cfg matches 1 run return 0",
        f"execute if score @s tm_waystone matches 100 at @s run function {NS}:survival/waystones/try_save_near_lodestone",
        f"execute if score @s tm_waystone matches 200 run function {NS}:survival/waystones/list_saved",
        f"execute if score @s tm_waystone matches 300 run function {NS}:survival/waystones/delete_last",
        f"execute if score @s tm_waystone matches 999 run dialog show @s {NS}:waystones",
    ]
    for slot in range(1, 17):
        dispatch_lines.append(
            f"execute if score @s tm_waystone matches {slot} run function {NS}:survival/waystones/teleport_req {{slot:{slot}}}"
        )
    dispatch_lines += [
        "scoreboard players set @s tm_waystone 0",
        "scoreboard players enable @s tm_waystone",
    ]
    write_fn("survival/waystones/handle_trigger.mcfunction", dispatch_lines)

    # Check nearby Lodestone (within 3x3x3 around player) when invoked via Dialog/trigger
    lodestone_checks = [
        "scoreboard players set #found_ls tm.misc 0",
    ]
    for dx in (-2, -1, 0, 1, 2):
        for dy in (-1, 0, 1, 2):
            for dz in (-2, -1, 0, 1, 2):
                if abs(dx) <= 2 and abs(dz) <= 2:
                    lodestone_checks.append(
                        f"execute if score #found_ls tm.misc matches 0 if block ~{dx} ~{dy} ~{dz} minecraft:lodestone run scoreboard players set #found_ls tm.misc 1"
                    )
    lodestone_checks += [
        "execute if score #found_ls tm.misc matches 0 run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0",
        'execute if score #found_ls tm.misc matches 0 run tellraw @s [{"text":"[Waystone] ","color":"red"},{"text":"Hãy đứng cạnh khối Đá Nam Châm (Lodestone, trong bán kính 2 block) rồi bấm Lưu — hoặc dùng La Bàn chuột phải trực tiếp lên Lodestone!","color":"yellow"}]',
        f"execute if score #found_ls tm.misc matches 1 run function {NS}:survival/waystones/save_here",
    ]
    write_fn("survival/waystones/try_save_near_lodestone.mcfunction", lodestone_checks)

    # Save current location into next slot 1..16
    write_fn(
        "survival/waystones/save_here.mcfunction",
        [
            f"execute unless score @s tm.pid matches 1.. run function {NS}:survival/assign_pid",
            "execute if score @s tm.ws_count matches 16.. run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0",
            'execute if score @s tm.ws_count matches 16.. run tellraw @s [{"text":"[Waystone] ","color":"red"},{"text":"Bạn đã đạt giới hạn tối đa 16 Waystone! Hãy xóa bớt điểm cuối trong menu Waystone. ","color":"yellow"}]',
            "execute if score @s tm.ws_count matches 16.. run return 0",
            "scoreboard players add @s tm.ws_count 1",
            # Prepare macro args in storage trip_monogatari:temp ws_save
            f"data modify storage {NS}:temp ws_save set value {{}}",
            f"execute store result storage {NS}:temp ws_save.pid int 1 run scoreboard players get @s tm.pid",
            f"execute store result storage {NS}:temp ws_save.slot int 1 run scoreboard players get @s tm.ws_count",
            f"execute store result storage {NS}:temp ws_save.x int 1 run data get entity @s Pos[0] 1",
            f"execute store result storage {NS}:temp ws_save.y int 1 run data get entity @s Pos[1] 1",
            f"execute store result storage {NS}:temp ws_save.z int 1 run data get entity @s Pos[2] 1",
            f"data modify storage {NS}:temp ws_save.dim set from entity @s Dimension",
            f"function {NS}:survival/waystones/save_macro with storage {NS}:temp ws_save",
            "playsound minecraft:block.beacon.activate master @s ~ ~ ~ 0.8 1.35",
            "particle minecraft:portal ~ ~1 ~ 0.4 0.6 0.4 0.1 25",
            'tellraw @s [{"text":"[Waystone] ","color":"aqua","bold":true},{"text":"Đã lưu điểm Waystone #","color":"green"},{"score":{"name":"@s","objective":"tm.ws_count"},"color":"gold","bold":true},{"text":"! Mở menu bằng ","color":"green"},{"text":"/trigger tm_waystone set 999","color":"aqua","underlined":true,"click_event":{"action":"run_command","command":"/trigger tm_waystone set 999"}}]',
        ],
    )

    write_fn(
        "survival/waystones/save_macro.mcfunction",
        [
            f'$data modify storage {NS}:waystones players."p$(pid)"."s$(slot)" set value {{dim:"$(dim)",x:$(x),y:$(y),z:$(z)}}',
        ],
    )

    # Delete last saved slot
    write_fn(
        "survival/waystones/delete_last.mcfunction",
        [
            "execute unless score @s tm.ws_count matches 1.. run tellraw @s [{\"text\":\"[Waystone] \",\"color\":\"yellow\"},{\"text\":\"Chưa có điểm Waystone nào để xóa.\",\"color\":\"gray\"}]",
            "execute unless score @s tm.ws_count matches 1.. run return 0",
            f"data modify storage {NS}:temp ws_del set value {{}}",
            f"execute store result storage {NS}:temp ws_del.pid int 1 run scoreboard players get @s tm.pid",
            f"execute store result storage {NS}:temp ws_del.slot int 1 run scoreboard players get @s tm.ws_count",
            f"function {NS}:survival/waystones/delete_macro with storage {NS}:temp ws_del",
            'tellraw @s [{"text":"[Waystone] ","color":"gold"},{"text":"Đã xóa Waystone #","color":"yellow"},{"score":{"name":"@s","objective":"tm.ws_count"},"color":"red"}]',
            "scoreboard players remove @s tm.ws_count 1",
        ],
    )

    write_fn(
        "survival/waystones/delete_macro.mcfunction",
        [
            f'$data remove storage {NS}:waystones players."p$(pid)"."s$(slot)"',
        ],
    )

    # List saved waystones in chat with clickable teleport buttons
    list_lines = [
        f"execute unless score @s tm.pid matches 1.. run function {NS}:survival/assign_pid",
        "execute unless score @s tm.ws_count matches 1.. run tellraw @s [{\"text\":\"[Waystone] \",\"color\":\"aqua\"},{\"text\":\"Bạn chưa lưu điểm nào. Đứng cạnh Lodestone bấm Lưu hoặc dùng La Bàn chuột phải lên Lodestone!\",\"color\":\"yellow\"}]",
        "execute unless score @s tm.ws_count matches 1.. run return 0",
        'tellraw @s [{"text":"══════ 🌀 DANH SÁCH WAYSTONE (","color":"aqua","bold":true},{"score":{"name":"@s","objective":"tm.ws_count"},"color":"gold"},{"text":"/16) ══════","color":"aqua","bold":true}]',
    ]
    for slot in range(1, 17):
        list_lines.append(
            f"execute if score @s tm.ws_count matches {slot}.. run function {NS}:survival/waystones/print_slot_req {{slot:{slot}}}"
        )
    write_fn("survival/waystones/list_saved.mcfunction", list_lines)

    write_fn(
        "survival/waystones/print_slot_req.mcfunction",
        [
            f"data modify storage {NS}:temp ws_print set value {{}}",
            f"execute store result storage {NS}:temp ws_print.pid int 1 run scoreboard players get @s tm.pid",
            f"$data modify storage {NS}:temp ws_print.slot set value $(slot)",
            f"function {NS}:survival/waystones/print_slot_macro with storage {NS}:temp ws_print",
        ],
    )

    write_fn(
        "survival/waystones/print_slot_macro.mcfunction",
        [
            f'$tellraw @s [{{"text":"  [Điểm #$(slot)] ","color":"gold","bold":true,"click_event":{{"action":"run_command","command":"/trigger tm_waystone set $(slot)"}}}},{{"nbt":"players.p$(pid).s$(slot).dim","storage":"{NS}:waystones","color":"light_purple"}},{{"text":" (","color":"gray"}},{{"nbt":"players.p$(pid).s$(slot).x","storage":"{NS}:waystones","color":"white"}},{{"text":", ","color":"gray"}},{{"nbt":"players.p$(pid).s$(slot).y","storage":"{NS}:waystones","color":"white"}},{{"text":", ","color":"gray"}},{{"nbt":"players.p$(pid).s$(slot).z","storage":"{NS}:waystones","color":"white"}},{{"text":") — [Bấm Dịch Chuyển]","color":"green","click_event":{{"action":"run_command","command":"/trigger tm_waystone set $(slot)"}}}}]',
        ],
    )

    # Teleport request with 45s (900t) gametime cooldown
    write_fn(
        "survival/waystones/teleport_req.mcfunction",
        [
            f"execute unless score @s tm.pid matches 1.. run function {NS}:survival/assign_pid",
            "$scoreboard players set #req_slot tm.misc $(slot)",
            "execute unless score @s tm.ws_count >= #req_slot tm.misc run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0",
            'execute unless score @s tm.ws_count >= #req_slot tm.misc run tellraw @s [{"text":"[Waystone] ","color":"red"},{"text":"Ô Waystone này chưa được lưu!","color":"yellow"}]',
            "execute unless score @s tm.ws_count >= #req_slot tm.misc run return 0",
            "# Cooldown check (45s = 900 ticks)",
            "execute store result score #now tm.misc run time query gametime",
            "scoreboard players operation #rem tm.misc = @s tm.ws_cd",
            "scoreboard players operation #rem tm.misc -= #now tm.misc",
            "execute if score #rem tm.misc matches 1.. run scoreboard players add #rem tm.misc 19",
            "scoreboard players set #c20 tm.misc 20",
            "execute if score #rem tm.misc matches 1.. run scoreboard players operation #rem tm.misc /= #c20 tm.misc",
            'execute if score #rem tm.misc matches 1.. run tellraw @s [{"text":"[Waystone] ","color":"red"},{"text":"Đang hồi chiêu dịch chuyển: còn ","color":"yellow"},{"score":{"name":"#rem","objective":"tm.misc"},"color":"gold"},{"text":" giây.","color":"yellow"}]',
            "execute if score #rem tm.misc matches 1.. run return 0",
            # Read slot into temp storage and execute cross-dim macro /tp
            f"data modify storage {NS}:temp ws_tp_key set value {{}}",
            f"execute store result storage {NS}:temp ws_tp_key.pid int 1 run scoreboard players get @s tm.pid",
            f"$data modify storage {NS}:temp ws_tp_key.slot set value $(slot)",
            f"function {NS}:survival/waystones/teleport_load with storage {NS}:temp ws_tp_key",
            # Apply 900t cooldown
            "scoreboard players operation @s tm.ws_cd = #now tm.misc",
            "scoreboard players add @s tm.ws_cd 900",
        ],
    )

    write_fn(
        "survival/waystones/teleport_load.mcfunction",
        [
            f'$data modify storage {NS}:temp ws_tp_dst set from storage {NS}:waystones players."p$(pid)"."s$(slot)"',
            f"function {NS}:survival/waystones/teleport_exec with storage {NS}:temp ws_tp_dst",
        ],
    )

    write_fn(
        "survival/waystones/teleport_exec.mcfunction",
        [
            "particle minecraft:portal ~ ~1 ~ 0.4 0.7 0.4 0.1 25",
            "$execute in $(dim) run tp @s $(x) $(y) $(z)",
            "execute at @s run playsound minecraft:entity.enderman.teleport master @s ~ ~ ~ 0.9 1.0",
            "execute at @s run particle minecraft:portal ~ ~1 ~ 0.4 0.7 0.4 0.1 30",
            'tellraw @s [{"text":"[Waystone] ","color":"aqua","bold":true},{"text":"Dịch chuyển thành công! (Hồi chiêu 45s)","color":"green"}]',
        ],
    )

    # Native MC 26.3 Waystone Dialog
    actions = [
        {
            "label": {"text": "📍 Lưu Waystone Mới (Cạnh Lodestone)", "color": "green"},
            "action": {"type": "minecraft:run_command", "command": "trigger tm_waystone set 100"},
        },
        {
            "label": {"text": "📋 Xem Danh Sách Tọa Độ Đã Lưu", "color": "aqua"},
            "action": {"type": "minecraft:run_command", "command": "trigger tm_waystone set 200"},
        },
    ]
    for slot in range(1, 17):
        actions.append(
            {
                "label": {"text": f"🌀 Dịch chuyển Điểm #{slot}", "color": "gold"},
                "action": {"type": "minecraft:run_command", "command": f"trigger tm_waystone set {slot}"},
            }
        )
    actions.append(
        {
            "label": {"text": "🗑 Xóa Điểm Waystone Cuối Cùng", "color": "red"},
            "action": {"type": "minecraft:run_command", "command": "trigger tm_waystone set 300"},
        }
    )
    actions.append(
        {
            "label": {"text": "⬅ Quay Lại Sổ Tay Chính", "color": "gray"},
            "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 1"},
        }
    )
    write_json(
        DP / "dialog" / "waystones.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "🌀 Hệ Thống Waystones (16 Điểm · Datapack 26.3)", "color": "aqua", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Đứng cạnh Lodestone bấm [Lưu Waystone Mới] hoặc dùng La Bàn chuột phải lên Lodestone để lưu (tối đa 16 điểm, hồi chiêu dịch chuyển 45s).",
                        "color": "gray",
                    },
                }
            ],
            "columns": 2,
            "actions": actions,
        },
    )


def main() -> int:
    build_shared_pid()
    build_end_portal_guard()
    build_thirst_temp_and_hud()
    build_waystones()
    print("[Wave 1] Generated EndPortalGuard + ThirstTemp/HUD + Waystones (MC 26.3 Datapack).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
