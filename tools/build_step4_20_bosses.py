#!/usr/bin/env python3
"""
Step 4 Builder — Hệ thống 20 Boss 3D (MythicMobs 5.14.0 + BetterModel 3.8.0 + Datapack 26.3 Summon Altars).

Generates:
1. Normalized 20 BetterModel `.bbmodel` files in `plugin-config/BetterModel/models/trip_<id>.bbmodel`
   (normalizes animation names so BetterModel auto-maps idle/walk/run/fly/attack/hurt/death/spawn/phase_enrage/skill_1/skill_2).
2. Modular MythicMobs 5.14 Free-safe YAML configs (22 mob entries covering all 20 Bosses + 2 Witch Coven Sisters):
   - Mobs/group_4a_jar_bosses.yml
   - Mobs/group_4b_world_bosses.yml
   - Mobs/group_4c_gravestone_bosses.yml
   - Mobs/group_4d_mini_bosses.yml
   - Skills/trip_boss_common.yml + group 4a/4b/4c/4d skill packs (Telegraph -> Strike -> Recovery, 3-Phase HP shifts)
   - DropTables/trip_boss_drops.yml (linked to Step 3 16 Ender Eyes + 20 Boss Trophies)
3. Datapack 26.3 Boss Trophies (20 canonical loot tables) + 6 World/Ritual Boss Summon Relics & Recipes + 3s Summon Rituals
4. Native 26.3 Dialog Menu: `dialog/boss_guide.json` + updated `dialog/main.json` & `handle_trigger.mcfunction`
5. Complete documentation: `inventory/HE_THONG_20_BOSS_STEP4.md`
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
MODELS_SRC = ROOT / "models" / "bosses"
BM_OUT = ROOT / "plugin-config" / "BetterModel" / "models"
MM_MOBS = ROOT / "plugin-config" / "MythicMobs" / "Mobs"
MM_SKILLS = ROOT / "plugin-config" / "MythicMobs" / "Skills"
MM_DROPS = ROOT / "plugin-config" / "MythicMobs" / "DropTables"
DP = ROOT / "datapack" / "trip_monogatari"
NS = "trip_monogatari"


# Exact mapping of all 20 approved .bbmodel files -> BetterModel ID + MythicMobs specs
BOSSES = [
    # ==================== GROUP 4A: 5 JAR BOSSES ====================
    {
        "group": "4a",
        "id": "redstone_golem",
        "mm_id": "TRIP_BOSS_REDSTONE_GOLEM",
        "src": "imported/redstone_golem.bbmodel",
        "display": "&c&lRedstone Golem &8[Raid Boss]",
        "title": "Redstone Golem",
        "tier": "RAID_BOSS (Tier 2)",
        "mc_type": "IRON_GOLEM",
        "hp": 900,
        "dmg": 14,
        "armor": 10,
        "speed": 0.25,
        "kb_res": 0.90,
        "bar_color": "RED",
        "bar_range": 64,
        "eye_drop": "corrupted_eye",
        "trophy_name": "Lõi Redstone Cổ Đại",
        "trophy_color": "#EF4444",
        "trophy_base": "minecraft:redstone_block",
        "fire_immune": True,
        "anim_map": {"idle": "idle", "walk": "walk", "run": "run", "attack": "attack"},
        "skill1": ("RedstoneSlam", "attack", "entity.iron_golem.attack", "lava", 16, 6, 160),
        "skill2": ("RedstoneMineField", "attack", "entity.generic.explode", "redstone", 18, 9, 260),
        "ultimate": ("RedstoneOverload", "attack", "entity.warden.sonic_boom", "flame", 26, 12, 520),
        "summon": None,
        "spawn_note": "Đợt cuối Raid Làng / Pháo đài Illager",
    },
    {
        "group": "4a",
        "id": "mega_knight",
        "mm_id": "TRIP_BOSS_MEGA_KNIGHT",
        "src": "imported/mega_knight.bbmodel",
        "display": "&6&lMega Knight &8[Raid Boss]",
        "title": "Mega Knight",
        "tier": "RAID_BOSS (Tier 2)",
        "mc_type": "IRON_GOLEM",
        "hp": 680,
        "dmg": 13,
        "armor": 12,
        "speed": 0.28,
        "kb_res": 0.85,
        "bar_color": "YELLOW",
        "bar_range": 56,
        "eye_drop": "corrupted_eye",
        "trophy_name": "Huy Hiệu Hắc Kỵ Sĩ",
        "trophy_color": "#F59E0B",
        "trophy_base": "minecraft:heavy_core",
        "fire_immune": False,
        "anim_map": {"idle": "idle", "walk": "walk", "attack": "attack", "skill_1": "leap_attack", "skill_2": "charge"},
        "skill1": ("MegaLeapSlam", "skill_1", "entity.ravager.attack", "crit", 18, 6, 170),
        "skill2": ("MegaIronCharge", "skill_2", "entity.ravager.roar", "cloud", 16, 5, 240),
        "ultimate": ("MegaQuakeCombo", "skill_1", "entity.generic.explode", "explosion", 24, 10, 480),
        "summon": None,
        "spawn_note": "Raid Làng / Pillager Outpost Overhaul",
    },
    {
        "group": "4a",
        "id": "master_samurai",
        "mm_id": "TRIP_BOSS_SHOGUN",
        "src": "imported/master_samurai.bbmodel",
        "display": "&4&lShogun — Kiếm Thánh &8[Raid Boss]",
        "title": "Shogun",
        "tier": "RAID_BOSS (Tier 3)",
        "mc_type": "VINDICATOR",
        "hp": 1150,
        "dmg": 16,
        "armor": 12,
        "speed": 0.35,
        "kb_res": 0.80,
        "bar_color": "RED",
        "bar_range": 64,
        "eye_drop": "magical_eye",
        "trophy_name": "Ấn Tín Tướng Quân Shogun",
        "trophy_color": "#DC2626",
        "trophy_base": "minecraft:netherite_scrap",
        "fire_immune": False,
        "anim_map": {"idle": "idle", "walk": "walk", "run": "run", "attack": "run_attack", "skill_1": "parry", "skill_2": "run_attack"},
        "skill1": ("ShogunIaidoDash", "skill_2", "entity.player.attack.sweep", "sweep_attack", 20, 6, 140),
        "skill2": ("ShogunParryCounter", "skill_1", "item.shield.block", "enchanted_hit", 18, 5, 220),
        "ultimate": ("ShogunCrimsonStorm", "skill_2", "entity.ender_dragon.growl", "crimson_spore", 28, 11, 460),
        "summon": None,
        "spawn_note": "Đợt cuối Raid / Woodland Mansion Overhaul",
    },
    {
        "group": "4a",
        "id": "royal_guard",
        "mm_id": "TRIP_BOSS_ROYAL_GUARD",
        "src": "imported/royal_guard.bbmodel",
        "display": "&e&lRoyal Guard &8[Elite Mini-Boss]",
        "title": "Royal Guard",
        "tier": "MINI_BOSS (Tier 2)",
        "mc_type": "VINDICATOR",
        "hp": 320,
        "dmg": 10,
        "armor": 10,
        "speed": 0.28,
        "kb_res": 0.80,
        "bar_color": "YELLOW",
        "bar_range": 32,
        "eye_drop": None,
        "trophy_name": "Mảnh Khiên Cận Vệ Hoàng Gia",
        "trophy_color": "#FACC15",
        "trophy_base": "minecraft:gold_ingot",
        "fire_immune": False,
        "anim_map": {
            "idle": "royal_guard_idel",
            "walk": "royal_guard_walk",
            "attack": "royal_guard_attack",
            "skill_1": "royal_guard_attack_2",
            "skill_2": "royal_guard_shield",
        },
        "skill1": ("GuardSpearThrust", "skill_1", "entity.player.attack.crit", "crit", 13, 5, 130),
        "skill2": ("GuardPhalanxWall", "skill_2", "item.shield.block", "end_rod", 10, 5, 220),
        "ultimate": None,
        "summon": None,
        "spawn_note": "Hộ vệ trong Pháo đài & Dinh thự Illager",
    },
    {
        "group": "4a",
        "id": "the_immortal",
        "mm_id": "TRIP_BOSS_THE_IMMORTAL",
        "src": "imported/the_immortal.bbmodel",
        "display": "&2&lThe Immortal &8[Dungeon Boss]",
        "title": "The Immortal",
        "tier": "DUNGEON_BOSS (Tier 2)",
        "mc_type": "WITHER_SKELETON",
        "hp": 620,
        "dmg": 12,
        "armor": 8,
        "speed": 0.30,
        "kb_res": 0.75,
        "bar_color": "GREEN",
        "bar_range": 48,
        "eye_drop": "undead_eye",
        "trophy_name": "Trái Tim Bất Tử",
        "trophy_color": "#4ADE80",
        "trophy_base": "minecraft:fermented_spider_eye",
        "fire_immune": False,
        "anim_map": {"idle": "idle", "walk": "run", "attack": "bite", "death": "die", "skill_1": "digg", "skill_2": "bite"},
        "skill1": ("ImmortalBurrowAmbush", "skill_1", "block.gravel.break", "soul", 15, 6, 170),
        "skill2": ("ImmortalSoulBite", "skill_2", "entity.wither.shoot", "witch", 17, 5, 230),
        "ultimate": ("ImmortalUndyingSurge", "skill_1", "entity.wither.spawn", "soul_fire_flame", 22, 10, 480),
        "summon": None,
        "spawn_note": "Hầm mộ Undead & Dungeons & Taverns",
    },

    # ==================== GROUP 4B: 6 MAIN WORLD / DUNGEON BOSSES (V4) ====================
    {
        "group": "4b",
        "id": "void_worm",
        "mm_id": "TRIP_BOSS_VOID_WORM",
        "src": "void_worm.bbmodel",
        "display": "&5&lVoid Worm — Cự Xà Hư Vô &8[World Boss]",
        "title": "Void Worm",
        "tier": "WORLD_BOSS (Tier 4)",
        "mc_type": "BLAZE",
        "hp": 2600,
        "dmg": 20,
        "armor": 14,
        "speed": 0.36,
        "kb_res": 1.00,
        "bar_color": "PURPLE",
        "bar_range": 96,
        "eye_drop": None,
        "trophy_name": "Hàm Răng Cự Xà Hư Vô",
        "trophy_color": "#A855F7",
        "trophy_base": "minecraft:chorus_fruit",
        "fire_immune": True,
        "anim_map": None,
        "skill1": ("VoidWormBeam", "skill_void_beam", "entity.warden.sonic_boom", "dragon_breath", 26, 16, 160),
        "skill2": ("VoidWormCoilCrush", "skill_void_coil_crush", "entity.ender_dragon.flap", "portal", 24, 9, 230),
        "ultimate": ("VoidWormRiftCollapse", "phase_enrage", "entity.enderman.scream", "reverse_portal", 34, 15, 500),
        "summon": {
            "id": "mysterious_worm",
            "name": "Trùng Hư Vô Bí Ẩn (Triệu Hồi Void Worm)",
            "color": "#A855F7",
            "base": "minecraft:chorus_fruit",
            "recipe": {"pattern": ["ECE", "CNC", "ECE"], "key": {"E": "minecraft:ender_pearl", "C": "minecraft:popped_chorus_fruit", "N": "minecraft:nether_star"}},
            "biome_note": "The End (Stellarity × Nullscape)",
        },
        "spawn_note": "Triệu hồi tại The End bằng Trùng Hư Vô Bí Ẩn",
    },
    {
        "group": "4b",
        "id": "warped_mosco",
        "mm_id": "TRIP_BOSS_WARPED_MOSCO",
        "src": "warped_mosco.bbmodel",
        "display": "&3&lWarped Mosco — Quái Muỗi Hư Biến &8[World Boss]",
        "title": "Warped Mosco",
        "tier": "WORLD_BOSS (Tier 3)",
        "mc_type": "RAVAGER",
        "hp": 1450,
        "dmg": 16,
        "armor": 11,
        "speed": 0.34,
        "kb_res": 0.90,
        "bar_color": "BLUE",
        "bar_range": 80,
        "eye_drop": "cursed_eye",
        "trophy_name": "Túi Huyết Thanh Warped",
        "trophy_color": "#14B8A6",
        "trophy_base": "minecraft:crimson_fungus",
        "fire_immune": True,
        "anim_map": None,
        "skill1": ("MoscoPounceSlam", "skill_pounce_slam", "entity.ravager.roar", "warped_spore", 20, 7, 150),
        "skill2": ("MoscoHemolymphSpray", "attack", "entity.llama.spit", "crimson_spore", 18, 12, 220),
        "ultimate": ("MoscoBloodFrenzy", "phase_enrage", "entity.wither.ambient", "damage_indicator", 28, 11, 460),
        "summon": {
            "id": "hemolymph_sac",
            "name": "Bọc Huyết Tương Biến Dị (Triệu Hồi Warped Mosco)",
            "color": "#14B8A6",
            "base": "minecraft:warped_fungus",
            "recipe": {"pattern": ["WMW", "MBM", "WMW"], "key": {"W": "minecraft:warped_fungus", "M": "minecraft:crimson_fungus", "B": "minecraft:blaze_rod"}},
            "biome_note": "Nether (Warped / Crimson Forest)",
        },
        "spawn_note": "Triệu hồi tại Nether bằng Bọc Huyết Tương Biến Dị",
    },
    {
        "group": "4b",
        "id": "forsaken",
        "mm_id": "TRIP_BOSS_THE_FORSAKEN",
        "src": "forsaken.bbmodel",
        "display": "&8&lThe Forsaken — Quỷ Mù Bóng Tối &8[Dungeon Boss]",
        "title": "The Forsaken",
        "tier": "DUNGEON_BOSS (Tier 4)",
        "mc_type": "WITHER_SKELETON",
        "hp": 1350,
        "dmg": 19,
        "armor": 14,
        "speed": 0.36,
        "kb_res": 0.95,
        "bar_color": "PURPLE",
        "bar_range": 64,
        "eye_drop": "wither_eye",
        "trophy_name": "Tinh Chất Hắc Ám Thuần Khiết",
        "trophy_color": "#6366F1",
        "trophy_base": "minecraft:echo_shard",
        "fire_immune": True,
        "anim_map": None,
        "skill1": ("ForsakenSonicScreech", "skill_sonic_screech", "entity.warden.sonic_boom", "sonic_boom", 24, 15, 160),
        "skill2": ("ForsakenShadowPounce", "attack", "entity.warden.roar", "sculk_soul", 22, 8, 210),
        "ultimate": ("ForsakenAbyssalDarkness", "phase_enrage", "entity.warden.emerge", "squid_ink", 30, 14, 480),
        "summon": None,
        "spawn_note": "Ancient City Overhaul / Hang Bóng Tối",
    },
    {
        "group": "4b",
        "id": "tremorzilla",
        "mm_id": "TRIP_BOSS_TREMORZILLA",
        "src": "tremorzilla.bbmodel",
        "display": "&a&lTremorzilla — Kaiju Hạt Nhân &8[World Boss]",
        "title": "Tremorzilla",
        "tier": "WORLD_BOSS (Tier 4)",
        "mc_type": "IRON_GOLEM",
        "hp": 2500,
        "dmg": 22,
        "armor": 16,
        "speed": 0.28,
        "kb_res": 1.00,
        "bar_color": "GREEN",
        "bar_range": 96,
        "eye_drop": "exotic_eye",
        "trophy_name": "Lõi Phản Ứng Hạt Nhân",
        "trophy_color": "#22C55E",
        "trophy_base": "minecraft:emerald_block",
        "fire_immune": True,
        "anim_map": None,
        "skill1": ("TremorAtomicBreath", "skill_atomic_breath", "entity.ender_dragon.growl", "happy_villager", 28, 18, 180),
        "skill2": ("TremorTailQuake", "skill_tail_quake", "entity.generic.explode", "explosion", 24, 10, 240),
        "ultimate": ("TremorNuclearMeltdown", "phase_enrage", "entity.wither.spawn", "totem_of_undying", 36, 15, 540),
        "summon": {
            "id": "nuclear_core_summon",
            "name": "Thanh Nhiên Liệu Uranium (Triệu Hồi Tremorzilla)",
            "color": "#22C55E",
            "base": "minecraft:slime_ball",
            "recipe": {"pattern": ["EGE", "GDG", "EGE"], "key": {"E": "minecraft:emerald", "G": "minecraft:glowstone_dust", "D": "minecraft:diamond_block"}},
            "biome_note": "Hang sâu / Khu vực trống Overworld",
        },
        "spawn_note": "Triệu hồi bằng Thanh Nhiên Liệu Uranium",
    },
    {
        "group": "4b",
        "id": "hullbreaker",
        "mm_id": "TRIP_BOSS_HULLBREAKER",
        "src": "hullbreaker.bbmodel",
        "display": "&b&lHullbreaker — Thủy Quái Vực Sâu &8[World Boss]",
        "title": "Hullbreaker",
        "tier": "WORLD_BOSS (Tier 4)",
        "mc_type": "ELDER_GUARDIAN",
        "hp": 2200,
        "dmg": 18,
        "armor": 14,
        "speed": 0.34,
        "kb_res": 0.95,
        "bar_color": "BLUE",
        "bar_range": 96,
        "eye_drop": "guardian_eye",
        "trophy_name": "Ngọc Trai Vực Thẳm",
        "trophy_color": "#06B6D4",
        "trophy_base": "minecraft:heart_of_the_sea",
        "fire_immune": False,
        "anim_map": None,
        "skill1": ("HullbreakerAbyssalLunge", "skill_abyssal_lunge", "entity.elder_guardian.curse", "bubble", 22, 12, 160),
        "skill2": ("HullbreakerMaelstrom", "skill_maelstrom_chomp", "entity.drowned.shoot", "splash", 20, 10, 220),
        "ultimate": ("HullbreakerDepthCrush", "phase_enrage", "entity.elder_guardian.ambient", "glow", 30, 14, 500),
        "summon": {
            "id": "abyssal_pearl_summon",
            "name": "Chuông Triệu Hồi Vực Thẳm (Triệu Hồi Hullbreaker)",
            "color": "#06B6D4",
            "base": "minecraft:nautilus_shell",
            "recipe": {"pattern": ["PNP", "NHN", "PNP"], "key": {"P": "minecraft:prismarine_shard", "N": "minecraft:nautilus_shell", "H": "minecraft:heart_of_the_sea"}},
            "biome_note": "Đại Dương Sâu (Deep Ocean)",
        },
        "spawn_note": "Triệu hồi tại Đại Dương Sâu bằng Chuông Vực Thẳm",
    },
    {
        "group": "4b",
        "id": "luxtructosaurus",
        "mm_id": "TRIP_BOSS_LUXTRUCTOSAURUS",
        "src": "luxtructosaurus.bbmodel",
        "display": "&6&lLuxtructosaurus — Bạo Chúa Dung Nham &8[World Boss]",
        "title": "Luxtructosaurus",
        "tier": "WORLD_BOSS (Tier 5)",
        "mc_type": "IRON_GOLEM",
        "hp": 3200,
        "dmg": 24,
        "armor": 18,
        "speed": 0.30,
        "kb_res": 1.00,
        "bar_color": "RED",
        "bar_range": 96,
        "eye_drop": "nether_eye",
        "trophy_name": "Mảnh Kiến Tạo Địa Chấn",
        "trophy_color": "#F97316",
        "trophy_base": "minecraft:magma_cream",
        "fire_immune": True,
        "anim_map": None,
        "skill1": ("LuxVolcanicEruption", "skill_volcanic_eruption", "entity.generic.explode", "lava", 28, 12, 170),
        "skill2": ("LuxMeteorStomp", "skill_meteor_stomp", "entity.ravager.roar", "flame", 26, 10, 240),
        "ultimate": ("LuxExtinctionCataclysm", "phase_enrage", "entity.ender_dragon.growl", "soul_fire_flame", 38, 16, 540),
        "summon": {
            "id": "amber_curiosity_summon",
            "name": "Hổ Phách Cổ Đại (Triệu Hồi Luxtructosaurus)",
            "color": "#F97316",
            "base": "minecraft:blaze_powder",
            "recipe": {"pattern": ["MBM", "BNB", "MBM"], "key": {"M": "minecraft:magma_block", "B": "minecraft:bone_block", "N": "minecraft:netherite_ingot"}},
            "biome_note": "Nether / Hang Nham Thạch",
        },
        "spawn_note": "Triệu hồi bằng Hổ Phách Cổ Đại",
    },

    # ==================== GROUP 4C: 4 GRAVESTONE DUNGEON BOSSES ====================
    {
        "group": "4c",
        "id": "blazing_devil",
        "mm_id": "TRIP_BOSS_BLAZING_DEVIL",
        "src": "blazing_devil.bbmodel",
        "display": "&c&lBlazing Devil — Ác Quỷ Địa Ngục &8[Dungeon Boss]",
        "title": "Blazing Devil",
        "tier": "DUNGEON_BOSS (Tier 3)",
        "mc_type": "WITHER_SKELETON",
        "hp": 920,
        "dmg": 15,
        "armor": 12,
        "speed": 0.33,
        "kb_res": 0.85,
        "bar_color": "RED",
        "bar_range": 56,
        "eye_drop": "nether_eye",
        "trophy_name": "Sừng Ác Quỷ Rực Cháy",
        "trophy_color": "#EA580C",
        "trophy_base": "minecraft:blaze_rod",
        "fire_immune": True,
        "anim_map": None,
        "skill1": ("DevilHellfireTrident", "skill_hellfire_trident", "item.trident.throw", "flame", 19, 12, 150),
        "skill2": ("DevilInfernoDive", "fly", "entity.blaze.shoot", "lava", 20, 8, 220),
        "ultimate": ("DevilBrimstoneNova", "phase_enrage", "entity.ghast.scream", "soul_fire_flame", 27, 13, 460),
        "summon": None,
        "spawn_note": "Pháo đài Nether (DnT / Incendium)",
    },
    {
        "group": "4c",
        "id": "grimgar_bugbear",
        "mm_id": "TRIP_BOSS_GRIMGAR",
        "src": "grimgar_bugbear.bbmodel",
        "display": "&6&lGrimgar — Chiến Tướng Hung Tàn &8[Dungeon Boss]",
        "title": "Grimgar",
        "tier": "DUNGEON_BOSS (Tier 2)",
        "mc_type": "IRON_GOLEM",
        "hp": 680,
        "dmg": 14,
        "armor": 10,
        "speed": 0.30,
        "kb_res": 0.85,
        "bar_color": "YELLOW",
        "bar_range": 48,
        "eye_drop": "evil_eye",
        "trophy_name": "Nanh Chiến Tướng Grimgar",
        "trophy_color": "#D97706",
        "trophy_base": "minecraft:goat_horn",
        "fire_immune": False,
        "anim_map": None,
        "skill1": ("GrimgarEarthquakeSmash", "skill_earthquake_smash", "entity.ravager.attack", "crit", 18, 7, 150),
        "skill2": ("GrimgarFrenzyCleave", "skill_frenzy_cleave", "entity.player.attack.sweep", "sweep_attack", 16, 6, 200),
        "ultimate": ("GrimgarWarlordRampage", "phase_enrage", "entity.ravager.roar", "angry_villager", 24, 10, 440),
        "summon": None,
        "spawn_note": "Hầm ngục Rừng & Dungeons & Taverns",
    },
    {
        "group": "4c",
        "id": "blighted_marrow",
        "mm_id": "TRIP_BOSS_BLIGHTED_MARROW",
        "src": "blighted_marrow.bbmodel",
        "display": "&2&lThe Blighted Marrow — Tướng Xương Dịch Bệnh &8[Dungeon Boss]",
        "title": "The Blighted Marrow",
        "tier": "DUNGEON_BOSS (Tier 3)",
        "mc_type": "WITHER_SKELETON",
        "hp": 860,
        "dmg": 14,
        "armor": 12,
        "speed": 0.31,
        "kb_res": 0.85,
        "bar_color": "GREEN",
        "bar_range": 48,
        "eye_drop": "undead_eye",
        "trophy_name": "Tủy Xương Dịch Bệnh",
        "trophy_color": "#84CC16",
        "trophy_base": "minecraft:bone",
        "fire_immune": False,
        "anim_map": None,
        "skill1": ("MarrowPlagueNova", "skill_plague_nova", "entity.wither.shoot", "sneeze", 17, 8, 160),
        "skill2": ("MarrowBlightCleave", "skill_blight_cleave", "entity.skeleton.hurt", "witch", 18, 6, 210),
        "ultimate": ("MarrowPestilenceStorm", "phase_enrage", "entity.wither.spawn", "spore_blossom_air", 25, 12, 460),
        "summon": None,
        "spawn_note": "Hầm mộ Cổ & Stronghold",
    },
    {
        "group": "4c",
        "id": "morbex_feared",
        "mm_id": "TRIP_BOSS_MORBEX",
        "src": "morbex_feared.bbmodel",
        "display": "&5&lMorbex — Tử Linh Pháp Sư &8[Dungeon Boss]",
        "title": "Morbex the Feared One",
        "tier": "DUNGEON_BOSS (Tier 3)",
        "mc_type": "EVOKER",
        "hp": 820,
        "dmg": 15,
        "armor": 10,
        "speed": 0.32,
        "kb_res": 0.80,
        "bar_color": "PURPLE",
        "bar_range": 56,
        "eye_drop": "undead_eye",
        "trophy_name": "Cổ Thư Hắc Ám Morbex",
        "trophy_color": "#9333EA",
        "trophy_base": "minecraft:book",
        "fire_immune": True,
        "anim_map": None,
        "skill1": ("MorbexDreadBarrage", "skill_dread_barrage", "entity.evoker.cast_spell", "witch", 18, 14, 150),
        "skill2": ("MorbexVoidRitual", "skill_void_ritual", "entity.illusioner.cast_spell", "portal", 20, 9, 230),
        "ultimate": ("MorbexSoulHarvest", "phase_enrage", "entity.wither.ambient", "soul", 26, 13, 460),
        "summon": None,
        "spawn_note": "Tháp Phù Thủy / Structory Towers / Dungeon",
    },

    # ==================== GROUP 4D: 5 VANILLA-MC MINI-BOSSES ====================
    {
        "group": "4d",
        "id": "fair_challenger",
        "mm_id": "TRIP_BOSS_FAIR_CHALLENGER",
        "src": "fair_challenger.bbmodel",
        "display": "&e&lFair Challenger — Vị Vua Sa Ngã &8[Mini-Boss]",
        "title": "Fair Challenger",
        "tier": "MINI_BOSS (Tier 2)",
        "mc_type": "VINDICATOR",
        "hp": 360,
        "dmg": 11,
        "armor": 10,
        "speed": 0.32,
        "kb_res": 0.70,
        "bar_color": "YELLOW",
        "bar_range": 32,
        "eye_drop": "cold_eye",
        "trophy_name": "Vương Miện Vị Vua Sa Ngã",
        "trophy_color": "#EAB308",
        "trophy_base": "minecraft:golden_apple",
        "fire_immune": False,
        "anim_map": None,
        "skill1": ("ChallengerRoyalCleave", "skill_royal_cleave", "entity.player.attack.sweep", "crit", 14, 5, 130),
        "skill2": ("ChallengerJudgmentThrust", "skill_judgment_thrust", "entity.player.attack.crit", "end_rod", 16, 7, 200),
        "ultimate": None,
        "summon": None,
        "spawn_note": "Tàn tích Hoàng gia / Tháp Tuyết",
    },
    {
        "group": "4d",
        "id": "magnetron",
        "mm_id": "TRIP_BOSS_MAGNETRON",
        "src": "magnetron.bbmodel",
        "display": "&9&lMagnetron — Người Máy Từ Trường &8[Mini-Boss]",
        "title": "Magnetron",
        "tier": "MINI_BOSS (Tier 3)",
        "mc_type": "IRON_GOLEM",
        "hp": 460,
        "dmg": 13,
        "armor": 14,
        "speed": 0.26,
        "kb_res": 0.90,
        "bar_color": "BLUE",
        "bar_range": 32,
        "eye_drop": "lost_eye",
        "trophy_name": "Lõi Nam Châm Lưỡng Cực",
        "trophy_color": "#3B82F6",
        "trophy_base": "minecraft:iron_block",
        "fire_immune": True,
        "anim_map": None,
        "skill1": ("MagnetronMagneticPull", "skill_1", "block.beacon.power_select", "electric_spark", 14, 10, 150),
        "skill2": ("MagnetronPolarityBeam", "skill_2", "entity.lightning_bolt.thunder", "crit", 18, 12, 220),
        "ultimate": None,
        "summon": None,
        "spawn_note": "Hầm mỏ sâu (Hopo Mineshaft) & Hang Từ",
    },
    {
        "group": "4d",
        "id": "farseer",
        "mm_id": "TRIP_BOSS_FARSEER",
        "src": "farseer.bbmodel",
        "display": "&d&lFarseer — Kẻ Thấy Tương Lai &8[Mini-Boss]",
        "title": "Farseer",
        "tier": "MINI_BOSS (Tier 3)",
        "mc_type": "BLAZE",
        "hp": 420,
        "dmg": 12,
        "armor": 8,
        "speed": 0.34,
        "kb_res": 0.70,
        "bar_color": "PURPLE",
        "bar_range": 36,
        "eye_drop": "cryptic_eye",
        "trophy_name": "Nhãn Cầu Tiên Tri",
        "trophy_color": "#C084FC",
        "trophy_base": "minecraft:ender_pearl",
        "fire_immune": True,
        "anim_map": None,
        "skill1": ("FarseerPsychicBeam", "skill_1", "entity.enderman.stare", "portal", 16, 14, 140),
        "skill2": ("FarseerMindShatter", "skill_2", "entity.elder_guardian.curse", "enchant", 15, 9, 220),
        "ultimate": None,
        "summon": None,
        "spawn_note": "Vùng biên giới & The End / Tháp Cổ",
    },
    {
        "group": "4d",
        "id": "mimic",
        "mm_id": "TRIP_BOSS_MIMIC",
        "src": "mimic.bbmodel",
        "display": "&6&lMimic — Rương Ăn Thịt &8[Mini-Boss]",
        "title": "Mimic",
        "tier": "MINI_BOSS (Tier 1)",
        "mc_type": "ZOMBIE",
        "hp": 220,
        "dmg": 10,
        "armor": 8,
        "speed": 0.33,
        "kb_res": 0.60,
        "bar_color": "YELLOW",
        "bar_range": 24,
        "eye_drop": "rogue_eye",
        "trophy_name": "Chiếc Răng Vàng Của Mimic",
        "trophy_color": "#F59E0B",
        "trophy_base": "minecraft:gold_nugget",
        "fire_immune": False,
        "anim_map": None,
        "skill1": ("MimicTongueLash", "skill_1", "block.chest.open", "crit", 12, 6, 110),
        "skill2": ("MimicLeapingChomp", "skill_2", "entity.evoker_fangs.attack", "damage_indicator", 15, 5, 170),
        "ultimate": None,
        "summon": None,
        "spawn_note": "Hầm ngục, Đền Rừng & Hầm Mỏ (rơi Cổ Vật Bước 5)",
    },
    {
        "group": "4d",
        "id": "witch_sister",
        "mm_id": "TRIP_BOSS_WITCH_KAIDAIA",
        "src": "witch_sister.bbmodel",
        "display": "&5&lKaidaia — Trưởng Tỷ Phù Thủy &8[Coven Mini-Boss]",
        "title": "Witch Sisters (Kaidaia, Malificaia, Sylvanaia)",
        "tier": "MINI_BOSS (Tier 2)",
        "mc_type": "WITCH",
        "hp": 320,
        "dmg": 10,
        "armor": 6,
        "speed": 0.30,
        "kb_res": 0.65,
        "bar_color": "PURPLE",
        "bar_range": 36,
        "eye_drop": "witch_eye",
        "trophy_name": "Bùa Nguyền Tam Tỷ Phù Thủy",
        "trophy_color": "#A855F7",
        "trophy_base": "minecraft:amethyst_shard",
        "fire_immune": False,
        "anim_map": None,
        "skill1": ("WitchHexPotion", "skill_1", "entity.witch.throw", "witch", 13, 12, 130),
        "skill2": ("WitchCovenRitual", "skill_2", "entity.witch.celebrate", "dragon_breath", 15, 10, 220),
        "ultimate": None,
        "summon": {
            "id": "coven_chalice_summon",
            "name": "Chén Độc Tam Tỷ (Triệu Hồi Witch Sisters)",
            "color": "#A855F7",
            "base": "minecraft:glass_bottle",
            "recipe": {"pattern": ["AGA", "GSG", "AGA"], "key": {"A": "minecraft:amethyst_shard", "G": "minecraft:glowstone_dust", "S": "minecraft:fermented_spider_eye"}},
            "biome_note": "Đầm Lầy / Túp Lều Phù Thủy",
        },
        "spawn_note": "Túp Lều Đầm Lầy (DnT) hoặc Triệu hồi bằng Chén Độc Tam Tỷ (tự gọi đủ 3 chị em!)",
    },
]


def write_json(path: Path, obj: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def normalize_bbmodel_for_bettermodel(src_path: Path, dst_path: Path, boss_id: str, custom_map: dict | None) -> list[str]:
    """
    Copy .bbmodel to BetterModel/models/trip_<id>.bbmodel with short normalized animation names
    (idle, walk, run, fly, attack, hurt, death, spawn, phase_enrage, skill_*) so BetterModel 3.8
    automatically binds standard locomotion/attack/death clips AND MythicMobs state{} calls match 100%.
    """
    data = json.loads(src_path.read_text(encoding="utf-8"))
    prefix = f"animation.{boss_id}."
    anims = data.get("animations") or []
    existing_names: set[str] = set()
    normalized: list[str] = []

    # First pass: shorten animation.<id>.<clip> -> <clip>
    for a in anims:
        raw_name = a.get("name", "")
        if raw_name.startswith(prefix):
            short = raw_name[len(prefix):]
            a["name"] = short
        existing_names.add(a["name"])

    # Second pass: add normalized aliases for JAR-imported models (royal_guard_idel -> idle, die -> death, etc.)
    if custom_map:
        by_name = {a["name"]: a for a in anims}
        for target_alias, source_name in custom_map.items():
            if target_alias not in by_name and source_name in by_name:
                cloned = json.loads(json.dumps(by_name[source_name]))
                cloned["name"] = target_alias
                cloned["uuid"] = f"{cloned.get('uuid', 'alias')[:28]}_{target_alias[:7]}"
                anims.append(cloned)
                by_name[target_alias] = cloned

    data["animations"] = anims
    normalized = [a["name"] for a in anims]
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    dst_path.write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
    return normalized


def build_boss_mob_yaml(b: dict, available_anims: list[str]) -> str:
    mid = f"trip_{b['id']}"
    has_spawn = "spawn" in available_anims
    has_phase = "phase_enrage" in available_anims
    has_death = "death" in available_anims
    has_attack = "attack" in available_anims

    dmg_mods = [
        "    - FALL 0",
        "    - SUFFOCATION 0",
        "    - CRAMMING 0",
        "    - DROWNING 0",
        "    - BLOCK_EXPLOSION 0.35",
        "    - ENTITY_EXPLOSION 0.35",
    ]
    if b["fire_immune"]:
        dmg_mods += ["    - FIRE 0", "    - FIRE_TICK 0", "    - LAVA 0", "    - HOT_FLOOR 0"]

    skills = [
        f"    - model{{mid={mid};damagetint=true}} @Self ~onSpawn",
    ]
    if has_spawn:
        skills.append(f"    - state{{mid={mid};s=spawn;li=2;lo=4}} @Self ~onSpawn")
    if b["mm_id"] == "TRIP_BOSS_WITCH_KAIDAIA":
        skills.append("    - skill{s=WitchSummonSisters} @Self ~onSpawn")
    if has_attack:
        skills.append(f"    - state{{mid={mid};s=attack;li=1;lo=2}} @Self ~onAttack")

    s1_name, _, _, _, _, _, s1_cd = b["skill1"]
    s2_name, _, _, _, _, _, s2_cd = b["skill2"]
    skills.append(f"    - skill{{s={s1_name}}} @Target ~onTimer:{s1_cd}")
    skills.append(f"    - skill{{s={s2_name}}} @Target ~onTimer:{s2_cd}")

    if b["ultimate"]:
        u_name, _, _, _, _, _, u_cd = b["ultimate"]
        # Phase 2 transition at <= 65% HP, Phase 3 Enrage + Ultimate at <= 35% HP
        skills.append(f"    - skill{{s=TripPhase2Shift_{b['id']}}} @Self ~onDamaged <65% 1")
        skills.append(f"    - skill{{s=TripPhase3Enrage_{b['id']}}} @Self ~onDamaged <35% 1")
        skills.append(f"    - skill{{s={u_name}}} @Target ~onTimer:{u_cd} <45%")

    if has_death:
        skills.append(f"    - state{{mid={mid};s=death;li=1;lo=0}} @Self ~onDeath")
    skills.append("    - skill{s=TripBossDeathAnnounce} @Self ~onDeath")

    # Note: BossBar + PreventOtherDrops + ThreatTable (100% MythicMobs 5.14 Free compatible!)
    lines = [
        f"{b['mm_id']}:",
        f"  Type: {b['mc_type']}",
        f"  Display: '{b['display']}'",
        f"  Health: {b['hp']}",
        f"  Damage: {b['dmg']}",
        f"  Armor: {b['armor']}",
        "  Options:",
        f"    MovementSpeed: {b['speed']}",
        f"    KnockbackResistance: {b['kb_res']}",
        "    FollowRange: 48",
        "    PreventOtherDrops: true",
        "    PreventRandomEquipment: true",
        "    PreventSunburn: true",
        "    Despawn: false",
        "    Silent: true",
        "  BossBar:",
        "    Enabled: true",
        f"    Title: '{b['display']}'",
        f"    Range: {b['bar_range']}",
        f"    Color: {b['bar_color']}",
        "    Style: SEGMENTED_10",
        "  DamageModifiers:",
        *dmg_mods,
        "  Drops:",
        f"    - TRIP_DROP_{b['id'].upper()}",
        "  Skills:",
        *skills,
        "",
    ]
    return "\n".join(lines)


def build_boss_skills_yaml(b: dict, available_anims: list[str]) -> str:
    mid = f"trip_{b['id']}"
    blocks = []

    def make_skill_block(skill_tuple, is_ult: bool = False) -> str:
        sname, anim, sfx, particle, dmg, radius, _ = skill_tuple
        use_anim = anim if anim in available_anims else ("attack" if "attack" in available_anims else available_anims[0])
        telegraph_ticks = 28 if is_ult else 16
        ring_color = "flame" if is_ult else "crit"
        return "\n".join(
            [
                f"{sname}:",
                "  Cooldown: 4",
                "  Conditions:",
                f"    - targetwithin{{{radius + 6}}}",
                "  Skills:",
                "    # Phase 1: Telegraph (Anticipation animation + ground warning ring + sound)",
                f"    - state{{mid={mid};s={use_anim};li=2;lo=3}} @Self",
                f"    - sound{{s={sfx};v=1.4;p=0.75}} @Self",
                f"    - effect:particlering{{p={ring_color};r={radius};points={radius * 6}}} @Self",
                f"    - delay {telegraph_ticks}",
                "    # Phase 2: Active Strike + VFX",
                f"    - sound{{s={sfx};v=1.6;p=1.05}} @Self",
                f"    - effect:particles{{p={particle};a={45 if is_ult else 28};hs={radius * 0.45:.1f};vs=1.2;s=0.12}} @Self",
                f"    - damage{{a={dmg}}} @PlayersInRadius{{r={radius}}}",
                f"    - throw{{v={1.4 if is_ult else 0.7};vy={0.65 if is_ult else 0.35}}} @PlayersInRadius{{r={radius}}}",
                f"    - potion{{t=SLOWNESS;d={80 if is_ult else 40};l=1}} @PlayersInRadius{{r={radius}}}",
                "",
            ]
        )

    blocks.append(make_skill_block(b["skill1"], is_ult=False))
    blocks.append(make_skill_block(b["skill2"], is_ult=False))
    if b["ultimate"]:
        blocks.append(make_skill_block(b["ultimate"], is_ult=True))
        p_anim = "phase_enrage" if "phase_enrage" in available_anims else ("attack" if "attack" in available_anims else available_anims[0])
        blocks.append(
            "\n".join(
                [
                    f"TripPhase2Shift_{b['id']}:",
                    "  Cooldown: 9999",
                    "  Skills:",
                    f"    - state{{mid={mid};s={p_anim};li=2;lo=4}} @Self",
                    "    - sound{s=entity.ender_dragon.growl;v=1.6;p=0.9} @Self",
                    "    - effect:particlering{p=end_rod;r=6;points=36} @Self",
                    "    - throw{v=1.2;vy=0.5} @PlayersInRadius{r=7}",
                    f"    - message{{m=\"&6&l[BOSS] &e{b['title']} &7bước vào &c&lGIAI ĐOẠN 2 &7— Sát thương và tốc độ tăng mạnh!\"}} @PlayersInRadius{{r=48}}",
                    "    - potion{t=RESISTANCE;d=50;l=3} @Self",
                    "",
                    f"TripPhase3Enrage_{b['id']}:",
                    "  Cooldown: 9999",
                    "  Skills:",
                    f"    - state{{mid={mid};s={p_anim};li=2;lo=4}} @Self",
                    "    - sound{s=entity.wither.spawn;v=1.8;p=0.8} @Self",
                    "    - effect:particlering{p=soul_fire_flame;r=8;points=48} @Self",
                    "    - throw{v=1.6;vy=0.65} @PlayersInRadius{r=8}",
                    f"    - message{{m=\"&4&l[CUỒNG NỘ] &c{b['title']} &7đã kích hoạt &4&lTUYỆT KỸ GIAI ĐOẠN 3!\"}} @PlayersInRadius{{r=64}}",
                    "    - potion{t=SPEED;d=600;l=1} @Self",
                    "    - potion{t=STRENGTH;d=600;l=0} @Self",
                    "",
                ]
            )
        )
    return "\n".join(blocks)


def build_boss_droptable_yaml(b: dict) -> str:
    drops = [
        "    - exp 450 1",
        f'    - cmd{{cmd="loot give <trigger.name> loot {NS}:item/boss_trophy/{b["id"]}"}} 1',
    ]
    if b["eye_drop"]:
        drops.append(f'    - cmd{{cmd="loot give <trigger.name> loot {NS}:item/eye/{b["eye_drop"]}"}} 1')
    return "\n".join([f"TRIP_DROP_{b['id'].upper()}:", "  Drops:", *drops, ""])


def main() -> int:
    BM_OUT.mkdir(parents=True, exist_ok=True)
    MM_MOBS.mkdir(parents=True, exist_ok=True)
    MM_SKILLS.mkdir(parents=True, exist_ok=True)
    MM_DROPS.mkdir(parents=True, exist_ok=True)

    group_mobs: dict[str, list[str]] = {"4a": [], "4b": [], "4c": [], "4d": []}
    group_skills: dict[str, list[str]] = {"4a": [], "4b": [], "4c": [], "4d": []}
    all_drops: list[str] = []
    summon_bosses: list[dict] = []

    # 1. Normalize all 20 .bbmodel files into BetterModel/models/trip_<id>.bbmodel + build MythicMobs YAML
    for b in BOSSES:
        src = MODELS_SRC / b["src"]
        if not src.exists():
            raise FileNotFoundError(f"Missing approved boss model: {src}")
        dst = BM_OUT / f"trip_{b['id']}.bbmodel"
        anims = normalize_bbmodel_for_bettermodel(src, dst, b["id"], b["anim_map"])
        group_mobs[b["group"]].append(build_boss_mob_yaml(b, anims))
        group_skills[b["group"]].append(build_boss_skills_yaml(b, anims))
        all_drops.append(build_boss_droptable_yaml(b))
        if b["summon"]:
            summon_bosses.append(b)

        # 2. Canonical Datapack 26.3 Boss Trophy Loot Table (used in Step 5 Altar Crafting!)
        write_json(
            DP / f"data/{NS}/loot_table/item/boss_trophy/{b['id']}.json",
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
                                        "components": {
                                            "minecraft:item_name": {
                                                "text": b["trophy_name"],
                                                "color": b["trophy_color"],
                                                "bold": True,
                                            },
                                            "minecraft:item_model": f"{NS}:trophy/{b['id']}",
                                            "minecraft:rarity": "epic",
                                            "minecraft:enchantment_glint_override": True,
                                            "minecraft:custom_data": {
                                                f"{NS}:item": f"trophy_{b['id']}",
                                                f"{NS}:boss_trophy": True,
                                                f"{NS}:boss_id": b["id"],
                                            },
                                        },
                                    },
                                    {
                                        "type": "minecraft:set_lore",
                                        "entity": "this",
                                        "mode": "replace_all",
                                        "lore": [
                                            {"text": f"Chiến lợi phẩm từ {b['title']} ({b['tier']})", "color": "gold", "italic": False},
                                            {"text": "Dùng để rèn Vũ Khí 3D Huyền Thoại tại Bàn Tế (Bước 5)", "color": "gray", "italic": True},
                                        ],
                                    },
                                ],
                            }
                        ],
                    }
                ]
            },
        )

    # Add 2 Coven Sister companions for Witch Sisters (Malificaia & Sylvanaia) sharing trip_witch_sister!
    sisters_extra = """
