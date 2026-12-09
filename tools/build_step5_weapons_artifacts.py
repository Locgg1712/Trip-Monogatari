#!/usr/bin/env python3
"""
Step 5 Builder (v2 — Stellarity-Inspired Signature Weapon Overhaul)
24 Unique Lore-Accurate 3D Boss Weapons, Ranged & Shields + 16 Artifacts/Relics (MC 26.3).

Generates:
1. 21 Zero-Tick `_technical` Enchantments (`data/trip_monogatari/enchantment/_technical/*.json`)
   + on-hit / combo / execute / AoE sub-functions (`data/trip_monogatari/function/item/passive/*.mcfunction`)
   covering 19 Melee Boss Weapons + 1 Trident (Melee & Thrown!) + 1 Celestial Bow (Arrow Impact!).
2. 3 Zero-Tick Shield-Block Event Advancements (`data/trip_monogatari/advancement/event/shield_block_*.json`)
   + holding predicates (`predicate/item/holding/shield_*.json`) + 1.5s gametime-cooldown counter functions
   (`function/item/shield/*.mcfunction`) modeled on Stellarity's Starstruck Shield.
3. 24 Canonical MC 26.3 Boss Weapons / Ranged / Shields (`data/trip_monogatari/loot_table/item/weapon/*.json`)
   with unique boss-faithful mechanics and italicized lore flavor quotes.
4. Boss Forging System (`data/trip_monogatari/function/forge/*`) + Dialog Menu (`dialog/forge_guide.json`).
5. 16 Artifacts & Relics (`data/trip_monogatari/loot_table/item/artifact/*.json` + `random_artifact.json`).
6. Syncs `plugin-config/MythicMobs/DropTables/trip_boss_drops.yml` safely.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
DP = ROOT / "datapack" / "trip_monogatari"
MM_DROPS = ROOT / "plugin-config" / "MythicMobs" / "DropTables" / "trip_boss_drops.yml"
NS = "trip_monogatari"

# Safe AoE enemy selector: never hits players, dropped items, displays, markers, or projectiles
ENEMY_AOE = f"type=!#{NS}:invalid_targets,type=!player"


# ==============================================================================
# 24 UNIQUE LORE-ACCURATE SIGNATURE ABILITIES (21 _technical Enchants + 3 Shields)
# ==============================================================================
PASSIVES: dict[str, dict] = {
    # --- TIER 5: LUXTRUCTOSAURUS ---
    "sunbreak_cataclysm": {
        "kind": "melee",
        "trigger_label": "Cận Chiến & Combo 3",
        "name": "Đại Họa Thiên Thạch",
        "color": "#F97316",
        "desc": "+2.5 Phép & Thiêu 5s. Đòn thứ 3 nổ Núi Lửa AoE 4.5b (+6.0 Phép, thiêu cả bầy & ban Kháng Lửa 6s)!",
        "cmds": [
            "particle minecraft:lava ~ ~1 ~ 0.4 0.4 0.4 0.05 10 force",
            "particle minecraft:flame ~ ~1 ~ 0.4 0.5 0.4 0.06 14 force",
            "playsound minecraft:item.firecharge.use player @a[distance=..16] ~ ~ ~ 0.55 0.9",
            "ignite @s 5",
            f"damage @s 2.5 {NS}:rpg_magic",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_sunbreak_burst",
        ],
        "sub_funcs": {
            "sub_sunbreak_burst": [
                "# Combo 3/3: Núi Lửa Phun Trào (Luxtructosaurus)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:explosion_emitter ~ ~1 ~ 0.4 0.4 0.4 0 1 force",
                "particle minecraft:lava ~ ~1 ~ 2.2 0.8 2.2 0.12 35 force",
                "playsound minecraft:entity.generic.explode player @a[distance=..24] ~ ~ ~ 0.9 0.75",
                "playsound minecraft:entity.blaze.shoot player @a[distance=..24] ~ ~ ~ 0.8 0.6",
                f"execute as @e[{ENEMY_AOE},distance=..4.5] run ignite @s 6",
                f"execute as @e[{ENEMY_AOE},distance=..4.5] run damage @s 6.0 {NS}:rpg_magic",
                "effect give @p[distance=..7] minecraft:fire_resistance 6 0 true",
            ]
        },
    },

    # --- TIER 4: VOID WORM ---
    "void_rift_rend": {
        "kind": "melee",
        "trigger_label": "Xuyên Giáp & Combo 3",
        "name": "Xé Toạc Thực Tại",
        "color": "#A855F7",
        "desc": "+2.5 Xuyên Giáp & nâng nhẹ 1s. Đòn thứ 3 mở Vết Nứt Hư Vô hút quái 4.5b & chém +5.0 Xuyên Giáp AoE!",
        "cmds": [
            "particle minecraft:reverse_portal ~ ~1 ~ 0.35 0.5 0.35 0.08 16 force",
            "playsound minecraft:entity.enderman.teleport player @a[distance=..16] ~ ~ ~ 0.55 1.55",
            f"damage @s 2.5 {NS}:rpg_pierce",
            "effect give @s minecraft:levitation 1 0 true",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_void_rift",
        ],
        "sub_funcs": {
            "sub_void_rift": [
                "# Combo 3/3: Vết Nứt Hư Vô (Void Worm)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "tag @s add tm.vortex_center",
                "particle minecraft:portal ~ ~1 ~ 1.8 1.0 1.8 0.2 50 force",
                "particle minecraft:dragon_breath ~ ~1 ~ 1.4 0.6 1.4 0.05 24 force",
                "playsound minecraft:entity.enderman.scream player @a[distance=..24] ~ ~ ~ 0.7 1.3",
                f"execute as @e[{ENEMY_AOE},tag=!tm.vortex_center,distance=0.5..4.5] at @s facing entity @n[tag=tm.vortex_center] feet run tp @s ^ ^0.15 ^1.1",
                f"execute as @e[{ENEMY_AOE},distance=..4.5] run damage @s 5.0 {NS}:rpg_pierce",
                "tag @s remove tm.vortex_center",
            ]
        },
    },

    # --- TIER 4: TREMORZILLA ---
    "tremor_meltdown": {
        "kind": "melee",
        "trigger_label": "Phóng Xạ & Combo 3",
        "name": "Tan Chảy Lò Phản Ứng",
        "color": "#22C55E",
        "desc": "+2.0 Phép & Độc Phóng Xạ II 4s. Đòn thứ 3 nổ Sóng Nguyên Tử 5b (+5.5 Phép, Độc II & Yếu 4s cả bầy)!",
        "cmds": [
            "particle minecraft:happy_villager ~ ~1 ~ 0.5 0.5 0.5 0.1 14 force",
            "playsound minecraft:entity.creeper.primed player @a[distance=..16] ~ ~ ~ 0.45 1.7",
            "effect give @s minecraft:poison 4 1 true",
            f"damage @s 2.0 {NS}:rpg_magic",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_tremor_meltdown",
        ],
        "sub_funcs": {
            "sub_tremor_meltdown": [
                "# Combo 3/3: Tan Chảy Lò Phản Ứng (Tremorzilla)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:sonic_boom ~ ~1.1 ~ 0 0 0 0 1 force",
                "particle minecraft:happy_villager ~ ~1 ~ 2.4 0.8 2.4 0.15 45 force",
                "playsound minecraft:entity.generic.explode player @a[distance=..24] ~ ~ ~ 0.85 1.35",
                f"execute as @e[{ENEMY_AOE},distance=..5.0] run effect give @s minecraft:poison 4 1 true",
                f"execute as @e[{ENEMY_AOE},distance=..5.0] run effect give @s minecraft:weakness 4 0 true",
                f"execute as @e[{ENEMY_AOE},distance=..5.0] run damage @s 5.5 {NS}:rpg_magic",
            ]
        },
    },

    # --- TIER 4: HULLBREAKER ---
    "hullbreaker_maelstrom": {
        "kind": "melee",
        "trigger_label": "Vực Sâu & Combo 3",
        "name": "Áp Suất Vực Thẳm",
        "color": "#06B6D4",
        "desc": "+2.5 Phép & Slowness II 3s. Đòn thứ 3 tạo Xoáy Nước hút quái 4.5b (+5.0 Phép AoE & Ân Huệ Cá Heo 4s)!",
        "cmds": [
            "particle minecraft:splash ~ ~1 ~ 0.5 0.5 0.5 0.15 20 force",
            "playsound minecraft:entity.player.splash player @a[distance=..16] ~ ~ ~ 0.6 1.2",
            "effect give @s minecraft:slowness 3 1 true",
            f"damage @s 2.5 {NS}:rpg_magic",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_hullbreaker_vortex",
        ],
        "sub_funcs": {
            "sub_hullbreaker_vortex": [
                "# Combo 3/3: Xoáy Nước Áp Suất (Hullbreaker)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "tag @s add tm.vortex_center",
                "particle minecraft:bubble_pop ~ ~1 ~ 2.0 0.8 2.0 0.1 40 force",
                "particle minecraft:splash ~ ~1 ~ 2.0 0.8 2.0 0.2 35 force",
                "playsound minecraft:entity.elder_guardian.curse player @a[distance=..20] ~ ~ ~ 0.55 1.3",
                f"execute as @e[{ENEMY_AOE},tag=!tm.vortex_center,distance=0.5..4.5] at @s facing entity @n[tag=tm.vortex_center] feet run tp @s ^ ^0.1 ^1.0",
                f"execute as @e[{ENEMY_AOE},distance=..4.5] run effect give @s minecraft:slowness 3 2 true",
                f"execute as @e[{ENEMY_AOE},distance=..4.5] run damage @s 5.0 {NS}:rpg_magic",
                "effect give @p[distance=..7] minecraft:dolphins_grace 4 0 true",
                "tag @s remove tm.vortex_center",
            ]
        },
    },

    # --- TIER 4: THE FORSAKEN ---
    "forsaken_sonic_execute": {
        "kind": "melee",
        "trigger_label": "Sóng Âm & Hành Quyết",
        "name": "Tiếng Thét Sóng Âm",
        "color": "#6366F1",
        "desc": "+3.0 Phép & Mù Darkness 3s. Hành Quyết mục tiêu <= 16 HP: nổ Sóng Âm +7.0 Xuyên Giáp & ban Hấp Thụ I 6s!",
        "cmds": [
            "particle minecraft:sculk_soul ~ ~1 ~ 0.35 0.5 0.35 0.05 14 force",
            "playsound minecraft:entity.warden.attack_impact player @a[distance=..16] ~ ~ ~ 0.65 1.3",
            f"damage @s 3.0 {NS}:rpg_magic",
            "effect give @s minecraft:darkness 3 0 true",
            "execute store result score #hp tm.misc run data get entity @s Health 1",
            f"execute if score #hp tm.misc matches 1..16 run function {NS}:item/passive/sub_forsaken_exec",
        ],
        "sub_funcs": {
            "sub_forsaken_exec": [
                "# Hành Quyết Sóng Âm (The Forsaken)",
                "particle minecraft:sonic_boom ~ ~1.1 ~ 0 0 0 0 1 force",
                "particle minecraft:sculk_charge_pop ~ ~1 ~ 0.8 0.8 0.8 0.1 24 force",
                "playsound minecraft:entity.warden.sonic_boom player @a[distance=..24] ~ ~ ~ 0.85 1.15",
                f"damage @s 7.0 {NS}:rpg_pierce",
                "effect give @p[distance=..7] minecraft:absorption 6 0 true",
            ]
        },
    },

    # --- TIER 4: AEGIR OCEAN TRIDENT (BOTH MELEE & THROWN!) ---
    "aegir_stormtide": {
        "kind": "trident",
        "trigger_label": "Cận Chiến & Ném Đinh Ba",
        "name": "Lôi Triều Hải Thần",
        "color": "#0EA5E9",
        "desc": "Kích hoạt cả khi đánh lẫn ném! +2.5 Phép, Slowness II 3s & 35% gọi Sét Đại Dương (+3.0 Phép + Speed I 3s)!",
        "cmds": [
            "particle minecraft:splash ~ ~1 ~ 0.5 0.5 0.5 0.15 20 force",
            "playsound minecraft:item.trident.thunder player @a[distance=..20] ~ ~ ~ 0.5 1.4",
            "effect give @s minecraft:slowness 3 1 true",
            f"damage @s 2.5 {NS}:rpg_magic",
            "execute store result score #roll tm.misc run random value 1..100",
            f"execute if score #roll tm.misc matches 1..35 run function {NS}:item/passive/sub_aegir_bolt",
        ],
        "sub_funcs": {
            "sub_aegir_bolt": [
                "# 35% Sét Đại Dương (Aegir Trident)",
                "summon minecraft:lightning_bolt ~ ~ ~",
                f"damage @s 3.0 {NS}:rpg_magic",
                "effect give @p[distance=..28] minecraft:speed 3 0 true",
            ]
        },
    },

    # --- TIER 3: SHOGUN ---
    "shogun_crimson_iaido": {
        "kind": "melee",
        "trigger_label": "Xuyên Giáp & Combo 4",
        "name": "Nhất Kích Cư Hợp",
        "color": "#DC2626",
        "desc": "+2.0 Xuyên Giáp & Weakness 3s. Đòn thứ 4 chém Huyết Phong Bão Kiếm (+5.5 Xuyên Giáp & Tốc Độ II 3s)!",
        "cmds": [
            "particle minecraft:sweep_attack ~ ~1.1 ~ 0.3 0.2 0.3 0 2 force",
            "playsound minecraft:entity.player.attack.sweep player @a[distance=..16] ~ ~ ~ 0.75 1.3",
            "effect give @s minecraft:weakness 3 0 true",
            f"damage @s 2.0 {NS}:rpg_pierce",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 4.. run function {NS}:item/passive/sub_shogun_storm",
        ],
        "sub_funcs": {
            "sub_shogun_storm": [
                "# Combo 4/4: Huyết Phong Bão Kiếm (Shogun)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:sweep_attack ~ ~1.1 ~ 1.2 0.3 1.2 0 6 force",
                "particle minecraft:crimson_spore ~ ~1 ~ 1.4 0.5 1.4 0.08 30 force",
                "playsound minecraft:entity.player.attack.crit player @a[distance=..20] ~ ~ ~ 1.0 0.9",
                "playsound minecraft:entity.player.attack.sweep player @a[distance=..20] ~ ~ ~ 1.0 1.5",
                f"damage @s 5.5 {NS}:rpg_pierce",
                "effect give @p[distance=..7] minecraft:speed 3 1 true",
            ]
        },
    },

    # --- TIER 3: WARPED MOSCO ---
    "mosco_blood_frenzy": {
        "kind": "melee",
        "trigger_label": "Hấp Huyết & Combo 3",
        "name": "Cơn Đói Huyết Tương",
        "color": "#14B8A6",
        "desc": "Gây Weakness 3s & Hồi Máu Regen II 2s. Đòn thứ 3 hút cạn huyết tương (+4.0 Xuyên Giáp, Hồi Máu Tức Thì & Sức Mạnh I 3s)!",
        "cmds": [
            "particle minecraft:crimson_spore ~ ~1 ~ 0.4 0.5 0.4 0.05 16 force",
            "playsound minecraft:entity.phantom.bite player @a[distance=..16] ~ ~ ~ 0.55 1.2",
            "effect give @s minecraft:weakness 3 0 true",
            "effect give @p[distance=..7] minecraft:regeneration 2 1 true",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_mosco_frenzy",
        ],
        "sub_funcs": {
            "sub_mosco_frenzy": [
                "# Combo 3/3: Cuồng Huyết Tương (Warped Mosco)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:warped_spore ~ ~1 ~ 1.0 0.8 1.0 0.1 28 force",
                "particle minecraft:heart ~ ~1.8 ~ 0.4 0.3 0.4 0.05 5 force",
                "playsound minecraft:entity.ravager.roar player @a[distance=..20] ~ ~ ~ 0.45 1.4",
                f"damage @s 4.0 {NS}:rpg_pierce",
                "effect give @p[distance=..7] minecraft:instant_health 1 0 true",
                "effect give @p[distance=..7] minecraft:strength 3 0 true",
            ]
        },
    },

    # --- TIER 3: BLAZING DEVIL ---
    "devil_brimstone_nova": {
        "kind": "melee",
        "trigger_label": "Hỏa Ngục & Combo 3",
        "name": "Tân Tinh Lưu Huỳnh",
        "color": "#EA580C",
        "desc": "+2.5 Phép & Thiêu 5s. Đòn thứ 3 nổ Tân Tinh Lưu Huỳnh 4b (+4.5 Phép AoE & thiêu cháy toàn bộ mục tiêu gần)!",
        "cmds": [
            "particle minecraft:flame ~ ~1 ~ 0.4 0.5 0.4 0.06 16 force",
            "playsound minecraft:item.firecharge.use player @a[distance=..16] ~ ~ ~ 0.55 1.0",
            "ignite @s 5",
            f"damage @s 2.5 {NS}:rpg_magic",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_devil_nova",
        ],
        "sub_funcs": {
            "sub_devil_nova": [
                "# Combo 3/3: Tân Tinh Lưu Huỳnh (Blazing Devil)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:soul_fire_flame ~ ~1 ~ 1.8 0.7 1.8 0.08 32 force",
                "particle minecraft:lava ~ ~1 ~ 1.5 0.5 1.5 0.1 18 force",
                "playsound minecraft:entity.blaze.shoot player @a[distance=..20] ~ ~ ~ 0.9 0.75",
                f"execute as @e[{ENEMY_AOE},distance=..4.0] run ignite @s 5",
                f"execute as @e[{ENEMY_AOE},distance=..4.0] run damage @s 4.5 {NS}:rpg_magic",
            ]
        },
    },

    # --- TIER 3: MAGNETRON ---
    "magnetron_polarity_storm": {
        "kind": "melee",
        "trigger_label": "Lôi Từ & Combo 3",
        "name": "Từ Trường Lôi Đình",
        "color": "#3B82F6",
        "desc": "+2.0 Phép & 30% giáng Sét. Đòn thứ 3 hút từ trường 4.5b rồi giáng Sét Lôi Đình (+4.5 Phép AoE)!",
        "cmds": [
            "particle minecraft:electric_spark ~ ~1 ~ 0.4 0.6 0.4 0.1 18 force",
            "execute store result score #roll tm.misc run random value 1..100",
            "execute if score #roll tm.misc matches 1..30 run summon minecraft:lightning_bolt ~ ~ ~",
            f"damage @s 2.0 {NS}:rpg_magic",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_magnetron_storm",
        ],
        "sub_funcs": {
            "sub_magnetron_storm": [
                "# Combo 3/3: Từ Trường Lôi Đình (Magnetron)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "tag @s add tm.vortex_center",
                "particle minecraft:electric_spark ~ ~1 ~ 2.0 1.0 2.0 0.2 42 force",
                "playsound minecraft:entity.lightning_bolt.thunder player @a[distance=..24] ~ ~ ~ 0.7 1.3",
                f"execute as @e[{ENEMY_AOE},tag=!tm.vortex_center,distance=0.5..4.5] at @s facing entity @n[tag=tm.vortex_center] feet run tp @s ^ ^0.1 ^1.0",
                "summon minecraft:lightning_bolt ~ ~ ~",
                f"execute as @e[{ENEMY_AOE},distance=..4.5] run damage @s 4.5 {NS}:rpg_magic",
                "tag @s remove tm.vortex_center",
            ]
        },
    },

    # --- TIER 3: BLIGHTED MARROW ---
    "marrow_pestilence_spread": {
        "kind": "melee",
        "trigger_label": "Ôn Dịch & Combo 3",
        "name": "Ôn Dịch Lây Lan",
        "color": "#84CC16",
        "desc": "Gây kép Wither I + Poison I 4s. Đòn thứ 3 phát tán Bão Ôn Dịch 4.5b (+3.5 Phép & lây Wither + Poison cả bầy)!",
        "cmds": [
            "particle minecraft:sneeze ~ ~1 ~ 0.4 0.4 0.4 0.04 14 force",
            "effect give @s minecraft:wither 4 0 true",
            "effect give @s minecraft:poison 4 0 true",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_marrow_plague",
        ],
        "sub_funcs": {
            "sub_marrow_plague": [
                "# Combo 3/3: Bão Ôn Dịch (Blighted Marrow)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:spore_blossom_air ~ ~1 ~ 2.2 0.8 2.2 0.05 40 force",
                "particle minecraft:sneeze ~ ~1 ~ 2.0 0.6 2.0 0.08 26 force",
                "playsound minecraft:entity.wither.shoot player @a[distance=..20] ~ ~ ~ 0.6 1.4",
                f"execute as @e[{ENEMY_AOE},distance=..4.5] run effect give @s minecraft:wither 4 0 true",
                f"execute as @e[{ENEMY_AOE},distance=..4.5] run effect give @s minecraft:poison 4 0 true",
                f"execute as @e[{ENEMY_AOE},distance=..4.5] run damage @s 3.5 {NS}:rpg_magic",
            ]
        },
    },

    # --- TIER 3: MORBEX ---
    "morbex_soul_reaper": {
        "kind": "melee",
        "trigger_label": "Tử Linh & Hành Quyết",
        "name": "Gặt Hái Linh Hồn",
        "color": "#9333EA",
        "desc": "+2.0 Phép & Glowing 5s. Hành Quyết mục tiêu <= 14 HP: gặt linh hồn +6.0 Xuyên Giáp, hồi Regen II 3s & Speed I 4s!",
        "cmds": [
            "particle minecraft:soul ~ ~1 ~ 0.35 0.5 0.35 0.05 14 force",
            "effect give @s minecraft:glowing 5 0 true",
            f"damage @s 2.0 {NS}:rpg_magic",
            "execute store result score #hp tm.misc run data get entity @s Health 1",
            f"execute if score #hp tm.misc matches 1..14 run function {NS}:item/passive/sub_morbex_reap",
        ],
        "sub_funcs": {
            "sub_morbex_reap": [
                "# Hành Quyết Tử Linh (Morbex)",
                "particle minecraft:soul_fire_flame ~ ~1 ~ 0.7 0.9 0.7 0.08 28 force",
                "playsound minecraft:particle.soul_escape player @a[distance=..20] ~ ~ ~ 1.2 0.85",
                "playsound minecraft:entity.vex.death player @a[distance=..20] ~ ~ ~ 0.7 0.7",
                f"damage @s 6.0 {NS}:rpg_pierce",
                "effect give @p[distance=..7] minecraft:regeneration 3 1 true",
                "effect give @p[distance=..7] minecraft:speed 4 0 true",
            ]
        },
    },

    # --- TIER 3: FARSEER ---
    "farseer_foresight_pierce": {
        "kind": "melee",
        "trigger_label": "Tâm Linh & Combo 3",
        "name": "Thấu Thị Đoạt Hồn",
        "color": "#C084FC",
        "desc": "+2.0 Phép, Glowing 6s & Slowness I 2s. Đòn thứ 3 phóng Tia Tâm Linh +4.5 Xuyên Giáp & Nhìn Đêm 8s!",
        "cmds": [
            "particle minecraft:enchant ~ ~1.2 ~ 0.4 0.5 0.4 0.5 18 force",
            "effect give @s minecraft:glowing 6 0 true",
            "effect give @s minecraft:slowness 2 0 true",
            f"damage @s 2.0 {NS}:rpg_magic",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_farseer_beam",
        ],
        "sub_funcs": {
            "sub_farseer_beam": [
                "# Combo 3/3: Tia Tâm Linh Thấu Thị (Farseer)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:end_rod ~ ~1.1 ~ 0.8 0.8 0.8 0.08 26 force",
                "playsound minecraft:entity.enderman.stare player @a[distance=..20] ~ ~ ~ 0.55 1.5",
                f"damage @s 4.5 {NS}:rpg_pierce",
                "effect give @p[distance=..7] minecraft:night_vision 8 0 true",
            ]
        },
    },

    # --- TIER 3: FREYA CELESTIAL BOW (RANGED ARROW IMPACT!) ---
    "freya_starfall": {
        "kind": "bow",
        "trigger_label": "Bắn Tên Trúng Đích",
        "name": "Mưa Sao Trời Freya",
        "color": "#38BDF8",
        "desc": "Mũi tên trúng đích gọi Ánh Sao Freya nổ AoE 3.5b gây +3.5 Phép & đánh dấu Glowing 6s mọi kẻ địch quanh tâm!",
        "cmds": [
            "particle minecraft:end_rod ~ ~1.2 ~ 1.4 0.9 1.4 0.08 28 force",
            "particle minecraft:firework ~ ~1.2 ~ 1.0 0.6 1.0 0.1 18 force",
            "playsound minecraft:block.amethyst_cluster.break player @a[distance=..24] ~ ~ ~ 1.0 1.4",
            "playsound minecraft:entity.firework_rocket.twinkle player @a[distance=..24] ~ ~ ~ 0.7 1.3",
            f"execute as @e[{ENEMY_AOE},distance=..3.5] run effect give @s minecraft:glowing 6 0 true",
            f"execute as @e[{ENEMY_AOE},distance=..3.5] run damage @s 3.5 {NS}:rpg_magic",
        ],
    },

    # --- TIER 2: REDSTONE GOLEM ---
    "redstone_core_overload": {
        "kind": "melee",
        "trigger_label": "Lõi Lò & Combo 3",
        "name": "Quá Tải Lõi Lò",
        "color": "#EF4444",
        "desc": "+2.0 Phép & tia lửa Redstone. Đòn thứ 3 kích nổ Bãi Mìn Redstone 4b (+4.0 Phép AoE & Slowness II 3s)!",
        "cmds": [
            "particle minecraft:flame ~ ~1 ~ 0.4 0.4 0.4 0.05 12 force",
            "playsound minecraft:entity.iron_golem.attack player @a[distance=..16] ~ ~ ~ 0.5 1.1",
            f"damage @s 2.0 {NS}:rpg_magic",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_redstone_mine",
        ],
        "sub_funcs": {
            "sub_redstone_mine": [
                "# Combo 3/3: Bãi Mìn Redstone (Redstone Golem)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:lava ~ ~0.6 ~ 1.8 0.4 1.8 0.1 24 force",
                "particle minecraft:explosion ~ ~1 ~ 0.5 0.5 0.5 0 2 force",
                "playsound minecraft:entity.generic.explode player @a[distance=..20] ~ ~ ~ 0.65 1.2",
                f"execute as @e[{ENEMY_AOE},distance=..4.0] run effect give @s minecraft:slowness 3 1 true",
                f"execute as @e[{ENEMY_AOE},distance=..4.0] run damage @s 4.0 {NS}:rpg_magic",
            ]
        },
    },

    # --- TIER 2: MEGA KNIGHT ---
    "megaknight_quake_combo": {
        "kind": "melee",
        "trigger_label": "Địa Chấn & Combo 3",
        "name": "Liên Hoàn Địa Chấn",
        "color": "#F59E0B",
        "desc": "Slowness II 2s & Mining Fatigue 3s. Đòn thứ 3 đập Địa Chấn 4b (+3.5 Phép AoE & ban Kháng Sát Thương I 2s)!",
        "cmds": [
            "particle minecraft:crit ~ ~1 ~ 0.5 0.5 0.5 0.15 16 force",
            "playsound minecraft:entity.ravager.attack player @a[distance=..16] ~ ~ ~ 0.55 1.1",
            "effect give @s minecraft:slowness 2 1 true",
            "effect give @s minecraft:mining_fatigue 3 0 true",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_megaknight_quake",
        ],
        "sub_funcs": {
            "sub_megaknight_quake": [
                "# Combo 3/3: Liên Hoàn Địa Chấn (Mega Knight)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:crit ~ ~0.6 ~ 2.0 0.4 2.0 0.2 35 force",
                "playsound minecraft:entity.iron_golem.damage player @a[distance=..20] ~ ~ ~ 0.9 0.7",
                f"execute as @e[{ENEMY_AOE},distance=..4.0] run effect give @s minecraft:slowness 3 1 true",
                f"execute as @e[{ENEMY_AOE},distance=..4.0] run damage @s 3.5 {NS}:rpg_magic",
                "effect give @p[distance=..7] minecraft:resistance 2 0 true",
            ]
        },
    },

    # --- TIER 2: GRIMGAR ---
    "grimgar_warlord_rage": {
        "kind": "melee",
        "trigger_label": "Cuồng Chiến & Combo 3",
        "name": "Huyết Chiến Cuồng Nộ",
        "color": "#D97706",
        "desc": "+1.5 Phép & Mining Fatigue 3s. Đòn thứ 3 hóa Cuồng Nộ (+3.5 Phép, Sức Mạnh I 4s & Tốc Độ I 4s)!",
        "cmds": [
            "particle minecraft:angry_villager ~ ~1.3 ~ 0.4 0.3 0.4 0.05 5 force",
            "effect give @s minecraft:mining_fatigue 3 0 true",
            f"damage @s 1.5 {NS}:rpg_magic",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_grimgar_rage",
        ],
        "sub_funcs": {
            "sub_grimgar_rage": [
                "# Combo 3/3: Cuồng Nộ Chiến Tướng (Grimgar)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:crit ~ ~1 ~ 0.8 0.8 0.8 0.15 24 force",
                "playsound minecraft:entity.ravager.roar player @a[distance=..20] ~ ~ ~ 0.5 1.15",
                f"damage @s 3.5 {NS}:rpg_magic",
                "effect give @p[distance=..7] minecraft:strength 4 0 true",
                "effect give @p[distance=..7] minecraft:speed 4 0 true",
            ]
        },
    },

    # --- TIER 2: THE IMMORTAL ---
    "immortal_undying_curse": {
        "kind": "melee",
        "trigger_label": "Héo Úa & Hành Quyết",
        "name": "Lời Nguyền Mộ Cổ",
        "color": "#4ADE80",
        "desc": "+1.5 Phép & Wither I 4s. Hành Quyết mục tiêu <= 10 HP: hút sinh lực +4.5 Phép & ban Hấp Thụ I 5s!",
        "cmds": [
            "particle minecraft:soul ~ ~1 ~ 0.4 0.4 0.4 0.05 12 force",
            "effect give @s minecraft:wither 4 0 true",
            f"damage @s 1.5 {NS}:rpg_magic",
            "execute store result score #hp tm.misc run data get entity @s Health 1",
            f"execute if score #hp tm.misc matches 1..10 run function {NS}:item/passive/sub_immortal_exec",
        ],
        "sub_funcs": {
            "sub_immortal_exec": [
                "# Hành Quyết Mộ Cổ (The Immortal)",
                "particle minecraft:totem_of_undying ~ ~1 ~ 0.6 0.6 0.6 0.12 20 force",
                "playsound minecraft:entity.wither_skeleton.death player @a[distance=..20] ~ ~ ~ 0.7 0.8",
                f"damage @s 4.5 {NS}:rpg_magic",
                "effect give @p[distance=..7] minecraft:absorption 5 0 true",
            ]
        },
    },

    # --- TIER 2: FAIR CHALLENGER ---
    "challenger_frost_judgment": {
        "kind": "melee",
        "trigger_label": "Băng Giá & Combo 3",
        "name": "Phán Quyết Băng Vương",
        "color": "#6AE4FF",
        "desc": "+1.5 Phép & Slowness II 3s. Đòn thứ 3 giáng Phán Quyết Đóng Băng (Slowness IV 2.5s & +3.5 Xuyên Giáp)!",
        "cmds": [
            "particle minecraft:snowflake ~ ~1 ~ 0.4 0.5 0.4 0.05 16 force",
            "playsound minecraft:block.glass.break player @a[distance=..16] ~ ~ ~ 0.4 1.5",
            "effect give @s minecraft:slowness 3 1 true",
            f"damage @s 1.5 {NS}:rpg_magic",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_challenger_judge",
        ],
        "sub_funcs": {
            "sub_challenger_judge": [
                "# Combo 3/3: Phán Quyết Băng Vương (Fair Challenger)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:snowflake ~ ~1 ~ 1.0 1.0 1.0 0.08 32 force",
                "playsound minecraft:entity.player.hurt_freeze player @a[distance=..20] ~ ~ ~ 0.9 0.9",
                "effect give @s minecraft:slowness 3 3 true",
                f"damage @s 3.5 {NS}:rpg_pierce",
            ]
        },
    },

    # --- TIER 2: WITCH SISTERS ---
    "witch_coven_cauldron": {
        "kind": "melee",
        "trigger_label": "Ngẫu Nhiên 3 Chị Em",
        "name": "Vạc Độc Tam Tỷ",
        "color": "#C084FC",
        "desc": "Ngẫu nhiên tung lời nguyền 1 trong 3 chị em: Kaidaia (Wither+2 Phép) / Malificaia (Độc II+Yếu) / Sylvanaia (Chậm+Mù+Hồi Máu)!",
        "cmds": [
            "particle minecraft:witch ~ ~1 ~ 0.5 0.5 0.5 0.08 18 force",
            "playsound minecraft:entity.witch.throw player @a[distance=..16] ~ ~ ~ 0.5 1.25",
            "execute store result score #hex tm.misc run random value 1..3",
            f"execute if score #hex tm.misc matches 1 run function {NS}:item/passive/sub_witch_kaidaia",
            f"execute if score #hex tm.misc matches 2 run function {NS}:item/passive/sub_witch_malificaia",
            f"execute if score #hex tm.misc matches 3 run function {NS}:item/passive/sub_witch_sylvanaia",
        ],
        "sub_funcs": {
            "sub_witch_kaidaia": [
                "# Kaidaia — Lời Nguyền Héo Úa",
                "effect give @s minecraft:wither 4 0 true",
                f"damage @s 2.0 {NS}:rpg_magic",
            ],
            "sub_witch_malificaia": [
                "# Malificaia — Độc Dược Suy Nhược",
                "effect give @s minecraft:poison 4 1 true",
                "effect give @s minecraft:weakness 3 0 true",
            ],
            "sub_witch_sylvanaia": [
                "# Sylvanaia — Màn Sương Rừng Sâu",
                "effect give @s minecraft:slowness 3 2 true",
                "effect give @s minecraft:darkness 3 0 true",
                "effect give @p[distance=..7] minecraft:regeneration 3 0 true",
            ],
        },
    },

    # --- TIER 1: MIMIC ---
    "mimic_golden_greed": {
        "kind": "melee",
        "trigger_label": "Siêu Nhanh & Combo 4",
        "name": "Tham Lam Hút Huyết",
        "color": "#F59E0B",
        "desc": "Hồi Regen I 2s mỗi đòn. Đòn thứ 4 ngoạm Răng Vàng (+3.0 Xuyên Giáp, Haste I 4s & 15% rơi Hạt Vàng thưởng)!",
        "cmds": [
            "particle minecraft:crit ~ ~1 ~ 0.3 0.4 0.3 0.08 8 force",
            "effect give @p[distance=..7] minecraft:regeneration 2 0 true",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 4.. run function {NS}:item/passive/sub_mimic_chomp",
        ],
        "sub_funcs": {
            "sub_mimic_chomp": [
                "# Combo 4/4: Ngoạm Răng Vàng (Mimic)",
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:wax_on ~ ~1 ~ 0.6 0.6 0.6 0.1 18 force",
                "playsound minecraft:entity.evoker_fangs.attack player @a[distance=..16] ~ ~ ~ 0.65 1.3",
                f"damage @s 3.0 {NS}:rpg_pierce",
                "effect give @p[distance=..7] minecraft:haste 4 0 true",
                "execute store result score #gold tm.misc run random value 1..100",
                "execute if score #gold tm.misc matches 1..15 run summon minecraft:item ~ ~0.6 ~ {Item:{id:\"minecraft:gold_nugget\",count:1}}",
            ]
        },
    },

    # --- 3 SHIELDS (ZERO-TICK BLOCK EVENT ADVANCEMENTS — STELLARITY STARSTRUCK PATTERN!) ---
    "tyr_phalanx_counter": {
        "kind": "shield",
        "trigger_label": "Đỡ Đòn Khiên (1.5s CD)",
        "name": "Phản Xung Phalanx",
        "color": "#FACC15",
        "desc": "Đỡ đòn thành công phóng xung chấn 4b gây 4.0 Phép + Slowness II 3s lên kẻ tấn công & ban Kháng Sát Thương I 2s!",
        "cmds": [
            "particle minecraft:sweep_attack ~ ~1 ~ 1.4 0.3 1.4 0 5 force",
            "particle minecraft:crit ~ ~1 ~ 1.6 0.5 1.6 0.15 24 force",
            "playsound minecraft:item.shield.block player @a[distance=..16] ~ ~ ~ 1.0 0.8",
            "playsound minecraft:entity.iron_golem.attack player @a[distance=..16] ~ ~ ~ 0.65 1.25",
            f"execute as @e[{ENEMY_AOE},distance=..4.0] run effect give @s minecraft:slowness 3 1 true",
            f"execute as @e[{ENEMY_AOE},distance=..4.0] run damage @s 4.0 {NS}:rpg_magic",
            "effect give @s minecraft:resistance 2 0 true",
        ],
    },
    "medusa_petrify_gaze": {
        "kind": "shield",
        "trigger_label": "Đỡ Đòn Khiên (1.5s CD)",
        "name": "Ánh Nhìn Hóa Đá",
        "color": "#22C55E",
        "desc": "Đỡ đòn thành công hóa đá mọi quái áp sát trong 4.5b: Slowness IV 3s, Weakness I 3s, Mining Fatigue II 4s & 3.5 Phép!",
        "cmds": [
            "particle minecraft:happy_villager ~ ~1.2 ~ 1.8 0.6 1.8 0.1 28 force",
            "particle minecraft:smoke ~ ~1 ~ 1.5 0.5 1.5 0.05 18 force",
            "playsound minecraft:block.deepslate.break player @a[distance=..16] ~ ~ ~ 1.1 0.7",
            "playsound minecraft:entity.elder_guardian.curse player @a[distance=..16] ~ ~ ~ 0.45 1.5",
            f"execute as @e[{ENEMY_AOE},distance=..4.5] run effect give @s minecraft:slowness 3 3 true",
            f"execute as @e[{ENEMY_AOE},distance=..4.5] run effect give @s minecraft:weakness 3 0 true",
            f"execute as @e[{ENEMY_AOE},distance=..4.5] run effect give @s minecraft:mining_fatigue 4 1 true",
            f"execute as @e[{ENEMY_AOE},distance=..4.5] run damage @s 3.5 {NS}:rpg_magic",
        ],
    },
    "holy_well_radiance": {
        "kind": "shield",
        "trigger_label": "Đỡ Đòn Khiên (1.5s CD)",
        "name": "Thánh Quang Hồi Sinh",
        "color": "#FDE047",
        "desc": "Đỡ đòn thành công bùng hào quang vàng hồi máu (Instant Health I + Regen II 3s) cho bạn & đồng đội 5b, thiêu đốt 5.0 Phép quái xung quanh!",
        "cmds": [
            "particle minecraft:end_rod ~ ~1.2 ~ 2.0 0.9 2.0 0.08 36 force",
            "particle minecraft:heart ~ ~1.8 ~ 1.2 0.4 1.2 0.05 8 force",
            "playsound minecraft:block.beacon.power_select player @a[distance=..20] ~ ~ ~ 0.8 1.5",
            "playsound minecraft:entity.player.levelup player @a[distance=..16] ~ ~ ~ 0.55 1.6",
            "effect give @a[distance=..5.0] minecraft:instant_health 1 0 true",
            "effect give @a[distance=..5.0] minecraft:regeneration 3 1 true",
            f"execute as @e[{ENEMY_AOE},distance=..5.0] run damage @s 5.0 {NS}:rpg_magic",
        ],
    },
}


# ==============================================================================
# 24 LEGENDARY 3D BOSS WEAPONS, RANGED & SHIELDS (100% UNIQUE PASSIVES + LORE)
# ==============================================================================
WEAPONS = [
    # --- Group 4B: 6 World / Deep Dungeon Bosses (Tier 3–5) ---
    {
        "id": "astral_void_blade",
        "boss_id": "void_worm",
        "name": "Lưỡi Kiếm Vết Nứt Hư Vô",
        "color": "#A855F7",
        "tier": 4,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/edgeoftheastralplane",
        "dmg": 11.5,
        "spd": -2.2,
        "passive": "void_rift_rend",
        "lore": "Rèn từ Hàm Răng Cự Xà Hư Vô (Void Worm).",
        "flavor": "❝ Nơi lưỡi kiếm lướt qua, không gian tự xé toạc nuốt chửng mọi giáp trụ. ❞",
    },
    {
        "id": "hemolymph_bloodedge",
        "boss_id": "warped_mosco",
        "name": "Huyết Kiếm Warped Mosco",
        "color": "#14B8A6",
        "tier": 3,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/bloodedge",
        "dmg": 9.8,
        "spd": -2.3,
        "passive": "mosco_blood_frenzy",
        "lore": "Rèn từ Túi Huyết Thanh Biến Dị (Warped Mosco).",
        "flavor": "❝ Cơn khát huyết tương Nether không bao giờ ngủ yên trên lưỡi đao đỏ thẫm. ❞",
    },
    {
        "id": "forsaken_sculk_scythe",
        "boss_id": "forsaken",
        "name": "Lưỡi Hái Hắc Ám The Forsaken",
        "color": "#6366F1",
        "tier": 4,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/sculkscythe",
        "dmg": 11.2,
        "spd": -2.4,
        "passive": "forsaken_sonic_execute",
        "lore": "Rèn từ Tinh Chất Hắc Ám Deep Dark (The Forsaken).",
        "flavor": "❝ Trong bóng tối tuyệt đối của Thành Cổ, kẻ yếu ớt chỉ nghe thấy tiếng sóng âm cuối cùng. ❞",
    },
    {
        "id": "tremor_creation_splitter",
        "boss_id": "tremorzilla",
        "name": "Đại Đao Phản Ứng Hạt Nhân",
        "color": "#22C55E",
        "tier": 4,
        "base": "minecraft:netherite_axe",
        "model": f"{NS}:weapon/creationsplitter",
        "dmg": 12.2,
        "spd": -2.8,
        "passive": "tremor_meltdown",
        "lore": "Rèn từ Lõi Phản Ứng Hạt Nhân (Tremorzilla).",
        "flavor": "❝ Ba nhịp rung chuyển mặt đất — và lò phản ứng nguyên tử sẽ tự tan chảy. ❞",
    },
    {
        "id": "hullbreaker_abyssal_blade",
        "boss_id": "hullbreaker",
        "name": "Thánh Kiếm Vực Thẳm Hullbreaker",
        "color": "#06B6D4",
        "tier": 4,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/aquantic_sacred_blade",
        "dmg": 11.0,
        "spd": -2.2,
        "passive": "hullbreaker_maelstrom",
        "lore": "Rèn từ Ngọc Trai Vực Thẳm Đại Dương (Hullbreaker).",
        "flavor": "❝ Không con tàu nào thoát khỏi vòng xoáy áp suất của cự thú đáy biển sâu. ❞",
    },
    {
        "id": "lux_sunbreak_greatsword",
        "boss_id": "luxtructosaurus",
        "name": "Đại Kiếm Nhật Thực Sunbreak",
        "color": "#F97316",
        "tier": 5,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/sunbreak",
        "dmg": 13.0,
        "spd": -2.5,
        "passive": "sunbreak_cataclysm",
        "lore": "Thần Binh Tối Thượng Tier 5 rèn từ Mảnh Kiến Tạo Địa Chấn (Luxtructosaurus).",
        "flavor": "❝ Ngọn lửa đã xóa sổ kỷ nguyên cổ đại nay bùng cháy dưới lòng bàn tay bạn. ❞",
    },

    # --- Group 4A: 5 JAR Bosses (Tier 2–3) ---
    {
        "id": "redstone_fuse_hammer",
        "boss_id": "redstone_golem",
        "name": "Chiến Búa Lõi Redstone",
        "color": "#EF4444",
        "tier": 2,
        "base": "minecraft:diamond_axe",
        "model": f"{NS}:weapon/powerfusehammer",
        "dmg": 9.2,
        "spd": -2.8,
        "passive": "redstone_core_overload",
        "lore": "Rèn từ Lõi Lò Redstone Cổ Đại (Redstone Golem).",
        "flavor": "❝ Mỗi cú đập tích nhiệt lõi lò cho tới khoảnh khắc bãi mìn bùng nổ. ❞",
    },
    {
        "id": "megaknight_fuse_blade",
        "boss_id": "mega_knight",
        "name": "Trọng Kiếm Hắc Kỵ Sĩ",
        "color": "#F59E0B",
        "tier": 2,
        "base": "minecraft:diamond_sword",
        "model": f"{NS}:weapon/powerfusesword",
        "dmg": 8.6,
        "spd": -2.5,
        "passive": "megaknight_quake_combo",
        "lore": "Rèn từ Huy Hiệu Thiết Giáp (Mega Knight).",
        "flavor": "❝ Nặng như núi đá, giáng xuống như sấm rền nghiền nát cả đội hình. ❞",
    },
    {
        "id": "shogun_muramasa",
        "boss_id": "master_samurai",
        "name": "Yêu Đao Muramasa Của Shogun",
        "color": "#DC2626",
        "tier": 3,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/muramasa",
        "dmg": 10.0,
        "spd": -1.9,
        "passive": "shogun_crimson_iaido",
        "lore": "Rèn từ Ấn Tín Kiếm Thánh (Shogun — Master Samurai).",
        "flavor": "❝ Bốn đường kiếm trong chớp mắt — gió máu nổi lên khi vỏ đao còn chưa khép. ❞",
    },
    {
        "id": "royal_guard_tyr_shield",
        "boss_id": "royal_guard",
        "name": "Đại Khiên Hoàng Gia Tyr",
        "color": "#FACC15",
        "tier": 2,
        "base": "minecraft:shield",
        "model": f"{NS}:shield/tyr_shield",
        "dmg": None,
        "spd": None,
        "passive": "tyr_phalanx_counter",
        "lore": "Rèn từ Mảnh Khiên Cận Vệ (Royal Guard) — +3 Giáp & +25% Kháng đẩy lùi.",
        "flavor": "❝ Tường khiên Phalanx bất bại — kẻ nào dám đánh vào sẽ tự lãnh sóng phản xung. ❞",
        "shield_armor": 3.0,
        "shield_kb": 0.25,
    },
    {
        "id": "immortal_lichblade",
        "boss_id": "the_immortal",
        "name": "Lichblade Bất Tử Thức Tỉnh",
        "color": "#4ADE80",
        "tier": 2,
        "base": "minecraft:diamond_sword",
        "model": f"{NS}:weapon/awakened_lichblade",
        "dmg": 8.8,
        "spd": -2.3,
        "passive": "immortal_undying_curse",
        "lore": "Rèn từ Trái Tim Mộ Cổ (The Immortal).",
        "flavor": "❝ Cái chết không phải kết thúc — nó chỉ là bữa tiệc cho thanh kiếm bất tử. ❞",
    },

    # --- Group 4C: 4 Gravestone Dungeon Bosses (Tier 2–3) ---
    {
        "id": "blazing_demon_greataxe",
        "boss_id": "blazing_devil",
        "name": "Đại Rìu Ác Quỷ Địa Ngục",
        "color": "#EA580C",
        "tier": 3,
        "base": "minecraft:netherite_axe",
        "model": f"{NS}:weapon/demonlordsgreataxe",
        "dmg": 10.6,
        "spd": -2.8,
        "passive": "devil_brimstone_nova",
        "lore": "Rèn từ Sừng Ác Quỷ Pháo Đài Nether (Blazing Devil).",
        "flavor": "❝ Được tôi luyện giữa biển lưu huỳnh — thiêu rụi mọi sinh linh cản bước. ❞",
    },
    {
        "id": "grimgar_demonic_cleaver",
        "boss_id": "grimgar_bugbear",
        "name": "Chiến Phủ Cuồng Nộ Grimgar",
        "color": "#D97706",
        "tier": 2,
        "base": "minecraft:diamond_axe",
        "model": f"{NS}:weapon/demoniccleaver",
        "dmg": 9.4,
        "spd": -2.7,
        "passive": "grimgar_warlord_rage",
        "lore": "Rèn từ Nanh Chiến Tướng Hầm Ngục (Grimgar).",
        "flavor": "❝ Càng vung rìu càng điên cuồng — dòng máu chiến tướng sục sôi không ngừng. ❞",
    },
    {
        "id": "marrow_plague_longsword",
        "boss_id": "blighted_marrow",
        "name": "Trường Kiếm Dịch Bệnh Blighted",
        "color": "#84CC16",
        "tier": 3,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/toxic_longsword",
        "dmg": 9.8,
        "spd": -2.3,
        "passive": "marrow_pestilence_spread",
        "lore": "Rèn từ Tủy Xương Ôn Dịch (Blighted Marrow).",
        "flavor": "❝ Một vết cắt nhỏ đủ làm cả đạo quân ngã gục trong cơn bão dịch bệnh. ❞",
    },
    {
        "id": "morbex_magi_scythe",
        "boss_id": "morbex_feared",
        "name": "Lưỡi Hái Tử Linh Morbex",
        "color": "#9333EA",
        "tier": 3,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/magiscythe",
        "dmg": 9.6,
        "spd": -2.2,
        "passive": "morbex_soul_reaper",
        "lore": "Rèn từ Cổ Thư Hắc Ám Tháp Phù Thủy (Morbex).",
        "flavor": "❝ Kẻ gieo kinh hoàng không bao giờ bỏ sót một linh hồn hấp hối nào. ❞",
    },

    # --- Group 4D: 5 Mini-Bosses (Tier 1–3) ---
    {
        "id": "challenger_royal_greatsword",
        "boss_id": "fair_challenger",
        "name": "Đại Kiếm Vương Quyền Sa Ngã",
        "color": "#EAB308",
        "tier": 2,
        "base": "minecraft:diamond_sword",
        "model": f"{NS}:weapon/ancient_royal_great_sword",
        "dmg": 8.6,
        "spd": -2.4,
        "passive": "challenger_frost_judgment",
        "lore": "Rèn từ Vương Miện Vị Vua Sa Ngã (Fair Challenger).",
        "flavor": "❝ Lời thề danh dự của vị vua băng giá — phán quyết lạnh thấu xương tủy. ❞",
    },
    {
        "id": "magnetron_mjolnir",
        "boss_id": "magnetron",
        "name": "Lôi Búa Từ Trường Mjolnir",
        "color": "#3B82F6",
        "tier": 3,
        "base": "minecraft:netherite_axe",
        "model": f"{NS}:weapon/mjolnir",
        "dmg": 10.4,
        "spd": -2.6,
        "passive": "magnetron_polarity_storm",
        "lore": "Rèn từ Lõi Nam Châm Hầm Mỏ Sâu (Magnetron).",
        "flavor": "❝ Kéo trọn kẻ thù vào tâm bão từ trường trước khi giáng búa lôi đình. ❞",
    },
    {
        "id": "farseer_watcher_claymore",
        "boss_id": "farseer",
        "name": "Trọng Kiếm Tiên Tri Farseer",
        "color": "#C084FC",
        "tier": 3,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/watcher_claymore",
        "dmg": 9.6,
        "spd": -2.3,
        "passive": "farseer_foresight_pierce",
        "lore": "Rèn từ Nhãn Cầu Biên Giới (Farseer).",
        "flavor": "❝ Nhìn thấy trước tương lai một giây là đủ để chém xuyên mọi lớp phòng ngự. ❞",
    },
    {
        "id": "mimic_vampiric_needle",
        "boss_id": "mimic",
        "name": "Đoản Kiếm Răng Vàng Mimic",
        "color": "#F59E0B",
        "tier": 1,
        "base": "minecraft:diamond_sword",
        "model": f"{NS}:weapon/vampiricneedle",
        "dmg": 7.4,
        "spd": -1.6,
        "passive": "mimic_golden_greed",
        "lore": "Rèn từ Chiếc Răng Vàng Kho Báu (Mimic).",
        "flavor": "❝ Lòng tham hóa thành tốc độ — vừa hút sinh lực vừa nhả vàng giữa chiến trận. ❞",
    },
    {
        "id": "witch_coven_loki_staff",
        "boss_id": "witch_sister",
        "name": "Quyền Trượng Tam Tỷ Phù Thủy",
        "color": "#A855F7",
        "tier": 2,
        "base": "minecraft:diamond_sword",
        "model": f"{NS}:ranged/loki_staff",
        "dmg": 8.2,
        "spd": -2.1,
        "passive": "witch_coven_cauldron",
        "lore": "Rèn từ Bùa Nguyền Tam Tỷ Đầm Lầy (Kaidaia, Malificaia & Sylvanaia).",
        "flavor": "❝ Ba chị em, ba lời nguyền — chẳng ai đoán được vạc độc hôm nay sẽ rót thứ gì. ❞",
    },

    # --- 4 Bonus 3D Ranged / Shields (100% Craftable in Datapack + Rare Boss Drops!) ---
    {
        "id": "freya_celestial_bow",
        "boss_id": None,
        "name": "Thần Cung Freya (3D)",
        "color": "#38BDF8",
        "tier": 3,
        "base": "minecraft:bow",
        "model": f"{NS}:ranged/freya_bow",
        "dmg": None,
        "spd": None,
        "passive": "freya_starfall",
        "lore": "Chế tạo 3×3 hoặc rơi 20% từ Boss Farseer & Void Worm.",
        "flavor": "❝ Mỗi mũi tên rời dây là một vì sao băng giáng xuống giữa màn đêm. ❞",
        "craft_recipe": {
            "pattern": ["AGA", "EBE", "AGA"],
            "key": {
                "A": "minecraft:amethyst_shard",
                "G": "minecraft:gold_ingot",
                "E": "minecraft:ender_pearl",
                "B": "minecraft:bow",
            },
        },
    },
    {
        "id": "aegir_ocean_trident",
        "boss_id": None,
        "name": "Đinh Ba Hải Thần Aegir (3D)",
        "color": "#06B6D4",
        "tier": 4,
        "base": "minecraft:trident",
        "model": f"{NS}:ranged/aegir_trident",
        "dmg": 10.5,
        "spd": -2.5,
        "passive": "aegir_stormtide",
        "lore": "Chế tạo 3×3 hoặc rơi 20% từ World Boss Hullbreaker.",
        "flavor": "❝ Dù cầm trên tay hay phóng đi giữa bão tố, sấm sét đại dương vẫn tuân lệnh Aegir. ❞",
        "craft_recipe": {
            "pattern": ["PHP", "DTD", "PHP"],
            "key": {
                "P": "minecraft:prismarine_crystals",
                "H": "minecraft:heart_of_the_sea",
                "D": "minecraft:diamond",
                "T": "minecraft:trident",
            },
        },
    },
    {
        "id": "medusa_aegis_shield",
        "boss_id": None,
        "name": "Khiên Hắc Xà Medusa (3D)",
        "color": "#22C55E",
        "tier": 3,
        "base": "minecraft:shield",
        "model": f"{NS}:shield/medusa_shield",
        "dmg": None,
        "spd": None,
        "passive": "medusa_petrify_gaze",
        "lore": "Chế tạo 3×3 hoặc rơi 20% từ Blighted Marrow & The Immortal (+4 Giáp, +35% KB).",
        "flavor": "❝ Đừng nhìn thẳng vào mặt khiên khi lưỡi kiếm của ngươi vừa chạm phải nó. ❞",
        "shield_armor": 4.0,
        "shield_kb": 0.35,
        "craft_recipe": {
            "pattern": ["OEO", "FSF", "OEO"],
            "key": {
                "O": "minecraft:obsidian",
                "E": "minecraft:emerald",
                "F": "minecraft:fermented_spider_eye",
                "S": "minecraft:shield",
            },
        },
    },
    {
        "id": "holy_well_aegis",
        "boss_id": None,
        "name": "Thánh Khiên Ánh Sáng (3D)",
        "color": "#FDE047",
        "tier": 4,
        "base": "minecraft:shield",
        "model": f"{NS}:shield/holy_well_shield",
        "dmg": None,
        "spd": None,
        "passive": "holy_well_radiance",
        "lore": "Chế tạo 3×3 hoặc rơi từ Luxtructosaurus (20%) & Fair Challenger (15%) (+5 Giáp, +2 Tim).",
        "flavor": "❝ Che chở đồng đội trong hiểm nguy, thánh quang sẽ chữa lành mọi vết thương. ❞",
        "shield_armor": 5.0,
        "shield_hp": 4.0,
        "craft_recipe": {
            "pattern": ["GNG", "DSD", "GDG"],
            "key": {
                "G": "minecraft:gold_block",
                "N": "minecraft:nether_star",
                "D": "minecraft:diamond",
                "S": "minecraft:shield",
            },
        },
    },
]

# 16 Artifacts & Relics (6 Equippable 3D RPG Hats + 10 Offhand / Step 7 Curios Trinkets)
ARTIFACTS = [
    {
        "id": "scuba_goggles",
        "name": "Kính Lặn Biển Sâu (Scuba Gear)",
        "color": "#38BDF8",
        "slot": "head",
        "base": "minecraft:turtle_helmet",
        "model": f"{NS}:hat/swimming_goggles",
        "attrs": [
            {"id": f"{NS}:art_oxygen", "attribute": "minecraft:oxygen_bonus", "amount": 6.0, "operation": "add_value", "slot": "head"},
            {"id": f"{NS}:art_water_speed", "attribute": "minecraft:water_movement_efficiency", "amount": 0.45, "operation": "add_value", "slot": "head"},
        ],
        "desc": "Đội đầu: Tăng gấp 3 thời gian thở & bơi nhanh dưới nước!",
    },
    {
        "id": "witch_coven_hat",
        "name": "Mũ Phù Thủy Tam Tỷ",
        "color": "#C084FC",
        "slot": "head",
        "base": "minecraft:leather_helmet",
        "model": f"{NS}:hat/witch_hat",
        "attrs": [
            {"id": f"{NS}:art_witch_luck", "attribute": "minecraft:luck", "amount": 2.0, "operation": "add_value", "slot": "head"},
            {"id": f"{NS}:art_witch_hp", "attribute": "minecraft:max_health", "amount": 2.0, "operation": "add_value", "slot": "head"},
        ],
        "desc": "Đội đầu: +2 May Mắn & +1 Tim tối đa.",
    },
    {
        "id": "miner_lantern_hat",
        "name": "Mũ Thợ Mỏ Dạ Quang",
        "color": "#FACC15",
        "slot": "head",
        "base": "minecraft:iron_helmet",
        "model": f"{NS}:hat/miner_hat",
        "attrs": [
            {"id": f"{NS}:art_miner_speed", "attribute": "minecraft:block_break_speed", "amount": 0.30, "operation": "add_multiplied_base", "slot": "head"},
            {"id": f"{NS}:art_miner_reach", "attribute": "minecraft:block_interaction_range", "amount": 1.0, "operation": "add_value", "slot": "head"},
        ],
        "desc": "Đội đầu: +30% tốc độ đào & +1 tầm với đặt/phá khối!",
    },
    {
        "id": "royal_boss_helm",
        "name": "Chiến Khôi Đại Đế",
        "color": "#F59E0B",
        "slot": "head",
        "base": "minecraft:diamond_helmet",
        "model": f"{NS}:hat/royal_boss_helm",
        "attrs": [
            {"id": f"{NS}:art_helm_armor", "attribute": "minecraft:armor", "amount": 4.0, "operation": "add_value", "slot": "head"},
            {"id": f"{NS}:art_helm_hp", "attribute": "minecraft:max_health", "amount": 4.0, "operation": "add_value", "slot": "head"},
        ],
        "desc": "Đội đầu: +4 Giáp & +2 Tim tối đa.",
    },
    {
        "id": "demon_horn_crown",
        "name": "Vương Miện Sừng Ác Quỷ",
        "color": "#EF4444",
        "slot": "head",
        "base": "minecraft:netherite_helmet",
        "model": f"{NS}:hat/demon_horn",
        "attrs": [
            {"id": f"{NS}:art_demon_dmg", "attribute": "minecraft:attack_damage", "amount": 1.5, "operation": "add_value", "slot": "head"},
            {"id": f"{NS}:art_demon_fire", "attribute": "minecraft:burning_time", "amount": -0.60, "operation": "add_multiplied_base", "slot": "head"},
        ],
        "desc": "Đội đầu: +1.5 Sát thương & giảm 60% thời gian cháy!",
    },
    {
        "id": "seraph_halo",
        "name": "Hào Quang Thiên Sứ",
        "color": "#FDE047",
        "slot": "head",
        "base": "minecraft:golden_helmet",
        "model": f"{NS}:hat/halo",
        "attrs": [
            {"id": f"{NS}:art_halo_fall", "attribute": "minecraft:safe_fall_distance", "amount": 6.0, "operation": "add_value", "slot": "head"},
            {"id": f"{NS}:art_halo_grav", "attribute": "minecraft:gravity", "amount": -0.18, "operation": "add_multiplied_base", "slot": "head"},
        ],
        "desc": "Đội đầu: Nhẹ bước trên không & tăng +6 block rơi an toàn!",
    },
    {
        "id": "running_shoes",
        "name": "Giày Lướt Gió Hermes",
        "color": "#38BDF8",
        "slot": "boots",
        "base": "minecraft:feather",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_speed", "attribute": "minecraft:movement_speed", "amount": 0.16, "operation": "add_multiplied_base", "slot": "offhand"},
            {"id": f"{NS}:art_step", "attribute": "minecraft:step_height", "amount": 0.5, "operation": "add_value", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +16% Tốc chạy & bước lên bậc cao hơn!",
    },
    {
        "id": "power_glove",
        "name": "Găng Tay Cuồng Lực",
        "color": "#EF4444",
        "slot": "hands",
        "base": "minecraft:blaze_powder",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_glove_dmg", "attribute": "minecraft:attack_damage", "amount": 2.0, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:art_glove_spd", "attribute": "minecraft:attack_speed", "amount": 0.10, "operation": "add_multiplied_base", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +2.0 Sát thương & +10% Tốc đánh.",
    },
    {
        "id": "crystal_heart",
        "name": "Trái Tim Pha Lê",
        "color": "#FB7185",
        "slot": "necklace",
        "base": "minecraft:amethyst_shard",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_heart_hp", "attribute": "minecraft:max_health", "amount": 4.0, "operation": "add_value", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +4 Máu tối đa (+2 Tim).",
    },
    {
        "id": "cloud_in_a_bottle",
        "name": "Đám Mây Trong Chai",
        "color": "#E0F2FE",
        "slot": "belt",
        "base": "minecraft:glass_bottle",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_cloud_jump", "attribute": "minecraft:jump_strength", "amount": 0.25, "operation": "add_multiplied_base", "slot": "offhand"},
            {"id": f"{NS}:art_cloud_fall", "attribute": "minecraft:safe_fall_distance", "amount": 4.0, "operation": "add_value", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +25% Độ cao nhảy & +4 block rơi an toàn.",
    },
    {
        "id": "obsidian_skull",
        "name": "Đầu Lâu Hắc Diện Thạch",
        "color": "#818CF8",
        "slot": "necklace",
        "base": "minecraft:obsidian",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_obs_armor", "attribute": "minecraft:armor_toughness", "amount": 3.0, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:art_obs_burn", "attribute": "minecraft:burning_time", "amount": -0.75, "operation": "add_multiplied_base", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +3 Độ cứng giáp & giảm 75% cháy.",
    },
    {
        "id": "vampiric_ring",
        "name": "Nhẫn Huyết Tộc",
        "color": "#DC2626",
        "slot": "ring",
        "base": "minecraft:redstone",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_vamp_dmg", "attribute": "minecraft:attack_damage", "amount": 1.2, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:art_vamp_hp", "attribute": "minecraft:max_health", "amount": 2.0, "operation": "add_value", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +1.2 Sát thương & +1 Tim tối đa.",
    },
    {
        "id": "lucky_scarf",
        "name": "Khăn Choàng May Mắn",
        "color": "#4ADE80",
        "slot": "necklace",
        "base": "minecraft:emerald",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_luck", "attribute": "minecraft:luck", "amount": 3.0, "operation": "add_value", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +3 May Mắn khi mở rương & câu cá!",
    },
    {
        "id": "steadfast_spikes",
        "name": "Đinh Giày Vững Chãi",
        "color": "#94A3B8",
        "slot": "boots",
        "base": "minecraft:iron_nugget",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_kb", "attribute": "minecraft:knockback_resistance", "amount": 0.50, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:art_sp_armor", "attribute": "minecraft:armor", "amount": 2.0, "operation": "add_value", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +50% Kháng đẩy lùi & +2 Giáp.",
    },
    {
        "id": "digging_claws",
        "name": "Móng Vuốt Đào Hầm",
        "color": "#D97706",
        "slot": "hands",
        "base": "minecraft:flint",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_dig_spd", "attribute": "minecraft:block_break_speed", "amount": 0.40, "operation": "add_multiplied_base", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +40% Tốc độ đào khối.",
    },
    {
        "id": "scarab_amulet",
        "name": "Bùa Bọ Hung Sa Mạc",
        "color": "#FBBF24",
        "slot": "ring",
        "base": "minecraft:gold_ingot",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_scarab_reach", "attribute": "minecraft:entity_interaction_range", "amount": 0.65, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:art_scarab_spd", "attribute": "minecraft:movement_speed", "amount": 0.08, "operation": "add_multiplied_base", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +0.65 tầm đánh cận chiến & +8% tốc chạy!",
    },
]


def write_json(path: Path, obj: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def main() -> int:
    # 1. Melee damage_type tag
    write_json(
        DP / f"data/{NS}/tags/damage_type/melee.json",
        {
            "replace": False,
            "values": [
                "minecraft:player_attack",
                "minecraft:mob_attack",
                "minecraft:spear",
                "minecraft:mace_smash",
            ],
        },
    )

    # Clean stale old _technical enchantments & passive functions before generating all 24 signature abilities
    for stale_dir in [
        DP / f"data/{NS}/enchantment/_technical",
        DP / f"data/{NS}/function/item/passive",
        DP / f"data/{NS}/function/item/shield",
    ]:
        if stale_dir.exists():
            shutil.rmtree(stale_dir)

    # 2. Generate 21 Zero-Tick `_technical` Enchantments (Melee + Trident + Bow) + Sub-Functions
    ench_count = 0
    shield_count = 0
    for pid, p in PASSIVES.items():
        kind = p["kind"]
        if kind == "shield":
            shield_count += 1
            continue

        ench_count += 1
        if kind == "bow":
            supported = ["minecraft:bow"]
            reqs = {
                "type": "minecraft:damage_source_properties",
                "predicate": {
                    "tags": [
                        {"id": "#minecraft:is_projectile", "expected": True},
                        {"id": "#minecraft:bypasses_invulnerability", "expected": False},
                    ]
                },
            }
        elif kind == "trident":
            supported = ["minecraft:trident"]
            reqs = {
                "type": "minecraft:all_of",
                "terms": [
                    {
                        "type": "minecraft:damage_source_properties",
                        "predicate": {
                            "tags": [{"id": "#minecraft:bypasses_invulnerability", "expected": False}]
                        },
                    },
                    {
                        "type": "minecraft:any_of",
                        "terms": [
                            {
                                "type": "minecraft:damage_source_properties",
                                "predicate": {
                                    "is_direct": True,
                                    "tags": [{"id": f"#{NS}:melee", "expected": True}],
                                },
                            },
                            {
                                "type": "minecraft:damage_source_properties",
                                "predicate": {
                                    "tags": [{"id": "#minecraft:is_projectile", "expected": True}],
                                },
                            },
                        ],
                    },
                ],
            }
        else:
            supported = [
                "minecraft:netherite_sword",
                "minecraft:diamond_sword",
                "minecraft:netherite_axe",
                "minecraft:diamond_axe",
            ]
            reqs = {
                "type": "minecraft:all_of",
                "terms": [
                    {
                        "type": "minecraft:damage_source_properties",
                        "predicate": {
                            "is_direct": True,
                            "tags": [
                                {"id": f"#{NS}:melee", "expected": True},
                                {"id": "#minecraft:bypasses_invulnerability", "expected": False},
                            ],
                        },
                    }
                ],
            }

        write_json(
            DP / f"data/{NS}/enchantment/_technical/{pid}.json",
            {
                "description": {"text": p["name"], "color": p["color"]},
                "supported_items": supported,
                "weight": 1,
                "max_level": 1,
                "min_cost": {"base": 0, "per_level_above_first": 0},
                "max_cost": {"base": 0, "per_level_above_first": 0},
                "anvil_cost": 4,
                "slots": ["mainhand"],
                "effects": {
                    "minecraft:post_attack": [
                        {
                            "enchanted": "attacker",
                            "affected": "victim",
                            "effect": {
                                "type": "minecraft:run_function",
                                "function": f"{NS}:item/passive/{pid}",
                            },
                            "requirements": reqs,
                        }
                    ]
                },
            },
        )
        write_text(
            DP / f"data/{NS}/function/item/passive/{pid}.mcfunction",
            "\n".join([f"# Zero-Tick Signature Ability: {p['name']} ({p['trigger_label']})", *p["cmds"]]),
        )
        for sf_name, sf_cmds in p.get("sub_funcs", {}).items():
            write_text(
                DP / f"data/{NS}/function/item/passive/{sf_name}.mcfunction",
                "\n".join(sf_cmds),
            )

    # 3. 24 Canonical 3D Boss Weapons, Shields & Ranged Relics + 3 Shield-Block Event Advancements
    boss_to_weapon: dict[str, dict] = {}
    for w in WEAPONS:
        wid = w["id"]
        pid = w["passive"]
        p = PASSIVES[pid]
        components: dict = {
            "minecraft:item_name": {"text": w["name"], "color": w["color"], "bold": True},
            "minecraft:item_model": w["model"],
            "minecraft:rarity": "epic" if w["tier"] >= 4 else ("rare" if w["tier"] >= 2 else "uncommon"),
            "minecraft:unbreakable": {},
            "minecraft:tooltip_display": {"hidden_components": ["minecraft:unbreakable"]},
            "minecraft:custom_data": {
                f"{NS}:item": f"weapon_{wid}",
                f"{NS}:is_boss_weapon": True,
                f"{NS}:tier": w["tier"],
            },
        }
        if p["kind"] != "shield":
            components["minecraft:enchantments"] = {f"{NS}:_technical/{pid}": 1}
        else:
            # Zero-Tick Shield Block Event Advancement + Predicate (Stellarity Starstruck Shield pattern!)
            write_json(
                DP / f"data/{NS}/predicate/item/holding/shield_{wid}.json",
                {
                    "type": "minecraft:entity_properties",
                    "entity": "this",
                    "predicate": {
                        "slots": {
                            "weapon.*": {
                                "predicates": {
                                    "minecraft:custom_data": {f"{NS}:item": f"weapon_{wid}"}
                                }
                            }
                        }
                    },
                },
            )
            write_json(
                DP / f"data/{NS}/advancement/event/shield_block_{wid}.json",
                {
                    "parent": f"{NS}:event/root",
                    "criteria": {
                        "blocked": {
                            "trigger": "minecraft:entity_hurt_player",
                            "conditions": {
                                "player": f"{NS}:item/holding/shield_{wid}",
                                "damage": {"blocked": True},
                            },
                        }
                    },
                    "rewards": {"function": f"{NS}:item/shield/{wid}"},
                },
            )
            write_text(
                DP / f"data/{NS}/function/item/shield/{wid}.mcfunction",
                "\n".join(
                    [
                        f"# Zero-Tick Shield Counter: {p['name']} (1.5s gametime cooldown)",
                        f"advancement revoke @s only {NS}:event/shield_block_{wid}",
                        "execute store result score #now tm.misc run time query gametime",
                        "scoreboard players operation #diff tm.misc = #now tm.misc",
                        "scoreboard players operation #diff tm.misc -= @s tm.shield_cd",
                        f"execute if score #diff tm.misc matches 30.. run function {NS}:item/shield/exec_{wid}",
                        f"execute unless score @s tm.shield_cd matches 1.. run function {NS}:item/shield/exec_{wid}",
                    ]
                ),
            )
            write_text(
                DP / f"data/{NS}/function/item/shield/exec_{wid}.mcfunction",
                "\n".join(
                    [
                        f"# Execute Shield Ability: {p['name']}",
                        "execute store result score @s tm.shield_cd run time query gametime",
                        *p["cmds"],
                    ]
                ),
            )

        lore_lines = [
            {"text": f"Cấp Trang Bị: Tier {w['tier']} • Thần Binh Boss 3D", "color": "gold", "italic": False},
            {"text": w["lore"], "color": "gray", "italic": False},
            {"text": f"✦ [{p['trigger_label']}] {p['name']}: {p['desc']}", "color": p["color"], "italic": False},
            {"text": w["flavor"], "color": "#AAAAAA", "italic": True},
        ]

        modifiers = [
            {"type": "minecraft:set_components", "components": components},
            {"type": "minecraft:set_lore", "entity": "this", "mode": "replace_all", "lore": lore_lines},
        ]

        attr_list = []
        if w["dmg"] is not None:
            attr_list.append(
                {
                    "id": "minecraft:base_attack_damage",
                    "attribute": "minecraft:attack_damage",
                    "amount": w["dmg"] - 1.0,
                    "operation": "add_value",
                    "slot": "mainhand",
                }
            )
        if w["spd"] is not None:
            attr_list.append(
                {
                    "id": "minecraft:base_attack_speed",
                    "attribute": "minecraft:attack_speed",
                    "amount": w["spd"],
                    "operation": "add_value",
                    "slot": "mainhand",
                }
            )
        if w.get("shield_armor"):
            attr_list.append(
                {
                    "id": f"{NS}:shield_armor",
                    "attribute": "minecraft:armor",
                    "amount": w["shield_armor"],
                    "operation": "add_value",
                    "slot": "offhand",
                }
            )
        if w.get("shield_kb"):
            attr_list.append(
                {
                    "id": f"{NS}:shield_kb",
                    "attribute": "minecraft:knockback_resistance",
                    "amount": w["shield_kb"],
                    "operation": "add_value",
                    "slot": "offhand",
                }
            )
        if w.get("shield_hp"):
            attr_list.append(
                {
                    "id": f"{NS}:shield_hp",
                    "attribute": "minecraft:max_health",
                    "amount": w["shield_hp"],
                    "operation": "add_value",
                    "slot": "offhand",
                }
            )
        if attr_list:
            modifiers.append({"type": "minecraft:set_attributes", "modifiers": attr_list})

        write_json(
            DP / f"data/{NS}/loot_table/item/weapon/{wid}.json",
            {
                "pools": [
                    {
                        "rolls": 1,
                        "entries": [{"type": "minecraft:item", "name": w["base"], "modifier": modifiers}],
                    }
                ]
            },
        )
        if w.get("craft_recipe"):
            cr = w["craft_recipe"]
            res_comps = dict(components)
            res_comps["minecraft:lore"] = lore_lines
            if attr_list:
                res_comps["minecraft:attribute_modifiers"] = [
                    {
                        "type": a["attribute"],
                        "id": a["id"],
                        "amount": a["amount"],
                        "operation": a["operation"],
                        "slot": a["slot"],
                    }
                    for a in attr_list
                ]
            write_json(
                DP / f"data/{NS}/recipe/weapon_{wid}.json",
                {
                    "type": "minecraft:crafting_shaped",
                    "category": "equipment",
                    "pattern": cr["pattern"],
                    "key": cr["key"],
                    "result": {
                        "id": w["base"],
                        "count": 1,
                        "components": res_comps,
                    },
                },
            )
        if w["boss_id"]:
            boss_to_weapon[w["boss_id"]] = w

    # 4. Boss Forging System
    forge_dispatch = [
        "# Forge Boss Trophy (Offhand) + Matching Base Weapon (Mainhand) into 3D Boss Legendary!",
        "scoreboard players set #forged tm.misc 0",
    ]
    for boss_id, w in boss_to_weapon.items():
        wid = w["id"]
        req_main = (
            "minecraft:shield"
            if w["base"] == "minecraft:shield"
            else ("minecraft:diamond_axe" if w["base"] == "minecraft:diamond_axe"
                  else ("minecraft:netherite_axe" if w["base"] == "minecraft:netherite_axe"
                        else ("minecraft:netherite_sword" if w["base"] == "minecraft:netherite_sword"
                              else "minecraft:diamond_sword")))
        )
        forge_dispatch.append(
            f'execute if score #forged tm.misc matches 0 if items entity @s weapon.offhand *[minecraft:custom_data~{{"{NS}:item":"trophy_{boss_id}"}}] if items entity @s weapon.mainhand {req_main} run function {NS}:forge/exec_{boss_id}'
        )
        write_text(
            DP / f"data/{NS}/function/forge/exec_{boss_id}.mcfunction",
            f"""
