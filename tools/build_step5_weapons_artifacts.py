#!/usr/bin/env python3
"""
Step 5 Builder (V2 — Stellarity 6.0.1 & Incendium 5.5.4 Ecosystem Rebalance)
"24 Phần Thưởng Boss Độc Bản" (12 Sidegrade Weapons/Shields + 4 Right-Click Active Focuses
+ 5 Offhand/Curios Boss Relics + 1 Heavy Tank Armor + 1 Blood Siphon Fist/Gauntlet
+ 1 Party-Support Bow) + 16 Artifacts/Relics (MC 26.3).

V2 Design Principles (aligned with `TRIP_MONOGATARI_REWORK_VU_KHI_VA_CAN_BANG_V2_STELLARITY.md`):
1. Balance alongside real Stellarity 6.0.1 & Incendium 5.5.4 stats (never obsolete End gear).
2. Eliminate broken mechanics: NO permanent 100% armor pierce on regular hits, NO infinite
   Regen per hit, NO Boss-breaking execute (strictly non-boss max_health <= 60; Bosses take
   stagger instead), NO per-arrow AoE on Freya Bow, NO 1.5s party-heal shield competing with
   Starstruck Shield, and max 1 primary + 1 secondary effect per item.
3. True variety: Distinct mechanical identities — delayed 3D/particle telegraphs (Redstone Mine,
   Sunbreak Crater, Plague Bell, Primal Reactor Core with self-overheat risk), combo bursts,
   gametime-gated active Focuses with native `minecraft:use_cooldown`, Heavy Armor, and
   Curios-compatible Boss Relics.
4. Zero-lag datapack architecture: uses `minecraft.used:warped_fungus_on_a_stick` scoreboard,
   unified `tm.marker` telegraphs (`tm.wp_telegraph`), and gametime cooldowns (`tm.wp_cd`,
   `tm.shield_cd`, `tm.soul_cd`, `tm.relic_cd`). Zero changes to `stellarity:*` namespace.
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
DP = ROOT / "datapack" / "trip_monogatari"
NS = "trip_monogatari"

ENEMY_AOE = f"type=!#{NS}:invalid_targets,type=!player"


def cd_check_calls(score_obj: str, ticks: int, target_fn: str) -> list[str]:
    """Generate gametime-based cooldown gate helper commands inside a passive/trigger function."""
    return [
        "execute store result score #now tm.misc run time query gametime",
        "scoreboard players set #cd_ok tm.misc 0",
        "execute unless score @p[distance=..8] " + score_obj + " matches 1.. run scoreboard players set #cd_ok tm.misc 1",
        "scoreboard players operation #diff tm.misc = #now tm.misc",
        "scoreboard players operation #diff tm.misc -= @p[distance=..8] " + score_obj,
        f"execute if score #diff tm.misc matches {ticks}.. run scoreboard players set #cd_ok tm.misc 1",
        f"execute if score #cd_ok tm.misc matches 1 run function {NS}:{target_fn}",
    ]


# ==============================================================================
# ABILITY DEFINITIONS (Zero-Tick _technical Enchants + 2 Shields)
# Note: Armor, Offhand Relics, and Right-Click Focuses are handled via native
# attributes, 1s offhand pulse / kill advancement, and use_cooldown right-click!
# ==============================================================================
PASSIVES: dict[str, dict] = {
    # --- 1. TIER 1: MIMIC DAGGER (Treasure Hunter / Marking — NO infinite Regen!) ---
    "mimic_golden_greed": {
        "kind": "melee",
        "trigger_label": "Đánh Dấu & Combo 4 (4s CD)",
        "name": "Tham Lam Săn Kho Báu",
        "color": "#F59E0B",
        "desc": "Đánh dấu mục tiêu (Glowing 5s). Đòn 4 (4s CD): +2.5 Phép, ban Luck II (8s) & 20% rơi thưởng Hạt Vàng!",
        "cmds": [
            "particle minecraft:wax_on ~ ~1 ~ 0.3 0.4 0.3 0.08 8 force",
            "effect give @s minecraft:glowing 5 0 true",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            *cd_check_calls("tm.wp_cd", 80, "item/passive/sub_mimic_chomp_gate"),
        ],
        "sub_funcs": {
            "sub_mimic_chomp_gate": [
                f"execute if score @p[distance=..7] tm.combo matches 4.. run function {NS}:item/passive/sub_mimic_chomp",
            ],
            "sub_mimic_chomp": [
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "execute store result score @p[distance=..7] tm.wp_cd run time query gametime",
                "particle minecraft:wax_on ~ ~1 ~ 0.6 0.6 0.6 0.1 18 force",
                "playsound minecraft:entity.evoker_fangs.attack player @a[distance=..16] ~ ~ ~ 0.65 1.35",
                f"damage @s 2.5 {NS}:rpg_magic",
                "effect give @p[distance=..7] minecraft:luck 8 1 true",
                "execute store result score #gold tm.misc run random value 1..100",
                'execute if score #gold tm.misc matches 1..20 run summon minecraft:item ~ ~0.6 ~ {Item:{id:"minecraft:gold_nugget",count:1}}',
            ],
        },
    },

    # --- 2. TIER 2: ROYAL GUARD TYR SHIELD (Steady Phalanx Tank Shield — 3s CD) ---
    "tyr_phalanx_counter": {
        "kind": "shield",
        "cd_ticks": 60,
        "trigger_label": "Đỡ Đòn Khiên (3s CD)",
        "name": "Phản Xung Phalanx",
        "color": "#FACC15",
        "desc": "Đỡ đòn (3s CD) phóng xung chấn 3.5b gây 3.0 Phép + Slowness I (2.5s) & ban Kháng Thương I (2s).",
        "cmds": [
            "particle minecraft:sweep_attack ~ ~1 ~ 1.2 0.3 1.2 0 4 force",
            "particle minecraft:crit ~ ~1 ~ 1.4 0.5 1.4 0.15 20 force",
            "playsound minecraft:item.shield.block player @a[distance=..16] ~ ~ ~ 1.0 0.85",
            f"execute as @e[{ENEMY_AOE},distance=..3.5] run effect give @s minecraft:slowness 3 0 true",
            f"execute as @e[{ENEMY_AOE},distance=..3.5] run damage @s 3.0 {NS}:rpg_magic",
            "effect give @s minecraft:resistance 2 0 true",
        ],
    },

    # --- 3. TIER 2: WITCH SISTERS COVEN STAFF (Deterministic 3-Step Melee Curse Rotation!) ---
    "witch_coven_cauldron": {
        "kind": "melee",
        "trigger_label": "Luân Phiên 3 Chị Em",
        "name": "Tam Nguyền Cận Chiến",
        "color": "#C084FC",
        "desc": "Xoay vòng 3 lời nguyền qua nhịp đánh (khác Sách Phép Stellarity): 1=Kaidaia (Wither 3s) → 2=Malificaia (Độc 3s) → 3=Sylvanaia (Slow II + 2.5 Phép)!",
        "cmds": [
            "particle minecraft:witch ~ ~1 ~ 0.45 0.45 0.45 0.06 14 force",
            "playsound minecraft:entity.witch.throw player @a[distance=..16] ~ ~ ~ 0.5 1.2",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            "execute if score @p[distance=..7] tm.combo matches 4.. run scoreboard players set @p[distance=..7] tm.combo 1",
            f"execute if score @p[distance=..7] tm.combo matches 1 run function {NS}:item/passive/sub_witch_kaidaia",
            f"execute if score @p[distance=..7] tm.combo matches 2 run function {NS}:item/passive/sub_witch_malificaia",
            f"execute if score @p[distance=..7] tm.combo matches 3 run function {NS}:item/passive/sub_witch_sylvanaia",
        ],
        "sub_funcs": {
            "sub_witch_kaidaia": [
                "particle minecraft:smoke ~ ~1 ~ 0.35 0.4 0.35 0.03 8 force",
                "effect give @s minecraft:wither 3 0 true",
            ],
            "sub_witch_malificaia": [
                "particle minecraft:crimson_spore ~ ~1 ~ 0.35 0.4 0.35 0.04 10 force",
                "effect give @s minecraft:poison 3 0 true",
            ],
            "sub_witch_sylvanaia": [
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "particle minecraft:snowflake ~ ~1 ~ 0.45 0.5 0.45 0.05 14 force",
                "effect give @s minecraft:slowness 3 1 true",
                f"damage @s 2.5 {NS}:rpg_magic",
            ],
        },
    },

    # --- 4. TIER 2: GRIMGAR BERSERKER AXE (True Low-HP Risk/Reward Tradeoff!) ---
    "grimgar_warlord_rage": {
        "kind": "melee",
        "trigger_label": "Cuồng Chiến (<=7 Tim · 4s CD)",
        "name": "Cuồng Chiến Đổi Máu",
        "color": "#D97706",
        "desc": "Gây Mining Fatigue I (2.5s). Khi HP người cầm <= 14 (<=7 Tim · 4s CD): bùng Cuồng Nộ +3.0 Phép & ban Strength I (3s)!",
        "cmds": [
            "particle minecraft:angry_villager ~ ~1.2 ~ 0.35 0.3 0.35 0.04 4 force",
            "effect give @s minecraft:mining_fatigue 3 0 true",
            "execute store result score #whp tm.misc run data get entity @p[distance=..7] Health 1",
            *cd_check_calls("tm.wp_cd", 80, "item/passive/sub_grimgar_gate"),
        ],
        "sub_funcs": {
            "sub_grimgar_gate": [
                f"execute if score #whp tm.misc matches 1..14 run function {NS}:item/passive/sub_grimgar_rage",
            ],
            "sub_grimgar_rage": [
                "execute store result score @p[distance=..7] tm.wp_cd run time query gametime",
                "particle minecraft:crit ~ ~1 ~ 0.8 0.8 0.8 0.15 24 force",
                "playsound minecraft:entity.ravager.roar player @a[distance=..20] ~ ~ ~ 0.45 1.2",
                f"damage @s 3.0 {NS}:rpg_magic",
                "effect give @p[distance=..7] minecraft:strength 3 0 true",
            ],
        },
    },

    # --- 5. TIER 2: REDSTONE GOLEM HAMMER (Delayed 1.0s Telegraphed Redstone Mine — Distinct from Fluffy Hammer!) ---
    "redstone_core_overload": {
        "kind": "melee",
        "trigger_label": "Đặt Mìn Hẹn Giờ 1s (5s CD)",
        "name": "Mìn Lõi Redstone",
        "color": "#EF4444",
        "desc": "Nặng nhưng chắc chắn: Đòn 3 (5s CD) gài Mìn Redstone tại chân mục tiêu — nháy vòng cảnh báo 1.0s rồi nổ 3.5b (+4.0 Phép & Slowness II 2.5s)!",
        "cmds": [
            "particle minecraft:flame ~ ~1 ~ 0.35 0.35 0.35 0.03 8 force",
            "playsound minecraft:entity.iron_golem.attack player @a[distance=..16] ~ ~ ~ 0.5 1.05",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            *cd_check_calls("tm.wp_cd", 100, "item/passive/sub_redstone_gate"),
        ],
        "sub_funcs": {
            "sub_redstone_gate": [
                f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_redstone_mine",
            ],
            "sub_redstone_mine": [
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "execute store result score @p[distance=..7] tm.wp_cd run time query gametime",
                'summon minecraft:marker ~ ~0.1 ~ {Tags:["tm.marker","tm.wp_telegraph","tm.wp_mine","smithed.entity"]}',
                "scoreboard players set @n[type=minecraft:marker,tag=tm.wp_mine,distance=..1] tm.vfx_ttl 20",
                "playsound minecraft:block.lever.click player @a[distance=..20] ~ ~ ~ 1.1 1.4",
            ],
        },
    },

    # --- 6. TIER 3: MAGNETRON MJOLNIR (Magnetic Pull + Controlled Lightning Combo 3 · 5s CD) ---
    "magnetron_polarity_storm": {
        "kind": "melee",
        "trigger_label": "Hút Từ & Sét Combo 3 (5s CD)",
        "name": "Từ Trường Lôi Đình",
        "color": "#3B82F6",
        "desc": "Đánh dấu Glowing (4s). Đòn 3 (5s CD): hút quái trong 4.0b về tâm rồi giáng 1 tia Sét chuẩn xác (+4.0 Phép AoE 3.5b)!",
        "cmds": [
            "particle minecraft:electric_spark ~ ~1 ~ 0.35 0.5 0.35 0.08 10 force",
            "effect give @s minecraft:glowing 4 0 true",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            *cd_check_calls("tm.wp_cd", 100, "item/passive/sub_magnetron_gate"),
        ],
        "sub_funcs": {
            "sub_magnetron_gate": [
                f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_magnetron_storm",
            ],
            "sub_magnetron_storm": [
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "execute store result score @p[distance=..7] tm.wp_cd run time query gametime",
                "tag @s add tm.vortex_center",
                "particle minecraft:electric_spark ~ ~1 ~ 1.8 0.9 1.8 0.18 36 force",
                "playsound minecraft:entity.lightning_bolt.thunder player @a[distance=..24] ~ ~ ~ 0.7 1.35",
                f"execute as @e[{ENEMY_AOE},tag=!tm.vortex_center,distance=0.5..4.0] at @s facing entity @n[tag=tm.vortex_center] feet run tp @s ^ ^0.1 ^0.95",
                "summon minecraft:lightning_bolt ~ ~ ~",
                f"execute as @e[{ENEMY_AOE},distance=..3.5] run damage @s 4.0 {NS}:rpg_magic",
                "tag @s remove tm.vortex_center",
            ],
        },
    },

    # --- 7. TIER 3: BLAZING DEVIL GREATAXE (Single-Target Burning Sear — Zero AoE Spam!) ---
    "devil_brimstone_nova": {
        "kind": "melee",
        "trigger_label": "Thiêu Đốt & Trừng Phạt (3.5s CD)",
        "name": "Trừng Phạt Lưu Huỳnh",
        "color": "#EA580C",
        "desc": "Thiêu cháy đơn mục tiêu (4s). Chém trúng kẻ đang bốc cháy (3.5s CD): kích nổ tia lửa đơn mục tiêu +2.5 Phép!",
        "cmds": [
            "particle minecraft:flame ~ ~1 ~ 0.35 0.45 0.35 0.05 12 force",
            "execute store result score #onfire tm.misc run data get entity @s Fire 1",
            "data modify entity @s Fire set value 80s",
            *cd_check_calls("tm.wp_cd", 70, "item/passive/sub_devil_gate"),
        ],
        "sub_funcs": {
            "sub_devil_gate": [
                f"execute if score #onfire tm.misc matches 1.. run function {NS}:item/passive/sub_devil_sear",
            ],
            "sub_devil_sear": [
                "execute store result score @p[distance=..7] tm.wp_cd run time query gametime",
                "particle minecraft:lava ~ ~1 ~ 0.45 0.45 0.45 0.08 14 force",
                "playsound minecraft:entity.blaze.shoot player @a[distance=..20] ~ ~ ~ 0.7 0.9",
                f"damage @s 2.5 {NS}:rpg_magic",
            ],
        },
    },

    # --- 8. TIER 3: SHOGUN MURAMASA (Technical 4-Hit Iaido — NO regular-hit armor pierce!) ---
    "shogun_crimson_iaido": {
        "kind": "melee",
        "trigger_label": "Kỹ Thuật Combo 4 (4s CD)",
        "name": "Nhất Kích Cư Hợp",
        "color": "#DC2626",
        "desc": "3 đòn đầu tích thế không xuyên giáp. Đòn 4 (4s CD): tung Nhất Kích Cư Hợp (+4.5 Xuyên Giáp & Speed II 2.5s)!",
        "cmds": [
            "particle minecraft:sweep_attack ~ ~1.1 ~ 0.25 0.15 0.25 0 1 force",
            "playsound minecraft:entity.player.attack.sweep player @a[distance=..16] ~ ~ ~ 0.65 1.35",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            *cd_check_calls("tm.wp_cd", 80, "item/passive/sub_shogun_gate"),
        ],
        "sub_funcs": {
            "sub_shogun_gate": [
                f"execute if score @p[distance=..7] tm.combo matches 4.. run function {NS}:item/passive/sub_shogun_storm",
            ],
            "sub_shogun_storm": [
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "execute store result score @p[distance=..7] tm.wp_cd run time query gametime",
                "particle minecraft:sweep_attack ~ ~1.1 ~ 1.0 0.25 1.0 0 5 force",
                "particle minecraft:crimson_spore ~ ~1 ~ 1.0 0.4 1.0 0.06 20 force",
                "playsound minecraft:entity.player.attack.crit player @a[distance=..20] ~ ~ ~ 0.95 1.0",
                f"damage @s 4.5 {NS}:rpg_pierce",
                "effect give @p[distance=..7] minecraft:speed 3 1 true",
            ],
        },
    },

    # --- 9. TIER 4: THE FORSAKEN SCULK SCYTHE (Primary Scythe — Strictly Non-Boss Execute!) ---
    "forsaken_sonic_execute": {
        "kind": "melee",
        "trigger_label": "Hành Quyết Quái / Stagger Boss (5s CD)",
        "name": "Tiếng Thét Sóng Âm",
        "color": "#6366F1",
        "desc": "Sidegrade Starless Scythe (+0.3 tầm đánh, 5s CD): Hành Quyết quái thường (<=60 MaxHP & <=14 HP) +6.5 Xuyên Giáp + Hấp Thụ; gặp Boss gây Stagger (+3.0 Phép + Slow I)!",
        "cmds": [
            "particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.45 0.3 0.04 10 force",
            "playsound minecraft:entity.warden.attack_impact player @a[distance=..16] ~ ~ ~ 0.6 1.3",
            "execute store result score #maxhp tm.misc run attribute @s minecraft:max_health get 1",
            "execute store result score #hp tm.misc run data get entity @s Health 1",
            *cd_check_calls("tm.wp_cd", 100, "item/passive/sub_forsaken_gate"),
        ],
        "sub_funcs": {
            "sub_forsaken_gate": [
                f"execute if score #maxhp tm.misc matches 1..60 if score #hp tm.misc matches 1..14 run return run function {NS}:item/passive/sub_forsaken_exec",
                f"execute if score #maxhp tm.misc matches 61.. run function {NS}:item/passive/sub_forsaken_stagger",
            ],
            "sub_forsaken_exec": [
                "execute store result score @p[distance=..7] tm.wp_cd run time query gametime",
                "particle minecraft:sonic_boom ~ ~1.1 ~ 0 0 0 0 1 force",
                "particle minecraft:sculk_charge_pop ~ ~1 ~ 0.8 0.8 0.8 0.1 22 force",
                "playsound minecraft:entity.warden.sonic_boom player @a[distance=..24] ~ ~ ~ 0.8 1.2",
                f"damage @s 6.5 {NS}:rpg_pierce",
                "effect give @p[distance=..7] minecraft:absorption 5 0 true",
            ],
            "sub_forsaken_stagger": [
                "execute store result score @p[distance=..7] tm.wp_cd run time query gametime",
                "particle minecraft:sculk_charge_pop ~ ~1.1 ~ 0.6 0.6 0.6 0.08 18 force",
                "playsound minecraft:entity.warden.tendril_clicks player @a[distance=..20] ~ ~ ~ 1.0 0.85",
                "effect give @s minecraft:slowness 2 0 true",
                f"damage @s 3.0 {NS}:rpg_magic",
            ],
        },
    },

    # --- 10. TIER 5: LUXTRUCTOSAURUS SUNBREAK (Sidegrade Great-Burst w/ 0.8s Telegraph!) ---
    "sunbreak_cataclysm": {
        "kind": "melee",
        "trigger_label": "Bùng Nổ Có Báo Trước 0.8s (6s CD)",
        "name": "Nhật Thực Có Báo Trước",
        "color": "#F97316",
        "desc": "Thiêu mục tiêu 4s. Đòn 3 (6s CD): đánh dấu Hố Nắng 0.8s dưới đất rồi bùng nổ 4.0b (+5.5 Phép & Fire Resistance 5s)!",
        "cmds": [
            "particle minecraft:flame ~ ~1 ~ 0.35 0.45 0.35 0.05 10 force",
            "data modify entity @s Fire set value 80s",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            *cd_check_calls("tm.wp_cd", 120, "item/passive/sub_sunbreak_gate"),
        ],
        "sub_funcs": {
            "sub_sunbreak_gate": [
                f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_sunbreak_burst",
            ],
            "sub_sunbreak_burst": [
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "execute store result score @p[distance=..7] tm.wp_cd run time query gametime",
                'summon minecraft:marker ~ ~0.1 ~ {Tags:["tm.marker","tm.wp_telegraph","tm.wp_sunbreak","smithed.entity"]}',
                "scoreboard players set @n[type=minecraft:marker,tag=tm.wp_sunbreak,distance=..1] tm.vfx_ttl 16",
                "playsound minecraft:item.firecharge.use player @a[distance=..22] ~ ~ ~ 1.0 0.8",
                "effect give @p[distance=..7] minecraft:fire_resistance 5 0 true",
            ],
        },
    },

    # --- 11. TIER 4: AEGIR OCEAN TRIDENT (Distinct Hydro-Pressure Sidegrade to Sandstorm Trident!) ---
    "aegir_stormtide": {
        "kind": "trident",
        "trigger_label": "Thủy Áp & Nước (4s CD)",
        "name": "Áp Suất Hải Thần",
        "color": "#0EA5E9",
        "desc": "Sidegrade Sandstorm Trident (4s CD): +2.5 Phép (+2.0 thêm nếu bạn/mục tiêu đang chạm nước hoặc trời mưa!) & ban Dolphin's Grace + Conduit Power (4s).",
        "cmds": [
            "particle minecraft:splash ~ ~1 ~ 0.45 0.45 0.45 0.14 16 force",
            *cd_check_calls("tm.wp_cd", 80, "item/passive/sub_aegir_pressure"),
        ],
        "sub_funcs": {
            "sub_aegir_pressure": [
                "execute store result score @p[distance=..28] tm.wp_cd run time query gametime",
                "particle minecraft:bubble_pop ~ ~1 ~ 0.7 0.6 0.7 0.1 20 force",
                "playsound minecraft:item.trident.thunder player @a[distance=..20] ~ ~ ~ 0.55 1.35",
                f"damage @s 2.5 {NS}:rpg_magic",
                "execute if entity @s[nbt={InWater:1b}] run damage @s 2.0 trip_monogatari:rpg_magic",
                "execute at @p[distance=..28] if block ~ ~ ~ minecraft:water run damage @s 2.0 trip_monogatari:rpg_magic",
                "effect give @p[distance=..28] minecraft:dolphins_grace 4 0 true",
                "effect give @p[distance=..28] minecraft:conduit_power 4 0 true",
            ],
        },
    },

    # --- 12. TIER 3: MEDUSA CONTROL SHIELD (1 PrimaryPetrify CC — 6s CD!) ---
    "medusa_petrify_gaze": {
        "kind": "shield",
        "cd_ticks": 120,
        "trigger_label": "Đỡ Đòn Hóa Đá (6s CD)",
        "name": "Ánh Nhìn Hóa Đá",
        "color": "#22C55E",
        "desc": "Khiên khống chế (6s CD): đỡ đòn thành công hóa đá quái trong 4.0b bằng Slowness III (2.5s) & +2.5 Phép.",
        "cmds": [
            "particle minecraft:happy_villager ~ ~1.2 ~ 1.6 0.5 1.6 0.08 24 force",
            "playsound minecraft:block.deepslate.break player @a[distance=..16] ~ ~ ~ 1.1 0.75",
            f"execute as @e[{ENEMY_AOE},distance=..4.0] run effect give @s minecraft:slowness 3 2 true",
            f"execute as @e[{ENEMY_AOE},distance=..4.0] run damage @s 2.5 {NS}:rpg_magic",
        ],
    },

    # --- 13. TIER 3: WARPED MOSCO GAUNTLETS (Limited Blood Siphon — NO infinite Regen!) ---
    "mosco_blood_frenzy": {
        "kind": "melee",
        "trigger_label": "Găng Hấp Huyết (6s CD)",
        "name": "Hút Huyết Có Giới Hạn",
        "color": "#14B8A6",
        "desc": "Găng tay tốc độ cao (-0.25 tầm đánh): Đòn 3 (6s CD) hút sinh lực (+2.0 Phép & hồi đúng 4 HP — KHÔNG Regen vô hạn!).",
        "cmds": [
            "particle minecraft:crimson_spore ~ ~1 ~ 0.35 0.45 0.35 0.04 10 force",
            "scoreboard players add @p[distance=..7] tm.combo 1",
            *cd_check_calls("tm.wp_cd", 120, "item/passive/sub_mosco_gate"),
        ],
        "sub_funcs": {
            "sub_mosco_gate": [
                f"execute if score @p[distance=..7] tm.combo matches 3.. run function {NS}:item/passive/sub_mosco_frenzy",
            ],
            "sub_mosco_frenzy": [
                "scoreboard players set @p[distance=..7] tm.combo 0",
                "execute store result score @p[distance=..7] tm.wp_cd run time query gametime",
                "particle minecraft:heart ~ ~1.7 ~ 0.35 0.25 0.35 0.05 4 force",
                "playsound minecraft:entity.phantom.bite player @a[distance=..20] ~ ~ ~ 0.6 1.25",
                f"damage @s 2.0 {NS}:rpg_magic",
                "effect give @p[distance=..7] minecraft:instant_health 1 0 true",
            ],
        },
    },

    # --- 14. TIER 3: FREYA SUPPORT BOW (NO per-arrow AoE! Party Support & Marking!) ---
    "freya_starfall": {
        "kind": "bow",
        "trigger_label": "Cung Hỗ Trợ Party (4s CD)",
        "name": "Dấu Ấn Thiên Giới",
        "color": "#38BDF8",
        "desc": "Khác hoàn toàn Sharanga/Clockwork (4s CD): Tên trúng đích đánh dấu Glowing (6s) + Weakness I (4s) & tăng Tốc Độ I (4s) cho đồng đội 8b!",
        "cmds": [
            "particle minecraft:end_rod ~ ~1.2 ~ 0.7 0.5 0.7 0.04 14 force",
            *cd_check_calls("tm.wp_cd", 80, "item/passive/sub_freya_mark"),
        ],
        "sub_funcs": {
            "sub_freya_mark": [
                "execute store result score @p[distance=..48] tm.wp_cd run time query gametime",
                "playsound minecraft:block.amethyst_cluster.break player @a[distance=..24] ~ ~ ~ 0.9 1.45",
                "effect give @s minecraft:glowing 6 0 true",
                "effect give @s minecraft:weakness 4 0 true",
                "effect give @a[distance=..8] minecraft:speed 4 0 true",
            ],
        },
    },
}


# ==============================================================================
# ALL 24 CANONICAL V2 BOSS REWARDS
# Kept exact loot IDs, RP 3D model paths & custom_data so drops/quests never break!
# ==============================================================================
WEAPONS = [
    # --- TIER 5: LUXTRUCTOSAURUS ---
    {
        "id": "lux_sunbreak_greatsword",
        "boss_id": "luxtructosaurus",
        "category": "weapon",
        "role_label": "Đại Kiếm Lửa Tối Thượng",
        "name": "Đại Kiếm Nhật Thực Sunbreak",
        "color": "#F97316",
        "tier": 5,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/dragonslayingblade",
        "dmg": 10.5,
        "spd": -2.95,
        "passive": "sunbreak_cataclysm",
        "lore": "Rèn từ Mảnh Kiến Tạo Địa Chấn (Luxtructosaurus) — Sidegrade ngang tầm đồ cuối Stellarity.",
        "flavor": "❝ Ngọn lửa đã xóa sổ kỷ nguyên cổ đại nay chờ đúng nhịp để bùng cháy. ❞",
    },

    # --- TIER 4: WORLD / DEEP DUNGEON REWARDS ---
    {
        "id": "forsaken_sculk_scythe",
        "boss_id": "forsaken",
        "category": "weapon",
        "role_label": "Lưỡi Hái Chủ Lực",
        "name": "Lưỡi Hái Hắc Ám The Forsaken",
        "color": "#6366F1",
        "tier": 4,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/sculkscythe",
        "dmg": 9.0,
        "spd": -2.9,
        "reach": 0.3,
        "passive": "forsaken_sonic_execute",
        "lore": "Rèn từ Tinh Chất Hắc Ám (The Forsaken) — Scythe duy nhất của Trip Monogatari.",
        "flavor": "❝ Kẻ yếu bị nuốt bởi sóng âm; Trùm lớn sẽ chao đảo trước tiếng gầm Sculk. ❞",
    },
    {
        "id": "aegir_ocean_trident",
        "boss_id": None,
        "category": "weapon",
        "role_label": "Đinh Ba Thủy Áp",
        "name": "Đinh Ba Hải Thần Aegir (3D)",
        "color": "#06B6D4",
        "tier": 4,
        "base": "minecraft:trident",
        "model": f"{NS}:ranged/aegir_trident",
        "dmg": 8.5,
        "spd": -2.9,
        "passive": "aegir_stormtide",
        "lore": "Chế tạo 3×3 hoặc rơi 20% từ Hullbreaker — mạnh nhất khi giao chiến dưới nước/mưa!",
        "flavor": "❝ Nơi có đại dương và cơn mưa, áp suất của Aegir sẽ nghiền nát mọi giáp sắt. ❞",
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
        "id": "astral_void_blade",
        "boss_id": "void_worm",
        "category": "focus",
        "role_label": "Pháp Khí Dịch Chuyển (10s CD)",
        "use_cd": 10.0,
        "name": "Cầu Dẫn Khe Nứt Void",
        "color": "#A855F7",
        "tier": 4,
        "base": "minecraft:warped_fungus_on_a_stick",
        "model": f"{NS}:focus/void_rift_orb",
        "dmg": None,
        "spd": None,
        "passive": None,
        "ability_title": "Mở Khe Nứt Thực Tại (10s CD)",
        "ability_desc": "Chuột Phải (10s CD): mở khe nứt tím 7b phía trước hút nhẹ quái thường (4.5b) & dịch chuyển lướt 5b theo hướng nhìn!",
        "lore": "Rèn từ Hàm Răng Cự Xà Hư Vô (Void Worm) trên nền Warped Fungus Stick.",
        "flavor": "❝ Không chém xuyên giáp bừa bãi — nó mở ra con đường bước xuyên không gian. ❞",
    },
    {
        "id": "tremor_creation_splitter",
        "boss_id": "tremorzilla",
        "category": "focus",
        "role_label": "Lõi Phóng Xạ (14s CD)",
        "use_cd": 14.0,
        "name": "Lõi Phản Ứng Sơ Khai Tremor",
        "color": "#22C55E",
        "tier": 4,
        "base": "minecraft:warped_fungus_on_a_stick",
        "model": f"{NS}:focus/tremor_reactor_core",
        "dmg": None,
        "spd": None,
        "passive": None,
        "ability_title": "Xả Lò Hạt Nhân 1.0s (14s CD)",
        "ability_desc": "Chuột Phải (14s CD): tụ áp suất 1.0s rồi nổ Sóng Nguyên Tử 5b (+8.0 Phép + Weakness I 4s) — đánh đổi tự dính Quá Nhiệt (Wither I + Slow I 2s)!",
        "lore": "Rèn từ Lõi Phản Ứng Hạt Nhân (Tremorzilla) trên nền Warped Fungus Stick.",
        "flavor": "❝ Năng lượng hủy diệt luôn đòi cái giá từ chính người khai hỏa. ❞",
    },
    {
        "id": "holy_well_aegis",
        "boss_id": None,
        "category": "focus",
        "role_label": "Thánh Ấn Bảo Vệ Party (12s CD)",
        "use_cd": 12.0,
        "name": "Thánh Ấn Hộ Mệnh (3D)",
        "color": "#FDE047",
        "tier": 4,
        "base": "minecraft:warped_fungus_on_a_stick",
        "model": f"{NS}:focus/holy_protective_seal",
        "dmg": None,
        "spd": None,
        "passive": None,
        "ability_title": "Vòng Thánh Quang Hộ Đội (12s CD)",
        "ability_desc": "Chuột Phải (12s CD): dựng vòng Thánh Quang 5b hồi Regen I (4s) + Resistance I (3s) cho đồng đội (không trùng Starstruck Shield!).",
        "lore": "Chế tạo 3×3 hoặc rơi 20% từ Luxtructosaurus & 15% Fair Challenger.",
        "flavor": "❝ Giữ nhịp sống cho cả tổ đội giữa cơn bão tuyệt kỹ Boss. ❞",
        "craft_recipe": {
            "pattern": ["GNG", "DWD", "GDG"],
            "key": {
                "G": "minecraft:gold_block",
                "N": "minecraft:nether_star",
                "D": "minecraft:diamond",
                "W": "minecraft:warped_fungus_on_a_stick",
            },
        },
    },
    {
        "id": "hullbreaker_abyssal_blade",
        "boss_id": "hullbreaker",
        "category": "relic",
        "curio_slot": "necklace",
        "role_label": "Di Vật Thủy Triều (NECKLACE)",
        "name": "Lõi Thủy Triều Vực Thẳm",
        "color": "#06B6D4",
        "tier": 4,
        "base": "minecraft:heart_of_the_sea",
        "model": f"{NS}:relic/abyssal_tide_core",
        "dmg": None,
        "spd": None,
        "passive": None,
        "ability_title": "Ân Huệ Vực Thẳm (Tay Phụ / NECKLACE)",
        "ability_desc": "Đeo ở NECKLACE hoặc Tay Phụ: +4.0 Oxy, +35% Bơi nhanh, +2.0 Độ Cứng Giáp; kích hoạt Dolphin's Grace khi chạm nước.",
        "relic_attrs": [
            {"id": f"{NS}:rel_hull_oxy", "attribute": "minecraft:oxygen_bonus", "amount": 4.0, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:rel_hull_swim", "attribute": "minecraft:water_movement_efficiency", "amount": 0.35, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:rel_hull_tough", "attribute": "minecraft:armor_toughness", "amount": 2.0, "operation": "add_value", "slot": "offhand"},
        ],
        "lore": "Rèn từ Ngọc Trai Vực Thẳm (Hullbreaker) — thay vũ khí trùng để tôn vinh Đinh Ba Aegir!",
        "flavor": "❝ Nhịp thở bất tận của đáy đại dương tăm tối. ❞",
    },

    # --- TIER 3: RAID, NETHER & DUNGEON SIDEGRADES ---
    {
        "id": "shogun_muramasa",
        "boss_id": "master_samurai",
        "category": "weapon",
        "role_label": "Katana Kỹ Thuật (Combo 4)",
        "name": "Yêu Đao Muramasa",
        "color": "#DC2626",
        "tier": 3,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/muramasa",
        "dmg": 7.2,
        "spd": -2.15,
        "passive": "shogun_crimson_iaido",
        "lore": "Rèn từ Ấn Tín Kiếm Thánh (Shogun) — đòi hỏi giữ nhịp 4 đòn để tung Nhất Kích Xuyên Giáp.",
        "flavor": "❝ Bốn nhát chém kỷ luật hơn ngàn vết chém loạn. ❞",
    },
    {
        "id": "hemolymph_bloodedge",
        "boss_id": "warped_mosco",
        "category": "weapon",
        "role_label": "Găng Hấp Huyết Giới Hạn",
        "name": "Găng Tay Huyết Tương Mosco",
        "color": "#14B8A6",
        "tier": 3,
        "base": "minecraft:netherite_sword",
        "model": f"{NS}:weapon/hemolymph_claws",
        "dmg": 6.8,
        "spd": -2.2,
        "reach": -0.25,
        "passive": "mosco_blood_frenzy",
        "lore": "Rèn từ Túi Huyết Thanh Biến Dị (Warped Mosco) — đánh gần (-0.25 tầm) đổi lấy hồi 4 HP mỗi 6s.",
        "flavor": "❝ Áp sát lấy máu đổi máu, nhưng không thể bất tử nhờ tốc đánh. ❞",
    },
    {
        "id": "blazing_demon_greataxe",
        "boss_id": "blazing_devil",
        "category": "weapon",
        "role_label": "Đại Rìu Thiêu Đốt Đơn Mục Tiêu",
        "name": "Đại Rìu Ác Quỷ Địa Ngục",
        "color": "#EA580C",
        "tier": 3,
        "base": "minecraft:netherite_axe",
        "model": f"{NS}:weapon/demonlordsgreataxe",
        "dmg": 10.0,
        "spd": -3.05,
        "passive": "devil_brimstone_nova",
        "lore": "Rèn từ Sừng Ác Quỷ (Blazing Devil) — trừng phạt đơn mục tiêu đang bốc cháy.",
        "flavor": "❝ Chém thẳng vào ngọn lửa — không lan AoE bừa bãi. ❞",
    },
    {
        "id": "magnetron_mjolnir",
        "boss_id": "magnetron",
        "category": "weapon",
        "role_label": "Búa Lôi Từ (Hút & Sét)",
        "name": "Lôi Búa Từ Trường Mjolnir",
        "color": "#3B82F6",
        "tier": 3,
        "base": "minecraft:netherite_axe",
        "model": f"{NS}:weapon/mjolnir",
        "dmg": 9.2,
        "spd": -3.0,
        "passive": "magnetron_polarity_storm",
        "lore": "Rèn từ Lõi Nam Châm (Magnetron) — hút gọn đội hình rồi giáng sét có kiểm soát (5s CD).",
        "flavor": "❝ Khác biệt với Fluffy Hammer: Mjolnir gom từ trường và gọi lôi đình theo nhịp. ❞",
    },
    {
        "id": "marrow_plague_longsword",
        "boss_id": "blighted_marrow",
        "category": "focus",
        "role_label": "Chuông Vùng Dịch (12s CD)",
        "use_cd": 12.0,
        "name": "Chuông Ôn Dịch Blighted",
        "color": "#84CC16",
        "tier": 3,
        "base": "minecraft:warped_fungus_on_a_stick",
        "model": f"{NS}:focus/blighted_plague_bell",
        "dmg": None,
        "spd": None,
        "passive": None,
        "ability_title": "Hồi Chuông Vùng Dịch 1.0s (12s CD)",
        "ability_desc": "Chuột Phải (12s CD): rung chuông đặt Vùng Dịch cảnh báo 1.0s (4.5b) trước mặt → nổ Độc I (4s) + 5.0 Phép tổng cộng (không phá khối)!",
        "lore": "Rèn từ Tủy Xương Ôn Dịch (Blighted Marrow) trên nền Warped Fungus Stick.",
        "flavor": "❝ Tiếng chuông vang lên trước khi làn khói xanh nuốt trọn khu vực. ❞",
    },
    {
        "id": "morbex_magi_scythe",
        "boss_id": "morbex_feared",
        "category": "relic",
        "curio_slot": "ring",
        "role_label": "Ấn Ký Gặt Hồn (RING)",
        "name": "Ấn Ký Gặt Hồn Morbex",
        "color": "#9333EA",
        "tier": 3,
        "base": "minecraft:amethyst_shard",
        "model": f"{NS}:relic/morbex_soul_ring",
        "dmg": None,
        "spd": None,
        "passive": None,
        "ability_title": "Thu Hoạch Mảnh Hồn (10s CD)",
        "ability_desc": "Đeo ở RING hoặc Tay Phụ (+1.0 DMG). Hạ gục mục tiêu (10s CD) thu Mảnh Hồn ban Speed I + Absorption I (5s)!",
        "relic_attrs": [
            {"id": f"{NS}:rel_morbex_dmg", "attribute": "minecraft:attack_damage", "amount": 1.0, "operation": "add_value", "slot": "offhand"},
        ],
        "lore": "Rèn từ Cổ Thư Hắc Ám (Morbex) — nhường vai trò Lưỡi Hái duy nhất cho The Forsaken.",
        "flavor": "❝ Mỗi sinh mạng ngã xuống hóa thành mảnh ngọc nâng bước kẻ săn mồi. ❞",
    },
    {
        "id": "farseer_watcher_claymore",
        "boss_id": "farseer",
        "category": "relic",
        "curio_slot": "necklace",
        "role_label": "Nhãn Cầu Tiên Tri (NECKLACE)",
        "name": "Nhãn Cầu Tiên Tri Farseer",
        "color": "#C084FC",
        "tier": 3,
        "base": "minecraft:flint",
        "forge_base": "minecraft:ender_eye",
        "model": f"{NS}:relic/farseer_oracle_eye",
        "dmg": None,
        "spd": None,
        "passive": None,
        "ability_title": "Soi Điểm Yếu (Mỗi 8s)",
        "ability_desc": "Đeo ở NECKLACE hoặc Tay Phụ (+0.4 Tầm Đánh, +1.5 May Mắn). Cầm Tay Phụ tự đánh dấu Glowing (6s) & Weakness I (4s) mọi quái trong 14b mỗi 8s!",
        "relic_attrs": [
            {"id": f"{NS}:rel_farseer_reach", "attribute": "minecraft:entity_interaction_range", "amount": 0.4, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:rel_farseer_luck", "attribute": "minecraft:luck", "amount": 1.5, "operation": "add_value", "slot": "offhand"},
        ],
        "lore": "Rèn từ Nhãn Cầu Biên Giới (Farseer) — công cụ đọc giao tranh & soi quái ẩn.",
        "flavor": "❝ Biết trước nơi kẻ thù đứng là nửa chiến thắng. ❞",
    },
    {
        "id": "freya_celestial_bow",
        "boss_id": None,
        "category": "weapon",
        "role_label": "Cung Hỗ Trợ Party (4s CD)",
        "name": "Thần Cung Hỗ Trợ Freya (3D)",
        "color": "#38BDF8",
        "tier": 3,
        "base": "minecraft:bow",
        "model": f"{NS}:ranged/freya_bow",
        "dmg": None,
        "spd": None,
        "passive": "freya_starfall",
        "lore": "Chế tạo 3×3 hoặc rơi 20% từ Farseer & Void Worm — không trùng vai trò sát thương với Sharanga.",
        "flavor": "❝ Ánh sao không hủy diệt một mình — nó thắp sáng mục tiêu cho cả tổ đội. ❞",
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
        "id": "medusa_aegis_shield",
        "boss_id": None,
        "category": "shield",
        "role_label": "Khiên Khống Chế (6s CD)",
        "name": "Khiên Hắc Xà Medusa (3D)",
        "color": "#22C55E",
        "tier": 3,
        "base": "minecraft:shield",
        "model": f"{NS}:shield/medusa_shield",
        "dmg": None,
        "spd": None,
        "passive": "medusa_petrify_gaze",
        "lore": "Chế tạo 3×3 hoặc rơi 20% từ Blighted Marrow & The Immortal (+3 Giáp, +25% KB Res).",
        "flavor": "❝ Hóa đá một nhịp đủ để đồng đội lật ngược thế trận. ❞",
        "shield_armor": 3.0,
        "shield_kb": 0.25,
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

    # --- TIER 2: OVERWORLD EARLY-MID & TANK/RELIC REWARDS ---
    {
        "id": "redstone_fuse_hammer",
        "boss_id": "redstone_golem",
        "category": "weapon",
        "role_label": "Búa Đặt Mìn (5s CD)",
        "name": "Chiến Búa Lõi Redstone",
        "color": "#EF4444",
        "tier": 2,
        "base": "minecraft:diamond_axe",
        "model": f"{NS}:weapon/powerfusehammer",
        "dmg": 9.5,
        "spd": -3.15,
        "passive": "redstone_core_overload",
        "lore": "Rèn từ Lõi Lò Redstone (Redstone Golem) — kiểm soát khu vực bằng mìn hẹn giờ 1.0s.",
        "flavor": "❝ Chậm rãi gài mìn, khống chế địa bàn thay vì vung búa mù quáng. ❞",
    },
    {
        "id": "ironclad_counter_gauntlets",
        "boss_id": "mega_knight",
        "category": "relic",
        "curio_slot": "hands",
        "role_label": "Găng Phản Công (HANDS · 10s CD)",
        "name": "Bao Tay Thiết Kỵ",
        "color": "#38BDF8",
        "tier": 2,
        "base": "minecraft:iron_ingot",
        "model": f"{NS}:relic/ironclad_counter_gauntlets",
        "dmg": None,
        "spd": None,
        "passive": None,
        "ability_title": "Thiết Giáp Tích Chấn → Phản Chấn Thiết Kỵ (10s CD)",
        "ability_desc": "Đeo ở ô HANDS (/trip curios). Nhận đòn hợp lệ từ quái/Boss tích Chấn Lực (tối đa 3 tầng, tồn tại 10s, tối đa 1 tầng/1.5s mỗi kẻ địch). Đủ 3 tầng: đòn cận chiến kế tiếp gây +3.0 Phép mục tiêu chính & sóng phản chấn 3b (+2.0 Phép + đẩy nhẹ tối đa 3 mục tiêu phụ, không choáng/ngắt phase Boss, hồi chiêu 10s).",
        "relic_attrs": [],
        "lore": "Rèn từ Huy Hiệu Thiết Giáp (Mega Knight) trên nền Thỏi Sắt — chuyển từ giáp nặng sang lối chơi chịu đòn & phản công.",
        "flavor": "❝ Chịu ba đòn thép, trả một nhịp chấn động. ❞",
    },
    {
        "id": "grimgar_demonic_cleaver",
        "boss_id": "grimgar_bugbear",
        "category": "weapon",
        "role_label": "Rìu Berserker (<7 Tim)",
        "name": "Chiến Phủ Cuồng Nộ Grimgar",
        "color": "#D97706",
        "tier": 2,
        "base": "minecraft:diamond_axe",
        "model": f"{NS}:weapon/grimgar_battleaxe",
        "dmg": 8.5,
        "spd": -2.95,
        "passive": "grimgar_warlord_rage",
        "lore": "Rèn từ Nanh Chiến Tướng (Grimgar) — càng ít máu càng mạnh, đánh đổi an toàn lấy burst!",
        "flavor": "❝ Chỉ khi đứng bên bờ vực ngã xuống, lưỡi rìu mới gầm thét thực sự. ❞",
    },
    {
        "id": "immortal_lichblade",
        "boss_id": "the_immortal",
        "category": "relic",
        "curio_slot": "belt",
        "role_label": "Lõi Cứu Nguy (BELT · 45s CD)",
        "name": "Lõi Linh Hồn Bất Tử",
        "color": "#4ADE80",
        "tier": 2,
        "base": "minecraft:echo_shard",
        "model": f"{NS}:relic/immortal_soul_core",
        "dmg": None,
        "spd": None,
        "passive": None,
        "ability_title": "Khiên Hộ Mệnh Tối Đa 1 Lần / 45s",
        "ability_desc": "Đeo ở BELT hoặc Tay Phụ (+2.0 HP, +1.0 Giáp). Cầm Tay Phụ khi tụt <= 3 Tim (45s CD) lập tức ban Absorption II (6s) + Resistance II (3s)!",
        "relic_attrs": [
            {"id": f"{NS}:rel_imm_hp", "attribute": "minecraft:max_health", "amount": 2.0, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:rel_imm_arm", "attribute": "minecraft:armor", "amount": 1.0, "operation": "add_value", "slot": "offhand"},
        ],
        "lore": "Rèn từ Trái Tim Mộ Cổ (The Immortal) — giữ sinh mạng trước ngưỡng tử thần có hồi chiêu.",
        "flavor": "❝ Một lần quay lưng với cái chết — đủ để lật kèo trận đánh. ❞",
    },
    {
        "id": "challenger_royal_greatsword",
        "boss_id": "fair_challenger",
        "category": "relic",
        "curio_slot": "ring",
        "role_label": "Ấn Đấu Tay Đôi (RING)",
        "name": "Ấn Tín Đấu Trường Sa Ngã",
        "color": "#EAB308",
        "tier": 2,
        "base": "minecraft:gold_ingot",
        "model": f"{NS}:relic/challenger_arena_ring",
        "dmg": None,
        "spd": None,
        "passive": None,
        "ability_title": "Danh Dự Đấu Sĩ Solo (8s CD)",
        "ability_desc": "Đeo ở RING hoặc Tay Phụ (+1.0 DMG, +1.0 Giáp). Cầm Tay Phụ khi chiến đấu đơn độc (không đồng đội 16b) tự nhận Resistance I (2s)!",
        "relic_attrs": [
            {"id": f"{NS}:rel_chal_dmg", "attribute": "minecraft:attack_damage", "amount": 1.0, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:rel_chal_arm", "attribute": "minecraft:armor", "amount": 1.0, "operation": "add_value", "slot": "offhand"},
        ],
        "lore": "Rèn từ Vương Miện Vị Vua Sa Ngã (Fair Challenger) — thưởng riêng cho lối chơi solo kỹ năng.",
        "flavor": "❝ Vinh quang thuộc về người dám đứng một mình trước vương quyền. ❞",
    },
    {
        "id": "witch_coven_loki_staff",
        "boss_id": "witch_sister",
        "category": "weapon",
        "role_label": "Pháp Trượng Cận Chiến 3 Nhánh",
        "name": "Quyền Trượng Tam Tỷ Phù Thủy",
        "color": "#A855F7",
        "tier": 2,
        "base": "minecraft:diamond_sword",
        "model": f"{NS}:ranged/loki_staff",
        "dmg": 6.5,
        "spd": -2.4,
        "passive": "witch_coven_cauldron",
        "lore": "Rèn từ Bùa Nguyền Tam Tỷ (Kaidaia, Malificaia & Sylvanaia) — xoay vòng 3 lời nguyền.",
        "flavor": "❝ Đánh đủ 3 nhịp để khép kín vòng nguyền của cả ba chị em. ❞",
    },
    {
        "id": "royal_guard_tyr_shield",
        "boss_id": "royal_guard",
        "category": "shield",
        "role_label": "Khiên Phòng Thủ Phalanx (3s CD)",
        "name": "Đại Khiên Hoàng Gia Tyr",
        "color": "#FACC15",
        "tier": 2,
        "base": "minecraft:shield",
        "model": f"{NS}:shield/tyr_shield",
        "dmg": None,
        "spd": None,
        "passive": "tyr_phalanx_counter",
        "lore": "Rèn từ Mảnh Khiên Cận Vệ (Royal Guard) — +2.5 Giáp & +20% Kháng đẩy lùi.",
        "flavor": "❝ Phòng tuyến vững chãi bảo vệ tuyến sau mà không làm hỏng cân bằng hồi máu. ❞",
        "shield_armor": 2.5,
        "shield_kb": 0.20,
    },

    # --- TIER 1: MIMIC EARLY OVERWORLD ---
    {
        "id": "mimic_vampiric_needle",
        "boss_id": "mimic",
        "category": "weapon",
        "role_label": "Dao Săn Kho Báu (Luck II)",
        "name": "Đoản Kiếm Răng Vàng Mimic",
        "color": "#F59E0B",
        "tier": 1,
        "base": "minecraft:diamond_sword",
        "model": f"{NS}:weapon/mimic_fang_dagger",
        "dmg": 6.0,
        "spd": -2.0,
        "passive": "mimic_golden_greed",
        "lore": "Rèn từ Chiếc Răng Vàng (Mimic) — dao săn kho báu tăng Luck II, không còn hồi máu vô hạn.",
        "flavor": "❝ Đánh dấu con mồi và gom vàng — đúng bản chất kẻ săn rương. ❞",
    },
]

# 16 Artifacts & Relics (Strictly balanced & capped together with CuriosGuiManager!)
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
            {"id": f"{NS}:art_water_speed", "attribute": "minecraft:water_movement_efficiency", "amount": 0.40, "operation": "add_value", "slot": "head"},
        ],
        "desc": "Đội đầu: Tăng thời gian thở & bơi nhanh dưới nước.",
    },
    {
        "id": "witch_coven_hat",
        "name": "Mũ Phù Thủy Tam Tỷ",
        "color": "#C084FC",
        "slot": "head",
        "base": "minecraft:leather_helmet",
        "model": f"{NS}:hat/witch_hat",
        "attrs": [
            {"id": f"{NS}:art_witch_luck", "attribute": "minecraft:luck", "amount": 1.5, "operation": "add_value", "slot": "head"},
            {"id": f"{NS}:art_witch_hp", "attribute": "minecraft:max_health", "amount": 2.0, "operation": "add_value", "slot": "head"},
        ],
        "desc": "Đội đầu: +1.5 May Mắn & +1 Tim tối đa.",
    },
    {
        "id": "miner_lantern_hat",
        "name": "Mũ Thợ Mỏ Dạ Quang",
        "color": "#FACC15",
        "slot": "head",
        "base": "minecraft:iron_helmet",
        "model": f"{NS}:hat/miner_hat",
        "attrs": [
            {"id": f"{NS}:art_miner_speed", "attribute": "minecraft:block_break_speed", "amount": 0.25, "operation": "add_multiplied_base", "slot": "head"},
            {"id": f"{NS}:art_miner_reach", "attribute": "minecraft:block_interaction_range", "amount": 1.0, "operation": "add_value", "slot": "head"},
        ],
        "desc": "Đội đầu: +25% tốc độ đào & +1 tầm với đặt/phá khối.",
    },
    {
        "id": "royal_boss_helm",
        "name": "Chiến Khôi Đại Đế",
        "color": "#F59E0B",
        "slot": "head",
        "base": "minecraft:diamond_helmet",
        "model": f"{NS}:hat/royal_boss_helm",
        "attrs": [
            {"id": f"{NS}:art_helm_armor", "attribute": "minecraft:armor", "amount": 3.0, "operation": "add_value", "slot": "head"},
            {"id": f"{NS}:art_helm_hp", "attribute": "minecraft:max_health", "amount": 4.0, "operation": "add_value", "slot": "head"},
        ],
        "desc": "Đội đầu: +3 Giáp & +2 Tim tối đa.",
    },
    {
        "id": "demon_horn_crown",
        "name": "Vương Miện Sừng Ác Quỷ",
        "color": "#EF4444",
        "slot": "head",
        "base": "minecraft:netherite_helmet",
        "model": f"{NS}:hat/demon_horn",
        "attrs": [
            {"id": f"{NS}:art_demon_dmg", "attribute": "minecraft:attack_damage", "amount": 1.0, "operation": "add_value", "slot": "head"},
            {"id": f"{NS}:art_demon_fire", "attribute": "minecraft:burning_time", "amount": -0.50, "operation": "add_multiplied_base", "slot": "head"},
        ],
        "desc": "Đội đầu: +1.0 Sát thương & giảm 50% thời gian cháy.",
    },
    {
        "id": "seraph_halo",
        "name": "Hào Quang Thiên Sứ",
        "color": "#FDE047",
        "slot": "head",
        "base": "minecraft:golden_helmet",
        "model": f"{NS}:hat/halo",
        "attrs": [
            {"id": f"{NS}:art_halo_fall", "attribute": "minecraft:safe_fall_distance", "amount": 5.0, "operation": "add_value", "slot": "head"},
            {"id": f"{NS}:art_halo_grav", "attribute": "minecraft:gravity", "amount": -0.15, "operation": "add_multiplied_base", "slot": "head"},
        ],
        "desc": "Đội đầu: Nhẹ bước trên không & tăng +5 block rơi an toàn.",
    },
    {
        "id": "running_shoes",
        "name": "Giày Lướt Gió Hermes",
        "color": "#38BDF8",
        "slot": "boots",
        "base": "minecraft:feather",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_speed", "attribute": "minecraft:movement_speed", "amount": 0.12, "operation": "add_multiplied_base", "slot": "offhand"},
            {"id": f"{NS}:art_step", "attribute": "minecraft:step_height", "amount": 0.5, "operation": "add_value", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +12% Tốc chạy & bước lên bậc cao hơn.",
    },
    {
        "id": "power_glove",
        "name": "Găng Tay Cuồng Lực",
        "color": "#EF4444",
        "slot": "hands",
        "base": "minecraft:blaze_powder",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_glove_dmg", "attribute": "minecraft:attack_damage", "amount": 1.2, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:art_glove_spd", "attribute": "minecraft:attack_speed", "amount": 0.08, "operation": "add_multiplied_base", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +1.2 Sát thương & +8% Tốc đánh.",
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
            {"id": f"{NS}:art_cloud_jump", "attribute": "minecraft:jump_strength", "amount": 0.22, "operation": "add_multiplied_base", "slot": "offhand"},
            {"id": f"{NS}:art_cloud_fall", "attribute": "minecraft:safe_fall_distance", "amount": 4.0, "operation": "add_value", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +22% Độ cao nhảy & +4 block rơi an toàn.",
    },
    {
        "id": "obsidian_skull",
        "name": "Đầu Lâu Hắc Diện Thạch",
        "color": "#818CF8",
        "slot": "necklace",
        "base": "minecraft:obsidian",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_obs_armor", "attribute": "minecraft:armor_toughness", "amount": 2.0, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:art_obs_burn", "attribute": "minecraft:burning_time", "amount": -0.60, "operation": "add_multiplied_base", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +2 Độ cứng giáp & giảm 60% cháy.",
    },
    {
        "id": "vampiric_ring",
        "name": "Nhẫn Huyết Tộc",
        "color": "#DC2626",
        "slot": "ring",
        "base": "minecraft:redstone",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_vamp_dmg", "attribute": "minecraft:attack_damage", "amount": 0.8, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:art_vamp_hp", "attribute": "minecraft:max_health", "amount": 2.0, "operation": "add_value", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +0.8 Sát thương & +1 Tim tối đa.",
    },
    {
        "id": "lucky_scarf",
        "name": "Khăn Choàng May Mắn",
        "color": "#4ADE80",
        "slot": "necklace",
        "base": "minecraft:emerald",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_luck", "attribute": "minecraft:luck", "amount": 2.0, "operation": "add_value", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +2 May Mắn khi mở rương & câu cá.",
    },
    {
        "id": "steadfast_spikes",
        "name": "Đinh Giày Vững Chãi",
        "color": "#94A3B8",
        "slot": "boots",
        "base": "minecraft:iron_nugget",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_kb", "attribute": "minecraft:knockback_resistance", "amount": 0.35, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:art_sp_armor", "attribute": "minecraft:armor", "amount": 2.0, "operation": "add_value", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +35% Kháng đẩy lùi & +2 Giáp.",
    },
    {
        "id": "digging_claws",
        "name": "Móng Vuốt Đào Hầm",
        "color": "#D97706",
        "slot": "hands",
        "base": "minecraft:flint",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_dig_spd", "attribute": "minecraft:block_break_speed", "amount": 0.35, "operation": "add_multiplied_base", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +35% Tốc độ đào khối.",
    },
    {
        "id": "scarab_amulet",
        "name": "Bùa Bọ Hung Sa Mạc",
        "color": "#FBBF24",
        "slot": "ring",
        "base": "minecraft:gold_ingot",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_scarab_reach", "attribute": "minecraft:entity_interaction_range", "amount": 0.45, "operation": "add_value", "slot": "offhand"},
            {"id": f"{NS}:art_scarab_spd", "attribute": "minecraft:movement_speed", "amount": 0.06, "operation": "add_multiplied_base", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +0.45 tầm đánh cận chiến & +6% tốc chạy.",
    },
]


def write_json(path: Path, obj: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def ensure_hook_line(path: Path, line: str) -> None:
    txt = path.read_text(encoding="utf-8")
    if line not in txt:
        path.write_text(txt.rstrip() + "\n" + line + "\n", encoding="utf-8")


def wire_datapack_hooks() -> None:
    """Idempotently wire V2 cooldown scoreboards, right-click triggers, relics, and delayed telegraphs."""
    init_p = DP / f"data/{NS}/function/init.mcfunction"
    init_txt = init_p.read_text(encoding="utf-8")
    new_objs = [
        "scoreboard objectives add tm.wp_cd dummy",
        "scoreboard objectives add tm.soul_cd dummy",
        "scoreboard objectives add tm.relic_cd dummy",
        "scoreboard objectives add tm.used_stick minecraft.used:minecraft.warped_fungus_on_a_stick",
    ]
    for obj in new_objs:
        if obj not in init_txt:
            init_txt = init_txt.replace(
                "scoreboard objectives add tm.shield_cd dummy",
                f"scoreboard objectives add tm.shield_cd dummy\n{obj}",
            )
    init_p.write_text(init_txt, encoding="utf-8")

    # 1-tick player check (ultra-light: only enters active dispatch when tm.used_stick >= 1)
    ensure_hook_line(
        DP / f"data/{NS}/function/loop/player/main_1t.mcfunction",
        f"execute if score @s tm.used_stick matches 1.. run function {NS}:item/active/dispatch",
    )

    # 1-second player check (offhand relics)
    ensure_hook_line(
        DP / f"data/{NS}/function/loop/player/main_1s.mcfunction",
        f"function {NS}:item/relic/tick_1s",
    )

    # Clean unified marker dispatch & wire tm.wp_telegraph (remove duplicate vfx_ctrl line if present)
    mk_p = DP / f"data/{NS}/function/loop/marker/main.mcfunction"
    lines = []
    seen = set()
    for l in mk_p.read_text(encoding="utf-8").splitlines():
        if l.strip() and l not in seen:
            lines.append(l)
            seen.add(l)
    tele_hook = f"execute if entity @s[tag=tm.wp_telegraph] run function {NS}:item/active/tick_telegraph"
    if tele_hook not in seen:
        lines.append(tele_hook)
    mk_p.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_active_focuses_and_telegraphs() -> None:
    """Build 4 Right-Click Focus skills + delayed telegraphs (Redstone Mine, Sunbreak Crater, Plague Bell, Reactor Core)."""
    write_text(
        DP / f"data/{NS}/function/item/active/dispatch.mcfunction",
        f"""