TRIP_BOSS_WITCH_MALIFICAIA:
  Type: WITCH
  Display: '&c&lMalificaia — Nhị Tỷ Hỏa Nguyền &8[Coven]'
  Health: 260
  Damage: 10
  Armor: 5
  Options:
    MovementSpeed: 0.31
    KnockbackResistance: 0.60
    FollowRange: 42
    PreventOtherDrops: true
    PreventSunburn: true
    Despawn: false
    Silent: true
  DamageModifiers:
    - FALL 0
    - FIRE 0
    - LAVA 0
  Skills:
    - model{mid=trip_witch_sister;damagetint=true} @Self ~onSpawn
    - state{mid=trip_witch_sister;s=spawn;li=2;lo=4} @Self ~onSpawn
    - skill{s=WitchHexPotion} @Target ~onTimer:140
    - state{mid=trip_witch_sister;s=death;li=1;lo=0} @Self ~onDeath

TRIP_BOSS_WITCH_SYLVANAIA:
  Type: WITCH
  Display: '&b&lSylvanaia — Tam Muội Băng Thuật &8[Coven]'
  Health: 260
  Damage: 9
  Armor: 5
  Options:
    MovementSpeed: 0.31
    KnockbackResistance: 0.60
    FollowRange: 42
    PreventOtherDrops: true
    PreventSunburn: true
    Despawn: false
    Silent: true
  DamageModifiers:
    - FALL 0
    - FREEZE 0
  Skills:
    - model{mid=trip_witch_sister;damagetint=true} @Self ~onSpawn
    - state{mid=trip_witch_sister;s=spawn;li=2;lo=4} @Self ~onSpawn
    - skill{s=WitchCovenRitual} @Target ~onTimer:180
    - state{mid=trip_witch_sister;s=death;li=1;lo=0} @Self ~onDeath
