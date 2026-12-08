#!/usr/bin/env python3
"""
dp_scaffold.py — Rapid Vanilla RPG Datapack + Resource Pack Scaffolder (MC 1.21.11 – 26.3)
Generates a clean, zero-error DP + RP structure with:
  - Multi-version pack.mcmeta overlays (1.21.11 / 26.1 / 26.2 / 26.3)
  - TPS-safe load/tick architecture, staggered player clocks (2t/5t/1s), unified marker loop
  - Macro-driven custom damage engine (regular + armor-piercing split) + invalid_targets tag
  - Starter Animated-Java-ready Boss state machine (is_alive gate, bossbar sync, HP% phases)
  - Starter RPG weapon loot table + dual-context 2D/3D item model + zero-tick _technical enchant
  - Starter native 26.x dialog menu + animated text shader overlay (text.vsh) + uninstall cmd
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.lstrip("\n"), encoding="utf-8")


def scaffold(ns: str, out: Path, boss: str, weapon: str) -> None:
    dp = out / "datapack"
    rp = out / "resourcepack"

    # ------------------------------------------------------------------
    # 1. DATAPACK pack.mcmeta (1.21.11 -> 26.3 overlays)
    # ------------------------------------------------------------------
    write_json(dp / "pack.mcmeta", {
        "id": ns,
        "pack": {
            "pack_format": 94,
            "min_format": 94,
            "max_format": 999,
            "description": [{"text": f"{ns} RPG Datapack (1.21.11 - 26.3)", "color": "#CB4BFF"}],
        },
        "overlays": {
            "entries": [
                {"directory": "overlay_data_1_21_11", "min_format": [94, 1], "max_format": [94, 1]},
                {"directory": "overlay_data_26_1",    "min_format": [94, 1], "max_format": [101, 1]},
                {"directory": "overlay_data_26_2",    "min_format": [94, 1], "max_format": [107, 1]},
            ]
        },
    })
    for ov in ("overlay_data_1_21_11", "overlay_data_26_1", "overlay_data_26_2"):
        (dp / ov / "data" / ns).mkdir(parents=True, exist_ok=True)

    # 2. load.json & tick.json
    write_json(dp / "data/minecraft/tags/function/load.json", {"values": [f"{ns}:init"]})
    write_json(dp / "data/minecraft/tags/function/tick.json", {"values": [f"{ns}:main"]})

    # 3. Entity target safety tag (#<ns>:invalid_targets & #<ns>:melee)
    write_json(dp / f"data/{ns}/tags/entity_type/invalid_targets.json", {
        "values": [
            "minecraft:marker", "minecraft:item_display", "minecraft:block_display",
            "minecraft:text_display", "minecraft:interaction", "minecraft:armor_stand",
            "minecraft:area_effect_cloud", "minecraft:item", "minecraft:experience_orb",
            "minecraft:painting", "minecraft:item_frame", "minecraft:glow_item_frame",
        ]
    })
    write_json(dp / f"data/{ns}/tags/damage_type/melee.json", {
        "values": ["minecraft:player_attack", "minecraft:mob_attack", "minecraft:mob_attack_no_aggro"]
    })

    # 4. Core init / main / staggered player clocks / unified marker loop
    write_text(dp / f"data/{ns}/function/init.mcfunction", f"""
# Bossbar
bossbar add {ns}:{boss} {{"translate":"entity.{ns}.{boss}","color":"#FF55FF"}}
bossbar set {ns}:{boss} color purple
bossbar set {ns}:{boss} style progress
bossbar set {ns}:{boss} max 500
bossbar set {ns}:{boss} players

# Core scoreboards
scoreboard objectives add {ns}.misc dummy
scoreboard objectives add {ns}.loop.2t dummy
scoreboard objectives add {ns}.loop.5t dummy
scoreboard objectives add {ns}.loop.1s dummy
scoreboard objectives add {ns}.dialog trigger
scoreboard objectives add {ns}.{boss}.health dummy
scoreboard objectives add {ns}.{boss}.hp_pct dummy
scoreboard objectives add {ns}.{boss}.hurt_time dummy
scoreboard objectives add {ns}.{boss}.cooldown dummy
scoreboard objectives add {ns}.{weapon}.cooldown dummy
""")

    write_text(dp / f"data/{ns}/function/main.mcfunction", f"""