scoreboard players set #forged tm.misc 1
data remove storage {NS}:forge saved_enchants
execute store success score #has_ench tm.misc run data modify storage {NS}:forge saved_enchants set from entity @s SelectedItem.components."minecraft:enchantments"
item replace entity @s weapon.mainhand with minecraft:air
clear @s *[minecraft:custom_data~{{"{NS}:item":"trophy_{boss_id}"}}] 1
loot replace entity @s weapon.mainhand loot {NS}:item/weapon/{wid}
playsound minecraft:block.smithing_table.use player @a[distance=..16] ~ ~ ~ 1.2 0.9
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.15
particle minecraft:totem_of_undying ~ ~1.2 ~ 0.5 0.6 0.5 0.15 40 force
tellraw @s [{{"text":"✦ [BÀN TẾ RÈN] ","color":"gold","bold":true}},{{"text":"Đã rèn thành công ","color":"gray"}},{{"text":"{w['name']}","color":"{w['color']}","bold":true}},{{"text":"!","color":"gold"}}]
""",
        )

    forge_dispatch.append(
        'execute if score #forged tm.misc matches 0 run tellraw @s [{"text":"[Bàn Tế Rèn] ","color":"red","bold":true},{"text":"Hãy ném Vũ Khí/Khiên nền + Chiến Lợi Phẩm Boss lên Bàn Tế Thế Giới (hoặc cầm 2 tay khi dùng menu này)!","color":"gray"}]'
    )
    write_text(DP / f"data/{NS}/function/forge/try_forge.mcfunction", "\n".join(forge_dispatch))

    # 4B. STELLARITY-STYLE WORLD-SPACE BOSS FORGE ALTAR + THẦN BINH CỔ THƯ (FORGE CODEX)
    import sys as _sys
    if str(ROOT / "tools") not in _sys.path:
        _sys.path.insert(0, str(ROOT / "tools"))
    from build_step4_20_bosses import BOSSES as _STEP4_BOSSES
    boss_meta = {b["id"]: b for b in _STEP4_BOSSES}

    # Block tag for valid Altar pedestal bases
    write_json(
        DP / f"data/{NS}/tags/block/altar_bases.json",
        {
            "replace": False,
            "values": [
                "minecraft:chiseled_polished_blackstone",
                "minecraft:smithing_table",
                "minecraft:lodestone",
            ],
        },
    )

    # Item 1: Lõi Bàn Tế Thần Binh (Craftable 3x3 to build a permanent Forge Altar at home!)
    altar_core_comps = {
        "minecraft:item_name": {"text": "Lõi Bàn Tế Thần Binh", "color": "#F59E0B", "bold": True},
        "minecraft:rarity": "epic",
        "minecraft:enchantment_glint_override": True,
        "minecraft:max_stack_size": 16,
        "minecraft:custom_data": {f"{NS}:item": "forge_altar_core"},
        "minecraft:lore": [
            {"text": "Vật Phẩm Kích Hoạt Bàn Tế Rèn 3D", "color": "gold", "italic": False},
            {"text": "Ném (Q) lên khối Smithing Table, Lodestone hoặc Chiseled Polished Blackstone", "color": "gray", "italic": False},
            {"text": "để dựng Bàn Tế Rèn Thần Binh cố định ngay tại căn cứ!", "color": "aqua", "italic": False},
        ],
    }
    write_json(
        DP / f"data/{NS}/loot_table/item/forge_altar_core.json",
        {
            "pools": [
                {
                    "rolls": 1,
                    "entries": [
                        {
                            "type": "minecraft:item",
                            "name": "minecraft:amethyst_cluster",
                            "modifier": [{"type": "minecraft:set_components", "components": altar_core_comps}],
                        }
                    ],
                }
            ]
        },
    )
    write_json(
        DP / f"data/{NS}/recipe/forge_altar_core.json",
        {
            "type": "minecraft:crafting_shaped",
            "category": "misc",
            "pattern": ["GAG", "OSO", "OOO"],
            "key": {
                "G": "minecraft:gold_ingot",
                "A": "minecraft:amethyst_shard",
                "O": "minecraft:obsidian",
                "S": "minecraft:smithing_table",
            },
            "result": {
                "id": "minecraft:amethyst_cluster",
                "count": 1,
                "components": altar_core_comps,
            },
        },
    )

    # Item 2: Sách Trống Ấn Ký Boss (Dropped when defeating any Boss — toss onto Altar for Forge Codex!)
    write_json(
        DP / f"data/{NS}/loot_table/item/blank_codex_book.json",
        {
            "pools": [
                {
                    "rolls": 1,
                    "entries": [
                        {
                            "type": "minecraft:item",
                            "name": "minecraft:book",
                            "modifier": [
                                {
                                    "type": "minecraft:set_components",
                                    "components": {
                                        "minecraft:item_name": {"text": "Sách Ấn Ký Trống (Ném Lên Bàn Tế)", "color": "#E879F9", "bold": True},
                                        "minecraft:rarity": "rare",
                                        "minecraft:enchantment_glint_override": True,
                                        "minecraft:custom_data": {f"{NS}:item": "blank_codex_book"},
                                        "minecraft:lore": [
                                            {"text": "Chiến lợi phẩm mở khóa Công Thức Rèn", "color": "gold", "italic": False},
                                            {"text": "Ném (Q) quyển sách này lên Bàn Tế Rèn Thần Binh", "color": "aqua", "italic": False},
                                            {"text": "để nhận Thần Binh Cổ Thư (đủ 24 công thức rèn)!", "color": "gray", "italic": False},
                                        ],
                                    },
                                }
                            ],
                        }
                    ],
                }
            ]
        },
    )

    # Item 3: Thần Binh Cổ Thư (Forge Codex — Written Book with all 20 Altar + 4 Crafting Table recipes!)
    base_vi = {
        "minecraft:diamond_sword": "Kiếm Kim Cương",
        "minecraft:diamond_axe": "Rìu Kim Cương",
        "minecraft:netherite_sword": "Kiếm Netherite",
        "minecraft:netherite_axe": "Rìu Netherite",
        "minecraft:shield": "Khiên (Shield)",
    }

    codex_pages = [
        [
            {"text": "━━━━━━━━━━━━━━\n", "color": "dark_purple"},
            {"text": " THẦN BINH CỔ THƯ\n", "color": "gold", "bold": True},
            {"text": "  Trip Monogatari\n", "color": "dark_gray", "italic": True},
            {"text": "━━━━━━━━━━━━━━\n\n", "color": "dark_purple"},
            {"text": "Cách rèn trên Bàn Tế:\n", "color": "dark_blue", "bold": True},
            {"text": "1. Hạ Boss → Bàn Tế hiện ngay tại chỗ (hoặc chế Lõi Bàn Tế ném lên Smithing Table).\n", "color": "black"},
            {"text": "2. Ném (Q) ", "color": "black"},
            {"text": "Vũ Khí Nền", "color": "dark_aqua", "bold": True},
            {"text": " + ", "color": "black"},
            {"text": "Chiến Lợi Phẩm Boss", "color": "dark_red", "bold": True},
            {"text": " lên mặt Bàn Tế.\n", "color": "black"},
            {"text": "✦ Giữ nguyên 100% Phù Phép!", "color": "dark_green", "bold": True},
        ]
    ]

    # Group 20 boss altar recipes by Tier (5 -> 1), 2 weapons per page for crisp readability
    ordered_boss_weapons = sorted(
        [(bid, w) for bid, w in boss_to_weapon.items()],
        key=lambda x: (-x[1]["tier"], x[1]["name"]),
    )
    for idx in range(0, len(ordered_boss_weapons), 2):
        chunk = ordered_boss_weapons[idx : idx + 2]
        page_comps = [
            {"text": f"✦ BÀN TẾ · TIER {chunk[0][1]['tier']}\n", "color": "dark_purple", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
        ]
        for bid, w in chunk:
            bm = boss_meta.get(bid, {})
            trophy_nm = bm.get("trophy_name", f"Chiến Lợi Phẩm {bid}")
            boss_nm = bm.get("title", bid)
            req_nm = base_vi.get(w["base"], w["base"].replace("minecraft:", ""))
            p = PASSIVES[w["passive"]]
            page_comps.extend(
                [
                    {"text": f"{w['name']}\n", "color": "dark_red", "bold": True},
                    {"text": f"• Nền: {req_nm}\n", "color": "dark_blue"},
                    {"text": f"• Boss: {trophy_nm} ({boss_nm})\n", "color": "dark_green"},
                    {"text": f"• Skill: {p['name']}\n\n", "color": "black"},
                ]
            )
        codex_pages.append(page_comps)

    # Final page: 4 Crafting Table 3x3 Bonus Weapons
    codex_pages.append(
        [
            {"text": "⚒ BÀN CHẾ TẠO 3x3\n", "color": "dark_aqua", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
            {"text": "4 Thần Binh rèn trực tiếp trên Bàn Chế Tạo (hoặc 20% rơi Boss):\n\n", "color": "black"},
            {"text": "• Cung Thiên Giới Freya\n", "color": "dark_purple", "bold": True},
            {"text": "  (Cung + Nether Star + Amethyst)\n", "color": "dark_gray"},
            {"text": "• Đinh Ba Đại Dương Aegir\n", "color": "dark_blue", "bold": True},
            {"text": "  (Trident + Heart of Sea)\n", "color": "dark_gray"},
            {"text": "• Khiên Hắc Xà Medusa\n", "color": "dark_green", "bold": True},
            {"text": "  (Khiên + Emerald + Obsidian)\n", "color": "dark_gray"},
            {"text": "• Thánh Khiên Ánh Sáng\n", "color": "gold", "bold": True},
            {"text": "  (Khiên + Nether Star + Gold)\n", "color": "dark_gray"},
        ]
    )

    write_json(
        DP / f"data/{NS}/loot_table/item/forge_codex.json",
        {
            "pools": [
                {
                    "rolls": 1,
                    "entries": [
                        {
                            "type": "minecraft:item",
                            "name": "minecraft:written_book",
                            "modifier": [
                                {
                                    "type": "minecraft:set_components",
                                    "components": {
                                        "minecraft:item_name": {"text": "Thần Binh Cổ Thư (Forge Codex)", "color": "#FACC15", "bold": True},
                                        "minecraft:rarity": "epic",
                                        "minecraft:enchantment_glint_override": True,
                                        "minecraft:damage_resistant": {"types": "#minecraft:is_fire"},
                                        "minecraft:custom_data": {f"{NS}:item": "forge_codex"},
                                        "minecraft:written_book_content": {
                                            "title": {"raw": "Thần Binh Cổ Thư"},
                                            "author": "Trip Monogatari",
                                            "pages": codex_pages,
                                        },
                                        "minecraft:lore": [
                                            {"text": "Sách Hướng Dẫn Rèn 24 Thần Binh 3D", "color": "gold", "italic": False},
                                            {"text": "Mở đọc toàn bộ công thức Bàn Tế Rèn & Bàn Chế Tạo!", "color": "gray", "italic": False},
                                        ],
                                    },
                                }
                            ],
                        }
                    ],
                }
            ]
        },
    )

    # Altar Functions (Zero-lag marker-based World-Space Crafting!)
    write_text(
        DP / f"data/{NS}/function/altar/consume_one.mcfunction",
        """