"""
    group_mobs["4d"].append(sisters_extra.strip() + "\n")

    # Write modular MythicMobs files
    group_filenames = {
        "4a": "group_4a_jar_bosses.yml",
        "4b": "group_4b_world_bosses.yml",
        "4c": "group_4c_gravestone_bosses.yml",
        "4d": "group_4d_mini_bosses.yml",
    }
    for g, fname in group_filenames.items():
        write_text(MM_MOBS / fname, f"# Trip Monogatari Bosses — Group {g.upper()} (MythicMobs 5.14 + BetterModel 3.8)\n\n" + "\n".join(group_mobs[g]))
        write_text(MM_SKILLS / f"trip_boss_skills_{g}.yml", f"# Trip Monogatari Boss Skills — Group {g.upper()}\n\n" + "\n".join(group_skills[g]))

    # Common shared skills (Death announcement + Coven Trio Summon)
    write_text(
        MM_SKILLS / "trip_boss_common.yml",
        """
# Shared Utility Skills for Trip Monogatari 20 Bosses (MythicMobs 5.14 Free)

TripBossDeathAnnounce:
  Skills:
    - sound{s=ui.toast.challenge_complete;v=1.5;p=0.9} @PlayersInRadius{r=64}
    - effect:particles{p=totem_of_undying;a=60;hs=1.5;vs=1.5;s=0.25} @Self
    - message{m="&6&l✦ [CHIẾN CÔNG] &e<caster.name> &7đã bị hạ gục!"} @PlayersInRadius{r=96}
    - command{c="execute at <caster.uuid> run function trip_monogatari:altar/spawn_victory_altar"} @Self
    - command{c="loot give <target.name> loot trip_monogatari:item/blank_codex_book"} @PlayersInRadius{r=32}
    - message{m="&d&l✦ [BÀN TẾ RÈN 3D] &7Một &eBàn Tế Rèn Thần Binh &7vừa hiện ra tại nơi Boss ngã! Ném &dSách Ấn Ký Trống &7lên Bàn Tế để mở &6Thần Binh Cổ Thư&7, rồi ném &bVũ Khí Nền + Chiến Lợi Phẩm Boss &7để rèn 3D (giữ nguyên Phù Phép)!"} @PlayersInRadius{r=64}