function {ns}:entity/main
function {ns}:item/main
function {ns}:mechanic/main

execute as @a at @s run function {ns}:loop/player/main
execute as @e[type=minecraft:marker,tag={ns}.marker] at @s run function {ns}:loop/marker/main
""")

    write_text(dp / f"data/{ns}/function/loop/player/main.mcfunction", f"""
scoreboard players add @s {ns}.loop.2t 1
execute if entity @s[scores={{{ns}.loop.2t=2..}}] run function {ns}:loop/player/main_2t

scoreboard players add @s {ns}.loop.5t 1
execute if entity @s[scores={{{ns}.loop.5t=5..}}] run function {ns}:loop/player/main_5t

scoreboard players add @s {ns}.loop.1s 1
execute if entity @s[scores={{{ns}.loop.1s=20..}}] run function {ns}:loop/player/main_1s

execute if entity @s[scores={{{ns}.dialog=1..}}] run function {ns}:dialog/handle_trigger
scoreboard players enable @s {ns}.dialog
""")
    write_text(dp / f"data/{ns}/function/loop/player/main_2t.mcfunction", f"scoreboard players set @s {ns}.loop.2t 0\n")
    write_text(dp / f"data/{ns}/function/loop/player/main_5t.mcfunction", f"scoreboard players set @s {ns}.loop.5t 0\n")
    write_text(dp / f"data/{ns}/function/loop/player/main_1s.mcfunction", f"""
scoreboard players set @s {ns}.loop.1s 0
scoreboard players remove @s[scores={{{ns}.{weapon}.cooldown=1..}}] {ns}.{weapon}.cooldown 1
""")
    write_text(dp / f"data/{ns}/function/loop/marker/main.mcfunction", f"""
# Dispatch lightweight markers here (1 scan per tick for the whole pack)
execute if entity @s[tag={ns}.{boss}.spawn_animation] run function {ns}:entity/{boss}/spawn_cutscene
""")

    # 5. Macro Custom Damage Engine
    write_json(dp / f"data/{ns}/damage_type/{weapon}.json", {
        "exhaustion": 0.1,
        "message_id": f"{ns}.{weapon}",
        "scaling": "when_caused_by_living_non_player",
    })
    write_text(dp / f"data/{ns}/function/damage/apply_macro.mcfunction", f"""
$execute if entity @s[type=minecraft:player] if score #damage_ap {ns}.misc matches 1.. run damage @s $(damage_ap) $(type_ap)$(attacker)
$damage @s $(damage) $(type)$(attacker)
$execute if entity @s[type=!minecraft:player] if score #damage_ap {ns}.misc matches 1.. run damage @s $(damage_ap) $(type_ap)$(attacker)
""")

    # 6. Starter Boss Architecture (Global is_alive gate + Bossbar + HP% Phase Machine)
    write_text(dp / f"data/{ns}/function/entity/main.mcfunction", f"""
execute if score #{boss}.is_alive {ns}.misc matches 1 as @e[type=minecraft:vindicator,tag={ns}.{boss}] at @s run function {ns}:entity/{boss}/main
execute if score #{boss}.is_alive {ns}.misc matches 1 unless entity @e[type=minecraft:vindicator,tag={ns}.{boss}] unless entity @e[type=minecraft:marker,tag={ns}.{boss}.spawn_animation] run scoreboard players set #{boss}.is_alive {ns}.misc 0
""")
    write_text(dp / f"data/{ns}/function/entity/{boss}/summon.mcfunction", f"""
summon minecraft:vindicator ~ ~ ~ {{NoAI:1b,NoGravity:1b,PersistenceRequired:1b,Silent:1b,active_effects:[{{id:"minecraft:invisibility",duration:-1,show_particles:0b}}],Tags:["{ns}.{boss}","{ns}.boss","{ns}.{boss}.phase_1","smithed.entity","smithed.strict"],attributes:[{{id:"minecraft:max_health",base:500d}},{{id:"minecraft:armor",base:10d}}],Health:500f,DeathLootTable:""}}
scoreboard players set #{boss}.is_alive {ns}.misc 1
playsound minecraft:item.trident.thunder hostile @a[distance=..64] ~ ~1 ~ 1.0 0.8
playsound minecraft:entity.warden.sonic_boom hostile @a[distance=..64] ~ ~1 ~ 0.6 1.0
""")
    write_text(dp / f"data/{ns}/function/entity/{boss}/spawn_cutscene.mcfunction", f"""