scoreboard players set @s tm.used_stick 0
# Match mainhand or offhand Boss Focuses (warped_fungus_on_a_stick + use_cooldown handles client/server CD!)
execute if items entity @s weapon.* minecraft:warped_fungus_on_a_stick[minecraft:custom_data~{{"{NS}:item":"weapon_marrow_plague_longsword"}}] run return run function {NS}:item/active/plague_bell
execute if items entity @s weapon.* minecraft:warped_fungus_on_a_stick[minecraft:custom_data~{{"{NS}:item":"weapon_tremor_creation_splitter"}}] run return run function {NS}:item/active/reactor_core
execute if items entity @s weapon.* minecraft:warped_fungus_on_a_stick[minecraft:custom_data~{{"{NS}:item":"weapon_astral_void_blade"}}] run return run function {NS}:item/active/void_conduit
execute if items entity @s weapon.* minecraft:warped_fungus_on_a_stick[minecraft:custom_data~{{"{NS}:item":"weapon_holy_well_aegis"}}] run return run function {NS}:item/active/holy_ward
""",
    )

    # Focus 1: Chuông Ôn Dịch Blighted (1.0s telegraphed Plague Bell zone 4.5b ahead)
    write_text(
        DP / f"data/{NS}/function/item/active/plague_bell.mcfunction",
        """