WitchSummonSisters:
  Cooldown: 9999
  Skills:
    - summon{type=TRIP_BOSS_WITCH_MALIFICAIA;amount=1;radius=3} @Self
    - summon{type=TRIP_BOSS_WITCH_SYLVANAIA;amount=1;radius=3} @Self
    - sound{s=entity.witch.celebrate;v=1.5;p=0.85} @Self
    - effect:particlering{p=witch;r=5;points=30} @Self
    - message{m="&5&l[TAM TỶ PHÙ THỦY] &dKaidaia, Malificaia & Sylvanaia &7đã hiện thân!"} @PlayersInRadius{r=48}
""",
    )

    write_text(MM_DROPS / "trip_boss_drops.yml", "# Trip Monogatari 20 Boss DropTables (linked to Step 3 Ender Eyes + Boss Trophies)\n\n" + "\n".join(all_drops))

    # 3. Datapack 26.3: 6 World / Ritual Boss Summon Relics + Recipes + 3s Ritual Functions!
    dialog_summon_actions = []
    trigger_dispatch_lines = []
    for s_idx, b in enumerate(summon_bosses, start=1):
        sm = b["summon"]
        sid = sm["id"]
        trig_val = 40 + s_idx

        # Summon Relic canonical loot table
        write_json(
            DP / f"data/{NS}/loot_table/item/summon/{sid}.json",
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
                                        "components": {
                                            "minecraft:item_name": {"text": sm["name"], "color": sm["color"], "bold": True},
                                            "minecraft:item_model": f"{NS}:summon/{sid}",
                                            "minecraft:max_stack_size": 1,
                                            "minecraft:rarity": "epic",
                                            "minecraft:enchantment_glint_override": True,
                                            "minecraft:custom_data": {
                                                f"{NS}:item": f"summon_{sid}",
                                                f"{NS}:summon_boss": b["mm_id"],
                                            },
                                        },
                                    },
                                    {
                                        "type": "minecraft:set_lore",
                                        "entity": "this",
                                        "mode": "replace_all",
                                        "lore": [
                                            {"text": f"Cầm trên tay & mở /trigger tm_dialog → Triệu Hồi {b['title']}", "color": "gold", "italic": False},
                                            {"text": f"Khu vực khuyến nghị: {sm['biome_note']}", "color": "gray", "italic": True},
                                        ],
                                    },
                                ],
                            }
                        ],
                    }
                ]
            },
        )

        # Crafting recipe for the Summon Relic
        write_json(
            DP / f"data/{NS}/recipe/summon_{sid}.json",
            {
                "type": "minecraft:crafting_shaped",
                "category": "misc",
                "pattern": sm["recipe"]["pattern"],
                "key": sm["recipe"]["key"],
                "result": {
                    "id": "minecraft:flint",
                    "count": 1,
                    "components": {
                        "minecraft:item_name": {"text": sm["name"], "color": sm["color"], "bold": True},
                        "minecraft:item_model": f"{NS}:summon/{sid}",
                        "minecraft:max_stack_size": 1,
                        "minecraft:rarity": "epic",
                        "minecraft:enchantment_glint_override": True,
                        "minecraft:custom_data": {
                            f"{NS}:item": f"summon_{sid}",
                            f"{NS}:summon_boss": b["mm_id"],
                        },
                        "minecraft:lore": [
                            {"text": f"Cầm trên tay & mở /trigger tm_dialog → Triệu Hồi {b['title']}", "color": "gold", "italic": False},
                            {"text": f"Khu vực khuyến nghị: {sm['biome_note']}", "color": "gray", "italic": True},
                        ],
                    },
                },
            },
        )

        # Summon ritual trigger function (verifies holding relic -> consumes -> 3s VFX ritual -> summons MythicMob!)
        write_text(
            DP / f"data/{NS}/function/boss/summon_{b['id']}.mcfunction",
            f"""
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:item":"summon_{sid}"}}] run tellraw @s [{{"text":"[Bàn Tế Triệu Hồi] ","color":"red","bold":true}},{{"text":"Bạn cần cầm ","color":"gray"}},{{"text":"{sm['name']}","color":"{sm['color']}","bold":true}},{{"text":" trên tay chính để triệu hồi!","color":"gray"}}]
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{{"{NS}:item":"summon_{sid}"}}] run return 0