particle minecraft:end_rod ~ ~1 ~ 0.3 0.5 0.3 0.05 6
kill @s
function {ns}:entity/{boss}/summon
""")
    write_text(dp / f"data/{ns}/function/entity/{boss}/main.mcfunction", f"""
bossbar set {ns}:{boss} players @a[distance=..48]
execute store result score @s {ns}.{boss}.health run data get entity @s Health
execute store result bossbar {ns}:{boss} value run scoreboard players get @s {ns}.{boss}.health

scoreboard players set #100 {ns}.misc 100
scoreboard players operation @s {ns}.{boss}.hp_pct = @s {ns}.{boss}.health
scoreboard players operation @s {ns}.{boss}.hp_pct *= #100 {ns}.misc
execute store result score #max {ns}.misc run attribute @s minecraft:max_health get
scoreboard players operation @s {ns}.{boss}.hp_pct /= #max {ns}.misc

execute if entity @s[tag={ns}.{boss}.phase_1,scores={{{ns}.{boss}.hp_pct=..50}}] run function {ns}:entity/{boss}/phase_2
""")
    write_text(dp / f"data/{ns}/function/entity/{boss}/phase_2.mcfunction", f"""
tag @s remove {ns}.{boss}.phase_1
tag @s add {ns}.{boss}.phase_2
playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..48] ~ ~ ~ 1.5 0.7
particle minecraft:explosion_emitter ~ ~1 ~ 0 0 0 0 1 force @a[distance=..48]
""")

    # 7. Starter RPG Weapon (Loot Table + Zero-Tick Technical Enchant + Event Advancement)
    write_text(dp / f"data/{ns}/function/item/main.mcfunction", "# Add active projectile / item markers here\n")
    write_text(dp / f"data/{ns}/function/mechanic/main.mcfunction", "# Add world-space altar / custom mechanic loops here\n")
    write_json(dp / f"data/{ns}/loot_table/item/weapon/{weapon}.json", {
        "pools": [{
            "rolls": 1,
            "entries": [{
                "type": "minecraft:item",
                "name": "minecraft:netherite_sword",
                "modifier": [
                    {
                        "type": "minecraft:set_components",
                        "components": {
                            "minecraft:unbreakable": {},
                            "minecraft:tooltip_display": {"hidden_components": ["minecraft:unbreakable"]},
                            "minecraft:item_model": f"{ns}:{weapon}",
                            "minecraft:custom_data": {f"{ns}:item": weapon},
                            "minecraft:rarity": "epic",
                            "minecraft:enchantments": {f"{ns}:_technical/{weapon}_hook": 1},
                        },
                    },
                    {
                        "type": "minecraft:set_lore",
                        "entity": "this",
                        "mode": "replace_all",
                        "lore": [
                            "",
                            {"translate": f"item.{ns}.{weapon}.desc", "fallback": "Unleashes a radiant strike on hit.", "color": "#EEEEEE", "italic": False},
                            "",
                            {"translate": f"{ns}.pack_name", "fallback": ns, "color": "#eaa7ff", "italic": False},
                        ],
                    },
                ],
            }],
        }]
    })
    write_json(dp / f"data/{ns}/enchantment/_technical/{weapon}_hook.json", {
        "description": {"translate": f"enchantment.{ns}.{weapon}_hook", "fallback": "Radiant Edge", "color": "#D600F4"},
        "supported_items": ["minecraft:netherite_sword"],
        "weight": 1, "max_level": 1,
        "min_cost": {"base": 0, "per_level_above_first": 0},
        "max_cost": {"base": 0, "per_level_above_first": 0},
        "anvil_cost": 2, "slots": ["mainhand"],
        "effects": {
            "minecraft:post_attack": [{
                "enchanted": "attacker",
                "affected": "victim",
                "effect": {"type": "minecraft:run_function", "function": f"{ns}:item/{weapon}/on_hit"},
                "requirements": {
                    "type": "minecraft:damage_source_properties",
                    "predicate": {
                        "is_direct": True,
                        "tags": [{"id": f"#{ns}:melee", "expected": True}],
                    },
                },
            }]
        },
    })
    write_text(dp / f"data/{ns}/function/item/{weapon}/on_hit.mcfunction", """