playsound minecraft:block.bell.use player @a[distance=..28] ~ ~ ~ 1.4 0.72
execute positioned ^ ^0.15 ^4.5 run summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.wp_telegraph","tm.wp_plague","smithed.entity"]}
execute positioned ^ ^0.15 ^4.5 run scoreboard players set @n[type=minecraft:marker,tag=tm.wp_plague,distance=..1] tm.vfx_ttl 40
""",
    )

    # Focus 2: Lõi Phản Ứng Sơ Khai Tremor (1.0s telegraphed Nuclear Shockwave + self-overheat risk!)
    write_text(
        DP / f"data/{NS}/function/item/active/reactor_core.mcfunction",
        """
playsound minecraft:entity.warden.sonic_charge player @a[distance=..28] ~ ~ ~ 1.3 0.85
effect give @s minecraft:wither 2 0 true
effect give @s minecraft:slowness 2 0 true
summon minecraft:marker ~ ~0.15 ~ {Tags:["tm.marker","tm.wp_telegraph","tm.wp_reactor","smithed.entity"]}
scoreboard players set @n[type=minecraft:marker,tag=tm.wp_reactor,distance=..1] tm.vfx_ttl 20
""",
    )

    # Focus 3: Cầu Dẫn Khe Nứt Void (Forward Void Rift pull on non-bosses + short safe blink)
    write_text(
        DP / f"data/{NS}/function/item/active/void_conduit.mcfunction",
        f"""