clear @s *[minecraft:custom_data~{{"{NS}:item":"summon_{sid}"}}] 1
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 1.4 0.75
particle minecraft:portal ~ ~1.2 ~ 2.0 1.5 2.0 0.2 120 force
particle minecraft:end_rod ~ ~1.5 ~ 1.5 2.0 1.5 0.08 80 force
tellraw @a [{{"text":"✦ [TRIỆU HỒI BOSS] ","color":"{sm['color']}","bold":true}},{{"selector":"@s","color":"gold"}},{{"text":" đang triệu hồi ","color":"gray"}},{{"text":"{b['title']}","color":"{sm['color']}","bold":true}},{{"text":" — chuẩn bị chiến đấu trong 3 giây!","color":"gray"}}]
execute at @s run summon minecraft:marker ~ ~0.2 ~ {{Tags:["tm.summon_ritual","tm.summon_{b['id']}","tm.marker","smithed.entity","smithed.strict"]}}
""",
        )

        dialog_summon_actions.append(
            {
                "label": {"text": f"Triệu Hồi {b['title']}", "color": sm["color"]},
                "action": {"type": "minecraft:run_command", "command": f"trigger tm_dialog set {trig_val}"},
            }
        )
        trigger_dispatch_lines.append(
            f"execute if score @s tm_dialog matches {trig_val} at @s run function {NS}:boss/summon_{b['id']}"
        )

    # Ritual marker tick (runs inside unified loop/marker/main.mcfunction — spawns MythicMob at tick 60 = 3.0s!)
    ritual_tick = [
        "scoreboard players add @s tm.clock 1",
        "execute if score @s tm.clock matches 1..59 run particle minecraft:enchant ~ ~1.2 ~ 1.2 0.8 1.2 0.15 12 force",
        "execute if score @s tm.clock matches 20 run playsound minecraft:block.beacon.ambient block @a[distance=..48] ~ ~ ~ 1.2 0.7",
        "execute if score @s tm.clock matches 40 run playsound minecraft:block.beacon.ambient block @a[distance=..48] ~ ~ ~ 1.4 1.1",
    ]
    for b in summon_bosses:
        ritual_tick.append(
            f"execute if score @s tm.clock matches 60 if entity @s[tag=tm.summon_{b['id']}] run function {NS}:boss/exec_spawn_{b['id']}"
        )
        write_text(
            DP / f"data/{NS}/function/boss/exec_spawn_{b['id']}.mcfunction",
            f"""
