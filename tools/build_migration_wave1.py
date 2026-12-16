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
    """Wave 1C (W1 Physical World-Space): 16-Slot Physical Lodestone Waystones (MC 26.3 Datapack).

    Strict Physical Rules:
      - NO portable Waystone item, NO /ws command, NO remote teleport or chat list.
      - Placed Lodestone -> marker (tm.waystone_node) + hugging interaction (tm.waystone_interact).
      - Right-click bare Lodestone OR interaction -> auto-anchor + auto-register (up to 16, deduped) + native Dialog.
      - Teleport requires standing near an active physical Lodestone (<= 5.5 blocks).
      - 45s cooldown (tm.ws_cd, decremented 1/s in main_1s) applied ONLY on successful safe landing.
      - 1-tick forceload verifies destination Lodestone still exists (else auto-invalidates slot, 0 CD)
        and tests 5 safe landing offsets against #waystone_passable / #waystone_hazard (aborts safely if blocked, 0 CD).
    """
    # Remove obsolete pre-W1 compass/chat-list files if present
    for obsolete in (
        DP / "advancement" / "event" / "waystone_bind_compass.json",
        DP / "function" / "survival" / "waystones" / "on_compass_bind.mcfunction",
        DP / "function" / "survival" / "waystones" / "list_saved.mcfunction",
        DP / "function" / "survival" / "waystones" / "print_slot_macro.mcfunction",
        DP / "function" / "survival" / "waystones" / "print_slot_req.mcfunction",
        DP / "function" / "survival" / "waystones" / "try_save_near_lodestone.mcfunction",
        DP / "function" / "survival" / "waystones" / "save_here.mcfunction",
    ):
        if obsolete.exists():
            obsolete.unlink()

    # Block tags for Safe Landing Check
    write_json(
        DP / "tags" / "block" / "waystone_passable.json",
        {
            "replace": False,
            "values": [
                "minecraft:air",
                "minecraft:cave_air",
                "minecraft:void_air",
                "minecraft:short_grass",
                "minecraft:tall_grass",
                "minecraft:fern",
                "minecraft:snow",
                "minecraft:torch",
                "minecraft:wall_torch",
                "minecraft:soul_torch",
                "minecraft:lantern",
                "minecraft:soul_lantern",
                "#minecraft:wool_carpets",
                "#minecraft:buttons",
                "#minecraft:pressure_plates",
                "#minecraft:signs",
                "#minecraft:banners",
            ],
        },
    )
    write_json(
        DP / "tags" / "block" / "waystone_hazard.json",
        {
            "replace": False,
            "values": [
                "minecraft:air",
                "minecraft:cave_air",
                "minecraft:void_air",
                "minecraft:lava",
                "minecraft:fire",
                "minecraft:soul_fire",
                "minecraft:magma_block",
                "minecraft:campfire",
                "minecraft:soul_campfire",
                "minecraft:cactus",
                "minecraft:sweet_berry_bush",
                "minecraft:wither_rose",
                "minecraft:powder_snow",
                "minecraft:water",
            ],
        },
    )

    # Zero-tick Advancements (MC 26.3 schema)
    write_json(
        DP / "advancement" / "event" / "waystone_place.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "place_lodestone": {
                    "trigger": "minecraft:placed_block",
                    "conditions": {
                        "location": {
                            "type": "minecraft:location_check",
                            "predicate": {
                                "block": {"blocks": "minecraft:lodestone"}
                            },
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:survival/waystones/on_place"},
        },
    )
    write_json(
        DP / "advancement" / "event" / "waystone_interact.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "use_lodestone": {
                    "trigger": "minecraft:default_block_use",
                    "conditions": {
                        "location": {
                            "type": "minecraft:location_check",
                            "predicate": {
                                "block": {"blocks": "minecraft:lodestone"}
                            },
                        }
                    },
                },
                "use_interact": {
                    "trigger": "minecraft:player_interacted_with_entity",
                    "conditions": {
                        "entity": {
                            "type": "minecraft:entity_properties",
                            "entity": "this",
                            "predicate": {
                                "entity_type": "minecraft:interaction",
                                "nbt": '{Tags:["tm.waystone_interact"]}',
                            },
                        }
                    },
                },
            },
            "requirements": [["use_lodestone", "use_interact"]],
            "rewards": {"function": f"{NS}:survival/waystones/on_interact"},
        },
    )

    # Placement handler: anchor marker + hugging interaction on newly placed Lodestone
    write_fn(
        "survival/waystones/on_place.mcfunction",
        [
            f"advancement revoke @s only {NS}:event/waystone_place",
            "execute unless score #waystones tm.cfg matches 1 run return 0",
            f"execute at @s run function {NS}:survival/waystones/find_target_lodestone",
            "execute unless score #ws_found tm.misc matches 1 run return 0",
            "execute at @n[type=minecraft:marker,tag=tm.waystone_node,distance=..6] run particle minecraft:enchant ~ ~0.9 ~ 0.35 0.35 0.35 0.05 12",
            "playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.5 1.25",
            "scoreboard players set @s tm.hud_alert_cd 3",
            'title @s actionbar [{"text":"✦ Đã đặt Waystone! Chuột phải vào Lodestone để kích hoạt & dịch chuyển.","color":"aqua"}]',
        ],
    )

    # Physical interaction handler: anchor -> auto-register (max 16, deduped) -> open Native Dialog
    write_fn(
        "survival/waystones/on_interact.mcfunction",
        [
            f"advancement revoke @s only {NS}:event/waystone_interact",
            "execute unless score #waystones tm.cfg matches 1 run return 0",
            f"execute unless score @s tm.pid matches 1.. run function {NS}:survival/assign_pid",
            f"execute at @s run function {NS}:survival/waystones/find_target_lodestone",
            "execute unless score #ws_found tm.misc matches 1 run return 0",
            # Scan slots 1..16 to detect duplicate (dim,bx,by,bz), first free slot, and active count
            "scoreboard players set #ws_dup tm.misc 0",
            "scoreboard players set #ws_free tm.misc 0",
            "scoreboard players set #ws_active tm.misc 0",
            "scoreboard players set #ws_last tm.misc 0",
            f"data modify storage {NS}:temp ws_scan set value {{}}",
            f"execute store result storage {NS}:temp ws_scan.pid int 1 run scoreboard players get @s tm.pid",
            f"function {NS}:survival/waystones/scan_slots with storage {NS}:temp ws_scan",
            "scoreboard players operation @s tm.ws_count = #ws_active tm.misc",
            # Auto-register if NOT already saved at exact (dim, bx, by, bz)
            f"execute if score #ws_dup tm.misc matches 0 if score #ws_free tm.misc matches 1..16 run function {NS}:survival/waystones/register_new",
            "execute if score #ws_dup tm.misc matches 0 if score #ws_free tm.misc matches 0 run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.7 1.0",
            "execute if score #ws_dup tm.misc matches 0 if score #ws_free tm.misc matches 0 run scoreboard players set @s tm.hud_alert_cd 3",
            'execute if score #ws_dup tm.misc matches 0 if score #ws_free tm.misc matches 0 run title @s actionbar [{"text":"✖ Đã đầy 16/16 Waystone! Hãy xóa bớt điểm trong menu để lưu thêm.","color":"red"}]',
            "execute if score #ws_dup tm.misc matches 1.. run playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.45 1.35",
            # Always open Native MC 26.3 Interactive Dialog (zero chat spam)
            f"dialog show @s {NS}:waystones",
        ],
    )

    write_fn(
        "survival/waystones/register_new.mcfunction",
        [
            f"data modify storage {NS}:temp ws_save set value {{}}",
            f"execute store result storage {NS}:temp ws_save.pid int 1 run scoreboard players get @s tm.pid",
            f"execute store result storage {NS}:temp ws_save.slot int 1 run scoreboard players get #ws_free tm.misc",
            f"function {NS}:survival/waystones/save_macro with storage {NS}:temp ws_save",
            "scoreboard players add @s tm.ws_count 1",
            "playsound minecraft:block.beacon.activate master @s ~ ~ ~ 0.8 1.35",
            "execute at @n[type=minecraft:marker,tag=tm.waystone_node,distance=..6] run particle minecraft:portal ~ ~0.9 ~ 0.45 0.55 0.45 0.08 28",
            f"advancement grant @s only {NS}:quests/ch1_waystone",
            "scoreboard players set @s tm.hud_alert_cd 3",
            'title @s actionbar [{"text":"✦ Đã kích hoạt Waystone #","color":"aqua","bold":true},{"score":{"name":"#ws_free","objective":"tm.misc"},"color":"gold","bold":true},{"text":" (","color":"gray"},{"score":{"name":"@s","objective":"tm.ws_count"},"color":"green"},{"text":"/16)","color":"gray"}]',
        ],
    )

    write_fn(
        "survival/waystones/save_macro.mcfunction",
        [
            f'$data modify storage {NS}:waystones players."p$(pid)"."s$(slot)" set from storage {NS}:temp ws_cur',
        ],
    )

    # Locate the placed/clicked Lodestone via 24-step eye raycast + compact nearby fallback
    write_fn(
        "survival/waystones/find_target_lodestone.mcfunction",
        [
            "scoreboard players set #ws_found tm.misc 0",
            "scoreboard players set #ws_ray tm.misc 0",
            f"execute anchored eyes positioned ^ ^ ^0.25 run function {NS}:survival/waystones/ray_step",
            f"execute if score #ws_found tm.misc matches 0 align xyz run function {NS}:survival/waystones/fallback_nearby",
            f"execute if score #ws_found tm.misc matches 0 if entity @e[type=minecraft:marker,tag=tm.waystone_node,distance=..5.5] at @n[type=minecraft:marker,tag=tm.waystone_node,distance=..5.5] if block ~ ~ ~ minecraft:lodestone run function {NS}:survival/waystones/anchor_here",
        ],
    )

    write_fn(
        "survival/waystones/ray_step.mcfunction",
        [
            "execute if score #ws_found tm.misc matches 1 run return 0",
            f"execute if block ~ ~ ~ minecraft:lodestone run function {NS}:survival/waystones/anchor_here",
            "execute if score #ws_found tm.misc matches 1 run return 0",
            f"execute if entity @e[type=minecraft:marker,tag=tm.waystone_node,distance=..0.65] at @n[type=minecraft:marker,tag=tm.waystone_node,distance=..0.65] if block ~ ~ ~ minecraft:lodestone run function {NS}:survival/waystones/anchor_here",
            "execute if score #ws_found tm.misc matches 1 run return 0",
            "scoreboard players add #ws_ray tm.misc 1",
            f"execute if score #ws_ray tm.misc matches ..24 positioned ^ ^ ^0.25 run function {NS}:survival/waystones/ray_step",
        ],
    )

    # Compact fallback around player (sorted nearest-first) if edge-angle click/place missed ray
    offsets = sorted(
        [(dx, dy, dz) for dx in range(-2, 3) for dy in range(-1, 3) for dz in range(-2, 3)],
        key=lambda t: t[0] * t[0] + (t[1] - 1) * (t[1] - 1) + t[2] * t[2],
    )
    fallback_lines = ["# Fallback search around aligned player block if eye ray missed"]
    for dx, dy, dz in offsets:
        fallback_lines.append(
            f"execute if score #ws_found tm.misc matches 0 positioned ~{dx} ~{dy} ~{dz} if block ~ ~ ~ minecraft:lodestone run function {NS}:survival/waystones/anchor_aligned"
        )
    write_fn("survival/waystones/fallback_nearby.mcfunction", fallback_lines)

    write_fn(
        "survival/waystones/anchor_here.mcfunction",
        [
            f"execute align xyz run function {NS}:survival/waystones/anchor_aligned",
        ],
    )

    write_fn(
        "survival/waystones/anchor_aligned.mcfunction",
        [
            "# Executed at exact integer corner (bx, by, bz) of a confirmed minecraft:lodestone",
            "scoreboard players set #ws_has_node tm.misc 0",
            "execute positioned ~0.5 ~0.5 ~0.5 if entity @e[type=minecraft:marker,tag=tm.waystone_node,distance=..0.4] run scoreboard players set #ws_has_node tm.misc 1",
            f"execute if score #ws_has_node tm.misc matches 0 run function {NS}:survival/waystones/spawn_node_aligned",
            'execute positioned ~0.5 ~-0.03 ~0.5 unless entity @e[type=minecraft:interaction,tag=tm.waystone_interact,distance=..0.4] run summon minecraft:interaction ~ ~ ~ {width:1.06f,height:1.06f,response:1b,Tags:["tm.waystone_interact"]}',
            f"data modify storage {NS}:temp ws_cur set value {{}}",
            f"execute positioned ~0.5 ~0.5 ~0.5 run data modify storage {NS}:temp ws_cur.bx set from entity @n[type=minecraft:marker,tag=tm.waystone_node,distance=..0.4] data.bx",
            f"execute positioned ~0.5 ~0.5 ~0.5 run data modify storage {NS}:temp ws_cur.by set from entity @n[type=minecraft:marker,tag=tm.waystone_node,distance=..0.4] data.by",
            f"execute positioned ~0.5 ~0.5 ~0.5 run data modify storage {NS}:temp ws_cur.bz set from entity @n[type=minecraft:marker,tag=tm.waystone_node,distance=..0.4] data.bz",
            f"data modify storage {NS}:temp ws_cur.dim set from entity @s Dimension",
            "scoreboard players set #ws_found tm.misc 1",
        ],
    )

    write_fn(
        "survival/waystones/spawn_node_aligned.mcfunction",
        [
            'summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.waystone_node","tm.ws_new"],data:{}}',
            "execute store result entity @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] data.bx int 1 run data get entity @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] Pos[0] 1",
            "execute store result entity @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] data.by int 1 run data get entity @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] Pos[1] 1",
            "execute store result entity @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] data.bz int 1 run data get entity @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] Pos[2] 1",
            "tp @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] ~0.5 ~0.5 ~0.5",
            "tag @e[type=minecraft:marker,tag=tm.ws_new,distance=..1.0] remove tm.ws_new",
        ],
    )

    # 1-second marker watchdog & gentle ambient particle (dispatched from loop/marker/main)
    write_fn(
        "survival/waystones/tick_node.mcfunction",
        [
            "# Cleanup orphaned interaction & marker if the Lodestone was broken",
            "execute unless block ~ ~ ~ minecraft:lodestone run kill @e[type=minecraft:interaction,tag=tm.waystone_interact,distance=..1.2]",
            "execute unless block ~ ~ ~ minecraft:lodestone run kill @s",
            "execute unless block ~ ~ ~ minecraft:lodestone run return 0",
            "# Gentle ambient Waystone particle (1 particle/sec, players within 24 blocks)",
            "execute if entity @p[distance=..24] run particle minecraft:enchant ~ ~0.9 ~ 0.35 0.35 0.35 0.05 1 normal @a[distance=..24]",
        ],
    )

    # Sparse-slot scanner (1..16): counts active slots, finds first free slot, last occupied slot, and exact (dim,bx,by,bz) duplicate
    scan_lines = [
        f"$function {NS}:survival/waystones/check_slot {{pid:$(pid),slot:{slot}}}"
        for slot in range(1, 17)
    ]
    write_fn("survival/waystones/scan_slots.mcfunction", scan_lines)

    write_fn(
        "survival/waystones/check_slot.mcfunction",
        [
            f'$execute unless data storage {NS}:waystones players."p$(pid)"."s$(slot)" if score #ws_free tm.misc matches 0 run scoreboard players set #ws_free tm.misc $(slot)',
            f'$execute unless data storage {NS}:waystones players."p$(pid)"."s$(slot)" run return 0',
            "scoreboard players add #ws_active tm.misc 1",
            "$scoreboard players set #ws_last tm.misc $(slot)",
            "execute if score #ws_dup tm.misc matches 1.. run return 0",
            f"data modify storage {NS}:temp ws_cmp set from storage {NS}:temp ws_cur",
            f'$execute store success score #ws_diff tm.misc run data modify storage {NS}:temp ws_cmp merge from storage {NS}:waystones players."p$(pid)"."s$(slot)"',
            "$execute if score #ws_diff tm.misc matches 0 run scoreboard players set #ws_dup tm.misc $(slot)",
        ],
    )

    write_fn(
        "survival/waystones/recount_slots.mcfunction",
        [
            "scoreboard players set #ws_active tm.misc 0",
            "scoreboard players set #ws_free tm.misc 0",
            "scoreboard players set #ws_last tm.misc 0",
            "scoreboard players set #ws_dup tm.misc 1",
            f"data modify storage {NS}:temp ws_scan set value {{}}",
            f"execute store result storage {NS}:temp ws_scan.pid int 1 run scoreboard players get @s tm.pid",
            f"function {NS}:survival/waystones/scan_slots with storage {NS}:temp ws_scan",
            "scoreboard players operation @s tm.ws_count = #ws_active tm.misc",
        ],
    )

    # Delete highest occupied Waystone slot
    write_fn(
        "survival/waystones/delete_last.mcfunction",
        [
            f"execute unless score @s tm.pid matches 1.. run function {NS}:survival/assign_pid",
            f"function {NS}:survival/waystones/recount_slots",
            "execute unless score #ws_last tm.misc matches 1.. run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.7 1.0",
            "execute unless score #ws_last tm.misc matches 1.. run scoreboard players set @s tm.hud_alert_cd 3",
            'execute unless score #ws_last tm.misc matches 1.. run title @s actionbar [{"text":"✖ Chưa có điểm Waystone nào để xóa.","color":"yellow"}]',
            "execute unless score #ws_last tm.misc matches 1.. run return 0",
            f"data modify storage {NS}:temp ws_del set value {{}}",
            f"execute store result storage {NS}:temp ws_del.pid int 1 run scoreboard players get @s tm.pid",
            f"execute store result storage {NS}:temp ws_del.slot int 1 run scoreboard players get #ws_last tm.misc",
            f"function {NS}:survival/waystones/delete_macro with storage {NS}:temp ws_del",
            "scoreboard players remove @s tm.ws_count 1",
            "playsound minecraft:block.grindstone.use player @s ~ ~ ~ 0.6 1.2",
            "scoreboard players set @s tm.hud_alert_cd 3",
            'title @s actionbar [{"text":"🗑 Đã xóa Waystone #","color":"gold"},{"score":{"name":"#ws_last","objective":"tm.misc"},"color":"red","bold":true}]',
        ],
    )

    write_fn(
        "survival/waystones/delete_macro.mcfunction",
        [
            f'$data remove storage {NS}:waystones players."p$(pid)"."s$(slot)"',
        ],
    )

    # Strict Physical-Proximity Trigger Dispatcher (/trigger tm_waystone)
    dispatch_lines = [
        'execute unless score #waystones tm.cfg matches 1 run title @s actionbar [{"text":"✖ Hệ thống Waystone đang tắt.","color":"red"}]',
        "execute unless score #waystones tm.cfg matches 1 run scoreboard players set @s tm_waystone 0",
        "execute unless score #waystones tm.cfg matches 1 run scoreboard players enable @s tm_waystone",
        "execute unless score #waystones tm.cfg matches 1 run return 0",
        "# Strict physical proximity guard: MUST stand near an active physical Lodestone Waystone (<= 5.5 blocks)",
        "scoreboard players set #ws_near tm.misc 0",
        "execute at @s if entity @e[type=minecraft:marker,tag=tm.waystone_node,distance=..5.5] at @n[type=minecraft:marker,tag=tm.waystone_node,distance=..5.5] if block ~ ~ ~ minecraft:lodestone run scoreboard players set #ws_near tm.misc 1",
        "execute if score #ws_near tm.misc matches 0 run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0",
        "execute if score #ws_near tm.misc matches 0 run scoreboard players set @s tm.hud_alert_cd 3",
        'execute if score #ws_near tm.misc matches 0 run title @s actionbar [{"text":"✖ Chỉ dùng được khi đứng cạnh khối Lodestone (Waystone) đã kích hoạt!","color":"red"}]',
        'execute if score #ws_near tm.misc matches 0 run tellraw @s [{"text":"[Waystone] ","color":"red","bold":true},{"text":"Không thể dịch chuyển từ xa! Hãy tới gần và chuột phải trực tiếp vào một khối ","color":"yellow"},{"text":"Lodestone (Waystone)","color":"aqua","bold":true},{"text":" trong thế giới.","color":"yellow"}]',
        "execute if score #ws_near tm.misc matches 0 run scoreboard players set @s tm_waystone 0",
        "execute if score #ws_near tm.misc matches 0 run scoreboard players enable @s tm_waystone",
        "execute if score #ws_near tm.misc matches 0 run return 0",
        f"execute if score @s tm_waystone matches 300 run function {NS}:survival/waystones/delete_last",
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

    # Teleport request: check 45s cooldown (tm.ws_cd, decremented 1/s in main_1s) -> load destination
    write_fn(
        "survival/waystones/teleport_req.mcfunction",
        [
            f"execute unless score @s tm.pid matches 1.. run function {NS}:survival/assign_pid",
            "execute if score @s tm.ws_cd matches 1.. run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0",
            "execute if score @s tm.ws_cd matches 1.. run scoreboard players set @s tm.hud_alert_cd 3",
            'execute if score @s tm.ws_cd matches 1.. run title @s actionbar [{"text":"⏳ Waystone đang hồi chiêu: còn ","color":"yellow"},{"score":{"name":"@s","objective":"tm.ws_cd"},"color":"gold","bold":true},{"text":"s","color":"yellow"}]',
            "execute if score @s tm.ws_cd matches 1.. run return 0",
            f"data modify storage {NS}:temp ws_tp_key set value {{}}",
            f"execute store result storage {NS}:temp ws_tp_key.pid int 1 run scoreboard players get @s tm.pid",
            f"$data modify storage {NS}:temp ws_tp_key.slot set value $(slot)",
            f"function {NS}:survival/waystones/teleport_load with storage {NS}:temp ws_tp_key",
        ],
    )

    write_fn(
        "survival/waystones/teleport_load.mcfunction",
        [
            f'$execute unless data storage {NS}:waystones players."p$(pid)"."s$(slot)" run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0',
            f'$execute unless data storage {NS}:waystones players."p$(pid)"."s$(slot)" run scoreboard players set @s tm.hud_alert_cd 3',
            f'$execute unless data storage {NS}:waystones players."p$(pid)"."s$(slot)" run title @s actionbar [{{"text":"✖ Ô Waystone #$(slot) chưa được kích hoạt!","color":"red"}}]',
            f'$execute unless data storage {NS}:waystones players."p$(pid)"."s$(slot)" run return 0',
            f'$data modify storage {NS}:temp ws_tp_dst set from storage {NS}:waystones players."p$(pid)"."s$(slot)"',
            # Legacy save-format compatibility fallback (x/y/z -> bx/by/bz)
            f"execute unless data storage {NS}:temp ws_tp_dst.bx run data modify storage {NS}:temp ws_tp_dst.bx set from storage {NS}:temp ws_tp_dst.x",
            f"execute unless data storage {NS}:temp ws_tp_dst.by run data modify storage {NS}:temp ws_tp_dst.by set from storage {NS}:temp ws_tp_dst.y",
            f"execute unless data storage {NS}:temp ws_tp_dst.bz run data modify storage {NS}:temp ws_tp_dst.bz set from storage {NS}:temp ws_tp_dst.z",
            f"$data modify storage {NS}:temp ws_tp_dst.pid set value $(pid)",
            f"$data modify storage {NS}:temp ws_tp_dst.slot set value $(slot)",
            f"function {NS}:survival/waystones/teleport_exec with storage {NS}:temp ws_tp_dst",
        ],
    )

    # 1-tick forceload: verify destination Lodestone still exists + probe 5 safe landing offsets + always cleanup
    write_fn(
        "survival/waystones/teleport_exec.mcfunction",
        [
            "$execute in $(dim) run forceload add $(bx) $(bz)",
            "scoreboard players set #ws_valid tm.misc 0",
            "$execute in $(dim) if block $(bx) $(by) $(bz) minecraft:lodestone run scoreboard players set #ws_valid tm.misc 1",
            # If destination Lodestone was destroyed: invalidate slot, recount, remove forceload, 0 CD consumed
            f'$execute if score #ws_valid tm.misc matches 0 run data remove storage {NS}:waystones players."p$(pid)"."s$(slot)"',
            f"execute if score #ws_valid tm.misc matches 0 run function {NS}:survival/waystones/recount_slots",
            "$execute if score #ws_valid tm.misc matches 0 in $(dim) run forceload remove $(bx) $(bz)",
            "execute if score #ws_valid tm.misc matches 0 run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.9 0.8",
            "execute if score #ws_valid tm.misc matches 0 run scoreboard players set @s tm.hud_alert_cd 4",
            '$execute if score #ws_valid tm.misc matches 0 run title @s actionbar [{"text":"✖ Waystone #$(slot) đã bị phá hủy và tự động gỡ bỏ!","color":"red"}]',
            '$execute if score #ws_valid tm.misc matches 0 run tellraw @s [{"text":"[Waystone] ","color":"red","bold":true},{"text":"Waystone #$(slot) tại ","color":"yellow"},{"text":"$(dim) ($(bx), $(by), $(bz))","color":"gray"},{"text":" đã bị phá hủy — đã tự động hủy liên kết (không tốn hồi chiêu).","color":"yellow"}]',
            "execute if score #ws_valid tm.misc matches 0 run return 0",
            # Destination Lodestone exists: probe 5 candidate safe landing spots
            "scoreboard players set #ws_landed tm.misc 0",
            '$execute in $(dim) positioned $(bx) $(by) $(bz) run summon minecraft:marker ~ ~ ~ {Tags:["tm.ws_probe"]}',
            f"$execute in $(dim) positioned $(bx) $(by) $(bz) at @n[type=minecraft:marker,tag=tm.ws_probe,distance=..1] run function {NS}:survival/waystones/try_land",
            # ALWAYS clean up probe marker and remove forceload
            "$execute in $(dim) positioned $(bx) $(by) $(bz) run kill @e[type=minecraft:marker,tag=tm.ws_probe,distance=..2]",
            "$execute in $(dim) run forceload remove $(bx) $(bz)",
            # If all 5 landing offsets were blocked/unsafe -> abort cleanly, 0 CD consumed
            "execute if score #ws_landed tm.misc matches 0 run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.9 0.8",
            "execute if score #ws_landed tm.misc matches 0 run scoreboard players set @s tm.hud_alert_cd 4",
            '$execute if score #ws_landed tm.misc matches 0 run title @s actionbar [{"text":"✖ Điểm đến Waystone #$(slot) bị chặn hoặc không an toàn!","color":"red"}]',
            '$execute if score #ws_landed tm.misc matches 0 run tellraw @s [{"text":"[Waystone] ","color":"red","bold":true},{"text":"Không tìm thấy vị trí đáp an toàn quanh Waystone #$(slot) (bị lấp kín hoặc có dung nham/vực thẳm). Đã hủy dịch chuyển (không tốn hồi chiêu).","color":"yellow"}]',
        ],
    )

    write_fn(
        "survival/waystones/try_land.mcfunction",
        [
            f"execute positioned ~1 ~ ~ run function {NS}:survival/waystones/test_offset",
            f"execute positioned ~-1 ~ ~ run function {NS}:survival/waystones/test_offset",
            f"execute positioned ~ ~ ~1 run function {NS}:survival/waystones/test_offset",
            f"execute positioned ~ ~ ~-1 run function {NS}:survival/waystones/test_offset",
            f"execute positioned ~ ~1 ~ run function {NS}:survival/waystones/test_offset",
        ],
    )

    write_fn(
        "survival/waystones/test_offset.mcfunction",
        [
            "execute if score #ws_landed tm.misc matches 1 run return 0",
            f"execute if block ~ ~ ~ #{NS}:waystone_passable if block ~ ~1 ~ #{NS}:waystone_passable unless block ~ ~-1 ~ #{NS}:waystone_hazard run function {NS}:survival/waystones/commit_tp",
        ],
    )

    write_fn(
        "survival/waystones/commit_tp.mcfunction",
        [
            "execute at @s run particle minecraft:portal ~ ~1 ~ 0.4 0.7 0.4 0.1 25",
            "tp @s ~0.5 ~ ~0.5",
            "execute at @s run playsound minecraft:entity.enderman.teleport master @s ~ ~ ~ 0.9 1.0",
            "execute at @s run particle minecraft:portal ~ ~1 ~ 0.4 0.7 0.4 0.1 30",
            "scoreboard players set @s tm.ws_cd 45",
            "scoreboard players set #ws_landed tm.misc 1",
            "scoreboard players set @s tm.hud_alert_cd 3",
            'title @s actionbar [{"text":"✦ Dịch chuyển Waystone thành công! ","color":"aqua","bold":true},{"text":"(Hồi chiêu 45s)","color":"gray"}]',
        ],
    )

    # Interactive Native MC 26.3 Waystone Dialog (opened ONLY by physical Lodestone interaction; NO chat list button!)
    actions = [
        {
            "label": {"text": f"🌀 Dịch chuyển Điểm #{slot}", "color": "gold"},
            "action": {"type": "minecraft:run_command", "command": f"trigger tm_waystone set {slot}"},
        }
        for slot in range(1, 17)
    ]
    actions.append(
        {
            "label": {"text": "🗑 Xóa Điểm Waystone Cuối", "color": "red"},
            "action": {"type": "minecraft:run_command", "command": "trigger tm_waystone set 300"},
        }
    )
    write_json(
        DP / "dialog" / "waystones.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "🌀 Trụ Dịch Chuyển Waystone (16 Điểm)", "color": "aqua", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Chuột phải trực tiếp lên khối Lodestone để tự động kích hoạt điểm này (tối đa 16 điểm). Chọn điểm đến bên dưới khi đứng cạnh một Waystone — hồi chiêu 45s, tự kiểm tra an toàn & tự hủy nếu khối đích bị phá.",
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