playsound minecraft:entity.enderman.teleport player @a[distance=..28] ~ ~ ~ 1.2 1.15
execute positioned ^ ^0.8 ^6.5 run particle minecraft:portal ~ ~ ~ 1.5 0.8 1.5 0.25 45 force
execute positioned ^ ^0.8 ^6.5 run particle minecraft:dragon_breath ~ ~ ~ 1.2 0.5 1.2 0.04 20 force
execute positioned ^ ^0.1 ^6.5 run summon minecraft:marker ~ ~ ~ {{Tags:["tm.wp_rift_pull"]}}
execute positioned ^ ^0.1 ^6.5 as @e[{ENEMY_AOE},distance=0.6..4.5] at @s facing entity @n[type=minecraft:marker,tag=tm.wp_rift_pull] feet run tp @s ^ ^0.1 ^1.3
execute positioned ^ ^0.1 ^6.5 run kill @n[type=minecraft:marker,tag=tm.wp_rift_pull]
execute anchored eyes if block ^ ^ ^5 #minecraft:replaceable run tp @s ^ ^0.2 ^4.5
""",
    )

    # Focus 4: Thánh Ấn Hộ Mệnh (5.0b Party Sanctuary Ward)
    write_text(
        DP / f"data/{NS}/function/item/active/holy_ward.mcfunction",
        f"""