particle minecraft:explosion_emitter ~ ~1 ~ 0 0 0 1 1 force
playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..96] ~ ~ ~ 1.5 0.85
summon minecraft:marker ~ ~ ~ {{Tags:["tm.spawn_boss","tm.spawn.{b['mm_id']}"]}}
kill @s
""",
        )
    ritual_tick.append("execute if score @s tm.clock matches 65.. run kill @s")
    write_text(DP / f"data/{NS}/function/boss/ritual_tick.mcfunction", "\n".join(ritual_tick))

    # Update unified loop/marker/main.mcfunction
    write_text(
        DP / f"data/{NS}/function/loop/marker/main.mcfunction",
        f"""
# Unified marker dispatch (zero extra @e scans!)
execute if entity @s[tag=tm.fld_anchor] run function {NS}:mechanic/fast_leaf_decay/tick_anchor
execute if entity @s[tag=tm.portal_cinematic] run function {NS}:end_remastered/portal/cinematic_tick
execute if entity @s[tag=tm.summon_ritual] run function {NS}:boss/ritual_tick
""",
    )

    # 4. Update Dialog Menus: main.json + boss_guide.json + handle_trigger.mcfunction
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

    write_json(
        DP / f"data/{NS}/dialog/boss_guide.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "20 Boss 3D — Bàn Tế Triệu Hồi (MythicMobs + BetterModel)", "color": "red", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Cầm Vật Phẩm Triệu Hồi trên tay chính và bấm nút bên dưới để kích hoạt nghi thức 3 giây gọi World/Coven Boss. Các Dungeon & Raid Boss xuất hiện tự nhiên trong Hầm ngục & Raid.",
                        "color": "gray",
                    },
                }
            ],
            "columns": 2,
            "actions": [
                *dialog_summon_actions,
                {
                    "label": {"text": "← Quay Lại Menu Chính", "color": "gray"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 1"},
                },
            ],
        },
    )

    write_text(
        DP / f"data/{NS}/function/dialog/handle_trigger.mcfunction",
        "\n".join(
            [
                f"execute if score @s tm_dialog matches 1 run dialog show @s {NS}:main",
                f"execute if score @s tm_dialog matches 10 run function {NS}:dialog/toggle_fast_leaf_decay",
                f"execute if score @s tm_dialog matches 20 run function {NS}:dialog/show_status",
                f"execute if score @s tm_dialog matches 30 run dialog show @s {NS}:eyes_guide",
                f"execute if score @s tm_dialog matches 31 run function {NS}:end_remastered/show_checklist",
                f"execute if score @s tm_dialog matches 32 run function {NS}:end_remastered/claim_map_cmd",
                f"execute if score @s tm_dialog matches 33 at @s run function {NS}:end_remastered/portal/scan_nearby",
                'execute if score @s tm_dialog matches 33 run tellraw @s [{"text":"[Cổng The End] ","color":"light_purple"},{"text":"Đã quét khung Cổng End quanh bạn — hãy cầm từng Mắt Ender 3D chuột phải vào khung!","color":"green"}]',
                f"execute if score @s tm_dialog matches 35 if entity @s[tag=tm.admin] run function {NS}:dialog/toggle_end_remastered",
                f"execute if score @s tm_dialog matches 40 run dialog show @s {NS}:boss_guide",
                *trigger_dispatch_lines,
                "scoreboard players set @s tm_dialog 0",
                "scoreboard players enable @s tm_dialog",
            ]
        ),
    )

    # 5. Write Step 4 Complete Boss Catalog
    doc_lines = [
        "# BƯỚC 4 — HỆ THỐNG 20 BOSS 3D (`MythicMobs 5.14` + `BetterModel 3.8` + Bàn Tế Triệu Hồi)",
        "",
        "> **Kiến trúc:** 20 file `.bbmodel` chuẩn hóa trong `plugin-config/BetterModel/models/trip_*.bbmodel` + **22 cấu hình Mob** (20 Boss + 2 chị em Witch Coven) + **56 Skills có Telegraph/3 Phase** + **20 DropTables** liên kết thẳng 16 Mắt Ender (Bước 3) & 20 Chiến Lợi Phẩm (Bước 5) + **6 Nghi Thức Triệu Hồi 3 giây** qua `/trigger tm_dialog`.",
        "",
        "## Bảng Tổng Hợp 20 Boss 3D",
        "",
        "| # | MythicMobs ID | BetterModel | Cấp / Tier | HP / DMG / Armor | Rơi Mắt Bước 3 | Cách gặp / Triệu hồi |",
        "|---|---|---|---|---|---|---|",
    ]
    for i, b in enumerate(BOSSES, start=1):
        eye_txt = f"`{b['eye_drop']}` (100%)" if b["eye_drop"] else "Chiến lợi phẩm"
        doc_lines.append(
            f"| {i} | `{b['mm_id']}` | `trip_{b['id']}` | {b['tier']} | `{b['hp']}` / `{b['dmg']}` / `{b['armor']}` | {eye_txt} | {b['spawn_note']} |"
        )
    doc_lines += [
        "",
        "## Lệnh Triệu Hồi & Kiểm Thử Nhanh cho Admin",
        "- Test từng Boss: `/mm mobs spawn TRIP_BOSS_VOID_WORM` *(hoặc bất kỳ ID nào trong bảng trên)*",
        "- Test lấy vật phẩm triệu hồi: `/loot give @s loot trip_monogatari:item/summon/mysterious_worm`",
        "- Chép toàn bộ `plugin-config/BetterModel/models/*.bbmodel` vào `plugins/BetterModel/models/` và `plugin-config/MythicMobs/*` vào `plugins/MythicMobs/` → chạy `/bm reload` & `/mm reload`.",
    ]
    (ROOT / "inventory" / "HE_THONG_20_BOSS_STEP4.md").write_text("\n".join(doc_lines) + "\n", encoding="utf-8")

    print(f"[OK] Step 4 built: 20 BetterModel .bbmodel files, 22 MythicMobs mob entries, 20 Boss DropTables, 20 Boss Trophies, 6 Summon Relics & Rituals!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