# Decrement dropped item entity count by 1 (MC 26.3 Item.count is int)
execute store result score #cnt tm.misc run data get entity @s Item.count 1
execute if score #cnt tm.misc matches ..1 run kill @s
execute if score #cnt tm.misc matches 2.. run scoreboard players remove #cnt tm.misc 1
execute if score #cnt tm.misc matches 2.. store result entity @s Item.count int 1 run scoreboard players get #cnt tm.misc
""",
    )

    write_text(
        DP / f"data/{NS}/function/altar/post_spawn_merge.mcfunction",
        f"""
# Merge saved enchantments from consumed base weapon WITHOUT overwriting _technical skill enchantment!
execute if score #has_ench tm.misc matches 1 unless data entity @s Item.components."minecraft:enchantments" run data modify entity @s Item.components."minecraft:enchantments" set value {{}}
execute if score #has_ench tm.misc matches 1 run data modify entity @s Item.components."minecraft:enchantments" merge from storage {NS}:altar saved_enchants
data merge entity @s {{Motion:[0.0,0.32,0.0],Invulnerable:1b,Glowing:1b,PickupDelay:15s}}
""",
    )

    write_text(
        DP / f"data/{NS}/function/altar/place_entities.mcfunction",
        """
# Summon Forge Altar anchor marker + rotating 3D glowing emblem above block center (~ ~1.0 ~)
summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.forge_altar","smithed.entity"]}
summon minecraft:item_display ~ ~0.45 ~ {Tags:["tm.forge_altar_disp","smithed.entity"],item:{id:"minecraft:nether_star",count:1},billboard:"fixed",Glowing:1b,brightness:{block:15,sky:15},transformation:{left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[0.0f,0.0f,0.0f],scale:[0.55f,0.55f,0.55f]}}
particle minecraft:totem_of_undying ~ ~0.5 ~ 0.6 0.6 0.6 0.12 35 force
particle minecraft:end_rod ~ ~0.4 ~ 0.5 0.5 0.5 0.08 24 force
playsound minecraft:block.beacon.activate player @a[distance=..28] ~ ~ ~ 1.1 1.2
playsound minecraft:block.enchantment_table.use player @a[distance=..28] ~ ~ ~ 1.0 0.9
""",
    )

    write_text(
        DP / f"data/{NS}/function/altar/spawn_victory_altar.mcfunction",
        f"""
