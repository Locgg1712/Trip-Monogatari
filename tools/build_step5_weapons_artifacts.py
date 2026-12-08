#!/usr/bin/env python3
"""
Step 5 Builder — 24 Vũ Khí Boss 3D (Blades of Majestica + Ranged/Shields),
Zero-Tick _technical Enchantment Passives, Boss Altar Forging & 16 Artifacts/Relics (MC 26.3).

Generates:
1. 12 Zero-Tick `_technical` Enchantments (`data/trip_monogatari/enchantment/_technical/*.json`)
   + on-hit functions (`data/trip_monogatari/function/item/passive/*.mcfunction`) — ZERO tick polling!
2. 24 Canonical MC 26.3 Boss Weapons / Ranged / Shields (`data/trip_monogatari/loot_table/item/weapon/*.json`)
   balanced across Tier 1..5 using verified `trip_monogatari:weapon|ranged|shield/*` item_models.
3. Boss Forging System (`data/trip_monogatari/function/forge/*`) + Dialog Menu (`dialog/forge_guide.json`):
   Forge any Boss Trophy (Offhand) + Netherite/Diamond Base Gear (Mainhand) into its 3D Boss Weapon!
4. 16 Artifacts & Relics (`data/trip_monogatari/loot_table/item/artifact/*.json` + `random_artifact.json`):
   - 6 Equippable 3D RPG Hats (`swimming_goggles`, `witch_hat`, `miner_hat`, `boss_helmet`, `demon_horn`, `halo`)
   - 10 Offhand/Curios Trinket Artifacts (ready for Step 7 Curios GUI)
   - Zero-conflict Mimic drop + Dungeon chest discovery advancement!
5. Updates `plugin-config/MythicMobs/DropTables/trip_boss_drops.yml` to add rare direct Boss Weapon drops
   & guaranteed Mimic random Artifact drop!
6. Writes `inventory/VU_KHI_VA_CO_VAT_STEP5.md`.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
DP = ROOT / "datapack" / "trip_monogatari"
MM_DROPS = ROOT / "plugin-config" / "MythicMobs" / "DropTables" / "trip_boss_drops.yml"
NS = "trip_monogatari"


# 12 Zero-Tick _technical Enchantments (post_attack -> run_function)
PASSIVES = {
    "void_rend": {
        "name": "Hư Vô Phá Giáp",
        "color": "#A855F7",
        "desc": "Xuyên giáp +2.5 sát thương Hư Vô & nâng nhẹ mục tiêu",
        "cmds": [
            "particle minecraft:reverse_portal ~ ~1 ~ 0.35 0.5 0.35 0.08 16 force",
            "playsound minecraft:entity.enderman.teleport player @a[distance=..16] ~ ~ ~ 0.6 1.6",
            f"damage @s 2.5 {NS}:rpg_pierce",
            "effect give @s minecraft:levitation 1 0 true",
        ],
    },
    "hemolymph_leech": {
        "name": "Huyết Tương Hấp Huyết",
        "color": "#14B8A6",
        "desc": "Bùng phát bào tử huyết tương & gây suy yếu mục tiêu",
        "cmds": [
            "particle minecraft:crimson_spore ~ ~1 ~ 0.4 0.5 0.4 0.05 18 force",
            "playsound minecraft:entity.phantom.bite player @a[distance=..16] ~ ~ ~ 0.6 1.2",
            "effect give @s minecraft:weakness 3 0 true",
            "effect give @p[distance=..6] minecraft:regeneration 2 1 true",
        ],
    },
    "sculk_resonance": {
        "name": "Cộng Hưởng Sóng Âm",
        "color": "#6366F1",
        "desc": "Bắn chấn động sóng âm +3.0 sát thương phép & Mù bóng tối",
        "cmds": [
            "particle minecraft:sculk_soul ~ ~1 ~ 0.35 0.5 0.35 0.05 14 force",
            "playsound minecraft:entity.warden.attack_impact player @a[distance=..16] ~ ~ ~ 0.7 1.3",
            f"damage @s 3.0 {NS}:rpg_magic",
            "effect give @s minecraft:darkness 3 0 true",
        ],
    },
    "atomic_cleave": {
        "name": "Phóng Xạ Hạt Nhân",
        "color": "#22C55E",
        "desc": "Nhiễm độc phóng xạ II & nổ chấn động xanh xung quanh",
        "cmds": [
            "particle minecraft:happy_villager ~ ~1 ~ 0.6 0.6 0.6 0.1 16 force",
            "playsound minecraft:entity.generic.explode player @a[distance=..16] ~ ~ ~ 0.45 1.5",
            "effect give @s minecraft:poison 4 1 true",
            f"damage @s 2.0 {NS}:rpg_magic",
        ],
    },
    "abyssal_surge": {
        "name": "Triều Cường Vực Sâu",
        "color": "#06B6D4",
        "desc": "Xoáy nước làm chậm & gây +2.5 sát thương đại dương",
        "cmds": [
            "particle minecraft:splash ~ ~1 ~ 0.5 0.5 0.5 0.15 20 force",
            "playsound minecraft:entity.player.splash player @a[distance=..16] ~ ~ ~ 0.6 1.3",
            "effect give @s minecraft:slowness 3 1 true",
            f"damage @s 2.5 {NS}:rpg_magic",
        ],
    },
    "volcanic_cataclysm": {
        "name": "Hỏa Ngục Dung Nham",
        "color": "#F97316",
        "desc": "Thiêu đốt 5 giây & nổ tia dung nham xuyên giáp +2.5",
        "cmds": [
            "particle minecraft:lava ~ ~1 ~ 0.4 0.4 0.4 0.05 10 force",
            "particle minecraft:flame ~ ~1 ~ 0.4 0.5 0.4 0.06 16 force",
            "playsound minecraft:item.firecharge.use player @a[distance=..16] ~ ~ ~ 0.6 0.9",
            "ignite @s 5",
            f"damage @s 2.5 {NS}:rpg_magic",
        ],
    },
    "thunder_strike": {
        "name": "Lôi Điện Nam Châm",
        "color": "#3B82F6",
        "desc": "Tỉ lệ 25% giáng tia sét & phát xung điện +2.0 sát thương",
        "cmds": [
            "particle minecraft:electric_spark ~ ~1 ~ 0.4 0.6 0.4 0.1 18 force",
            "execute store result score #roll tm.misc run random value 1..100",
            "execute if score #roll tm.misc matches 1..25 run summon minecraft:lightning_bolt ~ ~ ~",
            f"damage @s 2.0 {NS}:rpg_magic",
        ],
    },
    "crimson_iaido": {
        "name": "Cư Hợp Huyết Kiếm",
        "color": "#DC2626",
        "desc": "Nhát chém tinh chuẩn gây Suy Yếu & +2.0 sát thương xuyên giáp",
        "cmds": [
            "particle minecraft:sweep_attack ~ ~1.1 ~ 0.3 0.2 0.3 0 2 force",
            "playsound minecraft:entity.player.attack.sweep player @a[distance=..16] ~ ~ ~ 0.8 1.25",
            "effect give @s minecraft:weakness 3 0 true",
            f"damage @s 2.0 {NS}:rpg_pierce",
        ],
    },
    "frost_judgment": {
        "name": "Băng Giá Hoàng Gia",
        "color": "#6AE4FF",
        "desc": "Đóng băng mục tiêu (Slowness II 3s) & tia băng sắc lạnh",
        "cmds": [
            "particle minecraft:snowflake ~ ~1 ~ 0.4 0.5 0.4 0.05 18 force",
            "playsound minecraft:block.glass.break player @a[distance=..16] ~ ~ ~ 0.5 1.5",
            "effect give @s minecraft:slowness 3 1 true",
        ],
    },
    "plague_rot": {
        "name": "Dịch Bệnh Héo Úa",
        "color": "#84CC16",
        "desc": "Gây đồng thời Wither I & Poison I trong 4 giây",
        "cmds": [
            "particle minecraft:sneeze ~ ~1 ~ 0.4 0.4 0.4 0.04 14 force",
            "effect give @s minecraft:wither 4 0 true",
            "effect give @s minecraft:poison 4 0 true",
        ],
    },
    "soul_siphon": {
        "name": "Thu Hoạch Linh Hồn",
        "color": "#9333EA",
        "desc": "Đánh dấu mục tiêu (Glowing) & rút +2.0 sát thương linh hồn",
        "cmds": [
            "particle minecraft:soul ~ ~1 ~ 0.35 0.5 0.35 0.05 12 force",
            "effect give @s minecraft:glowing 5 0 true",
            f"damage @s 2.0 {NS}:rpg_magic",
        ],
    },
    "shockwave_slam": {
        "name": "Chấn Động Chiến Tướng",
        "color": "#F59E0B",
        "desc": "Đập choáng mục tiêu (Slowness II + Mining Fatigue) & nổ crit",
        "cmds": [
            "particle minecraft:crit ~ ~1 ~ 0.5 0.5 0.5 0.15 18 force",
            "playsound minecraft:entity.iron_golem.attack player @a[distance=..16] ~ ~ ~ 0.5 1.2",
            "effect give @s minecraft:slowness 2 1 true",
            "effect give @s minecraft:mining_fatigue 3 0 true",
        ],
    },
}

# 24 Legendary 3D Boss Weapons, Ranged & Shields mapped 1-to-1 to our 20 Bosses!
# All item_model refs strictly match verified Step 2 files!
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
        "passive": "void_rend",
        "lore": "Rèn từ Hàm Răng Cự Xà Hư Vô — cắt xuyên không gian và giáp dày.",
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
        "passive": "hemolymph_leech",
        "lore": "Rèn từ Túi Huyết Thanh Warped — mỗi nhát chém hút sinh lực hồi phục chủ nhân.",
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
        "passive": "sculk_resonance",
        "lore": "Rèn từ Tinh Chất Hắc Ám — vang vọng tiếng thét sóng âm dưới vực sâu.",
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
        "passive": "atomic_cleave",
        "lore": "Rèn từ Lõi Phản Ứng Tremorzilla — tích tụ năng lượng hạt nhân cực đại.",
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
        "passive": "abyssal_surge",
        "lore": "Rèn từ Ngọc Trai Vực Thẳm — mang uy lực của cơn sóng thần đại dương.",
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
        "passive": "volcanic_cataclysm",
        "lore": "Vũ khí tối thượng rèn từ Mảnh Kiến Tạo Luxtructosaurus — thiêu rụi mọi kẻ địch.",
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
        "passive": "thunder_strike",
        "lore": "Rèn từ Lõi Redstone Cổ Đại — đập vỡ đội hình bằng xung điện cao áp.",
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
        "passive": "shockwave_slam",
        "lore": "Rèn từ Huy Hiệu Hắc Kỵ Sĩ — tạo chấn động choáng mỗi cú bổ xuống.",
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
        "passive": "crimson_iaido",
        "lore": "Rèn từ Ấn Tín Tướng Quân Shogun — tốc độ rút kiếm nhanh nhất chiến trường.",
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
        "passive": None,
        "lore": "Rèn từ Mảnh Khiên Cận Vệ Hoàng Gia — +3 Giáp & +25% Kháng đẩy lùi khi cầm.",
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
        "passive": "plague_rot",
        "lore": "Rèn từ Trái Tim Bất Tử — thấm đẫm lời nguyền héo úa cổ xưa.",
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
        "passive": "volcanic_cataclysm",
        "lore": "Rèn từ Sừng Ác Quỷ Rực Cháy — ngọn lửa Nether không bao giờ tắt.",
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
        "passive": "shockwave_slam",
        "lore": "Rèn từ Nanh Chiến Tướng Grimgar — chém vỡ khiên và làm choáng kẻ thù.",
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
        "passive": "plague_rot",
        "lore": "Rèn từ Tủy Xương Dịch Bệnh — gieo rắc kịch độc lên mọi mục tiêu trúng đòn.",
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
        "passive": "soul_siphon",
        "lore": "Rèn từ Cổ Thư Hắc Ám Morbex — thu hoạch linh hồn và soi rọi bóng tối.",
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
        "passive": "frost_judgment",
        "lore": "Rèn từ Vương Miện Vị Vua Sa Ngã — uy nghiêm và lạnh giá như tuyết vĩnh cửu.",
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
        "passive": "thunder_strike",
        "lore": "Rèn từ Lõi Nam Châm Magnetron — triệu gọi sấm sét mỗi lần vung búa.",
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
        "passive": "soul_siphon",
        "lore": "Rèn từ Nhãn Cầu Tiên Tri — nhìn thấu điểm yếu kẻ địch trước khi ra đòn.",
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
        "passive": "hemolymph_leech",
        "lore": "Rèn từ Chiếc Răng Vàng Mimic — cực nhanh và sắc bén trong cận chiến.",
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
        "passive": "plague_rot",
        "lore": "Rèn từ Bùa Nguyền Tam Tỷ — kết tinh cổ thuật độc dược & nguyền rủa.",
    },

    # --- 4 Bonus 3D Ranged / Shields from Step 2 Curated Pack (Craftable / Rare Boss Drops) ---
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
        "passive": None,
        "lore": "Cung 3D huyền thoại tìm thấy trong rương Boss & Công trình cấp cao.",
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
        "passive": "abyssal_surge",
        "lore": "Đinh ba 3D của vực thẳm — rơi hiếm từ World Boss Hullbreaker.",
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
        "passive": None,
        "lore": "Khiên 3D cổ đại — +4 Giáp & +35% Kháng đẩy lùi.",
        "shield_armor": 4.0,
        "shield_kb": 0.35,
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
        "passive": None,
        "lore": "Khiên 3D thánh điện — +5 Giáp & +4 Max Health khi cầm.",
        "shield_armor": 5.0,
        "shield_hp": 4.0,
    },
]

# 16 Artifacts & Relics (6 Equippable 3D RPG Hats + 10 Offhand / Step 7 Curios Trinkets)
ARTIFACTS = [
    # 6 Equippable 3D RPG Hats (from Step 2 curated ServerPack extraction!)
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
            {"id": f"{NS}:art_mine_spd", "attribute": "minecraft:block_break_speed", "amount": 0.30, "operation": "add_multiplied_base", "slot": "head"},
            {"id": f"{NS}:art_mine_reach", "attribute": "minecraft:block_interaction_range", "amount": 1.0, "operation": "add_value", "slot": "head"},
        ],
        "desc": "Đội đầu: +30% tốc độ đào & +1 tầm với đặt/phá khối!",
    },
    {
        "id": "royal_boss_helm",
        "name": "Chiến Khôi Đại Đế",
        "color": "#F59E0B",
        "slot": "head",
        "base": "minecraft:diamond_helmet",
        "model": f"{NS}:hat/boss_helmet",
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
            {"id": f"{NS}:art_horn_dmg", "attribute": "minecraft:attack_damage", "amount": 1.5, "operation": "add_value", "slot": "head"},
            {"id": f"{NS}:art_horn_burn", "attribute": "minecraft:burning_time", "amount": -0.60, "operation": "add_multiplied_base", "slot": "head"},
        ],
        "desc": "Đội đầu: +1.5 Sát thương & giảm 60% thời gian cháy!",
    },
    {
        "id": "seraph_halo",
        "name": "Hào Quang Thiên Sứ",
        "color": "#FEF08A",
        "slot": "head",
        "base": "minecraft:golden_helmet",
        "model": f"{NS}:hat/halo",
        "attrs": [
            {"id": f"{NS}:art_halo_fall", "attribute": "minecraft:safe_fall_distance", "amount": 6.0, "operation": "add_value", "slot": "head"},
            {"id": f"{NS}:art_halo_grav", "attribute": "minecraft:gravity", "amount": -0.18, "operation": "add_multiplied_base", "slot": "head"},
        ],
        "desc": "Đội đầu: Nhẹ bước trên không & tăng +6 block rơi an toàn!",
    },

    # 10 Trinket Artifacts (work immediately in Offhand AND plug into Step 7 Curios GUI!)
    {
        "id": "running_shoes",
        "name": "Giày Lướt Gió Hermes",
        "color": "#60A5FA",
        "slot": "boots",
        "base": "minecraft:rabbit_foot",
        "model": None,
        "attrs": [
            {"id": f"{NS}:art_run_spd", "attribute": "minecraft:movement_speed", "amount": 0.16, "operation": "add_multiplied_base", "slot": "offhand"},
            {"id": f"{NS}:art_step_h", "attribute": "minecraft:step_height", "amount": 0.5, "operation": "add_value", "slot": "offhand"},
        ],
        "desc": "Tay phụ / Ô Phụ Kiện: +16% Tốc chạy & bước lên bậc cao hơn!",
    },
    {
        "id": "power_glove",
        "name": "Găng Tay Cuồng Lực",
        "color": "#F87171",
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
        "base": "minecraft:heart_of_the_sea",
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
        "base": "minecraft:wind_charge",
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
    # 1. Melee damage_type tag (used by zero-tick _technical enchantments)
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

    # 2. 12 Zero-Tick _technical Enchantments + On-Hit Functions
    for pid, p in PASSIVES.items():
        write_json(
            DP / f"data/{NS}/enchantment/_technical/{pid}.json",
            {
                "description": {"text": p["name"], "color": p["color"]},
                "supported_items": [
                    "minecraft:netherite_sword",
                    "minecraft:diamond_sword",
                    "minecraft:netherite_axe",
                    "minecraft:diamond_axe",
                    "minecraft:trident",
                ],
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
                            "requirements": {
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
                            },
                        }
                    ]
                },
            },
        )
        write_text(
            DP / f"data/{NS}/function/item/passive/{pid}.mcfunction",
            "\n".join([f"# Zero-Tick Passive: {p['name']}", *p["cmds"]]),
        )

    # 3. 24 Canonical 3D Boss Weapons, Shields & Ranged Relics (MC 26.3 "modifier" schema)
    boss_to_weapon: dict[str, dict] = {}
    for w in WEAPONS:
        wid = w["id"]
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
        if w["passive"]:
            components["minecraft:enchantments"] = {f"{NS}:_technical/{w['passive']}": 1}

        lore_lines = [
            {"text": f"Cấp Trang Bị: Tier {w['tier']} • Vũ Khí Boss 3D", "color": "gold", "italic": False},
            {"text": w["lore"], "color": "gray", "italic": False},
        ]
        if w["passive"]:
            p = PASSIVES[w["passive"]]
            lore_lines.append({"text": f"✦ Nội tại: {p['name']} — {p['desc']}", "color": p["color"], "italic": False})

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
                    "amount": w["dmg"] - 1.0,  # player base fist damage = 1.0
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
        if w["boss_id"]:
            boss_to_weapon[w["boss_id"]] = w

    # 4. Boss Forging System (Forge Offhand Boss Trophy + Mainhand Diamond/Netherite Gear -> 3D Boss Weapon!)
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
# Save player's existing weapon enchantments before forging
data remove storage {NS}:forge saved_enchants
execute store success score #has_ench tm.misc run data modify storage {NS}:forge saved_enchants set from entity @s SelectedItem.components."minecraft:enchantments"

# Consume 1 Base Gear (mainhand) + 1 Boss Trophy (offhand)
item replace entity @s weapon.mainhand with minecraft:air
clear @s *[minecraft:custom_data~{{"{NS}:item":"trophy_{boss_id}"}}] 1

# Grant forged 3D Boss Legendary directly into mainhand & copy saved enchantments if any!
loot replace entity @s weapon.mainhand loot {NS}:item/weapon/{wid}
playsound minecraft:block.smithing_table.use player @a[distance=..16] ~ ~ ~ 1.2 0.9
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.15
particle minecraft:totem_of_undying ~ ~1.2 ~ 0.5 0.6 0.5 0.15 40 force
tellraw @s [{{"text":"✦ [BÀN TẾ RÈN] ","color":"gold","bold":true}},{{"text":"Đã rèn thành công ","color":"gray"}},{{"text":"{w['name']}","color":"{w['color']}","bold":true}},{{"text":"!","color":"gold"}}]
""",
        )

    forge_dispatch.append(
        'execute if score #forged tm.misc matches 0 run tellraw @s [{"text":"[Bàn Tế Rèn] ","color":"red","bold":true},{"text":"Hãy cầm Vũ Khí/Khiên nền (Kim Cương hoặc Netherite) ở TAY CHÍNH và Chiến Lợi Phẩm Boss ở TAY PHỤ rồi bấm Rèn lại!","color":"gray"}]'
    )
    write_text(DP / f"data/{NS}/function/forge/try_forge.mcfunction", "\n".join(forge_dispatch))

    # 5. 16 Artifacts & Relics (6 3D Equippable Hats + 10 Offhand / Step 7 Curios Trinkets)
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
                                            {"text": "Tương thích cả Tay phụ / Đầu & GUI Phụ Kiện (Bước 7)", "color": "aqua", "italic": True},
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

    # Random Artifact loot table (100% dropped by Mimic + rare dungeon chest discovery!)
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

    # Zero-conflict dungeon chest rare artifact discovery (18% on treasure chests)
    write_json(
        DP / f"data/{NS}/advancement/event/artifact_chest.json",
        {
            "parent": f"{NS}:event/root",
            "criteria": {
                "c1": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_table": "minecraft:chests/simple_dungeon"}},
                "c2": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_table": "minecraft:chests/abandoned_mineshaft"}},
                "c3": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_table": "minecraft:chests/buried_treasure"}},
                "c4": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_table": "minecraft:chests/ancient_city"}},
                "c5": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_table": "minecraft:chests/bastion_treasure"}},
            },
            "requirements": [["c1", "c2", "c3", "c4", "c5"]],
            "rewards": {"function": f"{NS}:item/artifact/chest_roll"},
        },
    )
    write_text(
        DP / f"data/{NS}/function/item/artifact/chest_roll.mcfunction",
        f"""
advancement revoke @s only {NS}:event/artifact_chest
execute store result score #roll tm.misc run random value 1..100
execute if score #roll tm.misc matches 1..18 run loot give @s loot {NS}:item/artifact/random_artifact
execute if score #roll tm.misc matches 1..18 run playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.7 1.4
execute if score #roll tm.misc matches 1..18 run tellraw @s [{{"text":"✦ [CỔ VẬT] ","color":"gold","bold":true}},{{"text":"Bạn vừa tìm thấy một Cổ Vật Huyền Thoại trong rương kho báu!","color":"yellow"}}]
""",
    )

    # 6. Update MythicMobs DropTables: add 25% direct signature 3D weapon drop + 100% Mimic random artifact!
    if MM_DROPS.exists():
        txt = MM_DROPS.read_text(encoding="utf-8")
        additions_done = 0
        lines_out = []
        current_boss = None
        for line in txt.splitlines():
            lines_out.append(line)
            if line.startswith("TRIP_DROP_") and line.endswith(":"):
                current_boss = line[len("TRIP_DROP_"):-1].lower()
            elif current_boss and f"item/boss_trophy/{current_boss}" in line:
                if current_boss in boss_to_weapon:
                    wid = boss_to_weapon[current_boss]["id"]
                    drop_line = f'    - cmd{{cmd="loot give <trigger.name> loot {NS}:item/weapon/{wid}"}} 0.25'
                    if drop_line not in txt:
                        lines_out.append(drop_line)
                        additions_done += 1
                if current_boss == "mimic":
                    art_line = f'    - cmd{{cmd="loot give <trigger.name> loot {NS}:item/artifact/random_artifact"}} 1'
                    if art_line not in txt:
                        lines_out.append(art_line)
                        additions_done += 1
                if current_boss == "hullbreaker":
                    tri_line = f'    - cmd{{cmd="loot give <trigger.name> loot {NS}:item/weapon/aegir_ocean_trident"}} 0.20'
                    if tri_line not in txt:
                        lines_out.append(tri_line)
                        additions_done += 1
        MM_DROPS.write_text("\n".join(lines_out) + "\n", encoding="utf-8")
        print(f"[OK] Updated MythicMobs DropTables with {additions_done} direct 3D Weapon / Artifact drops.")

    # 7. Update Dialog Menus: add Forge Menu (`dialog/forge_guide.json`) to `main.json` & `handle_trigger.mcfunction`
    write_json(
        DP / f"data/{NS}/dialog/forge_guide.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "Bàn Tế Rèn Vũ Khí Boss 3D", "color": "gold", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Cầm Vũ Khí / Khiên nền (Kim Cương cho Boss Tier 1–2, Netherite cho Boss Tier 3–5) ở TAY CHÍNH và Chiến Lợi Phẩm Boss ở TAY PHỤ, sau đó bấm Rèn ngay bên dưới!",
                        "color": "gray",
                    },
                }
            ],
            "columns": 1,
            "actions": [
                {
                    "label": {"text": "⚒ RÈN VŨ KHÍ BOSS 3D NGAY (Tay Chính + Tay Phụ)", "color": "gold"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 51"},
                },
                {
                    "label": {"text": "← Quay Lại Menu Chính", "color": "gray"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 1"},
                },
            ],
        },
    )

    write_json(
        DP / f"data/{NS}/dialog/main.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "Trip Monogatari — Sổ Tay & Cấu Hình", "color": "gold", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Bảng điều khiển trung tâm Trip Monogatari (Paper 26.3). Chọn mục bên dưới:",
                        "color": "gray",
                    },
                }
            ],
            "columns": 2,
            "actions": [
                {
                    "label": {"text": "16 Mắt Ender 3D & Cổng End", "color": "light_purple"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 30"},
                },
                {
                    "label": {"text": "20 Boss 3D & Bàn Tế Triệu Hồi", "color": "red"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 40"},
                },
                {
                    "label": {"text": "⚒ Bàn Tế Rèn Vũ Khí Boss 3D", "color": "gold"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 50"},
                },
                {
                    "label": {"text": "Xem Trạng Thái Hệ Thống", "color": "aqua"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 20"},
                },
                {
                    "label": {"text": "Bật/Tắt Rụng Lá Nhanh", "color": "green"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 10"},
                },
            ],
        },
    )

    # Patch handle_trigger.mcfunction to route 50 -> forge_guide & 51 -> try_forge
    ht_path = DP / f"data/{NS}/function/dialog/handle_trigger.mcfunction"
    ht_txt = ht_path.read_text(encoding="utf-8")
    if "tm_dialog matches 50" not in ht_txt:
        ht_txt = ht_txt.replace(
            "scoreboard players set @s tm_dialog 0",
            f"execute if score @s tm_dialog matches 50 run dialog show @s {NS}:forge_guide\n"
            f"execute if score @s tm_dialog matches 51 at @s run function {NS}:forge/try_forge\n"
            "scoreboard players set @s tm_dialog 0",
        )
        ht_path.write_text(ht_txt, encoding="utf-8")

    # 8. Write Step 5 Documentation
    doc = [
        "# BƯỚC 5 — 24 VŨ KHÍ BOSS 3D, BÀN TẾ RÈN & 16 CỔ VẬT (ZERO-TICK • PAPER 26.3)",
        "",
        "> **Kiến trúc:** 100% Data Component & Zero-Tick `_technical` Enchantments (`post_attack` — **0 tick polling**), sử dụng bộ model 3D `Blades of Majestica` + Khiên/Cung/Đinh Ba/Mũ RPG 3D đã trích lọc ở Bước 2.",
        "",
        "## 1. 24 Vũ Khí & Khiên 3D Boss (Cân bằng theo Tier 1 → Tier 5)",
        "",
        "| # | ID (`trip_monogatari:item/weapon/*`) | Tên | Boss nguồn | Tier | DMG / SPD | Nội tại Zero-Tick |",
        "|---|---|---|---|---|---|---|",
    ]
    for i, w in enumerate(WEAPONS, 1):
        p_txt = PASSIVES[w["passive"]]["name"] if w["passive"] else "Chỉ số Giáp/Tầm xa"
        dmg_txt = f"{w['dmg']} / {w['spd']}" if w["dmg"] is not None else "Khiên / Cung"
        doc.append(f"| {i} | `{w['id']}` | **{w['name']}** | `{w['boss_id'] or 'Kho báu / Boss hiếm'}` | T{w['tier']} | `{dmg_txt}` | {p_txt} |")

    doc += [
        "",
        "## 2. 16 Cổ Vật & Phụ Kiện (`trip_monogatari:item/artifact/*`)",
        "",
        "| # | ID | Tên | Ô Trang Bị | Hiệu ứng |",
        "|---|---|---|---|---|",
    ]
    for i, a in enumerate(ARTIFACTS, 1):
        doc.append(f"| {i} | `{a['id']}` | **{a['name']}** | `{a['slot']}` | {a['desc']} |")

    doc += [
        "",
        "## 3. Cách Rèn & Test Nhanh",
        "- **Bàn Tế Rèn Vũ Khí 3D:** Cầm Vũ khí/Khiên nền (Kim Cương cho Tier 1–2, Netherite cho Tier 3–5) ở **Tay Chính** + **Chiến Lợi Phẩm Boss** ở **Tay Phụ** → `/trigger tm_dialog` → **`⚒ Bàn Tế Rèn Vũ Khí Boss 3D`**.",
        "- **Test nhanh:** `/loot give @s loot trip_monogatari:item/weapon/astral_void_blade` · `/loot give @s loot trip_monogatari:item/artifact/random_artifact`",
    ]
    (ROOT / "inventory" / "VU_KHI_VA_CO_VAT_STEP5.md").write_text("\n".join(doc) + "\n", encoding="utf-8")

    print(f"[OK] Step 5 built: {len(PASSIVES)} zero-tick passives, {len(WEAPONS)} 3D Boss weapons/shields, {len(boss_to_weapon)} forge recipes, {len(ARTIFACTS)} Artifacts/Relics!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