playsound minecraft:block.beacon.activate player @a[distance=..28] ~ ~ ~ 1.1 1.35
particle minecraft:end_rod ~ ~0.5 ~ 2.2 0.8 2.2 0.06 42 force
particle minecraft:heart ~ ~1.6 ~ 1.4 0.3 1.4 0.04 10 force
effect give @a[distance=..5.0] minecraft:regeneration 4 0 true
effect give @a[distance=..5.0] minecraft:resistance 3 0 true
execute as @e[{ENEMY_AOE},distance=..5.0] run damage @s 3.0 {NS}:rpg_magic
""",
    )

    # Unified delayed telegraph tick for Redstone Mine, Sunbreak Crater, Plague Bell, Primal Reactor Core
    write_text(
        DP / f"data/{NS}/function/item/active/tick_telegraph.mcfunction",
        f"""
scoreboard players remove @s tm.vfx_ttl 1

# 1. Redstone Mine (20t warning -> explode 3.5b at 0)
execute if entity @s[tag=tm.wp_mine] if score @s tm.vfx_ttl matches 1..20 run particle minecraft:dust{{color:[1.0,0.2,0.15],scale:1.5}} ~ ~0.2 ~ 1.2 0.1 1.2 0.01 5 force @a[distance=..32]
execute if entity @s[tag=tm.wp_mine] if score @s tm.vfx_ttl matches ..0 run function {NS}:item/active/detonate_mine