# Called automatically when any of the 20 Bosses is defeated!
# Places a glowing Boss Forge Altar pedestal at the Boss's death spot (skip if an Altar already exists within 4b)
execute align xyz positioned ~0.5 ~ ~0.5 unless entity @e[type=marker,tag=tm.forge_altar,distance=..4] run function {NS}:altar/spawn_victory_altar_exec
""",
    )

    write_text(
        DP / f"data/{NS}/function/altar/spawn_victory_altar_exec.mcfunction",
        f"""
execute if block ~ ~ ~ #minecraft:replaceable run setblock ~ ~ ~ minecraft:chiseled_polished_blackstone
execute unless block ~ ~ ~ #{NS}:altar_bases if block ~ ~1 ~ #minecraft:replaceable run setblock ~ ~1 ~ minecraft:chiseled_polished_blackstone
execute if block ~ ~ ~ #{NS}:altar_bases positioned ~ ~1.0 ~ run function {NS}:altar/place_entities
execute unless block ~ ~ ~ #{NS}:altar_bases if block ~ ~1 ~ #{NS}:altar_bases positioned ~ ~2.0 ~ run function {NS}:altar/place_entities
tag @n[type=marker,tag=tm.forge_altar,distance=..2.5] add tm.altar_victory
""",
    )

    write_text(
        DP / f"data/{NS}/function/altar/scan_core_nearby.mcfunction",
        f"""
