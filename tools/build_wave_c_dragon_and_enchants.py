#!/usr/bin/env python3
"""
Wave C Generator — Trip Monogatari (MC 26.3 / Paper 26.3)

Generates:
  1. True Ending Ender Dragon Moveset Add-on (dragon_addon/*)
     - Runs safely ON TOP of Stellarity 6.0.1 Ender Dragon.
     - ZERO Stellarity namespace overwrites, ZERO Dragon Health/DeathTime/DragonPhase/loot mutations.
     - 5 signature moves with mutual-exclusion cooldown (12-16s), <= 72 particles, force @a[distance=..96],
       plus automatic cleanup watchdog when no Ender Dragon is alive in minecraft:the_end.
  2. 26 Curated High-Craft Custom Enchantments (trip_monogatari:enchantment/*)
     - Strictly MC 26.3 JSON schema ("type": in all requirements/predicates, ZERO legacy "condition":).
     - ZERO vanilla block loot table overrides.
     - Never touches existing enchantment/_technical/* files.
     - Registers discovery cleanly in minecraft:tags/enchantment/{in_enchanting_table,tradeable,on_random_loot,treasure}.json
       with "replace": false.

Run:
  python tools/build_wave_c_dragon_and_enchants.py
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DP = ROOT / "datapack" / "trip_monogatari" / "data"
TM = DP / "trip_monogatari"
MC_TAGS_ENCH = DP / "minecraft" / "tags" / "enchantment"

FN_DRAGON = TM / "function" / "dragon_addon"
FN_ENCH = TM / "function" / "enchants"
ENCH_DIR = TM / "enchantment"
ADV_EVENT = TM / "advancement" / "event"


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


# =============================================================================
# PART 1: TRUE ENDING ENDER DRAGON MOVESET ADD-ON (STELLARITY-SAFE)
# =============================================================================

def build_dragon_addon() -> int:
    count = 0

    def emit(rel: str, lines: list[str]) -> None:
        nonlocal count
        write_text(FN_DRAGON / f"{rel}.mcfunction", "\n".join(lines))
        count += 1

    # 1. init.mcfunction
    emit("init", [
        "# True Ending Ender Dragon Add-on (Stellarity 6.0.1 compatible)",
        "scoreboard objectives add tm.drg_cd dummy",
        "scoreboard objectives add tm.drg_move dummy",
        "scoreboard objectives add tm.drg_step dummy",
        "execute unless score #dragon_addon tm.cfg matches 0..1 run scoreboard players set #dragon_addon tm.cfg 1",
        "execute unless score #drg_cd tm.drg_cd matches 0..99 run scoreboard players set #drg_cd tm.drg_cd 12",
        "execute unless score #drg_move tm.drg_move matches 0..5 run scoreboard players set #drg_move tm.drg_move 0",
    ])

    # 2. tick_1s.mcfunction (guarded cross-dimension dispatch)
    emit("tick_1s", [
        "# Runs once per second only when enabled and players are present in The End",
        "execute unless score #dragon_addon tm.cfg matches 1 run return 0",
        "execute in minecraft:the_end if entity @a[distance=0..300] run function trip_monogatari:dragon_addon/tick_end",
    ])

    # 3. tick_end.mcfunction (watchdog + active dragon dispatch)
    emit("tick_end", [
        "# Watchdog cleanup if no Ender Dragon is alive in The End",
        "execute unless entity @e[type=minecraft:ender_dragon,distance=0..300] run function trip_monogatari:dragon_addon/cleanup",
        "execute unless entity @e[type=minecraft:ender_dragon,distance=0..300] run return 0",
        "# Require at least 1 survival player within 120 blocks of the Ender Dragon",
        "execute as @n[type=minecraft:ender_dragon] at @s if entity @a[gamemode=survival,distance=..120] run function trip_monogatari:dragon_addon/dragon_tick",
    ])

    # 4. cleanup.mcfunction
    emit("cleanup", [
        "# Cleanup guard phantoms & temporary anchors when dragon dies/despawns",
        "kill @e[type=minecraft:phantom,tag=tm.dragon_phantom,distance=0..300]",
        "kill @e[type=minecraft:marker,tag=tm.drg_anchor,distance=0..300]",
        "scoreboard players set #drg_cd tm.drg_cd 12",
        "scoreboard players set #drg_step tm.drg_step 0",
    ])

    # 5. dragon_tick.mcfunction (mutual-exclusion cooldown + 5-move rotation)
    emit("dragon_tick", [
        "# Decrement 1s mutual-exclusion cooldown",
        "execute if score #drg_cd tm.drg_cd matches 1.. run scoreboard players remove #drg_cd tm.drg_cd 1",
        "execute if score #drg_cd tm.drg_cd matches 1.. run return 0",
        "# Rotate cleanly across 5 signature moves (NEVER touches Dragon Health/DeathTime/DragonPhase)",
        "scoreboard players add #drg_move tm.drg_move 1",
        "execute if score #drg_move tm.drg_move matches 6.. run scoreboard players set #drg_move tm.drg_move 1",
        "execute if score #drg_move tm.drg_move matches 1 run function trip_monogatari:dragon_addon/laser",
        "execute if score #drg_move tm.drg_move matches 2 run function trip_monogatari:dragon_addon/ultra_fireball",
        "execute if score #drg_move tm.drg_move matches 3 run function trip_monogatari:dragon_addon/shockwave",
        "execute if score #drg_move tm.drg_move matches 4 run function trip_monogatari:dragon_addon/triple_dive",
        "execute if score #drg_move tm.drg_move matches 5 run function trip_monogatari:dragon_addon/guard_phantoms",
    ])

    # -------------------------------------------------------------------------
    # MOVE 1: Ender Laser Sweep (laser.mcfunction)
    # 1.5s ActionBar telegraph + locking dust line + sonic_boom -> 8 magic dmg, zero block destruction
    # Particle budget: 12 telegraph + 60 beam = 72 total (each phase <= 60 <= 72)
    # -------------------------------------------------------------------------
    emit("laser", [
        "# Move 1: Ender Laser Sweep (1.5s telegraph -> beam ray, 15s CD)",
        "scoreboard players set #drg_cd tm.drg_cd 15",
        "execute unless entity @p[gamemode=survival,distance=..96] run return 0",
        "title @a[distance=..96] actionbar {\"text\":\"✦ Rồng Ender tụ Tia Hư Không (1.5s)! Né khỏi đường ngắm!\",\"color\":\"#C084FC\",\"bold\":true}",
        "playsound minecraft:block.beacon.power_select hostile @a[distance=..96] ~ ~ ~ 2.2 0.65",
        "kill @e[type=minecraft:marker,tag=tm.drg_laser,distance=..160]",
        "summon minecraft:marker ~ ~1.5 ~ {Tags:[\"tm.drg_anchor\",\"tm.drg_laser\"]}",
        "execute as @n[type=minecraft:marker,tag=tm.drg_laser] at @s facing entity @p[gamemode=survival,distance=..96] eyes run tp @s ~ ~ ~ ~ ~",
        "execute as @n[type=minecraft:marker,tag=tm.drg_laser] at @s run function trip_monogatari:dragon_addon/laser_telegraph",
        "schedule function trip_monogatari:dragon_addon/laser_fire 30t replace",
    ])

    telegraph_lines = [
        "# 12-point dashed purple telegraph line (12 particles <= 72)",
    ]
    for step in range(1, 13):
        dist = step * 3
        telegraph_lines.append(
            f"particle minecraft:dust{{color:[0.75,0.2,0.95],scale:2.0}} ^ ^ ^{dist} 0.05 0.05 0.05 0 1 force @a[distance=..96]"
        )
    emit("laser_telegraph", telegraph_lines)

    emit("laser_fire", [
        "# Fire Ender Laser Sweep after 1.5s warning (zero block break)",
        "execute in minecraft:the_end if entity @a[distance=0..300] run function trip_monogatari:dragon_addon/laser_fire_end",
    ])

    emit("laser_fire_end", [
        "execute unless entity @e[type=minecraft:ender_dragon,distance=0..300] run kill @e[type=minecraft:marker,tag=tm.drg_laser,distance=0..300]",
        "execute unless entity @e[type=minecraft:ender_dragon,distance=0..300] run return 0",
        "execute as @e[type=minecraft:marker,tag=tm.drg_laser,distance=0..300] at @s run function trip_monogatari:dragon_addon/laser_exec",
        "tag @a[tag=tm.drg_laser_hit] remove tm.drg_laser_hit",
        "kill @e[type=minecraft:marker,tag=tm.drg_laser,distance=0..300]",
    ])

    emit("laser_exec", [
        "playsound minecraft:entity.warden.sonic_boom hostile @a[distance=..96] ~ ~ ~ 2.4 1.25",
        "scoreboard players set #drg_step tm.drg_step 0",
        "function trip_monogatari:dragon_addon/laser_ray",
    ])

    emit("laser_ray", [
        "# 20 steps x 2.0b = 40b beam; 3 dust particles/step = 60 particles (<= 72)",
        "scoreboard players add #drg_step tm.drg_step 1",
        "particle minecraft:dust{color:[0.75,0.2,0.95],scale:2.0} ^ ^ ^2 0.25 0.25 0.25 0 3 force @a[distance=..96]",
        "execute positioned ^ ^ ^2 as @a[gamemode=survival,distance=..2.2,tag=!tm.drg_laser_hit] run function trip_monogatari:dragon_addon/laser_hit",
        "execute if score #drg_step tm.drg_step matches ..19 positioned ^ ^ ^2 run function trip_monogatari:dragon_addon/laser_ray",
    ])

    emit("laser_hit", [
        "tag @s add tm.drg_laser_hit",
        "damage @s 8 minecraft:magic",
        "playsound minecraft:entity.player.hurt hostile @s ~ ~ ~ 1.0 0.9",
    ])

    # -------------------------------------------------------------------------
    # MOVE 2: Chainfire Volley (ultra_fireball.mcfunction)
    # Telegraph growl + 3 staggered dragon_fireball shots aimed at players
    # Particle budget: 16 particles per shot x 3 = 48 (<= 48)
    # -------------------------------------------------------------------------
    emit("ultra_fireball", [
        "# Move 2: Chainfire Volley (3 staggered dragon fireballs, 14s CD)",
        "scoreboard players set #drg_cd tm.drg_cd 14",
        "title @a[distance=..96] actionbar {\"text\":\"✦ Rồng Ender khạc Loạt Cầu Lửa Hư Không (×3)!\",\"color\":\"#E879F9\",\"bold\":true}",
        "playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..96] ~ ~ ~ 2.5 0.78",
        "schedule function trip_monogatari:dragon_addon/fireball_1 10t replace",
        "schedule function trip_monogatari:dragon_addon/fireball_2 22t replace",
        "schedule function trip_monogatari:dragon_addon/fireball_3 34t replace",
    ])

    for idx in (1, 2, 3):
        emit(f"fireball_{idx}", [
            f"# Chainfire Volley shot #{idx}",
            "execute in minecraft:the_end if entity @a[distance=0..300] run function trip_monogatari:dragon_addon/fireball_shot",
        ])

    emit("fireball_shot", [
        "execute unless entity @e[type=minecraft:ender_dragon,distance=0..300] run return 0",
        "execute as @n[type=minecraft:ender_dragon] at @s if entity @p[gamemode=survival,distance=..96] run function trip_monogatari:dragon_addon/fireball_launch",
    ])

    emit("fireball_launch", [
        "# Aim and launch 1 dragon_fireball toward nearest survival player (16 particles/shot, 48 total)",
        "summon minecraft:marker ~ ~1.5 ~ {Tags:[\"tm.drg_anchor\",\"tm.drg_aim\"]}",
        "execute as @n[type=minecraft:marker,tag=tm.drg_aim] at @s facing entity @p[gamemode=survival,distance=..96] eyes run tp @s ~ ~ ~ ~ ~",
        "execute as @n[type=minecraft:marker,tag=tm.drg_aim] at @s run function trip_monogatari:dragon_addon/fireball_vec",
        "kill @e[type=minecraft:marker,tag=tm.drg_aim,distance=..160]",
    ])

    emit("fireball_vec", [
        "execute store result score #dx0 tm.misc run data get entity @s Pos[0] 100",
        "execute store result score #dy0 tm.misc run data get entity @s Pos[1] 100",
        "execute store result score #dz0 tm.misc run data get entity @s Pos[2] 100",
        "tp @s ^ ^ ^1",
        "execute store result score #dx1 tm.misc run data get entity @s Pos[0] 100",
        "execute store result score #dy1 tm.misc run data get entity @s Pos[1] 100",
        "execute store result score #dz1 tm.misc run data get entity @s Pos[2] 100",
        "scoreboard players operation #dx1 tm.misc -= #dx0 tm.misc",
        "scoreboard players operation #dy1 tm.misc -= #dy0 tm.misc",
        "scoreboard players operation #dz1 tm.misc -= #dz0 tm.misc",
        "summon minecraft:dragon_fireball ^ ^ ^2 {Tags:[\"tm.drg_fb\"],acceleration_power:0.12d}",
        "execute store result entity @n[type=minecraft:dragon_fireball,tag=tm.drg_fb] Motion[0] double 0.014 run scoreboard players get #dx1 tm.misc",
        "execute store result entity @n[type=minecraft:dragon_fireball,tag=tm.drg_fb] Motion[1] double 0.014 run scoreboard players get #dy1 tm.misc",
        "execute store result entity @n[type=minecraft:dragon_fireball,tag=tm.drg_fb] Motion[2] double 0.014 run scoreboard players get #dz1 tm.misc",
        "tag @n[type=minecraft:dragon_fireball,tag=tm.drg_fb] remove tm.drg_fb",
        "particle minecraft:dust{color:[0.92,0.28,0.86],scale:1.6} ^ ^ ^2 0.6 0.6 0.6 0.05 10 force @a[distance=..96]",
        "particle minecraft:dragon_breath ^ ^ ^2 0.5 0.5 0.5 0.06 6 force @a[distance=..96]",
        "playsound minecraft:entity.ender_dragon.shoot hostile @a[distance=..96] ~ ~ ~ 2.0 0.9",
    ])

    # -------------------------------------------------------------------------
    # MOVE 3: End Shockwave (shockwave.mcfunction)
    # Expanding dual purple/white ring (r=8 -> r=14, total 56 <= 64 particles)
    # + warden sonic_boom -> 7 magic dmg & safe non-void jolt inside distance=..14
    # -------------------------------------------------------------------------
    emit("shockwave", [
        "# Move 3: End Shockwave (expanding ring r=8..14, 15s CD)",
        "scoreboard players set #drg_cd tm.drg_cd 15",
        "title @a[distance=..96] actionbar {\"text\":\"✦ Sóng Xung Kích Hư Không sắp nổ! Lùi ra ngoài 14 ô!\",\"color\":\"#A855F7\",\"bold\":true}",
        "playsound minecraft:entity.ender_dragon.flap hostile @a[distance=..96] ~ ~ ~ 2.5 0.6",
        "kill @e[type=minecraft:marker,tag=tm.drg_shock,distance=..160]",
        "summon minecraft:marker ~ ~ ~ {Tags:[\"tm.drg_anchor\",\"tm.drg_shock\"]}",
        "schedule function trip_monogatari:dragon_addon/shockwave_r8 14t replace",
        "schedule function trip_monogatari:dragon_addon/shockwave_hit 28t replace",
    ])

    emit("shockwave_r8", [
        "execute in minecraft:the_end if entity @a[distance=0..300] run function trip_monogatari:dragon_addon/shockwave_r8_end",
    ])

    ring8_lines = ["# Ring stage 1 (r=8, 24 particles)"]
    for i in range(24):
        ang = (2 * math.pi * i) / 24
        x = round(8.0 * math.cos(ang), 2)
        z = round(8.0 * math.sin(ang), 2)
        if i % 2 == 0:
            ring8_lines.append(
                f"particle minecraft:dust{{color:[0.66,0.33,0.97],scale:1.9}} ~{x} ~0.6 ~{z} 0 0 0 0 1 force @a[distance=..96]"
            )
        else:
            ring8_lines.append(
                f"particle minecraft:end_rod ~{x} ~0.6 ~{z} 0 0.05 0 0.02 1 force @a[distance=..96]"
            )
    emit("shockwave_r8_ring", ring8_lines)
    emit("shockwave_r8_end", [
        "execute as @e[type=minecraft:marker,tag=tm.drg_shock,distance=0..300] at @s run function trip_monogatari:dragon_addon/shockwave_r8_ring",
    ])

    emit("shockwave_hit", [
        "execute in minecraft:the_end if entity @a[distance=0..300] run function trip_monogatari:dragon_addon/shockwave_hit_end",
    ])

    ring14_lines = [
        "# Ring stage 2 (r=14, 32 particles; total 24+32 = 56 <= 64) + 7 magic dmg & safe jolt",
        "playsound minecraft:entity.warden.sonic_boom hostile @a[distance=..96] ~ ~ ~ 2.4 0.85",
    ]
    for i in range(32):
        ang = (2 * math.pi * i) / 32
        x = round(14.0 * math.cos(ang), 2)
        z = round(14.0 * math.sin(ang), 2)
        if i % 2 == 0:
            ring14_lines.append(
                f"particle minecraft:dust{{color:[0.66,0.33,0.97],scale:2.0}} ~{x} ~0.8 ~{z} 0 0 0 0 1 force @a[distance=..96]"
            )
        else:
            ring14_lines.append(
                f"particle minecraft:end_rod ~{x} ~0.8 ~{z} 0 0.08 0 0.03 1 force @a[distance=..96]"
            )
    ring14_lines.extend([
        "execute as @a[gamemode=survival,distance=..14] at @s run function trip_monogatari:dragon_addon/shockwave_dmg",
    ])
    emit("shockwave_r14_ring", ring14_lines)

    emit("shockwave_dmg", [
        "# Deals 7 magic dmg & safe vertical stagger (NEVER launches players into the Void)",
        "damage @s 7 minecraft:magic",
        "effect give @s minecraft:levitation 1 2 true",
        "effect give @s minecraft:slow_falling 2 0 true",
        "effect give @s minecraft:slowness 2 1 true",
    ])

    emit("shockwave_hit_end", [
        "execute if entity @e[type=minecraft:ender_dragon,distance=0..300] as @e[type=minecraft:marker,tag=tm.drg_shock,distance=0..300] at @s run function trip_monogatari:dragon_addon/shockwave_r14_ring",
        "kill @e[type=minecraft:marker,tag=tm.drg_shock,distance=0..300]",
    ])

    # -------------------------------------------------------------------------
    # MOVE 4: Dive Swoop Burst (triple_dive.mcfunction)
    # 3 rapid staggered wing-gust / breath shock bursts punishing stationary archers
    # Particle budget: 18 per burst x 3 = 54 (<= 56)
    # -------------------------------------------------------------------------
    emit("triple_dive", [
        "# Move 4: Dive Swoop Burst (3 staggered gust bursts punishing stationary archers, 16s CD)",
        "scoreboard players set #drg_cd tm.drg_cd 16",
        "title @a[distance=..96] actionbar {\"text\":\"✦ Rồng Ender bổ nhào! Liên Hoàn Sóng Cánh (×3) — Di chuyển ngay!\",\"color\":\"#D946EF\",\"bold\":true}",
        "playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..96] ~ ~ ~ 2.5 1.15",
        "function trip_monogatari:dragon_addon/dive_lock",
        "schedule function trip_monogatari:dragon_addon/dive_1 14t replace",
        "schedule function trip_monogatari:dragon_addon/dive_2 28t replace",
        "schedule function trip_monogatari:dragon_addon/dive_3 42t replace",
    ])

    emit("dive_lock", [
        "kill @e[type=minecraft:marker,tag=tm.drg_dive,distance=0..300]",
        "execute at @p[gamemode=survival,distance=..96] run summon minecraft:marker ~ ~0.2 ~ {Tags:[\"tm.drg_anchor\",\"tm.drg_dive\"]}",
        "execute at @e[type=minecraft:marker,tag=tm.drg_dive,distance=0..300] run particle minecraft:dust{color:[0.85,0.28,0.94],scale:1.6} ~ ~0.4 ~ 1.5 0.1 1.5 0 6 force @a[distance=..96]",
    ])

    for idx in (1, 2, 3):
        next_lock = ["function trip_monogatari:dragon_addon/dive_lock"] if idx < 3 else []
        emit(f"dive_{idx}", [
            f"# Dive Swoop Burst #{idx}",
            "execute in minecraft:the_end if entity @a[distance=0..300] run function trip_monogatari:dragon_addon/dive_exec",
        ] + (["execute in minecraft:the_end if entity @a[distance=0..300] if entity @e[type=minecraft:ender_dragon,distance=0..300] run function trip_monogatari:dragon_addon/dive_lock"] if idx < 3 else []))

    emit("dive_exec", [
        "execute unless entity @e[type=minecraft:ender_dragon,distance=0..300] run kill @e[type=minecraft:marker,tag=tm.drg_dive,distance=0..300]",
        "execute unless entity @e[type=minecraft:ender_dragon,distance=0..300] run return 0",
        "execute as @e[type=minecraft:marker,tag=tm.drg_dive,distance=0..300] at @s run function trip_monogatari:dragon_addon/dive_burst",
        "kill @e[type=minecraft:marker,tag=tm.drg_dive,distance=0..300]",
    ])

    emit("dive_burst", [
        "# 12 particles/burst + 6 telegraph = 18/wave x 3 = 54 (<= 56)",
        "playsound minecraft:entity.ender_dragon.flap hostile @a[distance=..96] ~ ~ ~ 2.0 1.25",
        "particle minecraft:dragon_breath ~ ~0.6 ~ 1.8 0.4 1.8 0.08 8 force @a[distance=..96]",
        "particle minecraft:cloud ~ ~0.5 ~ 1.6 0.3 1.6 0.06 4 force @a[distance=..96]",
        "execute as @a[gamemode=survival,distance=..4.2] run damage @s 6 minecraft:dragon_breath",
    ])

    # -------------------------------------------------------------------------
    # MOVE 5: Crystal Guard Phantoms (guard_phantoms.mcfunction)
    # Only if End Crystals remain alive AND < 4 tm.dragon_phantom exist -> spawn 2 (24 HP)
    # -------------------------------------------------------------------------
    emit("guard_phantoms", [
        "# Move 5: Crystal Guard Phantoms (13s CD; falls back to Chainfire if no crystals remain)",
        "scoreboard players set #drg_cd tm.drg_cd 13",
        "execute unless entity @e[type=minecraft:end_crystal,distance=..120] run function trip_monogatari:dragon_addon/ultra_fireball",
        "execute unless entity @e[type=minecraft:end_crystal,distance=..120] run return 0",
        "scoreboard players set #drg_ph tm.drg_step 0",
        "execute as @e[type=minecraft:phantom,tag=tm.dragon_phantom,distance=..160] run scoreboard players add #drg_ph tm.drg_step 1",
        "execute if score #drg_ph tm.drg_step matches 4.. run function trip_monogatari:dragon_addon/shockwave",
        "execute if score #drg_ph tm.drg_step matches 4.. run return 0",
        "title @a[distance=..96] actionbar {\"text\":\"✦ Bóng Ma Hộ Vệ Pha Lê xuất hiện bảo vệ Trụ End!\",\"color\":\"#818CF8\",\"bold\":true}",
        "playsound minecraft:entity.phantom.swoop hostile @a[distance=..96] ~ ~ ~ 2.2 0.8",
        "execute at @n[type=minecraft:end_crystal] run function trip_monogatari:dragon_addon/spawn_guard_pair",
    ])

    emit("spawn_guard_pair", [
        "summon minecraft:phantom ~2 ~4 ~ {Tags:[\"tm.dragon_phantom\"],Health:24.0f,attributes:[{id:\"minecraft:max_health\",base:24.0d}],CustomName:{\"text\":\"Bóng Ma Hộ Vệ End\",\"color\":\"#C084FC\"}}",
        "summon minecraft:phantom ~-2 ~4 ~ {Tags:[\"tm.dragon_phantom\"],Health:24.0f,attributes:[{id:\"minecraft:max_health\",base:24.0d}],CustomName:{\"text\":\"Bóng Ma Hộ Vệ End\",\"color\":\"#C084FC\"}}",
        "particle minecraft:portal ~ ~4 ~ 1.8 1.2 1.8 0.2 20 force @a[distance=..96]",
    ])

    return count


# =============================================================================
# PART 2: 26 CURATED HIGH-CRAFT CUSTOM ENCHANTMENTS (MC 26.3 STRICT SCHEMA)
# =============================================================================

MELEE_REQ = {
    "type": "minecraft:damage_source_properties",
    "predicate": {
        "is_direct": True,
        "tags": [
            {"id": "#trip_monogatari:melee", "expected": True},
            {"id": "#minecraft:bypasses_invulnerability", "expected": False},
        ],
    },
}

PROJ_REQ = {
    "type": "minecraft:damage_source_properties",
    "predicate": {
        "tags": [
            {"id": "#minecraft:is_projectile", "expected": True},
            {"id": "#minecraft:bypasses_invulnerability", "expected": False},
        ],
    },
}

RANGED_ITEMS = ["minecraft:bow", "minecraft:crossbow"]
HOE_ITEMS = [
    "minecraft:wooden_hoe",
    "minecraft:stone_hoe",
    "minecraft:iron_hoe",
    "minecraft:golden_hoe",
    "minecraft:diamond_hoe",
    "minecraft:netherite_hoe",
]
XP_TOOL_WEAPON_ITEMS = [
    "minecraft:wooden_sword", "minecraft:stone_sword", "minecraft:iron_sword",
    "minecraft:golden_sword", "minecraft:diamond_sword", "minecraft:netherite_sword",
    "minecraft:wooden_axe", "minecraft:stone_axe", "minecraft:iron_axe",
    "minecraft:golden_axe", "minecraft:diamond_axe", "minecraft:netherite_axe",
    "minecraft:wooden_pickaxe", "minecraft:stone_pickaxe", "minecraft:iron_pickaxe",
    "minecraft:golden_pickaxe", "minecraft:diamond_pickaxe", "minecraft:netherite_pickaxe",
    "minecraft:wooden_shovel", "minecraft:stone_shovel", "minecraft:iron_shovel",
    "minecraft:golden_shovel", "minecraft:diamond_shovel", "minecraft:netherite_shovel",
    "minecraft:wooden_hoe", "minecraft:stone_hoe", "minecraft:iron_hoe",
    "minecraft:golden_hoe", "minecraft:diamond_hoe", "minecraft:netherite_hoe",
]


def level_lookup_req(values: list[float]) -> dict[str, Any]:
    return {
        "type": "minecraft:random_chance",
        "chance": {
            "type": "minecraft:enchantment_level",
            "amount": {
                "type": "minecraft:lookup",
                "values": values,
                "fallback": 0.0,
            },
        },
    }


def make_enchant(
    name: str,
    color: str,
    supported_items: str | list[str],
    slots: list[str],
    max_level: int,
    weight: int,
    min_base: int,
    min_per: int,
    max_base: int,
    max_per: int,
    anvil_cost: int,
    effects: dict[str, Any],
    exclusive_set: str | None = None,
) -> dict[str, Any]:
    obj: dict[str, Any] = {
        "description": {"text": name, "color": color},
        "supported_items": supported_items,
        "weight": weight,
        "max_level": max_level,
        "min_cost": {"base": min_base, "per_level_above_first": min_per},
        "max_cost": {"base": max_base, "per_level_above_first": max_per},
        "anvil_cost": anvil_cost,
        "slots": slots,
        "effects": effects,
    }
    if exclusive_set:
        obj["exclusive_set"] = exclusive_set
    return obj


def build_enchantments() -> tuple[int, int, int]:
    enchants: dict[str, dict[str, Any]] = {}

    # -------------------------------------------------------------------------
    # WEAPONS (6)
    # -------------------------------------------------------------------------
    enchants["vampiric_edge"] = make_enchant(
        "Hút Huyết", "#F43F5E", "#minecraft:enchantable/sharp_weapon", ["mainhand"],
        max_level=2, weight=3, min_base=14, min_per=12, max_base=45, max_per=12, anvil_cost=4,
        effects={
            "minecraft:post_attack": [
                {
                    "enchanted": "attacker",
                    "affected": "attacker",
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/vampiric_edge_1"},
                    "requirements": {"type": "minecraft:all_of", "terms": [MELEE_REQ, level_lookup_req([1.0, 0.0])]},
                },
                {
                    "enchanted": "attacker",
                    "affected": "attacker",
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/vampiric_edge_2"},
                    "requirements": {"type": "minecraft:all_of", "terms": [MELEE_REQ, level_lookup_req([0.0, 1.0])]},
                },
            ]
        },
    )

    enchants["executioner"] = make_enchant(
        "Đao Phủ", "#DC2626", "#minecraft:enchantable/sharp_weapon", ["mainhand"],
        max_level=2, weight=3, min_base=15, min_per=12, max_base=48, max_per=12, anvil_cost=4,
        effects={
            "minecraft:post_attack": [
                {
                    "enchanted": "attacker",
                    "affected": "victim",
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/executioner_1"},
                    "requirements": {"type": "minecraft:all_of", "terms": [MELEE_REQ, level_lookup_req([1.0, 0.0])]},
                },
                {
                    "enchanted": "attacker",
                    "affected": "victim",
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/executioner_2"},
                    "requirements": {"type": "minecraft:all_of", "terms": [MELEE_REQ, level_lookup_req([0.0, 1.0])]},
                },
            ]
        },
    )

    enchants["frostbite"] = make_enchant(
        "Băng Cắn", "#38BDF8", "#minecraft:enchantable/sharp_weapon", ["mainhand"],
        max_level=2, weight=5, min_base=10, min_per=10, max_base=38, max_per=10, anvil_cost=3,
        effects={
            "minecraft:post_attack": [
                {
                    "enchanted": "attacker",
                    "affected": "victim",
                    "effect": {
                        "type": "minecraft:all_of",
                        "effects": [
                            {
                                "type": "minecraft:apply_mob_effect",
                                "to_apply": "minecraft:slowness",
                                "min_duration": {"type": "minecraft:linear", "base": 2.5, "per_level_above_first": 1.5},
                                "max_duration": {"type": "minecraft:linear", "base": 3.5, "per_level_above_first": 1.5},
                                "min_amplifier": 0,
                                "max_amplifier": {"type": "minecraft:linear", "base": 0, "per_level_above_first": 1},
                            },
                            {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/frostbite"},
                        ],
                    },
                    "requirements": MELEE_REQ,
                }
            ]
        },
    )

    enchants["venom_strike"] = make_enchant(
        "Độc Kích", "#4ADE80", "#minecraft:enchantable/sharp_weapon", ["mainhand"],
        max_level=2, weight=5, min_base=10, min_per=10, max_base=38, max_per=10, anvil_cost=3,
        effects={
            "minecraft:post_attack": [
                {
                    "enchanted": "attacker",
                    "affected": "victim",
                    "effect": {
                        "type": "minecraft:all_of",
                        "effects": [
                            {
                                "type": "minecraft:apply_mob_effect",
                                "to_apply": "minecraft:poison",
                                "min_duration": {"type": "minecraft:linear", "base": 3.0, "per_level_above_first": 2.0},
                                "max_duration": {"type": "minecraft:linear", "base": 4.0, "per_level_above_first": 2.0},
                                "min_amplifier": 0,
                                "max_amplifier": 0,
                            },
                            {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/venom_strike"},
                        ],
                    },
                    "requirements": MELEE_REQ,
                }
            ]
        },
    )

    enchants["momentum"] = make_enchant(
        "Đà Chiến Đấu", "#F59E0B", "#minecraft:enchantable/sharp_weapon", ["mainhand"],
        max_level=2, weight=4, min_base=12, min_per=11, max_base=42, max_per=11, anvil_cost=3,
        effects={
            "minecraft:post_attack": [
                {
                    "enchanted": "attacker",
                    "affected": "attacker",
                    "effect": {
                        "type": "minecraft:all_of",
                        "effects": [
                            {
                                "type": "minecraft:apply_mob_effect",
                                "to_apply": "minecraft:speed",
                                "min_duration": {"type": "minecraft:linear", "base": 2.5, "per_level_above_first": 1.5},
                                "max_duration": {"type": "minecraft:linear", "base": 3.0, "per_level_above_first": 1.5},
                                "min_amplifier": 0,
                                "max_amplifier": {"type": "minecraft:linear", "base": 0, "per_level_above_first": 1},
                            },
                            {
                                "type": "minecraft:apply_mob_effect",
                                "to_apply": "minecraft:haste",
                                "min_duration": {"type": "minecraft:linear", "base": 2.5, "per_level_above_first": 1.5},
                                "max_duration": {"type": "minecraft:linear", "base": 3.0, "per_level_above_first": 1.5},
                                "min_amplifier": 0,
                                "max_amplifier": 0,
                            },
                        ],
                    },
                    "requirements": MELEE_REQ,
                }
            ]
        },
    )

    enchants["soul_reap"] = make_enchant(
        "Gặt Hồn", "#A855F7", "#minecraft:enchantable/sharp_weapon", ["mainhand"],
        max_level=3, weight=2, min_base=20, min_per=10, max_base=55, max_per=10, anvil_cost=5,
        effects={
            "minecraft:mob_experience": [
                {
                    "effect": {
                        "type": "minecraft:multiply",
                        "factor": {"type": "minecraft:linear", "base": 1.25, "per_level_above_first": 0.25},
                    }
                }
            ],
            "minecraft:post_attack": [
                {
                    "enchanted": "attacker",
                    "affected": "victim",
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/soul_reap_hit"},
                    "requirements": MELEE_REQ,
                }
            ],
        },
    )

    # -------------------------------------------------------------------------
    # BOWS & CROSSBOWS (5)
    # -------------------------------------------------------------------------
    enchants["storm_arrow"] = make_enchant(
        "Mũi Tên Sấm Sét", "#FACC15", RANGED_ITEMS, ["mainhand", "offhand"],
        max_level=1, weight=2, min_base=24, min_per=0, max_base=55, max_per=0, anvil_cost=6,
        effects={
            "minecraft:post_attack": [
                {
                    "enchanted": "attacker",
                    "affected": "victim",
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/storm_arrow"},
                    "requirements": {
                        "type": "minecraft:all_of",
                        "terms": [
                            PROJ_REQ,
                            {"type": "minecraft:random_chance", "chance": 0.35},
                        ],
                    },
                }
            ]
        },
    )

    enchants["echo_shot"] = make_enchant(
        "Tiễn Vọng Âm", "#818CF8", RANGED_ITEMS, ["mainhand", "offhand"],
        max_level=2, weight=2, min_base=20, min_per=12, max_base=55, max_per=12, anvil_cost=5,
        effects={
            "minecraft:post_attack": [
                {
                    "enchanted": "attacker",
                    "affected": "victim",
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/echo_shot_1"},
                    "requirements": {"type": "minecraft:all_of", "terms": [PROJ_REQ, level_lookup_req([1.0, 0.0])]},
                },
                {
                    "enchanted": "attacker",
                    "affected": "victim",
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/echo_shot_2"},
                    "requirements": {"type": "minecraft:all_of", "terms": [PROJ_REQ, level_lookup_req([0.0, 1.0])]},
                },
            ]
        },
    )

    enchants["rebound"] = make_enchant(
        "Tên Nảy", "#34D399", RANGED_ITEMS, ["mainhand", "offhand"],
        max_level=1, weight=4, min_base=12, min_per=0, max_base=40, max_per=0, anvil_cost=3,
        effects={
            "minecraft:hit_block": [
                {
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/rebound"},
                }
            ]
        },
    )

    enchants["eternal_frost"] = make_enchant(
        "Băng Vĩnh Cửu", "#67E8F9", RANGED_ITEMS, ["mainhand", "offhand"],
        max_level=2, weight=3, min_base=14, min_per=12, max_base=48, max_per=12, anvil_cost=4,
        effects={
            "minecraft:post_attack": [
                {
                    "enchanted": "attacker",
                    "affected": "victim",
                    "effect": {
                        "type": "minecraft:all_of",
                        "effects": [
                            {
                                "type": "minecraft:apply_mob_effect",
                                "to_apply": "minecraft:slowness",
                                "min_duration": {"type": "minecraft:linear", "base": 4.0, "per_level_above_first": 2.0},
                                "max_duration": {"type": "minecraft:linear", "base": 5.0, "per_level_above_first": 2.0},
                                "min_amplifier": {"type": "minecraft:linear", "base": 0, "per_level_above_first": 1},
                                "max_amplifier": 1,
                            },
                            {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/eternal_frost"},
                        ],
                    },
                    "requirements": PROJ_REQ,
                }
            ]
        },
    )

    enchants["accuracy_shot"] = make_enchant(
        "Xạ Thủ Chuẩn Xác", "#FB923C", RANGED_ITEMS, ["mainhand", "offhand"],
        max_level=2, weight=4, min_base=12, min_per=11, max_base=44, max_per=11, anvil_cost=3,
        effects={
            "minecraft:projectile_spread": [
                {
                    "effect": {
                        "type": "minecraft:add",
                        "value": {"type": "minecraft:linear", "base": -0.5, "per_level_above_first": -0.5},
                    }
                }
            ],
            "minecraft:damage": [
                {
                    "effect": {
                        "type": "minecraft:add",
                        "value": {"type": "minecraft:linear", "base": 1.0, "per_level_above_first": 1.0},
                    },
                    "requirements": PROJ_REQ,
                }
            ],
            "minecraft:projectile_spawned": [
                {
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/accuracy_shot"},
                }
            ],
        },
    )

    # -------------------------------------------------------------------------
    # ARMOR (7)
    # -------------------------------------------------------------------------
    enchants["vitality"] = make_enchant(
        "Sinh Lực", "#EF4444", "#minecraft:enchantable/chest_armor", ["chest"],
        max_level=2, weight=3, min_base=16, min_per=14, max_base=50, max_per=14, anvil_cost=4,
        effects={
            "minecraft:attributes": [
                {
                    "id": "trip_monogatari:enchantment.vitality",
                    "attribute": "minecraft:max_health",
                    "amount": {"type": "minecraft:linear", "base": 2.0, "per_level_above_first": 2.0},
                    "operation": "add_value",
                }
            ]
        },
    )

    enchants["venom_protection"] = make_enchant(
        "Kháng Độc", "#22C55E", "#minecraft:enchantable/armor", ["armor"],
        max_level=2, weight=5, min_base=10, min_per=10, max_base=36, max_per=10, anvil_cost=2,
        effects={
            "minecraft:damage_protection": [
                {
                    "effect": {
                        "type": "minecraft:add",
                        "value": {"type": "minecraft:linear", "base": 5.0, "per_level_above_first": 5.0},
                    },
                    "requirements": {
                        "type": "minecraft:all_of",
                        "terms": [
                            {
                                "type": "minecraft:damage_source_properties",
                                "predicate": {
                                    "tags": [
                                        {"id": "#minecraft:witch_resistant_to", "expected": True},
                                        {"id": "#minecraft:bypasses_invulnerability", "expected": False},
                                    ]
                                },
                            },
                            {
                                "type": "minecraft:entity_properties",
                                "entity": "this",
                                "predicate": {"effects": {"minecraft:poison": {}}},
                            },
                        ],
                    },
                }
            ],
            "minecraft:tick": [
                {
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/venom_protection_2"},
                    "requirements": {
                        "type": "minecraft:all_of",
                        "terms": [
                            level_lookup_req([0.0, 1.0]),
                            {
                                "type": "minecraft:entity_properties",
                                "entity": "this",
                                "predicate": {
                                    "effects": {"minecraft:poison": {}},
                                    "periodic_tick": 40,
                                },
                            },
                        ],
                    },
                }
            ],
        },
    )

    enchants["lava_walker"] = make_enchant(
        "Bước Qua Dung Nham", "#F97316", "#minecraft:enchantable/foot_armor", ["feet"],
        max_level=2, weight=2, min_base=18, min_per=12, max_base=52, max_per=12, anvil_cost=5,
        exclusive_set="minecraft:frost_walker",
        effects={
            "minecraft:damage_immunity": [
                {
                    "effect": {},
                    "requirements": {
                        "type": "minecraft:damage_source_properties",
                        "predicate": {
                            "tags": [
                                {"id": "#minecraft:burn_from_stepping", "expected": True},
                                {"id": "#minecraft:bypasses_invulnerability", "expected": False},
                            ]
                        },
                    },
                }
            ],
            "minecraft:tick": [
                {
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/lava_walker_1"},
                    "requirements": {
                        "type": "minecraft:all_of",
                        "terms": [
                            level_lookup_req([1.0, 0.0]),
                            {
                                "type": "minecraft:entity_properties",
                                "entity": "this",
                                "predicate": {"periodic_tick": 20},
                            },
                        ],
                    },
                },
                {
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/lava_walker_2"},
                    "requirements": {
                        "type": "minecraft:all_of",
                        "terms": [
                            level_lookup_req([0.0, 1.0]),
                            {
                                "type": "minecraft:entity_properties",
                                "entity": "this",
                                "predicate": {"periodic_tick": 20},
                            },
                        ],
                    },
                },
            ],
        },
    )

    enchants["step_assist"] = make_enchant(
        "Bước Cao", "#60A5FA", "#minecraft:enchantable/foot_armor", ["feet"],
        max_level=1, weight=4, min_base=14, min_per=0, max_base=44, max_per=0, anvil_cost=3,
        effects={
            "minecraft:attributes": [
                {
                    "id": "trip_monogatari:enchantment.step_assist",
                    "attribute": "minecraft:step_height",
                    "amount": 0.5,
                    "operation": "add_value",
                }
            ]
        },
    )

    enchants["agility"] = make_enchant(
        "Linh Hoạt", "#38BDF8", "#minecraft:enchantable/foot_armor", ["feet"],
        max_level=2, weight=5, min_base=10, min_per=12, max_base=40, max_per=12, anvil_cost=3,
        effects={
            "minecraft:attributes": [
                {
                    "id": "trip_monogatari:enchantment.agility",
                    "attribute": "minecraft:movement_speed",
                    "amount": {"type": "minecraft:linear", "base": 0.06, "per_level_above_first": 0.06},
                    "operation": "add_multiplied_base",
                }
            ]
        },
    )

    enchants["builder_arm"] = make_enchant(
        "Tay Thợ Xây", "#FBBF24", "#minecraft:enchantable/chest_armor", ["chest"],
        max_level=2, weight=4, min_base=12, min_per=12, max_base=44, max_per=12, anvil_cost=3,
        effects={
            "minecraft:attributes": [
                {
                    "id": "trip_monogatari:enchantment.builder_arm",
                    "attribute": "minecraft:block_interaction_range",
                    "amount": {"type": "minecraft:linear", "base": 1.0, "per_level_above_first": 1.0},
                    "operation": "add_value",
                }
            ]
        },
    )

    enchants["steadfast"] = make_enchant(
        "Kiên Định", "#94A3B8", "#minecraft:enchantable/leg_armor", ["legs"],
        max_level=2, weight=5, min_base=10, min_per=12, max_base=40, max_per=12, anvil_cost=3,
        effects={
            "minecraft:attributes": [
                {
                    "id": "trip_monogatari:enchantment.steadfast",
                    "attribute": "minecraft:knockback_resistance",
                    "amount": {"type": "minecraft:linear", "base": 0.1, "per_level_above_first": 0.1},
                    "operation": "add_value",
                }
            ]
        },
    )

    # -------------------------------------------------------------------------
    # TOOLS (5) — ZERO VANILLA BLOCK LOOT TABLE OVERRIDES!
    # -------------------------------------------------------------------------
    enchants["auto_smelt"] = make_enchant(
        "Tự Nung Chảy", "#FB923C", "#minecraft:enchantable/mining_loot", ["mainhand"],
        max_level=1, weight=3, min_base=18, min_per=0, max_base=50, max_per=0, anvil_cost=5,
        exclusive_set="minecraft:silk_touch",
        effects={
            "minecraft:tick": [
                {
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/auto_smelt"},
                    "requirements": {
                        "type": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {"periodic_tick": 5},
                    },
                }
            ]
        },
    )

    enchants["magnet"] = make_enchant(
        "Nam Châm Thu Hút", "#38BDF8", "#minecraft:enchantable/mining", ["mainhand"],
        max_level=1, weight=4, min_base=14, min_per=0, max_base=44, max_per=0, anvil_cost=4,
        effects={
            "minecraft:tick": [
                {
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/magnet"},
                    "requirements": {
                        "type": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {
                            "flags": {"is_sneaking": False},
                            "periodic_tick": 4,
                        },
                    },
                }
            ]
        },
    )

    enchants["experience_boost"] = make_enchant(
        "Tăng Kinh Nghiệm", "#A3E635", XP_TOOL_WEAPON_ITEMS, ["mainhand"],
        max_level=2, weight=4, min_base=12, min_per=12, max_base=44, max_per=12, anvil_cost=4,
        effects={
            "minecraft:block_experience": [
                {
                    "effect": {
                        "type": "minecraft:multiply",
                        "factor": {"type": "minecraft:linear", "base": 1.4, "per_level_above_first": 0.4},
                    }
                }
            ],
            "minecraft:mob_experience": [
                {
                    "effect": {
                        "type": "minecraft:multiply",
                        "factor": {"type": "minecraft:linear", "base": 1.35, "per_level_above_first": 0.35},
                    }
                }
            ],
        },
    )

    enchants["haste_miner"] = make_enchant(
        "Đào Thần Tốc", "#FDE047", "#minecraft:enchantable/mining", ["mainhand"],
        max_level=2, weight=4, min_base=14, min_per=12, max_base=46, max_per=12, anvil_cost=4,
        effects={},  # Driven zero-tick by advancement/event/ench_haste_miner_{1,2}.json (item_durability_changed)
    )

    enchants["replenish"] = make_enchant(
        "Tái Gieo Hạt", "#86EFAC", HOE_ITEMS, ["mainhand"],
        max_level=1, weight=4, min_base=14, min_per=0, max_base=44, max_per=0, anvil_cost=3,
        effects={
            "minecraft:tick": [
                {
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/replenish_tick"},
                    "requirements": {
                        "type": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {"periodic_tick": 5},
                    },
                }
            ]
        },
    )

    # -------------------------------------------------------------------------
    # ELYTRA (3)
    # -------------------------------------------------------------------------
    enchants["armored_elytra"] = make_enchant(
        "Cánh Giáp Thép", "#CBD5E1", ["minecraft:elytra"], ["chest"],
        max_level=2, weight=2, min_base=22, min_per=14, max_base=58, max_per=14, anvil_cost=6,
        effects={
            "minecraft:attributes": [
                {
                    "id": "trip_monogatari:enchantment.armored_elytra",
                    "attribute": "minecraft:armor",
                    "amount": {"type": "minecraft:linear", "base": 4.0, "per_level_above_first": 2.0},
                    "operation": "add_value",
                }
            ]
        },
    )

    enchants["kinetic_protection"] = make_enchant(
        "Chống Va Đập", "#38BDF8", ["minecraft:elytra"], ["chest"],
        max_level=2, weight=3, min_base=14, min_per=12, max_base=46, max_per=12, anvil_cost=4,
        effects={
            "minecraft:damage_protection": [
                {
                    "effect": {
                        "type": "minecraft:add",
                        "value": {"type": "minecraft:linear", "base": 6.0, "per_level_above_first": 6.0},
                    },
                    "requirements": {
                        "type": "minecraft:all_of",
                        "terms": [
                            {
                                "type": "minecraft:entity_properties",
                                "entity": "this",
                                "predicate": {"flags": {"is_fall_flying": True}},
                            },
                            {
                                "type": "minecraft:damage_source_properties",
                                "predicate": {
                                    "tags": [
                                        {"id": "#minecraft:bypasses_armor", "expected": True},
                                        {"id": "#minecraft:bypasses_invulnerability", "expected": False},
                                        {"id": "#minecraft:is_fire", "expected": False},
                                        {"id": "#minecraft:is_drowning", "expected": False},
                                        {"id": "#minecraft:witch_resistant_to", "expected": False},
                                    ]
                                },
                            },
                        ],
                    },
                }
            ]
        },
    )

    enchants["propulsion"] = make_enchant(
        "Động Cơ Cất Cánh", "#F472B6", ["minecraft:elytra"], ["chest"],
        max_level=1, weight=2, min_base=22, min_per=0, max_base=56, max_per=0, anvil_cost=6,
        effects={
            "minecraft:tick": [
                {
                    "effect": {"type": "minecraft:run_function", "function": "trip_monogatari:enchants/propulsion"},
                    "requirements": {
                        "type": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {
                            "flags": {"is_on_ground": True, "is_in_water": False},
                            "minecraft:type_specific/player": {
                                "input": {"jump": True, "sneak": True}
                            },
                        },
                    },
                }
            ]
        },
    )

    assert len(enchants) == 26, f"Expected 26 enchantments, got {len(enchants)}"

    for eid, edata in enchants.items():
        write_json(ENCH_DIR / f"{eid}.json", edata)

    # -------------------------------------------------------------------------
    # DISCOVERY TAGS (data/minecraft/tags/enchantment/*.json, "replace": false)
    # -------------------------------------------------------------------------
    treasure_ids = [
        "trip_monogatari:soul_reap",
        "trip_monogatari:storm_arrow",
        "trip_monogatari:echo_shot",
        "trip_monogatari:lava_walker",
        "trip_monogatari:armored_elytra",
        "trip_monogatari:kinetic_protection",
        "trip_monogatari:propulsion",
    ]
    all_ids = [f"trip_monogatari:{eid}" for eid in enchants.keys()]
    table_ids = [fid for fid in all_ids if fid not in treasure_ids]
    tradeable_ids = table_ids + [
        "trip_monogatari:lava_walker",
        "trip_monogatari:kinetic_protection",
    ]

    write_json(MC_TAGS_ENCH / "in_enchanting_table.json", {"replace": False, "values": table_ids})
    write_json(MC_TAGS_ENCH / "tradeable.json", {"replace": False, "values": tradeable_ids})
    write_json(MC_TAGS_ENCH / "on_random_loot.json", {"replace": False, "values": all_ids})
    write_json(MC_TAGS_ENCH / "treasure.json", {"replace": False, "values": treasure_ids})

    # -------------------------------------------------------------------------
    # ENCHANTMENT RUNTIME FUNCTIONS (function/enchants/**)
    # -------------------------------------------------------------------------
    fn_count = 0

    def emit_fn(rel: str, lines: list[str]) -> None:
        nonlocal fn_count
        write_text(FN_ENCH / f"{rel}.mcfunction", "\n".join(lines))
        fn_count += 1

    emit_fn("init", [
        "# Trip Monogatari 26 Custom Enchantments — Scoreboards & Config",
        "scoreboard objectives add tm.ench_vamp_cd dummy",
        "scoreboard objectives add tm.ench_exec_cd dummy",
        "scoreboard objectives add tm.ench_soul_cd dummy",
        "scoreboard objectives add tm.ench_storm_cd dummy",
        "scoreboard objectives add tm.ench_echo_cd dummy",
        "scoreboard objectives add tm.ench_lava_cd dummy",
        "scoreboard objectives add tm.ench_prop_cd dummy",
        "scoreboard objectives add tm.ench_tmp dummy",
        "scoreboard objectives add tm.ench_crop_w minecraft.mined:minecraft.wheat",
        "scoreboard objectives add tm.ench_crop_c minecraft.mined:minecraft.carrots",
        "scoreboard objectives add tm.ench_crop_p minecraft.mined:minecraft.potatoes",
        "scoreboard objectives add tm.ench_crop_b minecraft.mined:minecraft.beetroots",
        "scoreboard objectives add tm.ench_crop_n minecraft.mined:minecraft.nether_wart",
        "execute unless score #custom_enchants tm.cfg matches 0..1 run scoreboard players set #custom_enchants tm.cfg 1",
    ])

    emit_fn("tick_1s", [
        "# Decrement custom enchantment cooldowns once per second",
        "execute as @a[scores={tm.ench_vamp_cd=1..}] run scoreboard players remove @s tm.ench_vamp_cd 1",
        "execute as @a[scores={tm.ench_exec_cd=1..}] run scoreboard players remove @s tm.ench_exec_cd 1",
        "execute as @a[scores={tm.ench_soul_cd=1..}] run scoreboard players remove @s tm.ench_soul_cd 1",
        "execute as @a[scores={tm.ench_storm_cd=1..}] run scoreboard players remove @s tm.ench_storm_cd 1",
        "execute as @a[scores={tm.ench_echo_cd=1..}] run scoreboard players remove @s tm.ench_echo_cd 1",
        "execute as @a[scores={tm.ench_lava_cd=1..}] run scoreboard players remove @s tm.ench_lava_cd 1",
        "execute as @a[scores={tm.ench_prop_cd=1..}] run scoreboard players remove @s tm.ench_prop_cd 1",
        "# Clear stale crop-mined counters when not holding a hoe",
        "execute as @a[scores={tm.ench_crop_w=1..}] unless items entity @s weapon.mainhand #minecraft:hoes run scoreboard players set @s tm.ench_crop_w 0",
        "execute as @a[scores={tm.ench_crop_c=1..}] unless items entity @s weapon.mainhand #minecraft:hoes run scoreboard players set @s tm.ench_crop_c 0",
        "execute as @a[scores={tm.ench_crop_p=1..}] unless items entity @s weapon.mainhand #minecraft:hoes run scoreboard players set @s tm.ench_crop_p 0",
        "execute as @a[scores={tm.ench_crop_b=1..}] unless items entity @s weapon.mainhand #minecraft:hoes run scoreboard players set @s tm.ench_crop_b 0",
        "execute as @a[scores={tm.ench_crop_n=1..}] unless items entity @s weapon.mainhand #minecraft:hoes run scoreboard players set @s tm.ench_crop_n 0",
    ])

    # Weapons functions
    emit_fn("vampiric_edge_1", [
        "execute if score @s tm.ench_vamp_cd matches 1.. run return 0",
        "scoreboard players set @s tm.ench_vamp_cd 2",
        "effect give @s minecraft:regeneration 2 1 true",
        "particle minecraft:heart ~ ~1.3 ~ 0.35 0.25 0.35 0 2 force @a[distance=..32]",
    ])
    emit_fn("vampiric_edge_2", [
        "execute if score @s tm.ench_vamp_cd matches 1.. run return 0",
        "scoreboard players set @s tm.ench_vamp_cd 2",
        "effect give @s minecraft:regeneration 3 1 true",
        "particle minecraft:heart ~ ~1.3 ~ 0.35 0.25 0.35 0 3 force @a[distance=..32]",
    ])

    for lvl, dmg in ((1, 3), (2, 5)):
        emit_fn(f"executioner_{lvl}", [
            "execute if entity @s[type=#trip_monogatari:invalid_targets] run return 0",
            "execute store result score #hp tm.ench_tmp run data get entity @s Health 100",
            "execute store result score #mhp tm.ench_tmp run attribute @s minecraft:max_health get 100",
            "scoreboard players set #30 tm.ench_tmp 30",
            "scoreboard players set #100 tm.ench_tmp 100",
            "scoreboard players operation #mhp tm.ench_tmp *= #30 tm.ench_tmp",
            "scoreboard players operation #mhp tm.ench_tmp /= #100 tm.ench_tmp",
            "execute unless score #hp tm.ench_tmp <= #mhp tm.ench_tmp run return 0",
            f"damage @s {dmg} minecraft:magic",
            "particle minecraft:dust{color:[0.86,0.15,0.15],scale:1.4} ~ ~1.0 ~ 0.4 0.5 0.4 0 10 force @a[distance=..32]",
            "playsound minecraft:entity.player.attack.crit player @a[distance=..24] ~ ~ ~ 0.9 0.75",
        ])

    emit_fn("frostbite", [
        "execute if entity @s[type=#trip_monogatari:invalid_targets] run return 0",
        "data modify entity @s TicksFrozen set value 100",
        "particle minecraft:snowflake ~ ~1.0 ~ 0.35 0.4 0.35 0.03 8 force @a[distance=..32]",
    ])

    emit_fn("venom_strike", [
        "execute if entity @s[type=#trip_monogatari:invalid_targets] run return 0",
        "particle minecraft:dust{color:[0.29,0.87,0.50],scale:1.2} ~ ~1.0 ~ 0.35 0.4 0.35 0 8 force @a[distance=..32]",
    ])

    emit_fn("soul_reap_hit", [
        "particle minecraft:soul_fire_flame ~ ~1.0 ~ 0.35 0.4 0.35 0.02 6 force @a[distance=..32]",
    ])

    emit_fn("soul_reap_kill", [
        "advancement revoke @s only trip_monogatari:event/ench_soul_reap_kill",
        "execute if score @s tm.ench_soul_cd matches 1.. run return 0",
        "scoreboard players set @s tm.ench_soul_cd 6",
        "effect give @s minecraft:absorption 5 0 true",
        "particle minecraft:soul ~ ~1.1 ~ 0.4 0.4 0.4 0.04 10 force @a[distance=..32]",
        "playsound minecraft:particle.soul_escape player @s ~ ~ ~ 0.9 1.15",
    ])

    # Bows & Crossbows functions
    emit_fn("storm_arrow", [
        "execute if entity @s[type=#trip_monogatari:invalid_targets] run return 0",
        "execute if score @p[distance=..64] tm.ench_storm_cd matches 1.. run return 0",
        "scoreboard players set @p[distance=..64] tm.ench_storm_cd 4",
        "summon minecraft:lightning_bolt ~ ~ ~",
        "particle minecraft:electric_spark ~ ~1.0 ~ 0.5 0.6 0.5 0.1 12 force @a[distance=..48]",
    ])

    for lvl, dmg in ((1, 3), (2, 5)):
        emit_fn(f"echo_shot_{lvl}", [
            "execute if entity @s[type=#trip_monogatari:invalid_targets] run return 0",
            "execute if score @p[distance=..64] tm.ench_echo_cd matches 1.. run return 0",
            "scoreboard players set @p[distance=..64] tm.ench_echo_cd 3",
            "particle minecraft:sonic_boom ~ ~1.0 ~ 0 0 0 0 1 force @a[distance=..48]",
            "particle minecraft:sculk_soul ~ ~1.0 ~ 0.8 0.5 0.8 0.04 10 force @a[distance=..48]",
            "playsound minecraft:block.sculk_shrieker.shriek player @a[distance=..32] ~ ~ ~ 0.5 1.5",
            f"execute as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,distance=..3.5] run damage @s {dmg} minecraft:magic",
        ])

    emit_fn("rebound", [
        "# Bounce arrow once when hitting a solid block",
        "execute unless entity @s[type=#minecraft:arrows,tag=!tm.rebounded] run return 0",
        "tag @s add tm.rebounded",
        "data modify entity @s inGround set value 0b",
        "execute store result score #vx tm.ench_tmp run data get entity @s Motion[0] 100",
        "execute store result score #vz tm.ench_tmp run data get entity @s Motion[2] 100",
        "execute store result entity @s Motion[0] double -0.006 run scoreboard players get #vx tm.ench_tmp",
        "data modify entity @s Motion[1] set value 0.45d",
        "execute store result entity @s Motion[2] double -0.006 run scoreboard players get #vz tm.ench_tmp",
        "particle minecraft:crit ~ ~ ~ 0.15 0.15 0.15 0.1 6 force @a[distance=..32]",
        "playsound minecraft:entity.slime.jump_small block @a[distance=..24] ~ ~ ~ 0.7 1.4",
    ])

    emit_fn("eternal_frost", [
        "execute if entity @s[type=#trip_monogatari:invalid_targets] run return 0",
        "data modify entity @s TicksFrozen set value 160",
        "particle minecraft:snowflake ~ ~1.0 ~ 0.45 0.5 0.45 0.04 12 force @a[distance=..32]",
        "playsound minecraft:block.glass.break player @a[distance=..24] ~ ~ ~ 0.4 1.8",
    ])

    emit_fn("accuracy_shot", [
        "particle minecraft:crit ~ ~ ~ 0.1 0.1 0.1 0.05 4 force @a[distance=..32]",
        "playsound minecraft:entity.arrow.shoot player @a[distance=..24] ~ ~ ~ 0.5 1.45",
    ])

    # Armor functions
    emit_fn("venom_protection_2", [
        "# Lv II cleanses lingering poison periodically",
        "effect clear @s minecraft:poison",
        "particle minecraft:dust{color:[0.13,0.77,0.37],scale:1.1} ~ ~1.0 ~ 0.3 0.4 0.3 0 6 force @a[distance=..24]",
    ])

    for lvl, dur in ((1, 3), (2, 6)):
        emit_fn(f"lava_walker_{lvl}", [
            "execute if score @s tm.ench_lava_cd matches 1.. run return 0",
            "scoreboard players set #near_lava tm.ench_tmp 0",
            "execute if block ~ ~-1 ~ minecraft:lava run scoreboard players set #near_lava tm.ench_tmp 1",
            "execute if block ~ ~ ~ minecraft:lava run scoreboard players set #near_lava tm.ench_tmp 1",
            "execute if block ~1 ~-1 ~ minecraft:lava run scoreboard players set #near_lava tm.ench_tmp 1",
            "execute if block ~-1 ~-1 ~ minecraft:lava run scoreboard players set #near_lava tm.ench_tmp 1",
            "execute if block ~ ~-1 ~1 minecraft:lava run scoreboard players set #near_lava tm.ench_tmp 1",
            "execute if block ~ ~-1 ~-1 minecraft:lava run scoreboard players set #near_lava tm.ench_tmp 1",
            "execute unless score #near_lava tm.ench_tmp matches 1 run return 0",
            "scoreboard players set @s tm.ench_lava_cd 8",
            f"effect give @s minecraft:fire_resistance {dur} 0 true",
            "particle minecraft:flame ~ ~0.2 ~ 0.35 0.1 0.35 0.02 8 force @a[distance=..24]",
            "playsound minecraft:block.lava.extinguish player @s ~ ~ ~ 0.45 1.4",
        ])

    # Tools functions (ZERO vanilla block loot table overrides!)
    emit_fn("auto_smelt", [
        "# Zero-conflict item transform for raw iron/gold/copper drops within 6b",
        "execute as @e[type=minecraft:item,distance=..6,tag=!tm.no_smelt] if items entity @s contents minecraft:raw_iron at @s run function trip_monogatari:enchants/smelt_iron",
        "execute as @e[type=minecraft:item,distance=..6,tag=!tm.no_smelt] if items entity @s contents minecraft:raw_gold at @s run function trip_monogatari:enchants/smelt_gold",
        "execute as @e[type=minecraft:item,distance=..6,tag=!tm.no_smelt] if items entity @s contents minecraft:raw_copper at @s run function trip_monogatari:enchants/smelt_copper",
    ])
    for ore, ingot in (("iron", "minecraft:iron_ingot"), ("gold", "minecraft:gold_ingot"), ("copper", "minecraft:copper_ingot")):
        emit_fn(f"smelt_{ore}", [
            f"data modify entity @s Item.id set value \"{ingot}\"",
            "particle minecraft:flame ~ ~0.2 ~ 0.15 0.15 0.15 0.01 4 force @a[distance=..24]",
            "playsound minecraft:block.fire.extinguish block @a[distance=..16] ~ ~ ~ 0.35 1.8",
            "summon minecraft:experience_orb ~ ~0.2 ~ {Value:1}",
        ])

    emit_fn("magnet", [
        "# Pulls nearby dropped items & XP orbs within 7 blocks (paused while sneaking)",
        "execute if entity @s[gamemode=spectator] run return 0",
        "tp @e[type=minecraft:item,distance=0.8..7,tag=!tm.no_magnet,tag=!tm.altar_item] ~ ~0.3 ~",
        "tp @e[type=minecraft:experience_orb,distance=0.8..7] ~ ~0.3 ~",
    ])

    emit_fn("haste_miner_1", [
        "advancement revoke @s only trip_monogatari:event/ench_haste_miner_1",
        "effect give @s minecraft:haste 4 0 true",
    ])
    emit_fn("haste_miner_2", [
        "advancement revoke @s only trip_monogatari:event/ench_haste_miner_2",
        "effect give @s minecraft:haste 7 0 true",
    ])

    # Replenish (both break-crop auto-replant AND right-click harvest-replant)
    emit_fn("replenish_tick", [
        "# Auto-replant mature crops broken with a Replenish hoe (zero loot table overrides)",
        "execute if score @s tm.ench_crop_w matches 1.. run function trip_monogatari:enchants/replant_wheat",
        "execute if score @s tm.ench_crop_c matches 1.. run function trip_monogatari:enchants/replant_carrots",
        "execute if score @s tm.ench_crop_p matches 1.. run function trip_monogatari:enchants/replant_potatoes",
        "execute if score @s tm.ench_crop_b matches 1.. run function trip_monogatari:enchants/replant_beetroots",
        "execute if score @s tm.ench_crop_n matches 1.. run function trip_monogatari:enchants/replant_nether_wart",
    ])

    crop_specs = [
        ("wheat", "tm.ench_crop_w", "minecraft:wheat_seeds", "minecraft:farmland", "minecraft:wheat[age=0]"),
        ("carrots", "tm.ench_crop_c", "minecraft:carrot", "minecraft:farmland", "minecraft:carrots[age=0]"),
        ("potatoes", "tm.ench_crop_p", "minecraft:potato", "minecraft:farmland", "minecraft:potatoes[age=0]"),
        ("beetroots", "tm.ench_crop_b", "minecraft:beetroot_seeds", "minecraft:farmland", "minecraft:beetroots[age=0]"),
        ("nether_wart", "tm.ench_crop_n", "minecraft:nether_wart", "minecraft:soul_sand", "minecraft:nether_wart[age=0]"),
    ]
    for cname, obj, seed_item, soil, crop_state in crop_specs:
        emit_fn(f"replant_{cname}", [
            f"scoreboard players set @s {obj} 0",
            f"execute as @n[type=minecraft:item,distance=..6] if items entity @s contents {seed_item} at @s if block ~ ~-1 ~ {soil} if block ~ ~ ~ minecraft:air run function trip_monogatari:enchants/replant_{cname}_do",
        ])
        emit_fn(f"replant_{cname}_do", [
            f"setblock ~ ~ ~ {crop_state}",
            "execute store result score #cnt tm.ench_tmp run data get entity @s Item.count",
            "scoreboard players remove #cnt tm.ench_tmp 1",
            "execute if score #cnt tm.ench_tmp matches ..0 run kill @s",
            "execute if score #cnt tm.ench_tmp matches 1.. store result entity @s Item.count byte 1 run scoreboard players get #cnt tm.ench_tmp",
            "particle minecraft:happy_villager ~ ~0.3 ~ 0.25 0.2 0.25 0 6 force @a[distance=..24]",
            "playsound minecraft:item.crop.plant block @a[distance=..16] ~ ~ ~ 0.8 1.0",
        ])

    emit_fn("replenish_use", [
        "# Right-click harvest & replant mature crop via short raycast",
        "advancement revoke @s only trip_monogatari:event/ench_replenish",
        "scoreboard players set #rstep tm.ench_tmp 0",
        "execute anchored eyes positioned ^ ^ ^0.5 run function trip_monogatari:enchants/replenish_ray",
    ])
    emit_fn("replenish_ray", [
        "scoreboard players add #rstep tm.ench_tmp 1",
        "execute if block ~ ~ ~ minecraft:wheat[age=7] run function trip_monogatari:enchants/harvest_wheat",
        "execute if block ~ ~ ~ minecraft:carrots[age=7] run function trip_monogatari:enchants/harvest_carrots",
        "execute if block ~ ~ ~ minecraft:potatoes[age=7] run function trip_monogatari:enchants/harvest_potatoes",
        "execute if block ~ ~ ~ minecraft:beetroots[age=3] run function trip_monogatari:enchants/harvest_beetroots",
        "execute if block ~ ~ ~ minecraft:nether_wart[age=3] run function trip_monogatari:enchants/harvest_nether_wart",
        "execute if score #rstep tm.ench_tmp matches ..9 if block ~ ~ ~ minecraft:air positioned ^ ^ ^0.5 run function trip_monogatari:enchants/replenish_ray",
    ])
    for cname, loot_id, reset_state in (
        ("wheat", "minecraft:blocks/wheat", "minecraft:wheat[age=0]"),
        ("carrots", "minecraft:blocks/carrots", "minecraft:carrots[age=0]"),
        ("potatoes", "minecraft:blocks/potatoes", "minecraft:potatoes[age=0]"),
        ("beetroots", "minecraft:blocks/beetroots", "minecraft:beetroots[age=0]"),
        ("nether_wart", "minecraft:blocks/nether_wart", "minecraft:nether_wart[age=0]"),
    ):
        emit_fn(f"harvest_{cname}", [
            "scoreboard players set #rstep tm.ench_tmp 99",
            f"loot spawn ~ ~0.2 ~ loot {loot_id}",
            f"setblock ~ ~ ~ {reset_state}",
            "particle minecraft:happy_villager ~ ~0.3 ~ 0.25 0.2 0.25 0 6 force @a[distance=..24]",
            "playsound minecraft:item.crop.plant block @a[distance=..16] ~ ~ ~ 0.8 1.0",
        ])

    # Elytra function
    emit_fn("propulsion", [
        "# Sneak-jump Elytra takeoff boost with 6s CD",
        "execute if score @s tm.ench_prop_cd matches 1.. run return 0",
        "scoreboard players set @s tm.ench_prop_cd 6",
        "summon minecraft:wind_charge ~ ~0.15 ~ {Motion:[0.0,-1.2,0.0]}",
        "effect give @s minecraft:jump_boost 1 4 true",
        "particle minecraft:cloud ~ ~0.2 ~ 0.4 0.1 0.4 0.08 16 force @a[distance=..48]",
        "playsound minecraft:entity.wind_charge.wind_burst player @a[distance=..32] ~ ~ ~ 0.9 1.15",
    ])

    # -------------------------------------------------------------------------
    # ZERO-TICK EVENT ADVANCEMENTS (advancement/event/ench_*.json)
    # -------------------------------------------------------------------------
    adv_count = 0

    def emit_adv(name: str, data: dict[str, Any]) -> None:
        nonlocal adv_count
        write_json(ADV_EVENT / f"{name}.json", data)
        adv_count += 1

    emit_adv("ench_haste_miner_1", {
        "parent": "trip_monogatari:event/root",
        "criteria": {
            "mine": {
                "trigger": "minecraft:item_durability_changed",
                "conditions": {
                    "item": {
                        "predicates": {
                            "minecraft:enchantments": [
                                {"enchantments": "trip_monogatari:haste_miner", "levels": 1}
                            ]
                        }
                    }
                },
            }
        },
        "rewards": {"function": "trip_monogatari:enchants/haste_miner_1"},
    })

    emit_adv("ench_haste_miner_2", {
        "parent": "trip_monogatari:event/root",
        "criteria": {
            "mine": {
                "trigger": "minecraft:item_durability_changed",
                "conditions": {
                    "item": {
                        "predicates": {
                            "minecraft:enchantments": [
                                {"enchantments": "trip_monogatari:haste_miner", "levels": {"min": 2}}
                            ]
                        }
                    }
                },
            }
        },
        "rewards": {"function": "trip_monogatari:enchants/haste_miner_2"},
    })

    emit_adv("ench_soul_reap_kill", {
        "parent": "trip_monogatari:event/root",
        "criteria": {
            "kill": {
                "trigger": "minecraft:player_killed_entity",
                "conditions": {
                    "player": {
                        "type": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {
                            "equipment": {
                                "mainhand": {
                                    "predicates": {
                                        "minecraft:enchantments": [
                                            {"enchantments": "trip_monogatari:soul_reap"}
                                        ]
                                    }
                                }
                            }
                        },
                    }
                },
            }
        },
        "rewards": {"function": "trip_monogatari:enchants/soul_reap_kill"},
    })

    emit_adv("ench_replenish", {
        "parent": "trip_monogatari:event/root",
        "criteria": {
            "use_hoe": {
                "trigger": "minecraft:item_used_on_block",
                "conditions": {
                    "location": {
                        "type": "minecraft:match_tool",
                        "predicate": {
                            "predicates": {
                                "minecraft:enchantments": [
                                    {"enchantments": "trip_monogatari:replenish"}
                                ]
                            }
                        },
                    }
                },
            }
        },
        "rewards": {"function": "trip_monogatari:enchants/replenish_use"},
    })

    return len(enchants), fn_count, adv_count


def verify_outputs() -> None:
    import re

    errs: list[str] = []
    top_enchs = sorted(p.stem for p in ENCH_DIR.glob("*.json"))
    tech_enchs = sorted(p.stem for p in (ENCH_DIR / "_technical").glob("*.json"))
    assert len(top_enchs) == 26, f"Expected 26 enchants, got {len(top_enchs)}"
    assert len(tech_enchs) == 12, f"Expected 12 _technical enchants, got {len(tech_enchs)}"

    def check_json(obj: Any, rel: str) -> None:
        if isinstance(obj, list):
            for x in obj:
                check_json(x, rel)
        elif isinstance(obj, dict):
            if "condition" in obj:
                errs.append(f"{rel}: legacy 'condition' key")
            if "type_specific" in obj:
                errs.append(f"{rel}: legacy 'type_specific' key")
            if obj.get("type") == "minecraft:run_function":
                fn = obj["function"].split(":", 1)[1]
                if not (TM / "function" / f"{fn}.mcfunction").exists():
                    errs.append(f"{rel}: missing function {obj['function']}")
            if obj.get("type") == "minecraft:damage_source_properties":
                for t in (obj.get("predicate") or {}).get("tags") or []:
                    if not str(t.get("id", "")).startswith("#"):
                        errs.append(f"{rel}: damage tag missing # prefix: {t}")
            for v in obj.values():
                check_json(v, rel)

    for p in sorted(ENCH_DIR.glob("*.json")):
        check_json(json.loads(p.read_text(encoding="utf-8")), p.name)
    for p in sorted(ADV_EVENT.glob("ench_*.json")):
        check_json(json.loads(p.read_text(encoding="utf-8")), p.name)

    for tname in ("in_enchanting_table", "tradeable", "on_random_loot", "treasure"):
        td = json.loads((MC_TAGS_ENCH / f"{tname}.json").read_text(encoding="utf-8"))
        assert td.get("replace") is False, f"{tname}: replace must be false"
        for v in td["values"]:
            eid = v.split(":", 1)[1]
            if not (ENCH_DIR / f"{eid}.json").exists():
                errs.append(f"{tname}: missing enchant {v}")

    mc_loot_dir = DP / "minecraft" / "loot_table"
    mc_loot = list(mc_loot_dir.rglob("*.json")) if mc_loot_dir.exists() else []
    assert not mc_loot, f"Unexpected minecraft loot table overrides: {mc_loot}"

    for f in sorted(FN_DRAGON.rglob("*.mcfunction")):
        active_lines = [l.strip() for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.lstrip().startswith("#")]
        txt = "\n".join(active_lines)
        for bad in ("DragonPhase", "DeathTime", "NoAI", "Invulnerable", "stellarity:"):
            if bad in txt:
                errs.append(f"{f.name}: forbidden token {bad}")
        for m in re.finditer(r"function\s+trip_monogatari:([a-z0-9_/]+)", txt):
            if not (TM / "function" / f"{m.group(1)}.mcfunction").exists():
                errs.append(f"{f.name}: missing target function {m.group(1)}")
        for line in active_lines:
            if line.startswith("particle "):
                if "force @a[distance=..96]" not in line:
                    errs.append(f"{f.name}: particle missing force @a[distance=..96]: {line}")
                m_cnt = re.search(r"\s(\d+)\s+force\s+@a", line)
                if m_cnt and int(m_cnt.group(1)) > 72:
                    errs.append(f"{f.name}: particle count > 72: {line}")

    for f in sorted(FN_ENCH.rglob("*.mcfunction")):
        txt = f.read_text(encoding="utf-8")
        for m in re.finditer(r"function\s+trip_monogatari:([a-z0-9_/]+)", txt):
            if not (TM / "function" / f"{m.group(1)}.mcfunction").exists():
                errs.append(f"{f.name}: missing target function {m.group(1)}")

    assert not errs, "Wave C self-check failed:\n" + "\n".join(errs)
    print(
        f"[WAVE-C-VERIFY] PASS: {len(top_enchs)} custom enchants | "
        f"{len(tech_enchs)} _technical preserved | 0 vanilla loot overrides | 0 errors."
    )


def main() -> int:
    drg_fns = build_dragon_addon()
    ench_cnt, ench_fns, adv_cnt = build_enchantments()
    print(
        f"[WAVE-C] Generated: {drg_fns} dragon_addon mcfunctions | "
        f"{ench_cnt} custom enchantments | {ench_fns} enchants mcfunctions | "
        f"{adv_cnt} event advancements | 4 minecraft:tags/enchantment/*.json (replace=false)"
    )
    verify_outputs()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