# 2. Sunbreak Solar Crater (16t warning -> explode 4.0b at 0)
execute if entity @s[tag=tm.wp_sunbreak] if score @s tm.vfx_ttl matches 1..16 run particle minecraft:dust{{color:[0.98,0.45,0.09],scale:1.6}} ~ ~0.2 ~ 1.4 0.1 1.4 0.01 6 force @a[distance=..32]
execute if entity @s[tag=tm.wp_sunbreak] if score @s tm.vfx_ttl matches ..0 run function {NS}:item/active/detonate_sunbreak

# 3. Blighted Plague Bell (20t warning -> 2 pulses at ttl=20 and ttl=0)
execute if entity @s[tag=tm.wp_plague] if score @s tm.vfx_ttl matches 21..40 run particle minecraft:dust{{color:[0.52,0.8,0.09],scale:1.6}} ~ ~0.2 ~ 1.6 0.1 1.6 0.01 7 force @a[distance=..32]
execute if entity @s[tag=tm.wp_plague] if score @s tm.vfx_ttl matches 20 run function {NS}:item/active/pulse_plague
execute if entity @s[tag=tm.wp_plague] if score @s tm.vfx_ttl matches 1..19 run particle minecraft:sneeze ~ ~0.3 ~ 1.5 0.3 1.5 0.02 4 force @a[distance=..32]
execute if entity @s[tag=tm.wp_plague] if score @s tm.vfx_ttl matches ..0 run function {NS}:item/active/end_plague

# 4. Tremorzilla Primal Reactor Core (20t warning -> explode 5.0b at 0)
execute if entity @s[tag=tm.wp_reactor] if score @s tm.vfx_ttl matches 1..20 run particle minecraft:dust{{color:[0.13,0.77,0.37],scale:1.8}} ~ ~0.2 ~ 1.8 0.1 1.8 0.01 8 force @a[distance=..36]
execute if entity @s[tag=tm.wp_reactor] if score @s tm.vfx_ttl matches ..0 run function {NS}:item/active/detonate_reactor
""",
    )

    write_text(
        DP / f"data/{NS}/function/item/active/detonate_mine.mcfunction",
        f"""
particle minecraft:lava ~ ~0.4 ~ 1.5 0.4 1.5 0.1 24 force @a[distance=..32]
particle minecraft:explosion ~ ~0.8 ~ 0.4 0.4 0.4 0 2 force @a[distance=..32]
playsound minecraft:entity.generic.explode player @a[distance=..24] ~ ~ ~ 0.9 1.2
execute as @e[{ENEMY_AOE},distance=..3.5] run effect give @s minecraft:slowness 3 1 true
execute as @e[{ENEMY_AOE},distance=..3.5] run damage @s 4.0 {NS}:rpg_magic
kill @s
""",
    )
    write_text(
        DP / f"data/{NS}/function/item/active/detonate_sunbreak.mcfunction",
        f"""
particle minecraft:explosion_emitter ~ ~0.8 ~ 0.3 0.3 0.3 0 1 force @a[distance=..36]
particle minecraft:lava ~ ~0.7 ~ 1.8 0.7 1.8 0.12 32 force @a[distance=..36]
playsound minecraft:entity.generic.explode player @a[distance=..24] ~ ~ ~ 1.0 0.75
execute as @e[{ENEMY_AOE},distance=..4.0] run data modify entity @s Fire set value 80s
execute as @e[{ENEMY_AOE},distance=..4.0] run damage @s 5.5 {NS}:rpg_magic
kill @s
""",
    )
    write_text(
        DP / f"data/{NS}/function/item/active/pulse_plague.mcfunction",
        f"""
particle minecraft:spore_blossom_air ~ ~0.8 ~ 2.0 0.6 2.0 0.04 35 force @a[distance=..32]
playsound minecraft:entity.wither.shoot player @a[distance=..24] ~ ~ ~ 0.6 1.35
execute as @e[{ENEMY_AOE},distance=..4.5] run effect give @s minecraft:poison 4 0 true
execute as @e[{ENEMY_AOE},distance=..4.5] run damage @s 2.5 {NS}:rpg_magic
""",
    )
    write_text(
        DP / f"data/{NS}/function/item/active/end_plague.mcfunction",
        f"""
function {NS}:item/active/pulse_plague
kill @s
""",
    )
    write_text(
        DP / f"data/{NS}/function/item/active/detonate_reactor.mcfunction",
        f"""
particle minecraft:sonic_boom ~ ~1.0 ~ 0 0 0 0 1 force @a[distance=..36]
particle minecraft:happy_villager ~ ~0.8 ~ 2.2 0.7 2.2 0.14 45 force @a[distance=..36]
playsound minecraft:entity.generic.explode player @a[distance=..28] ~ ~ ~ 1.0 1.25
execute as @e[{ENEMY_AOE},distance=..5.0] run effect give @s minecraft:weakness 4 0 true
execute as @e[{ENEMY_AOE},distance=..5.0] run damage @s 8.0 {NS}:rpg_magic
kill @s
""",
    )


def build_relic_passives() -> None:
    """Build 1s offhand Relic passives & Morbex kill-sigil advancement (zero-lag)."""
    write_text(
        DP / f"data/{NS}/function/item/relic/tick_1s.mcfunction",
        f"""
# 1. Hullbreaker Tide Core in offhand & underwater -> Dolphin's Grace
execute if entity @s[nbt={{InWater:1b}}] if items entity @s weapon.offhand *[minecraft:custom_data~{{"{NS}:item":"weapon_hullbreaker_abyssal_blade"}}] run effect give @s minecraft:dolphins_grace 3 0 true

# 2. Immortal Soul Core in offhand when HP <= 6 (3 hearts) -> strict 45s emergency save
execute store result score #php tm.misc run data get entity @s Health 1
execute if score #php tm.misc matches 1..6 if items entity @s weapon.offhand *[minecraft:custom_data~{{"{NS}:item":"weapon_immortal_lichblade"}}] run function {NS}:item/relic/immortal_save

# 3. Farseer Oracle Eye in offhand (every 8s = #tick tm.clock 0 + 8s CD) -> mark enemies 14b
execute if score #tick tm.clock matches 0 if items entity @s weapon.offhand *[minecraft:custom_data~{{"{NS}:item":"weapon_farseer_watcher_claymore"}}] run function {NS}:item/relic/farseer_pulse

# 4. Fair Challenger Duellist Seal in offhand (solo, no other players within 16b) -> Resistance I
execute if items entity @s weapon.offhand *[minecraft:custom_data~{{"{NS}:item":"weapon_challenger_royal_greatsword"}}] unless entity @a[distance=0.5..16] run function {NS}:item/relic/duellist_buff
""",
    )

    write_text(
        DP / f"data/{NS}/function/item/relic/immortal_save.mcfunction",
        """
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @s tm.soul_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @s tm.soul_cd
execute if score #diff tm.misc matches 900.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/relic/immortal_save_exec
""",
    )
    write_text(
        DP / f"data/{NS}/function/item/relic/immortal_save_exec.mcfunction",
        """
execute store result score @s tm.soul_cd run time query gametime
effect give @s minecraft:absorption 6 1 true
effect give @s minecraft:resistance 3 1 true
particle minecraft:totem_of_undying ~ ~1 ~ 0.5 0.6 0.5 0.12 28 force
playsound minecraft:item.totem.use player @a[distance=..20] ~ ~ ~ 0.75 1.2
tellraw @s [{"text":"✦ [LÕI BẤT TỬ] ","color":"green","bold":true},{"text":"Kích hoạt Khiên Hộ Mệnh! (Hồi chiêu: 45s)","color":"gray"}]
""",
    )

    write_text(
        DP / f"data/{NS}/function/item/relic/farseer_pulse.mcfunction",
        f"""
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @s tm.relic_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @s tm.relic_cd
execute if score #diff tm.misc matches 160.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/relic/farseer_pulse_exec
""",
    )
    write_text(
        DP / f"data/{NS}/function/item/relic/farseer_pulse_exec.mcfunction",
        f"""