particle minecraft:crit ~ ~1 ~ 0.3 0.3 0.3 0.1 8
playsound minecraft:entity.player.attack.crit player @a[distance=..16] ~ ~ ~ 0.8 1.2
""")

    # 8. Native 26.x Dialog Menu & Admin Uninstall
    write_json(dp / f"data/{ns}/dialog/main.json", {
        "type": "minecraft:multi_action",
        "title": {"text": f"{ns} RPG Menu", "color": "#FF76D0"},
        "can_close_with_escape": True,
        "after_action": "none",
        "pause": False,
        "columns": 2,
        "body": {"type": "minecraft:plain_message", "width": 320, "contents": [{"text": "Vanilla RPG Control Panel", "color": "gold"}]},
        "actions": [{
            "label": {"text": f"Give {weapon}", "color": "aqua"},
            "action": {"type": "minecraft:run_command", "command": f"/loot give @s loot {ns}:item/weapon/{weapon}"},
        }],
        "exit_action": {"label": {"translate": "gui.done", "fallback": "Done"}},
    })
    write_text(dp / f"data/{ns}/function/dialog/handle_trigger.mcfunction", f"""
scoreboard players set @s {ns}.dialog 0
dialog show @s {ns}:main
""")
    write_text(dp / f"data/{ns}/function/_cmd/uninstall.mcfunction", f"""
bossbar remove {ns}:{boss}
scoreboard objectives remove {ns}.misc
scoreboard objectives remove {ns}.loop.2t
scoreboard objectives remove {ns}.loop.5t
scoreboard objectives remove {ns}.loop.1s
scoreboard objectives remove {ns}.dialog
kill @e[type=minecraft:marker,tag={ns}.marker]
""")

    # ------------------------------------------------------------------
    # 9. PAIRED RESOURCE PACK (1.21.11 -> 26.3 overlays + Dual 2D/3D Item + Text Shader)
    # ------------------------------------------------------------------
    write_json(rp / "pack.mcmeta", {
        "pack": {
            "pack_format": 88,
            "min_format": 75,
            "max_format": [97, 1],
            "description": [{"text": f"{ns} RPG Resource Pack (1.21.11 - 26.3)", "color": "#CB4BFF"}],
        },
        "overlays": {
            "entries": [
                {"directory": "overlay_assets_1_21_11", "min_format": 75, "max_format": 75},
                {"directory": "overlay_assets_26_1",    "min_format": 84, "max_format": 84},
                {"directory": "overlay_assets_26_2",    "min_format": 88, "max_format": 88},
                {"directory": "overlay_assets_26_3",    "min_format": 97, "max_format": 97},
            ]
        },
    })
    for ov in ("overlay_assets_1_21_11", "overlay_assets_26_1", "overlay_assets_26_2", "overlay_assets_26_3"):
        (rp / ov / "assets/minecraft").mkdir(parents=True, exist_ok=True)

    # Dual-context 2D GUI / 3D Held item definition
    write_json(rp / f"assets/{ns}/items/{weapon}.json", {
        "model": {
            "type": "minecraft:select",
            "property": "minecraft:display_context",
            "cases": [{
                "when": ["thirdperson_righthand", "thirdperson_lefthand", "firstperson_righthand", "firstperson_lefthand"],
                "model": {"type": "minecraft:model", "model": f"{ns}:item/{weapon}_3d"},
            }],
            "fallback": {"type": "minecraft:model", "model": f"{ns}:item/{weapon}"},
        }
    })
    write_json(rp / f"assets/{ns}/models/item/{weapon}.json", {
        "parent": "minecraft:item/handheld",
        "textures": {"layer0": f"{ns}:item/{weapon}"},
    })
    write_json(rp / f"assets/{ns}/models/item/{weapon}_3d.json", {
        "parent": "minecraft:item/handheld",
        "textures": {"layer0": f"{ns}:item/{weapon}"},
    })
    write_json(rp / "assets/minecraft/atlases/items.json", {
        "sources": [{"type": "minecraft:directory", "source": "particle_custom", "prefix": "particle_custom/"}]
    })
    write_text(rp / f"assets/{ns}/shaders/include/animated_text.glsl", """