# Only runs when dropped items exist within 6 blocks of a player (once per second)
execute as @e[type=item,distance=..6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:item":"forge_altar_core"}}}}}}}}] at @s if block ~ ~-0.35 ~ #{NS}:altar_bases run function {NS}:altar/activate_from_core
""",
    )

    write_text(
        DP / f"data/{NS}/function/altar/activate_from_core.mcfunction",
        f"""
# Triggered when a player tosses Forge Altar Core onto Smithing Table / Lodestone / Chiseled Polished Blackstone
execute align xyz positioned ~0.5 ~0.65 ~0.5 unless entity @e[type=marker,tag=tm.forge_altar,distance=..2] run function {NS}:altar/activate_from_core_exec
""",
    )

    write_text(
        DP / f"data/{NS}/function/altar/activate_from_core_exec.mcfunction",
        f"""
function {NS}:altar/consume_one
execute positioned ~ ~0.35 ~ run function {NS}:altar/place_entities
tellraw @a[distance=..16] [{{"text":"✦ [BÀN TẾ RÈN THẦN BINH] ","color":"gold","bold":true}},{{"text":"Đã kích hoạt Bàn Tế Rèn 3D! Ném ","color":"gray"}},{{"text":"Sách (Book)","color":"light_purple","bold":true}},{{"text":" lên Bàn Tế sau khi hạ Boss để nhận ","color":"gray"}},{{"text":"Thần Binh Cổ Thư","color":"yellow","bold":true}},{{"text":", hoặc ném Vũ Khí Nền + Chiến Lợi Phẩm Boss để rèn!","color":"gray"}}]
""",
    )

    write_text(
        DP / f"data/{NS}/function/altar/break.mcfunction",
        f"""
# Clean up Altar if the pedestal block underneath is broken
kill @e[type=item_display,tag=tm.forge_altar_disp,distance=..1.8]
loot spawn ~ ~0.2 ~ loot {NS}:item/forge_altar_core
playsound minecraft:block.beacon.deactivate player @a[distance=..20] ~ ~ ~ 0.9 1.1
particle minecraft:smoke ~ ~0.3 ~ 0.4 0.3 0.4 0.05 16 force
kill @s
""",
    )

    write_text(
        DP / f"data/{NS}/function/altar/tick.mcfunction",
        f"""
# Unified marker tick for Boss Forge Altar (super lightweight!)
execute unless block ~ ~-0.6 ~ #{NS}:altar_bases run function {NS}:altar/break
execute if block ~ ~-0.6 ~ #{NS}:altar_bases as @n[type=item_display,tag=tm.forge_altar_disp,distance=..1.5] at @s run tp @s ~ ~ ~ ~4 ~
execute if block ~ ~-0.6 ~ #{NS}:altar_bases if score #tick tm.clock matches 0 run particle minecraft:enchant ~ ~0.55 ~ 0.45 0.25 0.45 0.02 3 normal
execute if block ~ ~-0.6 ~ #{NS}:altar_bases if entity @e[type=item,distance=..1.6] run function {NS}:altar/check_items
""",
    )

    write_text(
        DP / f"data/{NS}/function/altar/try_codex.mcfunction",
        f"""
# Transform tossed Book into Thần Binh Cổ Thư (Forge Codex) — Stellarity Endonomicon style!
scoreboard players set #can_codex tm.misc 0
execute if entity @s[tag=tm.altar_victory] run scoreboard players set #can_codex tm.misc 1
execute if entity @p[distance=..10,advancements={{{NS}:boss_hunter/root=true}}] run scoreboard players set #can_codex tm.misc 1
execute if entity @n[type=item,distance=..1.6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:item":"blank_codex_book"}}}}}}}}] run scoreboard players set #can_codex tm.misc 1
execute if score #can_codex tm.misc matches 1 run function {NS}:altar/craft_codex
execute if score #can_codex tm.misc matches 0 unless entity @e[type=item,distance=..1.6,tag=tm.codex_warned] run function {NS}:altar/codex_locked_notice
""",
    )

    write_text(
        DP / f"data/{NS}/function/altar/codex_locked_notice.mcfunction",
        """
tag @n[type=item,distance=..1.6,nbt={Item:{id:"minecraft:book"}}] add tm.codex_warned
playsound minecraft:block.note_block.bass player @a[distance=..12] ~ ~ ~ 0.8 0.7
tellraw @a[distance=..12] [{"text":"✦ [Bàn Tế Rèn] ","color":"light_purple","bold":true},{"text":"Hãy hạ gục ít nhất 1 Boss 3D (hoặc ném Sách Ấn Ký Trống rơi từ Boss) để khai mở Thần Binh Cổ Thư!","color":"gray"}]
""",
    )

    write_text(
        DP / f"data/{NS}/function/altar/craft_codex.mcfunction",
        f"""
scoreboard players set #altar_crafted tm.misc 1
tag @e[type=item,distance=..2.2] add tm.altar_old
execute as @n[type=item,distance=..1.6,nbt={{Item:{{id:"minecraft:book"}}}}] run function {NS}:altar/consume_one
loot spawn ~ ~0.35 ~ loot {NS}:item/forge_codex
execute as @n[type=item,distance=..1.5,tag=!tm.altar_old] run data merge entity @s {{Motion:[0.0,0.32,0.0],Invulnerable:1b,Glowing:1b,PickupDelay:12s}}
tag @e[type=item,distance=..2.5,tag=tm.altar_old] remove tm.altar_old
particle minecraft:enchant ~ ~0.6 ~ 0.6 0.6 0.6 0.15 45 force
particle minecraft:end_rod ~ ~0.5 ~ 0.5 0.5 0.5 0.1 24 force
playsound minecraft:block.enchantment_table.use player @a[distance=..20] ~ ~ ~ 1.2 1.0
playsound minecraft:ui.toast.challenge_complete player @a[distance=..20] ~ ~ ~ 0.8 1.2
tellraw @a[distance=..16] [{{"text":"📖 [THẦN BINH CỔ THƯ] ","color":"gold","bold":true}},{{"text":"Bàn Tế đã khai ấn quyển ","color":"gray"}},{{"text":"Thần Binh Cổ Thư","color":"yellow","bold":true}},{{"text":" — mở đọc trọn bộ công thức rèn 24 Thần Binh 3D!","color":"gray"}}]
""",
    )

    # Dispatch check_items + 20 World-Space Altar Crafting recipes!
    altar_checks = [
        "# Check tossed Book (Codex) or any of the 20 Boss Trophy + Base Weapon recipes!",
        "scoreboard players set #altar_crafted tm.misc 0",
        f'execute if score #altar_crafted tm.misc matches 0 if entity @e[type=item,distance=..1.6,nbt={{Item:{{id:"minecraft:book"}}}}] run function {NS}:altar/try_codex',
    ]
    for boss_id, w in boss_to_weapon.items():
        wid = w["id"]
        req_main = (
            "minecraft:shield"
            if w["base"] == "minecraft:shield"
            else ("minecraft:diamond_axe" if w["base"] == "minecraft:diamond_axe"
                  else ("minecraft:netherite_axe" if w["base"] == "minecraft:netherite_axe"
                        else ("minecraft:netherite_sword" if w["base"] == "minecraft:netherite_sword"
                              else "minecraft:diamond_sword")))
        )
        altar_checks.append(
            f'execute if score #altar_crafted tm.misc matches 0 '
            f'if entity @e[type=item,distance=..1.6,nbt={{Item:{{id:"{req_main}"}}}}] '
            f'if entity @e[type=item,distance=..1.6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:item":"trophy_{boss_id}"}}}}}}}}] '
            f'run function {NS}:altar/craft_{boss_id}'
        )
        write_text(
            DP / f"data/{NS}/function/altar/craft_{boss_id}.mcfunction",
            f"""
# World-Space Altar Forge: {req_main} + trophy_{boss_id} -> {w['name']} (Preserves Enchantments!)
scoreboard players set #altar_crafted tm.misc 1
data remove storage {NS}:altar saved_enchants
execute store success score #has_ench tm.misc run data modify storage {NS}:altar saved_enchants set from entity @n[type=item,distance=..1.6,nbt={{Item:{{id:"{req_main}"}}}}] Item.components."minecraft:enchantments"
tag @e[type=item,distance=..2.2] add tm.altar_old
execute as @n[type=item,distance=..1.6,nbt={{Item:{{id:"{req_main}"}}}}] run function {NS}:altar/consume_one
execute as @n[type=item,distance=..1.6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:item":"trophy_{boss_id}"}}}}}}}}] run function {NS}:altar/consume_one
loot spawn ~ ~0.35 ~ loot {NS}:item/weapon/{wid}
execute as @n[type=item,distance=..1.5,tag=!tm.altar_old] run function {NS}:altar/post_spawn_merge
tag @e[type=item,distance=..2.5,tag=tm.altar_old] remove tm.altar_old
particle minecraft:totem_of_undying ~ ~0.6 ~ 0.6 0.6 0.6 0.16 50 force
particle minecraft:end_rod ~ ~0.5 ~ 0.5 0.5 0.5 0.1 25 force
playsound minecraft:block.smithing_table.use player @a[distance=..24] ~ ~ ~ 1.3 0.85
playsound minecraft:ui.toast.challenge_complete player @a[distance=..24] ~ ~ ~ 0.9 1.15
tellraw @a[distance=..18] [{{"text":"✦ [BÀN TẾ RÈN 3D] ","color":"gold","bold":true}},{{"text":"Đã rèn thành công ","color":"gray"}},{{"text":"{w['name']}","color":"{w['color']}","bold":true}},{{"text":" (giữ nguyên toàn bộ Phù Phép)!","color":"green"}}]
""",
        )
    write_text(DP / f"data/{NS}/function/altar/check_items.mcfunction", "\n".join(altar_checks))

    # 5. 16 Artifacts & Relics
    for art in ARTIFACTS:
        aid = art["id"]
        comps: dict = {
            "minecraft:item_name": {"text": art["name"], "color": art["color"], "bold": True},
            "minecraft:max_stack_size": 1,
            "minecraft:rarity": "rare",
            "minecraft:enchantment_glint_override": True,
            "minecraft:unbreakable": {},
            "minecraft:tooltip_display": {"hidden_components": ["minecraft:unbreakable"]},
            "minecraft:custom_data": {
                f"{NS}:item": f"artifact_{aid}",
                f"{NS}:is_artifact": True,
                f"{NS}:curio_slot": art["slot"],
            },
        }
        if art["model"]:
            comps["minecraft:item_model"] = art["model"]
        if art["slot"] == "head":
            comps["minecraft:equippable"] = {"slot": "head"}

        write_json(
            DP / f"data/{NS}/loot_table/item/artifact/{aid}.json",
            {
                "pools": [
                    {
                        "rolls": 1,
                        "entries": [
                            {
                                "type": "minecraft:item",
                                "name": art["base"],
                                "modifier": [
                                    {"type": "minecraft:set_components", "components": comps},
                                    {
                                        "type": "minecraft:set_lore",
                                        "entity": "this",
                                        "mode": "replace_all",
                                        "lore": [
                                            {"text": f"Cổ Vật / Phụ Kiện ({art['slot'].upper()})", "color": "gold", "italic": False},
                                            {"text": art["desc"], "color": "gray", "italic": False},
                                            {"text": "Đeo trực tiếp hoặc gắn vào 6 Ô /trip curios", "color": "aqua", "italic": True},
                                        ],
                                    },
                                    {"type": "minecraft:set_attributes", "modifiers": art["attrs"]},
                                ],
                            }
                        ],
                    }
                ]
            },
        )

    write_json(
        DP / f"data/{NS}/loot_table/item/artifact/random_artifact.json",
        {
            "pools": [
                {
                    "rolls": 1,
                    "entries": [
                        {"type": "minecraft:loot_table", "value": f"{NS}:item/artifact/{a['id']}", "weight": 1}
                        for a in ARTIFACTS
                    ],
                }
            ]
        },
    )

    print(
        f"[OK] Step 5 v2 built: {ench_count} zero-tick _technical enchantments + "
        f"{shield_count} zero-tick shield counters = {len(PASSIVES)} unique abilities "
        f"for {len(WEAPONS)} 3D Boss weapons/shields, {len(boss_to_weapon)} forge recipes, {len(ARTIFACTS)} Artifacts!"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