execute store result score @s tm.relic_cd run time query gametime
particle minecraft:enchant ~ ~1.2 ~ 0.8 0.5 0.8 0.25 18 force
execute as @e[{ENEMY_AOE},distance=..14] run effect give @s minecraft:glowing 6 0 true
execute as @e[{ENEMY_AOE},distance=..14] run effect give @s minecraft:weakness 4 0 true
""",
    )

    write_text(
        DP / f"data/{NS}/function/item/relic/duellist_buff.mcfunction",
        """
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @s tm.relic_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @s tm.relic_cd
execute if score #diff tm.misc matches 160.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/relic/duellist_buff_exec
""",
    )
    write_text(
        DP / f"data/{NS}/function/item/relic/duellist_buff_exec.mcfunction",
        """
execute store result score @s tm.relic_cd run time query gametime
effect give @s minecraft:resistance 3 0 true
""",
    )

    # Morbex Soul Harvest Sigil zero-tick kill event advancement
    write_json(
        DP / f"data/{NS}/advancement/event/morbex_sigil_kill.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "kill": {
                    "trigger": "minecraft:player_killed_entity",
                    "conditions": {
                        "player": {
                            "type": "minecraft:entity_properties",
                            "entity": "this",
                            "predicate": {
                                "slots": {
                                    "weapon.*": {
                                        "predicates": {
                                            "minecraft:custom_data": {f"{NS}:item": "weapon_morbex_magi_scythe"}
                                        }
                                    }
                                }
                            },
                        }
                    },
                }
            },
            "rewards": {"function": f"{NS}:item/relic/morbex_sigil_kill"},
        },
    )
    write_text(
        DP / f"data/{NS}/function/item/relic/morbex_sigil_kill.mcfunction",
        f"""
advancement revoke @s only {NS}:event/morbex_sigil_kill
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @s tm.relic_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @s tm.relic_cd
execute if score #diff tm.misc matches 200.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function {NS}:item/relic/morbex_sigil_exec
""",
    )
    write_text(
        DP / f"data/{NS}/function/item/relic/morbex_sigil_exec.mcfunction",
        """
execute store result score @s tm.relic_cd run time query gametime
effect give @s minecraft:speed 5 0 true
effect give @s minecraft:absorption 5 0 true
particle minecraft:soul ~ ~1 ~ 0.5 0.5 0.5 0.08 16 force
playsound minecraft:particle.soul_escape player @a[distance=..16] ~ ~ ~ 0.9 1.0
""",
    )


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

    # Clean stale enchantments & passive/shield/active/relic dirs before regenerating cleanly
    for stale_dir in [
        DP / f"data/{NS}/enchantment/_technical",
        DP / f"data/{NS}/function/item/passive",
        DP / f"data/{NS}/function/item/shield",
        DP / f"data/{NS}/function/item/active",
        DP / f"data/{NS}/function/item/relic",
    ]:
        if stale_dir.exists():
            shutil.rmtree(stale_dir)
    # Remove any old shield block advancements/predicates (e.g., holy_well_aegis moved from shield -> focus)
    for old_adv in (DP / f"data/{NS}/advancement/event").glob("shield_block_*.json"):
        old_adv.unlink()
    for old_pred in (DP / f"data/{NS}/predicate/item/holding").glob("shield_*.json"):
        old_pred.unlink()

    # Wire init/loop hooks + active focuses + relic passives
    wire_datapack_hooks()
    build_active_focuses_and_telegraphs()
    build_relic_passives()

    # 2. Generate Zero-Tick `_technical` Enchantments (Melee + Trident + Bow) + Sub-Functions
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
                        "predicate": {"tags": [{"id": "#minecraft:bypasses_invulnerability", "expected": False}]},
                    },
                    {
                        "type": "minecraft:any_of",
                        "terms": [
                            {
                                "type": "minecraft:damage_source_properties",
                                "predicate": {"is_direct": True, "tags": [{"id": f"#{NS}:melee", "expected": True}]},
                            },
                            {
                                "type": "minecraft:damage_source_properties",
                                "predicate": {"tags": [{"id": "#minecraft:is_projectile", "expected": True}]},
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
                            "effect": {"type": "minecraft:run_function", "function": f"{NS}:item/passive/{pid}"},
                            "requirements": reqs,
                        }
                    ]
                },
            },
        )
        write_text(
            DP / f"data/{NS}/function/item/passive/{pid}.mcfunction",
            "\n".join([f"# Zero-Tick V2 Ability: {p['name']} ({p['trigger_label']})", *p["cmds"]]),
        )
        for sf_name, sf_cmds in p.get("sub_funcs", {}).items():
            write_text(
                DP / f"data/{NS}/function/item/passive/{sf_name}.mcfunction",
                "\n".join(sf_cmds),
            )

    # 3. Build All 24 Reworked Boss Rewards (Weapons, Shields, Armor, Focuses, Relics)
    boss_to_weapon: dict[str, dict] = {}
    for w in WEAPONS:
        wid = w["id"]
        pid = w.get("passive")
        cat = w["category"]
        p = PASSIVES[pid] if pid else None

        cdata: dict = {
            f"{NS}:item": f"weapon_{wid}",
            f"{NS}:is_boss_weapon": True,
            f"{NS}:tier": w["tier"],
            f"{NS}:reward_category": cat,
        }
        if w.get("curio_slot"):
            cdata[f"{NS}:curio_slot"] = w["curio_slot"]

        components: dict = {
            "minecraft:item_name": {"text": w["name"], "color": w["color"], "bold": True},
            "minecraft:item_model": w["model"],
            "minecraft:max_stack_size": 1,
            "minecraft:rarity": "epic" if w["tier"] >= 4 else ("rare" if w["tier"] >= 2 else "uncommon"),
            "minecraft:unbreakable": {},
            "minecraft:tooltip_display": {"hidden_components": ["minecraft:unbreakable"]},
            "minecraft:custom_data": cdata,
        }
        if cat == "focus" and w.get("use_cd"):
            components["minecraft:use_cooldown"] = {
                "seconds": float(w["use_cd"]),
                "cooldown_group": f"{NS}:focus_{wid}",
            }
            components["minecraft:enchantment_glint_override"] = True
        elif cat == "relic":
            components["minecraft:enchantment_glint_override"] = True
        elif cat == "armor":
            components["minecraft:equippable"] = {"slot": "chest"}

        if p and p["kind"] != "shield":
            components["minecraft:enchantments"] = {f"{NS}:_technical/{pid}": 1}
        elif p and p["kind"] == "shield":
            cd_t = p.get("cd_ticks", 60)
            write_json(
                DP / f"data/{NS}/predicate/item/holding/shield_{wid}.json",
                {
                    "type": "minecraft:entity_properties",
                    "entity": "this",
                    "predicate": {
                        "slots": {
                            "weapon.*": {
                                "predicates": {"minecraft:custom_data": {f"{NS}:item": f"weapon_{wid}"}}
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
                        f"# Zero-Tick Shield Counter: {p['name']} ({cd_t}t gametime cooldown)",
                        f"advancement revoke @s only {NS}:event/shield_block_{wid}",
                        "execute store result score #now tm.misc run time query gametime",
                        "scoreboard players operation #diff tm.misc = #now tm.misc",
                        "scoreboard players operation #diff tm.misc -= @s tm.shield_cd",
                        f"execute if score #diff tm.misc matches {cd_t}.. run function {NS}:item/shield/exec_{wid}",
                        f"execute unless score @s tm.shield_cd matches 1.. run function {NS}:item/shield/exec_{wid}",
                    ]
                ),
            )
            write_text(
                DP / f"data/{NS}/function/item/shield/exec_{wid}.mcfunction",
                "\n".join(["execute store result score @s tm.shield_cd run time query gametime", *p["cmds"]]),
            )

        if p:
            ab_line = f"✦ [{p['trigger_label']}] {p['name']}: {p['desc']}"
        else:
            ab_line = f"✦ {w['ability_title']}: {w['ability_desc']}"

        lore_lines = [
            {"text": f"Tier {w['tier']} • {w['role_label']} • Phần Thưởng Boss V2", "color": "gold", "italic": False},
            {"text": w["lore"], "color": "gray", "italic": False},
            {"text": ab_line, "color": p["color"] if p else w["color"], "italic": False},
        ]
        if w.get("curio_slot"):
            curio_txt = (
                f"Di Vật Boss ({w['curio_slot'].upper()}) — Trang bị vào ô Hands trong /trip curios"
                if w["id"] == "ironclad_counter_gauntlets"
                else f"Di Vật Boss ({w['curio_slot'].upper()}) — Đeo ở /trip curios hoặc cầm Tay Phụ"
            )
            lore_lines.append({"text": curio_txt, "color": "aqua", "italic": False})
        lore_lines.append({"text": w["flavor"], "color": "#AAAAAA", "italic": True})

        modifiers = [
            {"type": "minecraft:set_components", "components": components},
            {"type": "minecraft:set_lore", "entity": "this", "mode": "replace_all", "lore": lore_lines},
        ]

        attr_list = []
        if w.get("dmg") is not None:
            attr_list.append(
                {"id": "minecraft:base_attack_damage", "attribute": "minecraft:attack_damage", "amount": w["dmg"] - 1.0, "operation": "add_value", "slot": "mainhand"}
            )
        if w.get("spd") is not None:
            attr_list.append(
                {"id": "minecraft:base_attack_speed", "attribute": "minecraft:attack_speed", "amount": w["spd"], "operation": "add_value", "slot": "mainhand"}
            )
        if w.get("reach") is not None:
            attr_list.append(
                {"id": f"{NS}:wp_reach", "attribute": "minecraft:entity_interaction_range", "amount": w["reach"], "operation": "add_value", "slot": "mainhand"}
            )
        if w.get("shield_armor"):
            attr_list.append(
                {"id": f"{NS}:shield_armor", "attribute": "minecraft:armor", "amount": w["shield_armor"], "operation": "add_value", "slot": "offhand"}
            )
        if w.get("shield_kb"):
            attr_list.append(
                {"id": f"{NS}:shield_kb", "attribute": "minecraft:knockback_resistance", "amount": w["shield_kb"], "operation": "add_value", "slot": "offhand"}
            )
        for extra_attr in w.get("armor_attrs", []) + w.get("relic_attrs", []):
            attr_list.append(extra_attr)

        if attr_list:
            modifiers.append({"type": "minecraft:set_attributes", "modifiers": attr_list})

        write_json(
            DP / f"data/{NS}/loot_table/item/weapon/{wid}.json",
            {"pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": w["base"], "modifier": modifiers}]}]},
        )
        if w.get("craft_recipe"):
            cr = w["craft_recipe"]
            res_comps = dict(components)
            res_comps["minecraft:lore"] = lore_lines
            if attr_list:
                res_comps["minecraft:attribute_modifiers"] = [
                    {"type": a["attribute"], "id": a["id"], "amount": a["amount"], "operation": a["operation"], "slot": a["slot"]}
                    for a in attr_list
                ]
            write_json(
                DP / f"data/{NS}/recipe/weapon_{wid}.json",
                {
                    "type": "minecraft:crafting_shaped",
                    "category": "equipment",
                    "pattern": cr["pattern"],
                    "key": cr["key"],
                    "result": {"id": w["base"], "count": 1, "components": res_comps},
                },
            )
        if w["boss_id"]:
            boss_to_weapon[w["boss_id"]] = w

    # 4. Boss Forging System (Updated to dynamically accept each Boss reward's V2 base item!)
    forge_dispatch = [
        "# Forge Boss Trophy (Offhand) + Matching Base Item (Mainhand) into 3D Boss Reward!",
        "scoreboard players set #forged tm.misc 0",
    ]
    for boss_id, w in boss_to_weapon.items():
        wid = w["id"]
        req_main = w.get("forge_base", w["base"])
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
        'execute if score #forged tm.misc matches 0 run tellraw @s [{"text":"[Bàn Tế Rèn] ","color":"red","bold":true},{"text":"Hãy ném Vật Phẩm Nền + Chiến Lợi Phẩm Boss lên Bàn Tế Thế Giới! (Xem nền chuẩn trong Thần Binh Cổ Thư)","color":"gray"}]'
    )
    write_text(DP / f"data/{NS}/function/forge/try_forge.mcfunction", "\n".join(forge_dispatch))

    # 4B. World-Space Boss Forge Altar + Forge Codex (Thần Binh Cổ Thư V2)
    if str(ROOT / "tools") not in sys.path:
        sys.path.insert(0, str(ROOT / "tools"))
    from build_step4_20_bosses import BOSSES as _STEP4_BOSSES
    boss_meta = {b["id"]: b for b in _STEP4_BOSSES}

    write_json(
        DP / f"data/{NS}/tags/block/altar_bases.json",
        {"replace": False, "values": ["minecraft:chiseled_polished_blackstone", "minecraft:smithing_table", "minecraft:lodestone"]},
    )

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
        {"pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:amethyst_cluster", "modifier": [{"type": "minecraft:set_components", "components": altar_core_comps}]}]}]},
    )
    write_json(
        DP / f"data/{NS}/recipe/forge_altar_core.json",
        {
            "type": "minecraft:crafting_shaped",
            "category": "misc",
            "pattern": ["GAG", "OSO", "OOO"],
            "key": {"G": "minecraft:gold_ingot", "A": "minecraft:amethyst_shard", "O": "minecraft:obsidian", "S": "minecraft:smithing_table"},
            "result": {"id": "minecraft:amethyst_cluster", "count": 1, "components": altar_core_comps},
        },
    )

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
                                            {"text": "Ném (Q) quyển sách này lên Bàn Tế Rèn", "color": "aqua", "italic": False},
                                            {"text": "để nhận Thần Binh Cổ Thư (đủ 24 phần thưởng V2)!", "color": "gray", "italic": False},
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

    base_vi = {
        "minecraft:diamond_sword": "Kiếm Kim Cương",
        "minecraft:diamond_axe": "Rìu Kim Cương",
        "minecraft:diamond_chestplate": "Giáp Ngực Kim Cương",
        "minecraft:netherite_sword": "Kiếm Netherite",
        "minecraft:netherite_axe": "Rìu Netherite",
        "minecraft:shield": "Khiên (Shield)",
        "minecraft:warped_fungus_on_a_stick": "Warped Fungus Stick",
        "minecraft:gold_ingot": "Thỏi Vàng",
        "minecraft:ender_eye": "Mắt Ender",
        "minecraft:echo_shard": "Mảnh Echo",
        "minecraft:amethyst_shard": "Mảnh Thạch Anh Tím",
        "minecraft:heart_of_the_sea": "Trái Tim Biển",
    }

    codex_pages = [
        [
            {"text": "━━━━━━━━━━━━━━\n", "color": "dark_purple"},
            {"text": " THẦN BINH CỔ THƯ\n", "color": "gold", "bold": True},
            {"text": " Phiên Bản V2 Cân Bằng\n", "color": "dark_gray", "italic": True},
            {"text": "━━━━━━━━━━━━━━\n\n", "color": "dark_purple"},
            {"text": "24 Phần Thưởng Boss V2 gồm Vũ Khí, Khiên, Giáp, Pháp Khí & Di Vật Curios.\n\n", "color": "black"},
            {"text": "Ném (Q) ", "color": "black"},
            {"text": "Vật Phẩm Nền", "color": "dark_aqua", "bold": True},
            {"text": " + ", "color": "black"},
            {"text": "Trophy Boss", "color": "dark_red", "bold": True},
            {"text": " lên Bàn Tế Rèn.\n", "color": "black"},
            {"text": "✦ Giữ 100% Phù Phép!", "color": "dark_green", "bold": True},
        ]
    ]

    ordered_boss_weapons = sorted([(bid, w) for bid, w in boss_to_weapon.items()], key=lambda x: (-x[1]["tier"], x[1]["name"]))
    for idx in range(0, len(ordered_boss_weapons), 2):
        chunk = ordered_boss_weapons[idx : idx + 2]
        page_comps = [
            {"text": f"✦ BÀN TẾ · TIER {chunk[0][1]['tier']}\n", "color": "dark_purple", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
        ]
        for bid, w in chunk:
            bm = boss_meta.get(bid, {})
            trophy_nm = bm.get("trophy_name", f"Chiến Lợi Phẩm {bid}")
            boss_nm = "Shogun" if bid == "master_samurai" else bm.get("title", bid)
            forge_mat = w.get("forge_base", w["base"])
            req_nm = base_vi.get(forge_mat, forge_mat.replace("minecraft:", ""))
            sk_name = PASSIVES[w["passive"]]["name"] if w.get("passive") else w["ability_title"]
            page_comps.extend(
                [
                    {"text": f"{w['name']}\n", "color": "dark_red", "bold": True},
                    {"text": f"• Nền: {req_nm}\n", "color": "dark_blue"},
                    {"text": f"• Boss: {trophy_nm} ({boss_nm})\n", "color": "dark_green"},
                    {"text": f"• Vai trò: {sk_name}\n\n", "color": "black"},
                ]
            )
        codex_pages.append(page_comps)

    codex_pages.append(
        [
            {"text": "⚒ BÀN CHẾ TẠO 3x3\n", "color": "dark_aqua", "bold": True},
            {"text": "━━━━━━━━━━━━━━\n", "color": "gray"},
            {"text": "4 Phần Thưởng chế trên Bàn Chế Tạo (hoặc 20% rơi Boss):\n\n", "color": "black"},
            {"text": "• Cung Hỗ Trợ Freya\n", "color": "dark_purple", "bold": True},
            {"text": "  (Cung + Ngọc Ender + Amethyst)\n", "color": "dark_gray"},
            {"text": "• Đinh Ba Hải Thần Aegir\n", "color": "dark_blue", "bold": True},
            {"text": "  (Trident + Heart of Sea)\n", "color": "dark_gray"},
            {"text": "• Khiên Hắc Xà Medusa\n", "color": "dark_green", "bold": True},
            {"text": "  (Khiên + Emerald + Obsidian)\n", "color": "dark_gray"},
            {"text": "• Thánh Ấn Hộ Mệnh\n", "color": "gold", "bold": True},
            {"text": "  (Warped Stick + Nether Star)\n", "color": "dark_gray"},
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
                                        "minecraft:item_name": {"text": "Thần Binh Cổ Thư (Forge Codex V2)", "color": "#FACC15", "bold": True},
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
                                            {"text": "Sách Hướng Dẫn Rèn 24 Phần Thưởng Boss V2", "color": "gold", "italic": False},
                                            {"text": "Mở đọc đủ Vũ Khí, Giáp, Pháp Khí & Di Vật Curios!", "color": "gray", "italic": False},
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

    # Altar world crafting files (keeping exact clean behavior)
    write_text(
        DP / f"data/{NS}/function/altar/consume_one.mcfunction",
        """