ivec3 colorInt = ivec3(Color.rgb * 255);
float time = abs(fract(fract(GameTime * 300.0) / 1.0) - 0.5) * 2.0;
float t = abs(fract(time) - 0.5) * 2.0;
float hue = mod(time * 0.5, 1.0);

if (colorInt == ivec3(255, 118, 208)) {
    color = vec4(hsvToRgb(hue, 1.0, 1.0), Color.a);
} else if (colorInt == ivec3(214, 0, 244)) {
    color = mix(vec4(0.7, 0.0, 0.7, Color.a), vec4(1.0, 0.0, 1.0, Color.a), t);
}
if (colorInt == ivec3(63, 29, 52)) {
    color = vec4(hsvToRgb(hue, 1.0, 0.25), Color.a);
} else if (colorInt == ivec3(53, 0, 61)) {
    color = mix(vec4(0.175, 0.0, 0.175, Color.a), vec4(0.25, 0.0, 0.25, Color.a), t);
}
""")
    text_vsh_26_3 = f"""
#version 330
#extension GL_ARB_separate_shader_objects : require
#if !defined(IS_GUI) && !defined(IS_SEE_THROUGH)
#include <minecraft:fog.glsl>
#include <minecraft:sample_lightmap.glsl>
#endif
#include <minecraft:dynamictransforms.glsl>
#include <minecraft:projection.glsl>
#include <minecraft:globals.glsl>

layout(location = 0) in vec3 Position;
layout(location = 1) in vec4 Color;
layout(location = 2) in vec2 UV0;
#if !defined(IS_GUI) && !defined(IS_SEE_THROUGH)
layout(location = 3) in ivec2 UV2;
uniform sampler2D Sampler2;
layout(location = 0) out float sphericalVertexDistance;
layout(location = 1) out float cylindricalVertexDistance;
#endif
layout(location = 2) out vec4 vertexColor;
layout(location = 3) out vec2 texCoord0;

vec3 hsvToRgb(float h, float s, float v) {{
    vec3 rgb = clamp(abs(mod(h * 6.0 + vec3(0.0, 4.0, 2.0), 6.0) - 3.0) - 1.0, 0.0, 1.0);
    return v * mix(vec3(1.0), rgb, s);
}}

void main() {{
    vec4 color = Color;
    gl_Position = ProjMat * ModelViewMat * vec4(Position, 1.0);
    #include <{ns}:animated_text.glsl>
#if !defined(IS_GUI) && !defined(IS_SEE_THROUGH)
    sphericalVertexDistance = fog_spherical_distance(Position);
    cylindricalVertexDistance = fog_cylindrical_distance(Position);
    vertexColor = color * sample_lightmap(Sampler2, UV2);
#else
    vertexColor = color;
#endif
    texCoord0 = UV0;
}}
"""
    write_text(rp / "overlay_assets_26_2/assets/minecraft/shaders/core/text.vsh", text_vsh_26_3)
    write_text(rp / "overlay_assets_26_3/assets/minecraft/shaders/core/text.vsh", text_vsh_26_3)

    print(f"Scaffolded RPG Datapack + Resource Pack '{ns}' at {out}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Scaffold a Vanilla RPG Datapack + Resource Pack (1.21.11 – 26.3)")
    ap.add_argument("--namespace", required=True, help="Lowercase pack namespace (e.g. trip_monogatari)")
    ap.add_argument("--out", type=Path, required=True, help="Output directory")
    ap.add_argument("--boss", default="fallen_king", help="Starter boss ID")
    ap.add_argument("--weapon", default="sunblade", help="Starter weapon ID")
    args = ap.parse_args()
    scaffold(args.namespace.lower(), args.out.resolve(), args.boss.lower(), args.weapon.lower())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