execute store result score #cnt tm.misc run data get entity @s Item.count 1
execute if score #cnt tm.misc matches ..1 run kill @s
execute if score #cnt tm.misc matches 2.. run scoreboard players remove #cnt tm.misc 1
execute if score #cnt tm.misc matches 2.. store result entity @s Item.count int 1 run scoreboard players get #cnt tm.misc
""",
    )
    write_text(
        DP / f"data/{NS}/function/altar/post_spawn_merge.mcfunction",
        f"""
execute if score #has_ench tm.misc matches 1 unless data entity @s Item.components."minecraft:enchantments" run data modify entity @s Item.components."minecraft:enchantments" set value {{}}
execute if score #has_ench tm.misc matches 1 run data modify entity @s Item.components."minecraft:enchantments" merge from storage {NS}:altar saved_enchants
data merge entity @s {{Motion:[0.0,0.32,0.0],Invulnerable:1b,Glowing:1b,PickupDelay:15s}}
""",
    )
    write_text(
        DP / f"data/{NS}/function/altar/place_entities.mcfunction",
        """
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
        f"execute align xyz positioned ~0.5 ~ ~0.5 unless entity @e[type=marker,tag=tm.forge_altar,distance=..4] run function {NS}:altar/spawn_victory_altar_exec",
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
        f'execute as @e[type=item,distance=..6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:item":"forge_altar_core"}}}}}}}}] at @s if block ~ ~-0.35 ~ #{NS}:altar_bases run function {NS}:altar/activate_from_core',
    )
    write_text(
        DP / f"data/{NS}/function/altar/activate_from_core.mcfunction",
        f"execute align xyz positioned ~0.5 ~0.65 ~0.5 unless entity @e[type=marker,tag=tm.forge_altar,distance=..2] run function {NS}:altar/activate_from_core_exec",
    )
    write_text(
        DP / f"data/{NS}/function/altar/activate_from_core_exec.mcfunction",
        f"""
function {NS}:altar/consume_one
execute positioned ~ ~0.35 ~ run function {NS}:altar/place_entities
tellraw @a[distance=..16] [{{"text":"✦ [BÀN TẾ RÈN THẦN BINH] ","color":"gold","bold":true}},{{"text":"Đã kích hoạt Bàn Tế Rèn 3D! Ném ","color":"gray"}},{{"text":"Sách (Book)","color":"light_purple","bold":true}},{{"text":" lên Bàn Tế sau khi hạ Boss để nhận ","color":"gray"}},{{"text":"Thần Binh Cổ Thư","color":"yellow","bold":true}},{{"text":", hoặc ném Vật Phẩm Nền + Trophy Boss để rèn!","color":"gray"}}]
""",
    )
    write_text(
        DP / f"data/{NS}/function/altar/break.mcfunction",
        f"""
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
execute unless block ~ ~-0.6 ~ #{NS}:altar_bases run function {NS}:altar/break
execute if block ~ ~-0.6 ~ #{NS}:altar_bases as @n[type=item_display,tag=tm.forge_altar_disp,distance=..1.5] at @s run tp @s ~ ~ ~ ~4 ~
execute if block ~ ~-0.6 ~ #{NS}:altar_bases if score #tick tm.clock matches 0 run particle minecraft:enchant ~ ~0.55 ~ 0.45 0.25 0.45 0.02 3 normal
execute if block ~ ~-0.6 ~ #{NS}:altar_bases if entity @e[type=item,distance=..1.6] run function {NS}:altar/check_items
""",
    )
    write_text(
        DP / f"data/{NS}/function/altar/try_codex.mcfunction",
        f"""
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
tellraw @a[distance=..16] [{{"text":"📖 [THẦN BINH CỔ THƯ V2] ","color":"gold","bold":true}},{{"text":"Đã khai ấn ","color":"gray"}},{{"text":"Thần Binh Cổ Thư V2","color":"yellow","bold":true}},{{"text":" — đủ 24 công thức Vũ Khí, Giáp, Pháp Khí & Di Vật!","color":"gray"}}]
""",
    )

    altar_checks = [
        "# Check tossed Book (Codex) or any of the 20 Boss Trophy + V2 Base Item recipes!",
        "scoreboard players set #altar_crafted tm.misc 0",
        f'execute if score #altar_crafted tm.misc matches 0 if entity @e[type=item,distance=..1.6,nbt={{Item:{{id:"minecraft:book"}}}}] run function {NS}:altar/try_codex',
    ]
    for boss_id, w in boss_to_weapon.items():
        wid = w["id"]
        req_main = w.get("forge_base", w["base"])
        altar_checks.append(
            f'execute if score #altar_crafted tm.misc matches 0 '
            f'if entity @e[type=item,distance=..1.6,nbt={{Item:{{id:"{req_main}"}}}}] '
            f'if entity @e[type=item,distance=..1.6,nbt={{Item:{{components:{{"minecraft:custom_data":{{"{NS}:item":"trophy_{boss_id}"}}}}}}}}] '
            f'run function {NS}:altar/craft_{boss_id}'
        )
        write_text(
            DP / f"data/{NS}/function/altar/craft_{boss_id}.mcfunction",
            f"""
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
tellraw @a[distance=..18] [{{"text":"✦ [BÀN TẾ RÈN V2] ","color":"gold","bold":true}},{{"text":"Đã rèn thành công ","color":"gray"}},{{"text":"{w['name']}","color":"{w['color']}","bold":true}},{{"text":" (giữ nguyên Phù Phép)!","color":"green"}}]
""",
        )
    write_text(DP / f"data/{NS}/function/altar/check_items.mcfunction", "\n".join(altar_checks))

    # 5. 16 Artifacts & Relics (V2 Conservative Balanced Values)
    for art in ARTIFACTS:
        aid = art["id"]
        comps: dict = {
            "minecraft:item_name": {"text": art["name"], "color": art["color"], "bold": True},
            "minecraft:max_stack_size": 1,
            "minecraft:rarity": "rare",
            "minecraft:enchantment_glint_override": True,
            "minecraft:unbreakable": {},
            "minecraft:tooltip_display": {"hidden_components": ["minecraft:unbreakable"]},
            "minecraft:custom_data": {f"{NS}:item": f"artifact_{aid}", f"{NS}:is_artifact": True, f"{NS}:curio_slot": art["slot"]},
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
                    "entries": [{"type": "minecraft:loot_table", "value": f"{NS}:item/artifact/{a['id']}", "weight": 1} for a in ARTIFACTS],
                }
            ]
        },
    )

    print(
        f"[OK] Step 5 V2 built: {ench_count} _technical enchants + {shield_count} shields + 4 right-click Focuses "
        f"+ 6 Curio Boss Relics = {len(WEAPONS)} V2 Boss Rewards, {len(boss_to_weapon)} forge recipes, {len(ARTIFACTS)} Artifacts!"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
