#!/usr/bin/env python3
"""
Step 8 Builder — 5-Chapter Quest System (Advancements + Native 26.3 Dialog Quest Book)
& 1-Command Release Packager (`dist/`) for Trip Monogatari (Paper 26.3).

Generates:
1. 21 Advancements under `data/trip_monogatari/advancement/quests/` (Root + 5 Chapters x 4 Quests)
   with EXP rewards + celebratory announcements!
2. Native 26.3 Dialog Quest Book (`data/trip_monogatari/dialog/quest_book.json`) wired into `/trigger tm_dialog`.
3. Deployment-ready `dist/` bundle:
   - `dist/datapacks/` (25 external 26.3 packs + `zzz_trip_stellarity_nullscape_compat_26_3.zip` + `zzzz_trip_monogatari_26_3.zip`)
   - `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` (+ SHA-1)
   - `dist/resourcepacks/trip_monogatari_unified_rp_26_3_noshaders.zip` (+ SHA-1, Vulkan/Oraxen zero-shader safe)
   - `dist/plugin-config/BetterModel/` + `dist/plugin-config/MythicMobs/`
4. Final Deployment & QA Guide: `INSTALL_PAPER_26_3.md`
"""
from __future__ import annotations

import re
import hashlib
import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
DP = ROOT / "datapack" / "trip_monogatari"
RP = ROOT / "resourcepack" / "trip_monogatari"
EXT_DP = ROOT / "external-packs" / "datapacks-26.3"
EXT_RP = ROOT / "external-packs" / "resourcepacks-26.3"
CFG = ROOT / "plugin-config"
DIST = ROOT / "dist"
NS = "trip_monogatari"


def write_json(path: Path, obj: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def sha1_file(path: Path) -> str:
    h = hashlib.sha1()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_5_chapter_quests() -> int:
    """
    Build 3 Rich Native MC 26.3 Advancement Tabs (alongside the existing `end_remastered` 16-Eye Tab = 4 Tabs, 89 Advancements!):
      - Tab 1 (`quests/`): Hành Trình & Phiêu Lưu (Chương I Sinh Tồn, Chương II Cần Thủ 3 Chiều, Chương VI–VII Cổng The End & Stellarity, Chương X Khảo Cổ & Đĩa Nhạc)
      - Tab 2 (`boss_hunter/`): Săn Đủ 20 Boss 3D (Chương III Mini-Boss, Chương IV Raid & Dungeon, Chương V Nether, Chương VIII 5 World Boss & Huyền Thoại)
      - Tab 3 (`arsenal/`): Thợ Rèn 24 Thần Binh 3D & 16 Cổ Vật Curios (Chương IX Thần Binh T1–T5, 4 Món Chế Tạo/Khiên 3D & 6 Mũ 3D + 10 Curios)
    """
    for folder in ["quests", "boss_hunter", "arsenal"]:
        d = DP / f"data/{NS}/advancement/{folder}"
        if d.exists():
            shutil.rmtree(d)

    def inv_custom(key: str, val) -> dict:
        return {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:{key}": val}}}]}}

    def inv_item(items) -> dict:
        return {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": items}]}}

    def emit_tab(folder: str, root_cfg: dict, entries: list[dict]) -> int:
        tdir = DP / f"data/{NS}/advancement/{folder}"
        write_json(
            tdir / "root.json",
            {
                "display": {
                    "icon": root_cfg["icon"],
                    "title": {"text": root_cfg["title"], "color": root_cfg["color"], "bold": True},
                    "description": {"text": root_cfg["desc"], "color": "gray"},
                    "background": root_cfg["bg"],
                    "show_toast": True,
                    "announce_to_chat": False,
                },
                "criteria": {"enter_world": {"trigger": "minecraft:tick"}},
            },
        )
        for q in entries:
            adv: dict = {
                "parent": q["parent"],
                "display": {
                    "icon": q["icon"],
                    "title": {"text": q["title"], "color": q["color"], "bold": q["frame"] == "challenge"},
                    "description": {"text": q["desc"], "color": "gray"},
                    "frame": q["frame"],
                    "show_toast": True,
                    "announce_to_chat": q["frame"] != "task",
                },
                "criteria": q["criteria"],
                "rewards": {"experience": q["xp"]},
            }
            if "requirements" in q:
                adv["requirements"] = q["requirements"]
            write_json(tdir / f"{q['id']}.json", adv)
        return len(entries) + 1

    VANILLA_DISCS = [
        "minecraft:music_disc_13", "minecraft:music_disc_cat", "minecraft:music_disc_blocks",
        "minecraft:music_disc_chirp", "minecraft:music_disc_far", "minecraft:music_disc_mall",
        "minecraft:music_disc_mellohi", "minecraft:music_disc_stal", "minecraft:music_disc_strad",
        "minecraft:music_disc_ward", "minecraft:music_disc_11", "minecraft:music_disc_wait",
        "minecraft:music_disc_pigstep", "minecraft:music_disc_otherside", "minecraft:music_disc_5",
        "minecraft:music_disc_relic", "minecraft:music_disc_creator", "minecraft:music_disc_creator_music_box",
        "minecraft:music_disc_precipice",
    ]
    VANILLA_TRIMS = [
        "minecraft:sentry_armor_trim_smithing_template", "minecraft:dune_armor_trim_smithing_template",
        "minecraft:coast_armor_trim_smithing_template", "minecraft:wild_armor_trim_smithing_template",
        "minecraft:ward_armor_trim_smithing_template", "minecraft:eye_armor_trim_smithing_template",
        "minecraft:vex_armor_trim_smithing_template", "minecraft:tide_armor_trim_smithing_template",
        "minecraft:snout_armor_trim_smithing_template", "minecraft:rib_armor_trim_smithing_template",
        "minecraft:spire_armor_trim_smithing_template", "minecraft:wayfinder_armor_trim_smithing_template",
        "minecraft:shaper_armor_trim_smithing_template", "minecraft:silence_armor_trim_smithing_template",
        "minecraft:raiser_armor_trim_smithing_template", "minecraft:host_armor_trim_smithing_template",
        "minecraft:flow_armor_trim_smithing_template", "minecraft:bolt_armor_trim_smithing_template",
    ]

    # ==========================================================================
    # TAB 1: HÀNH TRÌNH & PHIÊU LƯU (quests/ — 25 Advancements: Ch I, II, VI, VII, X)
    # ==========================================================================
    tab1 = [
        # --- Chương I: Sinh Tồn & Tiện Ích (6 mốc) ---
        {
            "id": "ch1_first_axe", "parent": f"{NS}:quests/root",
            "icon": {"id": "minecraft:iron_axe"}, "title": "I.1 • Bước Chân Đầu Tiên", "color": "#4ADE80",
            "desc": "Chế tạo Rìu Sắt — chặt nguyên cây nhanh bằng Timber & lá tự rụng nhanh.", "frame": "task", "xp": 60,
            "criteria": {"c": inv_item("minecraft:iron_axe")},
        },
        {
            "id": "ch1_hydration", "parent": f"{NS}:quests/ch1_first_axe",
            "icon": {"id": "minecraft:honey_bottle"}, "title": "I.2 • Giải Khát & Cân Bằng Nhiệt", "color": "#38BDF8",
            "desc": "Uống Chai Nước, Xô Sữa hoặc Chai Mật Ong để hồi +8/20 Độ Khát trên ActionBar.", "frame": "task", "xp": 80,
            "criteria": {"c": {"trigger": "minecraft:consume_item", "conditions": {"item": {"items": ["minecraft:potion", "minecraft:milk_bucket", "minecraft:honey_bottle"]}}}},
        },
        {
            "id": "ch1_diamond_gear", "parent": f"{NS}:quests/ch1_first_axe",
            "icon": {"id": "minecraft:diamond_chestplate"}, "title": "I.3 • Áo Giáp Kim Cương", "color": "#22D3EE",
            "desc": "Sở hữu Giáp Ngực Kim Cương để sẵn sàng săn Mini-Boss & khám phá hầm ngục.", "frame": "task", "xp": 120,
            "criteria": {"c": inv_item("minecraft:diamond_chestplate")},
        },
        {
            "id": "ch1_waystone", "parent": f"{NS}:quests/ch1_diamond_gear",
            "icon": {"id": "minecraft:lodestone"}, "title": "I.4 • Đá Dịch Chuyển Waystone", "color": "#38BDF8",
            "desc": "Sở hữu Lodestone — Shift+Chuột phải để lưu tối đa 16 điểm dịch chuyển (/trip waystone).", "frame": "goal", "xp": 150,
            "criteria": {"c": inv_item("minecraft:lodestone")},
        },
        {
            "id": "ch1_enchant_table", "parent": f"{NS}:quests/ch1_diamond_gear",
            "icon": {"id": "minecraft:enchanting_table"}, "title": "I.5 • Bàn Phù Phép & Mắt Cổ Ngữ", "color": "#C084FC",
            "desc": "Thực hiện một lần Phù phép (có 15% tỉ lệ nhận Mắt Cổ Ngữ Cryptic Eye!).", "frame": "task", "xp": 140,
            "criteria": {"c": {"trigger": "minecraft:enchanted_item"}},
        },
        {
            "id": "ch1_nether_enter", "parent": f"{NS}:quests/ch1_waystone",
            "icon": {"id": "minecraft:obsidian"}, "title": "I.6 • Địa Ngục Incendium (48°C)", "color": "#F97316",
            "desc": "Bước vào The Nether đại tu (nhớ mang Kháng Lửa hoặc Cá Lửa Blazefish chống sốc nhiệt!).", "frame": "goal", "xp": 220,
            "criteria": {"c": {"trigger": "minecraft:changed_dimension", "conditions": {"to": "minecraft:the_nether"}}},
        },

        # --- Chương II: Hội Cần Thủ 3 Chiều & SOL (7 mốc) ---
        {
            "id": "ch2_iron_rod", "parent": f"{NS}:quests/root",
            "icon": {"id": "minecraft:fishing_rod", "components": {"minecraft:item_model": f"{NS}:rods/iron_fishing_rod"}},
            "title": "II.1 • Cần Thủ Khởi Nghiệp", "color": "#E2E8F0",
            "desc": "Chế tạo Cần Câu Sắt (+1 Luck) để bắt đầu câu 10 loài Cá Overworld.", "frame": "task", "xp": 100,
            "criteria": {"c": inv_custom("item", "iron_fishing_rod")},
        },
        {
            "id": "ch2_first_fish", "parent": f"{NS}:quests/ch2_iron_rod",
            "icon": {"id": "minecraft:cooked_salmon", "components": {"minecraft:item_model": f"{NS}:fish/rainbow_trout"}},
            "title": "II.2 • Mẻ Cá Đặc Sản Đầu Tiên", "color": "#38BDF8",
            "desc": "Câu được 1 trong 16 loài Cá đặc sản (sưu tầm Ẩm Thực 40 món & nhận hiệu ứng!).", "frame": "task", "xp": 120,
            "criteria": {"c": inv_custom("is_custom_fish", True)},
        },
        {
            "id": "ch2_diamond_rod", "parent": f"{NS}:quests/ch2_first_fish",
            "icon": {"id": "minecraft:fishing_rod", "components": {"minecraft:item_model": f"{NS}:rods/diamond_fishing_rod"}},
            "title": "II.3 • Cần Câu Kim Cương", "color": "#38BDF8",
            "desc": "Chế tạo Cần Câu Kim Cương (+2 Luck) săn cá quý theo quần xã.", "frame": "task", "xp": 180,
            "criteria": {"c": inv_custom("item", "diamond_fishing_rod")},
        },
        {
            "id": "ch2_neptunium_rod", "parent": f"{NS}:quests/ch2_diamond_rod",
            "icon": {"id": "minecraft:fishing_rod", "components": {"minecraft:item_model": f"{NS}:rods/neptunium_fishing_rod"}},
            "title": "II.4 • Cần Câu Hải Thần Neptunium", "color": "#2DD4BF",
            "desc": "Chế tạo Cần Câu Hải Thần Neptunium (+4 Luck, 65% dính cá đặc sản!).", "frame": "challenge", "xp": 420,
            "criteria": {"c": inv_custom("item", "neptunium_fishing_rod")},
        },
        {
            "id": "ch2_lava_rod", "parent": f"{NS}:quests/ch2_first_fish",
            "icon": {"id": "minecraft:fishing_rod", "components": {"minecraft:item_model": f"{NS}:rods/lava_fishing_rod"}},
            "title": "II.5 • Cần Câu Dung Nham Nether", "color": "#EA580C",
            "desc": "Chế tạo Cần Câu Dung Nham thả thẳng xuống hồ Lava Nether!", "frame": "goal", "xp": 260,
            "criteria": {"c": inv_custom("is_lava_rod", True)},
        },
        {
            "id": "ch2_nether_fish", "parent": f"{NS}:quests/ch2_lava_rod",
            "icon": {"id": "minecraft:cooked_salmon", "components": {"minecraft:item_model": f"{NS}:fish/blazefish"}},
            "title": "II.6 • Thợ Săn Cá Lửa", "color": "#F59E0B",
            "desc": "Câu được loài Cá Dung Nham đầu tiên (Blazefish, Obsidianfish, Soulsucker...).", "frame": "goal", "xp": 320,
            "criteria": {"c": inv_custom("fish_zone", "nether_lava")},
        },
        {
            "id": "ch2_all_lava_fish", "parent": f"{NS}:quests/ch2_nether_fish",
            "icon": {"id": "minecraft:cooked_salmon", "components": {"minecraft:item_model": f"{NS}:fish/obsidianfish"}},
            "title": "II.7 • Bậc Thầy Biển Dung Nham (6/6 Cá Lửa)", "color": "#F97316",
            "desc": "Câu đủ trọn bộ 6 loài Cá Dung Nham Nether (Blazefish, Searing Cod, Glowdine, Magmacubefish, Obsidianfish, Soulsucker)!", "frame": "challenge", "xp": 750,
            "criteria": {
                fid: inv_custom("item", f"fish_{fid}")
                for fid in ["blazefish", "searing_cod", "glowdine", "magmacubefish", "obsidianfish", "soulsucker"]
            },
        },

        # --- Chương VI & VII: Cổng The End & Stellarity (6 mốc) ---
        {
            "id": "ch6_first_eye", "parent": f"{NS}:quests/root",
            "icon": {"id": "minecraft:echo_shard", "components": {"minecraft:item_model": f"{NS}:eye/old_eye"}},
            "title": "VI.1 • Ánh Nhìn Từ Hư Không", "color": "#C084FC",
            "desc": "Tìm thấy viên Mắt Ender 3D đầu tiên (xem chi tiết 16 viên ở Tab End Remastered!).", "frame": "task", "xp": 150,
            "criteria": {"c": inv_custom("is_end_eye", True)},
        },
        {
            "id": "ch6_exotic_eye", "parent": f"{NS}:quests/ch6_first_eye",
            "icon": {"id": "minecraft:echo_shard", "components": {"minecraft:item_model": f"{NS}:eye/exotic_eye"}},
            "title": "VI.2 • Mắt Kỳ Dị Đại Dương", "color": "#FB7185",
            "desc": "Chế tạo Mắt Kỳ Dị từ Trái Tim Đại Dương & Vỏ Ốc (hoặc săn Tremorzilla).", "frame": "goal", "xp": 280,
            "criteria": {"c": inv_custom("item", "exotic_eye")},
        },
        {
            "id": "ch6_stronghold_map", "parent": f"{NS}:quests/ch6_first_eye",
            "icon": {"id": "minecraft:filled_map"}, "title": "VI.3 • Bản Đồ Stronghold (6/16 Mắt)", "color": "#38BDF8",
            "desc": "Thu thập đủ 6 Mắt Ender 3D khác nhau để nhận Bản Đồ Dẫn Đường Stronghold.", "frame": "goal", "xp": 350,
            "criteria": {"c": inv_custom("item", "stronghold_map")},
        },
        {
            "id": "ch6_summon_relic", "parent": f"{NS}:quests/ch6_stronghold_map",
            "icon": {"id": "minecraft:chorus_fruit"}, "title": "VI.4 • Di Vật Triệu Hồi World Boss", "color": "#A855F7",
            "desc": "Chế tạo 1 trong 6 Vật Phẩm Triệu Hồi & ném (Q) lên Bàn Tế Triệu Hồi tại Đền / Đấu Trường riêng (0 dòng lệnh!).", "frame": "goal", "xp": 400,
            "criteria": {
                "s1": inv_custom("summon_boss", "TRIP_BOSS_VOID_WORM"),
                "s2": inv_custom("summon_boss", "TRIP_BOSS_WARPED_MOSCO"),
                "s3": inv_custom("summon_boss", "TRIP_BOSS_TREMORZILLA"),
                "s4": inv_custom("summon_boss", "TRIP_BOSS_HULLBREAKER"),
                "s5": inv_custom("summon_boss", "TRIP_BOSS_LUXTRUCTOSAURUS"),
                "s6": inv_custom("summon_boss", "TRIP_BOSS_WITCH_KAIDAIA"),
            },
            "requirements": [["s1", "s2", "s3", "s4", "s5", "s6"]],
        },
        {
            "id": "ch6_tremorzilla_arena", "parent": f"{NS}:quests/ch6_summon_relic",
            "icon": {"id": "minecraft:crying_obsidian"}, "title": "VI.5 • Đấu Trường La Mã Cổ Đại Tremorzilla", "color": "#4ADE80",
            "desc": "Đặt chân tới Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37) ngoài trời ở vùng Badlands / Núi đá!", "frame": "goal", "xp": 450,
            "criteria": {
                "loc": {
                    "trigger": "minecraft:location",
                    "conditions": {
                        "player": {
                            "type": "minecraft:entity_properties",
                            "entity": "this",
                            "predicate": {
                                "minecraft:location": {
                                    "structures": f"#{NS}:boss_loc/tremorzilla"
                                }
                            },
                        }
                    },
                }
            },
        },
        {
            "id": "ch7_enter_end", "parent": f"{NS}:quests/ch6_stronghold_map",
            "icon": {"id": "minecraft:end_portal_frame"}, "title": "VII.1 • Vượt Cổng Stellarity × Nullscape", "color": "#D946EF",
            "desc": "Lắp đủ 12 Mắt Ender 3D khác nhau & bước qua Nghi Thức 170-tick vào The End (28 Biome)!", "frame": "challenge", "xp": 650,
            "criteria": {"c": {"trigger": "minecraft:changed_dimension", "conditions": {"to": "minecraft:the_end"}}},
        },
        {
            "id": "ch7_dragon_slayer", "parent": f"{NS}:quests/ch7_enter_end",
            "icon": {"id": "minecraft:dragon_head"}, "title": "VII.2 • Chinh Phục Rồng Ender Stellarity", "color": "#FDE047",
            "desc": "Đánh bại Rồng Ender đại tu của Stellarity 6.0.1 tại Đảo Trung Tâm!", "frame": "challenge", "xp": 900,
            "criteria": {"c": {"trigger": "minecraft:player_killed_entity", "conditions": {"entity": {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"entity_type": "minecraft:ender_dragon"}}}}},
        },

        # --- Chương X: Khảo Cổ Học & Bộ Sưu Tập Đĩa Nhạc (5 mốc — giữ tinh thần gốc!) ---
        {
            "id": "ch10_brush", "parent": f"{NS}:quests/root",
            "icon": {"id": "minecraft:brush"}, "title": "X.1 • Nhà Khảo Cổ Học Tập Sự", "color": "#D97706",
            "desc": "Chế tạo Chổi Khảo Cổ (Brush) để quét di tích cát & tàn tích cổ đại.", "frame": "task", "xp": 80,
            "criteria": {"c": inv_item("minecraft:brush")},
        },
        {
            "id": "ch10_sherd", "parent": f"{NS}:quests/ch10_brush",
            "icon": {"id": "minecraft:decorated_pot"}, "title": "X.2 • Mảnh Gốm Cổ Đại", "color": "#F59E0B",
            "desc": "Quét được một Mảnh Gốm Cổ (Pottery Sherd) từ tàn tích khảo cổ.", "frame": "goal", "xp": 180,
            "criteria": {"c": inv_item("#minecraft:decorated_pot_sherds")},
        },
        {
            "id": "ch10_trim", "parent": f"{NS}:quests/ch10_sherd",
            "icon": {"id": "minecraft:silence_armor_trim_smithing_template"}, "title": "X.3 • Hoa Văn Giáp Cổ (Armor Trim)", "color": "#38BDF8",
            "desc": "Tìm thấy một Khuôn Rèn Hoa Văn Giáp (Armor Trim) trong các công trình phiêu lưu.", "frame": "goal", "xp": 250,
            "criteria": {"c": inv_item(VANILLA_TRIMS)},
        },
        {
            "id": "ch10_first_disc", "parent": f"{NS}:quests/ch10_brush",
            "icon": {"id": "minecraft:music_disc_otherside"}, "title": "X.4 • Đĩa Nhạc Đầu Tiên", "color": "#4ADE80",
            "desc": "Thu thập Đĩa Nhạc đầu tiên trong chuyến hành trình phiêu lưu.", "frame": "task", "xp": 120,
            "criteria": {"c": inv_item(VANILLA_DISCS)},
        },
        {
            "id": "ch10_disc_collector", "parent": f"{NS}:quests/ch10_first_disc",
            "icon": {"id": "minecraft:jukebox"}, "title": "X.5 • Nhà Sưu Tầm 4 Đĩa Huyền Thoại", "color": "#FACC15",
            "desc": "Sưu tầm đồng thời 4 đĩa nhạc biểu tượng: Pigstep (Nether), Otherside (Dungeon), Relic (Khảo cổ) & Creator (Trial Chamber)!", "frame": "challenge", "xp": 800,
            "criteria": {
                "pigstep": inv_item("minecraft:music_disc_pigstep"),
                "otherside": inv_item("minecraft:music_disc_otherside"),
                "relic": inv_item("minecraft:music_disc_relic"),
                "creator": inv_item("minecraft:music_disc_creator"),
            },
        },
    ]

    # ==========================================================================
    # TAB 2: SĂN ĐỦ 20 BOSS 3D (boss_hunter/ — 25 Advancements: Ch III, IV, V, VIII)
    # ==========================================================================
    tab2 = [
        # Nhánh A: 6 Mini-Boss (Chương III)
        {"id": "b_mimic", "parent": f"{NS}:boss_hunter/root", "icon": {"id": "minecraft:diamond_sword", "components": {"minecraft:item_model": f"{NS}:weapon/mimic_fang_dagger"}}, "title": "III.1 • Mimic (Rương Quái Vật)", "color": "#F59E0B", "desc": "Hạ Mini-Boss Mimic (220 HP) & nhặt Chiến Lợi Phẩm — rơi 100% Cổ Vật!", "frame": "task", "xp": 180, "criteria": {"c": inv_custom("item", "trophy_mimic")}},
        {"id": "b_royal_guard", "parent": f"{NS}:boss_hunter/b_mimic", "icon": {"id": "minecraft:shield", "components": {"minecraft:item_model": f"{NS}:shield/tyr_shield"}}, "title": "III.2 • Royal Guard (Cận Vệ Hoàng Gia)", "color": "#FACC15", "desc": "Hạ Royal Guard (320 HP) trong Pháo đài/Dinh thự Illager.", "frame": "task", "xp": 220, "criteria": {"c": inv_custom("item", "trophy_royal_guard")}},
        {"id": "b_fair_challenger", "parent": f"{NS}:boss_hunter/b_royal_guard", "icon": {"id": "minecraft:gold_ingot", "components": {"minecraft:item_model": f"{NS}:relic/challenger_arena_ring"}}, "title": "III.3 • Fair Challenger (Vua Sa Ngã)", "color": "#6AE4FF", "desc": "Hạ Fair Challenger (360 HP) tại Tàn tích Hoàng gia / Tháp Tuyết.", "frame": "task", "xp": 260, "criteria": {"c": inv_custom("item", "trophy_fair_challenger")}},
        {"id": "b_witch_sister", "parent": f"{NS}:boss_hunter/b_fair_challenger", "icon": {"id": "minecraft:diamond_sword", "components": {"minecraft:item_model": f"{NS}:ranged/loki_staff"}}, "title": "III.4 • Tam Tỷ Phù Thủy (Witch Sisters)", "color": "#C084FC", "desc": "Đánh bại Kaidaia cùng 2 chị em Malificaia & Sylvanaia tại Đầm Lầy!", "frame": "goal", "xp": 320, "criteria": {"c": inv_custom("item", "trophy_witch_sister")}},
        {"id": "b_magnetron", "parent": f"{NS}:boss_hunter/b_witch_sister", "icon": {"id": "minecraft:netherite_axe", "components": {"minecraft:item_model": f"{NS}:weapon/mjolnir"}}, "title": "III.5 • Magnetron (Khổng Lồ Từ Trường)", "color": "#3B82F6", "desc": "Hạ Magnetron (460 HP, 14 Giáp) dưới Hầm Mỏ Sâu Hopo.", "frame": "goal", "xp": 360, "criteria": {"c": inv_custom("item", "trophy_magnetron")}},
        {"id": "b_farseer", "parent": f"{NS}:boss_hunter/b_magnetron", "icon": {"id": "minecraft:ender_eye", "components": {"minecraft:item_model": f"{NS}:relic/farseer_oracle_eye"}}, "title": "III.6 • Farseer (Nhà Tiên Tri Hư Không)", "color": "#A855F7", "desc": "Hạ Farseer (420 HP) ở Tháp Cổ / Biên giới.", "frame": "goal", "xp": 360, "criteria": {"c": inv_custom("item", "trophy_farseer")}},

        # Nhánh B: 3 Raid Boss (Chương IV.A)
        {"id": "b_mega_knight", "parent": f"{NS}:boss_hunter/root", "icon": {"id": "minecraft:iron_ingot", "components": {"minecraft:item_model": f"{NS}:relic/ironclad_counter_gauntlets"}}, "title": "IV.1 • Mega Knight (Hắc Kỵ Sĩ Raid)", "color": "#F59E0B", "desc": "Hạ Raid Boss Mega Knight (680 HP — 3 Phase) tại Raid Làng / Outpost.", "frame": "goal", "xp": 380, "criteria": {"c": inv_custom("item", "trophy_mega_knight")}},
        {"id": "b_redstone_golem", "parent": f"{NS}:boss_hunter/b_mega_knight", "icon": {"id": "minecraft:diamond_axe", "components": {"minecraft:item_model": f"{NS}:weapon/powerfusehammer"}}, "title": "IV.2 • Redstone Golem (Lõi Lò Cổ)", "color": "#EF4444", "desc": "Hạ Raid Boss Redstone Golem (900 HP — Miễn Lửa) ở đợt cuối Raid!", "frame": "goal", "xp": 480, "criteria": {"c": inv_custom("item", "trophy_redstone_golem")}},
        {"id": "b_shogun", "parent": f"{NS}:boss_hunter/b_redstone_golem", "icon": {"id": "minecraft:netherite_sword", "components": {"minecraft:item_model": f"{NS}:weapon/muramasa"}}, "title": "IV.3 • Shogun — Kiếm Thánh (1.150 HP)", "color": "#DC2626", "desc": "Đánh bại Raid Boss tối thượng Shogun tại Woodland Mansion / Đợt cuối Raid!", "frame": "challenge", "xp": 650, "criteria": {"c": inv_custom("item", "trophy_master_samurai")}},

        # Nhánh C: 6 Dungeon Boss (Chương IV.B & V)
        {"id": "b_the_immortal", "parent": f"{NS}:boss_hunter/root", "icon": {"id": "minecraft:echo_shard", "components": {"minecraft:item_model": f"{NS}:relic/immortal_soul_core"}}, "title": "IV.4 • The Immortal (Hầm Mộ Undead)", "color": "#4ADE80", "desc": "Hạ Dungeon Boss The Immortal (620 HP) trong Hầm Mộ Cổ.", "frame": "goal", "xp": 360, "criteria": {"c": inv_custom("item", "trophy_the_immortal")}},
        {"id": "b_grimgar", "parent": f"{NS}:boss_hunter/b_the_immortal", "icon": {"id": "minecraft:diamond_axe", "components": {"minecraft:item_model": f"{NS}:weapon/grimgar_battleaxe"}}, "title": "IV.5 • Grimgar (Chiến Tướng Rừng)", "color": "#D97706", "desc": "Hạ Dungeon Boss Grimgar (680 HP) trong Hầm Ngục Rừng.", "frame": "goal", "xp": 380, "criteria": {"c": inv_custom("item", "trophy_grimgar_bugbear")}},
        {"id": "b_morbex", "parent": f"{NS}:boss_hunter/b_grimgar", "icon": {"id": "minecraft:amethyst_shard", "components": {"minecraft:item_model": f"{NS}:relic/morbex_soul_ring"}}, "title": "IV.6 • Morbex (Kẻ Gieo Kinh Hoàng)", "color": "#9333EA", "desc": "Hạ Dungeon Boss Morbex (820 HP) tại Tháp Phù Thủy / Structory.", "frame": "goal", "xp": 460, "criteria": {"c": inv_custom("item", "trophy_morbex_feared")}},
        {"id": "b_blighted_marrow", "parent": f"{NS}:boss_hunter/b_morbex", "icon": {"id": "minecraft:warped_fungus_on_a_stick", "components": {"minecraft:item_model": f"{NS}:focus/blighted_plague_bell"}}, "title": "IV.7 • Blighted Marrow (Ôn Dịch Cổ)", "color": "#84CC16", "desc": "Hạ Dungeon Boss Blighted Marrow (860 HP) trong Hầm Mộ & Stronghold.", "frame": "goal", "xp": 480, "criteria": {"c": inv_custom("item", "trophy_blighted_marrow")}},
        {"id": "b_blazing_devil", "parent": f"{NS}:boss_hunter/b_blighted_marrow", "icon": {"id": "minecraft:netherite_axe", "components": {"minecraft:item_model": f"{NS}:weapon/demonlordsgreataxe"}}, "title": "V.1 • Blazing Devil (Ác Quỷ Nether)", "color": "#EA580C", "desc": "Hạ Dungeon Boss Blazing Devil (920 HP) tại Pháo Đài Nether Incendium!", "frame": "goal", "xp": 540, "criteria": {"c": inv_custom("item", "trophy_blazing_devil")}},
        {"id": "b_forsaken", "parent": f"{NS}:boss_hunter/b_blazing_devil", "icon": {"id": "minecraft:netherite_sword", "components": {"minecraft:item_model": f"{NS}:weapon/sculkscythe"}}, "title": "VIII.1 • The Forsaken (Deep Dark Tier 4)", "color": "#6366F1", "desc": "Đánh bại The Forsaken (1.350 HP) trong Ancient City Overhaul!", "frame": "challenge", "xp": 850, "criteria": {"c": inv_custom("item", "trophy_forsaken")}},

        # Nhánh D: 5 World Boss + 4 Danh Hiệu Tối Thượng (Chương V & VIII)
        {"id": "b_warped_mosco", "parent": f"{NS}:boss_hunter/root", "icon": {"id": "minecraft:netherite_sword", "components": {"minecraft:item_model": f"{NS}:weapon/hemolymph_claws"}}, "title": "V.2 • Warped Mosco (World Boss Nether)", "color": "#14B8A6", "desc": "Triệu hồi bằng Bọc Huyết Tương & đánh bại Warped Mosco (1.450 HP)!", "frame": "challenge", "xp": 800, "criteria": {"c": inv_custom("item", "trophy_warped_mosco")}},
        {"id": "b_hullbreaker", "parent": f"{NS}:boss_hunter/b_warped_mosco", "icon": {"id": "minecraft:heart_of_the_sea", "components": {"minecraft:item_model": f"{NS}:relic/abyssal_tide_core"}}, "title": "VIII.2 • Hullbreaker (Cự Thú Vực Thẳm)", "color": "#06B6D4", "desc": "Triệu hồi bằng Chuông Vực Thẳm ngoài Đại Dương & hạ Hullbreaker (2.200 HP)!", "frame": "challenge", "xp": 1000, "criteria": {"c": inv_custom("item", "trophy_hullbreaker")}},
        {"id": "b_tremorzilla", "parent": f"{NS}:boss_hunter/b_hullbreaker", "icon": {"id": "minecraft:warped_fungus_on_a_stick", "components": {"minecraft:item_model": f"{NS}:focus/tremor_reactor_core"}}, "title": "VIII.3 • Tremorzilla (Quái Thú Hạt Nhân)", "color": "#22C55E", "desc": "Triệu hồi bằng Thanh Uranium & hạ Tremorzilla (2.500 HP, 16 Giáp)!", "frame": "challenge", "xp": 1100, "criteria": {"c": inv_custom("item", "trophy_tremorzilla")}},
        {"id": "b_void_worm", "parent": f"{NS}:boss_hunter/b_tremorzilla", "icon": {"id": "minecraft:warped_fungus_on_a_stick", "components": {"minecraft:item_model": f"{NS}:focus/void_rift_orb"}}, "title": "VIII.4 • Void Worm (Cự Xà Hư Vô)", "color": "#A855F7", "desc": "Triệu hồi tại The End & đánh bại Void Worm (2.600 HP)!", "frame": "challenge", "xp": 1200, "criteria": {"c": inv_custom("item", "trophy_void_worm")}},
        {"id": "b_luxtructosaurus", "parent": f"{NS}:boss_hunter/b_void_worm", "icon": {"id": "minecraft:netherite_sword", "components": {"minecraft:item_model": f"{NS}:weapon/dragonslayingblade"}}, "title": "VIII.5 • Luxtructosaurus (Apex Tier 5!)", "color": "#F97316", "desc": "Đánh bại Trùm Tối Thượng Luxtructosaurus (3.200 HP, 18 Giáp)!", "frame": "challenge", "xp": 1600, "criteria": {"c": inv_custom("item", "trophy_luxtructosaurus")}},
        {
            "id": "b_wither_vanilla", "parent": f"{NS}:boss_hunter/b_warped_mosco",
            "icon": {"id": "minecraft:nether_star"}, "title": "V.3 • Kẻ Diệt Wither", "color": "#94A3B8",
            "desc": "Đánh bại Wither để lấy Sao Địa Ngục (chế Trùng Hư Vô & Thánh Khiên Ánh Sáng)!", "frame": "goal", "xp": 500,
            "criteria": {"c": {"trigger": "minecraft:player_killed_entity", "conditions": {"entity": {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"entity_type": "minecraft:wither"}}}}},
        },
        {
            "id": "b_all_5_world", "parent": f"{NS}:boss_hunter/b_luxtructosaurus",
            "icon": {"id": "minecraft:netherite_block"}, "title": "VIII.6 • Kẻ Diệt Thế (5/5 World Boss)", "color": "#EF4444",
            "desc": "Thu thập Chiến Lợi Phẩm của đủ cả 5 World Boss tối thượng!", "frame": "challenge", "xp": 2000,
            "criteria": {bid: inv_custom("item", f"trophy_{bid}") for bid in ["warped_mosco", "hullbreaker", "tremorzilla", "void_worm", "luxtructosaurus"]},
        },
        {
            "id": "b_legend_all_20", "parent": f"{NS}:boss_hunter/b_all_5_world",
            "icon": {"id": "minecraft:dragon_egg"}, "title": "✦ HUYỀN THOẠI TRIP MONOGATARI (20/20 BOSS)", "color": "#FDE047",
            "desc": "Đánh bại & thu thập đủ toàn bộ 20 Chiến Lợi Phẩm Boss 3D của server!", "frame": "challenge", "xp": 5000,
            "criteria": {
                bid: inv_custom("item", f"trophy_{bid}")
                for bid in [
                    "mimic", "royal_guard", "fair_challenger", "witch_sister", "magnetron", "farseer",
                    "mega_knight", "redstone_golem", "master_samurai",
                    "the_immortal", "grimgar_bugbear", "morbex_feared", "blighted_marrow", "blazing_devil", "forsaken",
                    "warped_mosco", "hullbreaker", "tremorzilla", "void_worm", "luxtructosaurus",
                ]
            },
        },
        {
            "id": "b_all_6_mini", "parent": f"{NS}:boss_hunter/b_farseer",
            "icon": {"id": "minecraft:gold_block"}, "title": "III.7 • Thợ Săn Mini-Boss (6/6)", "color": "#FACC15",
            "desc": "Hạ trọn bộ 6 Mini-Boss 3D của Trip Monogatari!", "frame": "challenge", "xp": 750,
            "criteria": {bid: inv_custom("item", f"trophy_{bid}") for bid in ["mimic", "royal_guard", "fair_challenger", "witch_sister", "magnetron", "farseer"]},
        },
    ]

    # ==========================================================================
    # TAB 3: THẦN BINH 3D & 16 CỔ VẬT CURIOS (arsenal/ — 22 Advancements: Ch IX)
    # ==========================================================================
    tab3 = [
        # Nhánh 1: Thợ Rèn 24 Thần Binh 3D (Cổ Thư -> T1 -> T5)
        {"id": "a_forge_codex", "parent": f"{NS}:arsenal/root", "icon": {"id": "minecraft:written_book", "components": {"minecraft:item_model": f"{NS}:forge_codex"}}, "title": "IX.0 • Thần Binh Cổ Thư (Forge Codex)", "color": "#E879F9", "desc": "Ném (Q) Sách Ấn Ký Trống (rơi từ Boss) lên Bàn Tế Rèn 3D để khai ấn Thần Binh Cổ Thư (đủ 24 công thức)!", "frame": "goal", "xp": 220, "criteria": {"c": inv_custom("item", "forge_codex")}},
        {"id": "a_first_weapon", "parent": f"{NS}:arsenal/a_forge_codex", "icon": {"id": "minecraft:diamond_sword", "components": {"minecraft:item_model": f"{NS}:weapon/mimic_fang_dagger"}}, "title": "IX.1 • Thần Binh 3D Đầu Tiên", "color": "#F59E0B", "desc": "Ném (Q) Vũ Khí Nền + Chiến Lợi Phẩm Boss lên Bàn Tế Rèn 3D (giữ nguyên Phù Phép!) hoặc nhặt trực tiếp.", "frame": "task", "xp": 250, "criteria": {"c": inv_custom("is_boss_weapon", True)}},
        {"id": "a_tier2_weapon", "parent": f"{NS}:arsenal/a_first_weapon", "icon": {"id": "minecraft:diamond_axe", "components": {"minecraft:item_model": f"{NS}:weapon/powerfusehammer"}}, "title": "IX.2 • Vũ Khí Chiến Tướng (Tier 2)", "color": "#38BDF8", "desc": "Sở hữu một Thần Binh Boss cấp Tier 2 (nền Kim Cương).", "frame": "task", "xp": 300, "criteria": {"c": inv_custom("tier", 2)}},
        {"id": "a_tier3_weapon", "parent": f"{NS}:arsenal/a_tier2_weapon", "icon": {"id": "minecraft:netherite_sword", "components": {"minecraft:item_model": f"{NS}:weapon/muramasa"}}, "title": "IX.3 • Thần Binh Netherite (Tier 3)", "color": "#EF4444", "desc": "Sở hữu một Thần Binh Boss cấp Tier 3 (Muramasa, Găng Huyết Tương, Mjolnir...).", "frame": "goal", "xp": 450, "criteria": {"c": inv_custom("tier", 3)}},
        {"id": "a_tier4_weapon", "parent": f"{NS}:arsenal/a_tier3_weapon", "icon": {"id": "minecraft:warped_fungus_on_a_stick", "components": {"minecraft:item_model": f"{NS}:focus/void_rift_orb"}}, "title": "IX.4 • Sức Mạnh World Boss (Tier 4)", "color": "#A855F7", "desc": "Sở hữu một Phần Thưởng World Boss cấp Tier 4!", "frame": "challenge", "xp": 800, "criteria": {"c": inv_custom("tier", 4)}},
        {"id": "a_sunbreak_t5", "parent": f"{NS}:arsenal/a_tier4_weapon", "icon": {"id": "minecraft:netherite_sword", "components": {"minecraft:item_model": f"{NS}:weapon/dragonslayingblade"}}, "title": "IX.5 • Đại Kiếm Nhật Thực Sunbreak (Tier 5)", "color": "#F97316", "desc": "Sở hữu Thần Binh tối thượng Tier 5 rèn từ Luxtructosaurus!", "frame": "challenge", "xp": 1500, "criteria": {"c": inv_custom("item", "weapon_lux_sunbreak_greatsword")}},
        {
            "id": "a_apex_trinity", "parent": f"{NS}:arsenal/a_sunbreak_t5",
            "icon": {"id": "minecraft:netherite_sword", "components": {"minecraft:item_model": f"{NS}:weapon/sculkscythe"}},
            "title": "IX.6 • Tam Đại Thần Binh Tối Thượng", "color": "#FDE047",
            "desc": "Sở hữu đồng thời Đại Kiếm Nhật Thực Sunbreak, Lưỡi Kiếm Vết Nứt Hư Vô & Lưỡi Hái The Forsaken!", "frame": "challenge", "xp": 2200,
            "criteria": {
                "sun": inv_custom("item", "weapon_lux_sunbreak_greatsword"),
                "void": inv_custom("item", "weapon_astral_void_blade"),
                "sculk": inv_custom("item", "weapon_forsaken_sculk_scythe"),
            },
        },

        # Nhánh 2: 4 Thần Binh Chế Tạo 3x3 & 3 Khiên Phản Đòn
        {"id": "a_freya_bow", "parent": f"{NS}:arsenal/root", "icon": {"id": "minecraft:bow", "components": {"minecraft:item_model": f"{NS}:ranged/freya_bow"}}, "title": "IX.7 • Thần Cung Freya (Mưa Sao Trời)", "color": "#38BDF8", "desc": "Chế tạo 3×3 hoặc nhặt Thần Cung Freya (rơi 20% từ Farseer / Void Worm).", "frame": "goal", "xp": 400, "criteria": {"c": inv_custom("item", "weapon_freya_celestial_bow")}},
        {"id": "a_aegir_trident", "parent": f"{NS}:arsenal/a_freya_bow", "icon": {"id": "minecraft:trident", "components": {"minecraft:item_model": f"{NS}:ranged/aegir_trident"}}, "title": "IX.8 • Đinh Ba Hải Thần Aegir", "color": "#06B6D4", "desc": "Chế tạo 3×3 hoặc nhặt Đinh Ba Aegir (20% từ Hullbreaker — gọi Sét Đại Dương!).", "frame": "challenge", "xp": 600, "criteria": {"c": inv_custom("item", "weapon_aegir_ocean_trident")}},
        {"id": "a_medusa_shield", "parent": f"{NS}:arsenal/root", "icon": {"id": "minecraft:shield", "components": {"minecraft:item_model": f"{NS}:shield/medusa_shield"}}, "title": "IX.9 • Khiên Hắc Xà Medusa (Hóa Đá)", "color": "#22C55E", "desc": "Chế tạo 3×3 hoặc nhặt Khiên Medusa (đỡ đòn hóa đá Slowness IV mọi quái áp sát!).", "frame": "goal", "xp": 420, "criteria": {"c": inv_custom("item", "weapon_medusa_aegis_shield")}},
        {"id": "a_holy_shield", "parent": f"{NS}:arsenal/a_medusa_shield", "icon": {"id": "minecraft:warped_fungus_on_a_stick", "components": {"minecraft:item_model": f"{NS}:focus/holy_protective_seal"}}, "title": "IX.10 • Thánh Ấn Hộ Mệnh", "color": "#FDE047", "desc": "Chế tạo 3×3 hoặc nhặt Thánh Ấn Hộ Mệnh (chuột phải 12s CD dựng Vòng Thánh Quang hồi máu & kháng sát thương cả đội!).", "frame": "challenge", "xp": 750, "criteria": {"c": inv_custom("item", "weapon_holy_well_aegis")}},
        {
            "id": "a_all_3_shields", "parent": f"{NS}:arsenal/a_holy_shield",
            "icon": {"id": "minecraft:shield", "components": {"minecraft:item_model": f"{NS}:shield/tyr_shield"}},
            "title": "IX.11 • Pháo Đài Hộ Vệ (Khiên & Thánh Ấn)", "color": "#FACC15",
            "desc": "Sưu tầm trọn bộ 3 bảo vật hộ vệ: Đại Khiên Tyr, Khiên Medusa & Thánh Ấn Hộ Mệnh!", "frame": "challenge", "xp": 1000,
            "criteria": {
                "tyr": inv_custom("item", "weapon_royal_guard_tyr_shield"),
                "medusa": inv_custom("item", "weapon_medusa_aegis_shield"),
                "holy": inv_custom("item", "weapon_holy_well_aegis"),
            },
        },

        # Nhánh 3: 16 Cổ Vật & 6 Mũ 3D (/trip curios)
        {"id": "a_first_artifact", "parent": f"{NS}:arsenal/root", "icon": {"id": "minecraft:turtle_helmet", "components": {"minecraft:item_model": f"{NS}:hat/swimming_goggles"}}, "title": "IX.12 • Kho Báu Cổ Vật Đầu Tiên", "color": "#FACC15", "desc": "Nhặt 1 trong 16 Cổ Vật (hạ Mimic rơi 100%!) & đeo trong /trip curios.", "frame": "task", "xp": 160, "criteria": {"c": inv_custom("is_artifact", True)}},
        {"id": "a_hat_scuba", "parent": f"{NS}:arsenal/a_first_artifact", "icon": {"id": "minecraft:turtle_helmet", "components": {"minecraft:item_model": f"{NS}:hat/swimming_goggles"}}, "title": "Mũ 3D • Kính Lặn Biển Sâu", "color": "#38BDF8", "desc": "Sở hữu Kính Lặn Biển Sâu (tăng gấp 3 thời gian thở & bơi nhanh).", "frame": "task", "xp": 140, "criteria": {"c": inv_custom("item", "artifact_scuba_goggles")}},
        {"id": "a_hat_miner", "parent": f"{NS}:arsenal/a_hat_scuba", "icon": {"id": "minecraft:iron_helmet", "components": {"minecraft:item_model": f"{NS}:hat/miner_hat"}}, "title": "Mũ 3D • Mũ Thợ Mỏ Dạ Quang", "color": "#FACC15", "desc": "Sở hữu Mũ Thợ Mỏ Dạ Quang (+30% tốc đào & +1 tầm với!).", "frame": "task", "xp": 140, "criteria": {"c": inv_custom("item", "artifact_miner_lantern_hat")}},
        {"id": "a_hat_witch", "parent": f"{NS}:arsenal/a_hat_miner", "icon": {"id": "minecraft:leather_helmet", "components": {"minecraft:item_model": f"{NS}:hat/witch_hat"}}, "title": "Mũ 3D • Mũ Phù Thủy Tam Tỷ", "color": "#C084FC", "desc": "Sở hữu Mũ Phù Thủy Tam Tỷ (+2 May Mắn & +1 Tim).", "frame": "task", "xp": 160, "criteria": {"c": inv_custom("item", "artifact_witch_coven_hat")}},
        {"id": "a_hat_royal", "parent": f"{NS}:arsenal/a_hat_witch", "icon": {"id": "minecraft:diamond_helmet", "components": {"minecraft:item_model": f"{NS}:hat/royal_boss_helm"}}, "title": "Mũ 3D • Chiến Khôi Đại Đế", "color": "#F59E0B", "desc": "Sở hữu Chiến Khôi Đại Đế (+4 Giáp & +2 Tim tối đa!).", "frame": "goal", "xp": 220, "criteria": {"c": inv_custom("item", "artifact_royal_boss_helm")}},
        {"id": "a_hat_demon", "parent": f"{NS}:arsenal/a_hat_royal", "icon": {"id": "minecraft:netherite_helmet", "components": {"minecraft:item_model": f"{NS}:hat/demon_horn"}}, "title": "Mũ 3D • Vương Miện Sừng Ác Quỷ", "color": "#EF4444", "desc": "Sở hữu Vương Miện Sừng Ác Quỷ (+1.5 Sát thương & giảm 60% cháy).", "frame": "goal", "xp": 240, "criteria": {"c": inv_custom("item", "artifact_demon_horn_crown")}},
        {"id": "a_hat_halo", "parent": f"{NS}:arsenal/a_hat_demon", "icon": {"id": "minecraft:golden_helmet", "components": {"minecraft:item_model": f"{NS}:hat/halo"}}, "title": "Mũ 3D • Hào Quang Thiên Sứ", "color": "#FDE047", "desc": "Sở hữu Hào Quang Thiên Sứ (nhẹ bước & +6 block rơi an toàn).", "frame": "goal", "xp": 240, "criteria": {"c": inv_custom("item", "artifact_seraph_halo")}},
        {
            "id": "a_all_6_hats", "parent": f"{NS}:arsenal/a_hat_halo",
            "icon": {"id": "minecraft:diamond_helmet", "components": {"minecraft:item_model": f"{NS}:hat/royal_boss_helm"}},
            "title": "IX.13 • Tủ Đồ Hoàng Gia (6/6 Mũ 3D)", "color": "#F59E0B",
            "desc": "Sưu tầm đủ trọn bộ 6 Mũ Cổ Vật 3D độc quyền!", "frame": "challenge", "xp": 750,
            "criteria": {h: inv_custom("item", f"artifact_{h}") for h in ["scuba_goggles", "witch_coven_hat", "miner_lantern_hat", "royal_boss_helm", "demon_horn_crown", "seraph_halo"]},
        },
        {
            "id": "a_combat_curios", "parent": f"{NS}:arsenal/a_first_artifact",
            "icon": {"id": "minecraft:blaze_powder"}, "title": "IX.14 • Bộ Phụ Kiện Sát Thủ (/trip curios)", "color": "#EF4444",
            "desc": "Sở hữu bộ 3 phụ kiện chiến đấu: Găng Tay Cuồng Lực, Trái Tim Pha Lê & Nhẫn Huyết Tộc!", "frame": "goal", "xp": 450,
            "criteria": {
                "glove": inv_custom("item", "artifact_power_glove"),
                "heart": inv_custom("item", "artifact_crystal_heart"),
                "ring": inv_custom("item", "artifact_vampiric_ring"),
            },
        },
        {
            "id": "a_all_16_artifacts", "parent": f"{NS}:arsenal/a_combat_curios",
            "icon": {"id": "minecraft:amethyst_cluster"}, "title": "IX.15 • Nhà Sưu Tầm 16 Cổ Vật", "color": "#FDE047",
            "desc": "Thu thập trọn bộ tất cả 16 Cổ Vật & Phụ Kiện của Trip Monogatari!", "frame": "challenge", "xp": 1800,
            "criteria": {
                a: inv_custom("item", f"artifact_{a}")
                for a in [
                    "scuba_goggles", "witch_coven_hat", "miner_lantern_hat", "royal_boss_helm", "demon_horn_crown", "seraph_halo",
                    "running_shoes", "power_glove", "crystal_heart", "cloud_in_a_bottle", "obsidian_skull",
                    "vampiric_ring", "lucky_scarf", "steadfast_spikes", "digging_claws", "scarab_amulet",
                ]
            },
        },
    ]

    total = 0
    total += emit_tab(
        "quests",
        {
            "icon": {"id": "minecraft:nether_star"},
            "title": "Hành Trình & Phiêu Lưu",
            "color": "gold",
            "desc": "Chương I (Sinh Tồn), II (Cần Thủ 3 Chiều), VI–VII (Cổng The End & Stellarity) & X (Khảo Cổ & Đĩa Nhạc)!",
            "bg": "minecraft:block/deepslate_tiles",
        },
        tab1,
    )
    total += emit_tab(
        "boss_hunter",
        {
            "icon": {"id": "minecraft:netherite_sword", "components": {"minecraft:item_model": f"{NS}:weapon/dragonslayingblade"}},
            "title": "Trip Monogatari — Săn 20 Boss 3D",
            "color": "red",
            "desc": "Chương III (6 Mini-Boss), IV (Raid & Dungeon), V (Nether) & VIII (5 World Boss Tier 4–5)!",
            "bg": "minecraft:block/blackstone",
        },
        tab2,
    )
    total += emit_tab(
        "arsenal",
        {
            "icon": {"id": "minecraft:diamond_helmet", "components": {"minecraft:item_model": f"{NS}:hat/royal_boss_helm"}},
            "title": "Trip Monogatari — Thần Binh & Cổ Vật",
            "color": "aqua",
            "desc": "Chương IX: 24 Thần Binh 3D (Tier 1–5), 3 Khiên Phản Đòn, 6 Mũ 3D & 16 Cổ Vật /trip curios!",
            "bg": "minecraft:block/polished_deepslate",
        },
        tab3,
    )

    # Dialog Quest Book (`dialog/quest_book.json`) & wire into `dialog/main.json`
    write_json(
        DP / f"data/{NS}/dialog/quest_book.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "4 Nhánh Gameplay V2.1 & 10 Chương Thành Tựu", "color": "gold", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Trip Monogatari V2.1 hỗ trợ 4 nhánh trải nghiệm song song — KHÔNG khóa chéo lẫn nhau:\n• Combat (Tab Boss & Thần Binh): 20 Boss 3D, 24 Thần Binh V2, Tộc & Nguyên Tố (không ép cày nông/câu cá).\n• Lifestyle (Crop & Kettle v1.4 nguyên bản, SOL 40 món tùy chọn, 28 Loài Cá): thư giãn, không ép săn Boss.\n• Exploration: Terralith, Incendium, Nullscape × Stellarity (28 Biome), 16 Mắt Ender 3D.\n• Collection (Phím L): 4 Tab Thành Tựu (~89 mốc / 10 Chương), Cổ Vật, Đĩa Nhạc & Gốm Cổ — hoàn toàn tùy chọn!",
                        "color": "gray",
                    },
                }
            ],
            "columns": 1,
            "actions": [
                {"label": {"text": "Mở Hồ Sơ Tộc & Nguyên Tố (/char)", "color": "aqua"}, "action": {"type": "minecraft:run_command", "command": "/char"}},
                {"label": {"text": "Xem Tiến Trình 16 Mắt Ender", "color": "light_purple"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 31"}},
                {"label": {"text": "Xem Tiến Độ Ăn Đa Dạng (SOL) & Câu Cá (Tùy Chọn)", "color": "green"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 61"}},
                {"label": {"text": "← Quay Lại Menu Chính", "color": "gray"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 1"}},
            ],
        },
    )

    write_json(
        DP / f"data/{NS}/dialog/main.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "Trip Monogatari — Sổ Tay Datapack-First (26.3)", "color": "gold", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Chào mừng tới Trip Monogatari (MC 26.3 Datapack-First)! Dùng lệnh ngắn hoặc vật phẩm vật lý trong thế giới:\n• /menu (Hub) · /char (Tộc & Nguyên Tố) · Hộp Cổ Vật (6 Ô Curios) · Ba Lô 3D · Chuột phải Lodestone (Waystones) · /quest (Nhiệm Vụ) · Phím [L]",
                        "color": "gray",
                    },
                }
            ],
            "columns": 2,
            "actions": [
                {"label": {"text": "📖 4 Nhánh V2.1 & 10 Chương Thành Tựu", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 70"}},
                {"label": {"text": "🧬 Hồ Sơ 8 Tộc & 9 Nguyên Tố (Dialog)", "color": "aqua"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 90"}},
                {"label": {"text": "💍 Khoang 6 Ô Cổ Vật Curios (Dialog)", "color": "light_purple"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 85"}},
                {"label": {"text": "👁 16 Mắt Ender 3D & Cổng End", "color": "light_purple"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 30"}},
                {"label": {"text": "🐉 20 Boss 3D & Bàn Tế Triệu Hồi", "color": "red"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 40"}},
                {"label": {"text": "⚒ Bàn Tế Rèn Boss & WHQ 3D", "color": "yellow"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 50"}},
                {"label": {"text": "⚔ Nâng Cấp Rank Bàn Tế I–III", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 95"}},
                {"label": {"text": "🎣 Ẩm Thực (SOL) & Câu Cá 3 Chiều", "color": "green"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 60"}},
            ],
        },
    )

    ht_path = DP / f"data/{NS}/function/dialog/handle_trigger.mcfunction"
    ht_txt = ht_path.read_text(encoding="utf-8")
    if "tm_dialog matches 70" not in ht_txt:
        ht_txt = ht_txt.replace(
            "scoreboard players set @s tm_dialog 0",
            f"execute if score @s tm_dialog matches 70 run dialog show @s {NS}:quest_book\n"
            "scoreboard players set @s tm_dialog 0",
        )
        ht_path.write_text(ht_txt, encoding="utf-8")

    return total


def zip_dir(src_dir: Path, dst_zip: Path) -> None:
    dst_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dst_zip, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(src_dir.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(src_dir).as_posix())


def include_entity_sprites(merged: dict[str, bytes]) -> None:
    """Expose rig textures to the 26.3 item atlas without replacing trim sources."""
    atlas = "assets/minecraft/atlases/items.json"
    data = json.loads(merged.get(atlas, b'{"sources":[]}'))
    sources = data["sources"]
    for path in sorted(merged):
        if not path.endswith(".png"):
            continue
        if path.startswith(("assets/trip_monogatari/textures/entity/boss_dp/",
                            "assets/trip_monogatari/textures/entity/wildlife/")):
            resource = "trip_monogatari:" + path.split("/textures/")[1][:-4]
            sprite = resource
        elif path.startswith("assets/cnk/textures/cnk_entity/"):
            resource = "cnk:" + path.split("/textures/")[1][:-4]
            sprite = resource.replace(":cnk_entity/", ":entity/")
        else:
            continue
        source = {"type": "minecraft:single", "resource": resource, "sprite": sprite}
        if source not in sources:
            sources.append(source)
    merged[atlas] = json.dumps(data, indent=2).encode()


def build_unified_rp(dst_zip: Path, strip_shaders: bool) -> tuple[int, str]:
    """
    Merge Crop & Kettle RP + Stellarity 6.0.1 RP + Trip Monogatari RP cleanly into ONE unified MC 26.3 RP!
    Priority (lowest -> highest):
      1. CropAndKettle-v1.4-Resource-Pack.zip
      2. Stellarity-6.0.1-RP.zip (extracting 26.3 shader overlay if strip_shaders=False)
      3. resourcepack/trip_monogatari/ (HIGHEST — carries merged font/default.json + 119 BoM + 16 Eyes + 16 Fish + 4 Rods!)
    """
    merged: dict[str, bytes] = {}

    def ingest_zip(zp: Path, allow_overlay_26_3: bool = False) -> None:
        with zipfile.ZipFile(zp) as z:
            for name in z.namelist():
                if name.endswith("/") or name == "pack.mcmeta":
                    continue
                # Skip older pre-26.3 overlays
                if name.startswith(("overlay_assets_1_21_11/", "overlay_assets_26_1/", "overlay_assets_26_2/")):
                    continue
                target_name = name
                if name.startswith("overlay_assets_26_3/"):
                    if not allow_overlay_26_3:
                        continue
                    target_name = name[len("overlay_assets_26_3/"):]
                if strip_shaders and "/shaders/" in target_name:
                    continue
                merged[target_name] = z.read(name)

    ck_rp = EXT_RP / "CropAndKettle-v1.4-Resource-Pack.zip"
    st_rp = EXT_RP / "Stellarity-6.0.1-RP.zip"
    if ck_rp.exists():
        ingest_zip(ck_rp, allow_overlay_26_3=False)
    if st_rp.exists():
        ingest_zip(st_rp, allow_overlay_26_3=not strip_shaders)

    # Layer 3 (Highest): Trip Monogatari RP
    for p in sorted(RP.rglob("*")):
        if p.is_file():
            rel = p.relative_to(RP).as_posix()
            if rel == "pack.mcmeta":
                continue
            if strip_shaders and "/shaders/" in rel:
                continue
            merged[rel] = p.read_bytes()

    # Keep unused source artwork out of the pack when its path is invalid in Minecraft.
    for name in list(merged):
        if name.startswith("assets/") and not re.fullmatch(r"[a-z0-9_./-]+", name):
            del merged[name]
    include_entity_sprites(merged)

    # Unified MC 26.3 pack.mcmeta (Zero-Shader Vanilla Client 26.3)
    suffix_label = " (Zero-Shader 26.3)" if strip_shaders else ""
    merged["pack.mcmeta"] = (
        json.dumps(
            {
                "pack": {
                    "pack_format": 97,
                    "min_format": [97, 0],
                    "max_format": [97, 99],
                    "description": [
                        {"text": "Trip Monogatari", "color": "gold", "bold": True},
                        {"text": f" — Unified 26.3 RP{suffix_label}", "color": "aqua"},
                    ],
                }
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n"
    ).encode("utf-8")

    dst_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dst_zip, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for rel in sorted(merged.keys()):
            zout.writestr(rel, merged[rel])

    return len(merged), sha1_file(dst_zip)


def package_release() -> dict:
    dist_dp = DIST / "datapacks"
    dist_rp = DIST / "resourcepacks"
    dist_cfg = DIST / "plugin-config"

    if DIST.exists():
        shutil.rmtree(DIST)
    dist_dp.mkdir(parents=True, exist_ok=True)
    dist_rp.mkdir(parents=True, exist_ok=True)

    # 1. Copy all 26 validated external/compat 26.3 Datapacks + package zzzz_trip_monogatari_26_3.zip (loads LAST!)
    ext_count = 0
    for zp in sorted(EXT_DP.glob("*.zip")):
        shutil.copy2(zp, dist_dp / zp.name)
        ext_count += 1
    tm_dp_zip = dist_dp / "zzzz_trip_monogatari_26_3.zip"
    zip_dir(DP, tm_dp_zip)

    # 2. Build the SINGLE Zero-Shader Unified 26.3 RP (0 shader files — Vanilla Client 26.3 safe!)
    unified_rp = dist_rp / "trip_monogatari_unified_rp_26_3.zip"
    n_rp, sha1_rp = build_unified_rp(unified_rp, strip_shaders=True)

    # 3. Copy GravesX config (BetterModel & MythicMobs permanently removed)
    shutil.copytree(CFG, dist_cfg)

    return {
        "dp_total": ext_count + 1,
        "tm_dp_size": tm_dp_zip.stat().st_size,
        "rp_files": n_rp,
        "rp_size": unified_rp.stat().st_size,
        "rp_sha1": sha1_rp,
    }


def write_install_guide(rel: dict) -> None:
    lines = [
        "# HƯỚNG DẪN CÀI ĐẶT & VẬN HÀNH SERVER — TRIP MONOGATARI (PAPER 26.3 · DATAPACK-FIRST)",
        "",
        "> **Phiên bản đích:** **Paper 26.3 (Java 25 LTS)** · **Client Vanilla 26.3 sạch (Zero-Shader · không cần cài mod!)**  ",
        "> **Kiến trúc:** **Datapack-First (Phase 5 Minimal Kernel)** — toàn bộ gameplay chuẩn Vanilla 26.3 chạy trong Datapack `trip_monogatari`; `TripMonogatariCore` chỉ chạy các ngoại lệ kỹ thuật đã chứng minh (`.ai/PLUGIN_EXCEPTION_REGISTER.md`).  ",
        "> **Tài liệu chân lý số liệu:** [`STATUS.md`](STATUS.md) · **Thư mục phát hành trọn gói:** `dist/`",
        "",
        "---",
        "",
        "## 1. Yêu Cầu Hạ Tầng & Bảo Mật Vận Hành",
        "- **Máy chủ đích:** PaperMC **26.3**, **JDK 25 LTS**, khuyến nghị **6–8 GB RAM** cho `31` datapack + `22` Boss 3D Datapack (`Chunky` pre-gen `2000–3000` block Overworld).",
        "- **Trạng thái Build Plugin:** **Đã gỡ vĩnh viễn `MythicMobs`, `BetterModel` và `Oraxen`** — toàn bộ 20 Boss (22 rig 3D `item_display` + 32 hitbox `interaction`) chạy **100% Datapack Boss Engine**. Các file trong `server-plugins/` (`GravesX`, `packetevents`, `InteractiveChat`, hạ tầng) đã sẵn sàng; [`TripMonogatariCore`](plugin-source/TripMonogatariCore/README.md) & [`TripMonogatariTestSuite`](plugin-source/TripMonogatariTestSuite/README.md) biên dịch sạch trên **JDK 25 + Paper 26.3**.",
        "- **Bảo mật & Giám sát khuyến nghị:** Cài thêm **`LuckPerms`** (phân quyền lệnh/admin) và **`spark`** (đo TPS/CPU). Nếu bật `online-mode=false` thì **bắt buộc** cài lớp đăng nhập (**`AuthMeReloaded`** hoặc `nLogin`).",
        "- **Phát hành Resource Pack:** Đưa file RP duy nhất lên link tải HTTPS tĩnh (hoặc local host) và khai báo `resource-pack`, `resource-pack-sha1`, `require-resource-pack=true` trong `server.properties` (**không dùng Oraxen, không dùng BetterModel, Zero-Shader**).",
        "",
        "---",
        "",
        "## 2. Cài đặt Server trong 4 Bước Nhanh",
        "",
        "### Bước A — Cài Plugins (`plugins/`)",
        "1. Chép **9 plugin nền** từ `server-plugins/` vào `plugins/`:",
        "   - **Bia Mộ 3D ngoài phạm vi chuyển đổi:** `GravesX-2026.4.9.3.jar` *(đã bật `death.entity: true` & `death.environmental: true` trong `grave.yml`)*",
        "   - **Chat Showcase:** `packetevents-spigot-2.15.1.jar`, `InteractiveChat-2026.1.3.0.jar`",
        "   - **Hạ tầng vận hành:** `EssentialsX-2.22.0.jar`, `PlaceholderAPI-2.12.3.jar`, `VaultUnlocked-2.20.3.jar`, `multiverse-core-5.8.2.jar`, `Chunky-Paper-1.5.66.jar`, `SkinsRestorer.jar`",
        "   - **KHÔNG cần `MythicMobs`, `BetterModel` hay `Oraxen`** *(đã gỡ vĩnh viễn — 22 Boss chạy 100% Datapack)*.",
        "2. Build Java Plugin [`plugin-source/TripMonogatariCore/`](plugin-source/TripMonogatariCore/README.md) trên JDK 25 (`gradle test build`) rồi chép `TripMonogatariCore-1.0.0.jar` vào `plugins/` *(chỉ giữ Minimal Kernel ngoại lệ kỹ thuật: Curios 6 ô kéo-thả, Ba Lô 9→180 ô, CustomItemCraftGuard, Boss Phase Gate/Pre-Damage/Hitbox Bridge, Spirit SQLite v5, `-10%` Soul Decay heal hook)*.",
        "3. Chép cấu hình từ `dist/plugin-config/GravesX/` → `plugins/GravesX/`.",
        "",
        "### Bước B — Cài Bộ Datapack 26.3 (`world/datapacks/`)",
        f"- Chép toàn bộ **{rel['dp_total']} file `.zip`** trong `dist/datapacks/` vào `<world>/datapacks/` **(tạo world MỚI để Terralith + Incendium + Stellarity × Nullscape + Dungeons & Taverns sinh địa hình sạch 100%!)**.",
        "- Thứ tự ưu tiên đã được đảm bảo tự động nhờ tiền tố tên file:",
        "  1. **29 Datapack Modrinth 26.3** (`Terralith`, `Incendium`, `Nullscape`, `Stellarity`, `Dungeons & Taverns` + **9 gói DnT Overhauls**, `Towns & Towers`, `Tidal Towns`, `Hopo` ×3, `Structory` + `Towers`, `Explorify`, `Katters Structures`, `Crop & Kettle v1.4`, `Timber v8.1.1`, `Banner Bedsheets`, `Banner Flags`, `Gardener's Dream`, `Mine Treasure`)",
        "  2. **`zzz_trip_stellarity_nullscape_compat_26_3.zip`** *(cầu nối gộp 28 biome The End + material rules + recipes)*",
        "  3. **`zzzz_trip_monogatari_26_3.zip`** *(lõi Trip Monogatari Datapack-First: **100% Datapack Boss Engine 22 rig 3D + 32 hitboxes**, WHQ V2 3 bộ giáp 2/4 & 4/4 + 11 vũ khí/công cụ, Four Elements V3.0 Spirit Realm + 8 Heroic Rigs + 20 Trial Stages + Skill HUD, 5 Chức Nghiệp, Câu Cá V2 40 loài, 16 Mắt Ender 3D + EndPortalGuard, Thirst/Temp + Unified ActionBar HUD, Waystones 16 điểm, 26 phù phép chuẩn MC 26.3, 4 Tab Thành Tựu 92 mốc & `Fast Leaf Decay`)*",
        "",
        "### Bước C — Cài Unified Resource Pack 26.3 Duy Nhất (`Zero-Shader`)",
        "Chỉ phát hành **1 bản RP thống nhất duy nhất** (gộp `Crop & Kettle RP` + `Stellarity RP` + `Trip Monogatari RP`, đã lọc bỏ **100% `shaders/`** và **gỡ `BetterModel-build.zip`**):",
        "",
        "| File phát hành duy nhất | Số file / Dung lượng | SHA-1 (dán vào `server.properties`) |",
        "|---|---|---|",
        f"| `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` | `{rel['rp_files']}` files · `{rel['rp_size']/1024/1024:.2f} MB` | `{rel['rp_sha1']}` |",
        "",
        "### Bước D — Khởi Động & Kiểm Chứng Nhanh",
        "1. Khởi động Paper 26.3 → kiểm tra log khởi động `[Java Kernel Active]` vs `[Datapack-Owned]` của `TripMonogatariCore` và kiểm tra `/trip status`.",
        "2. Không cần `/bm reload` hay `/mm reload` — toàn bộ 22 Boss 3D & 8 Linh Thể/Hộ Vệ nạp thẳng cùng Datapack + Unified RP.",
        "3. Dùng `Chunky` pre-gen bán kính `2000–3000` block Overworld để chạy mượt 20 TPS cho tổ đội.",
        "",
        "---",
        "",
        "## 3. Lệnh Kiểm Thử Nhanh Trong Game (Phase 6 Live QA Checklist)",
        "- **Mở Sổ Tay Datapack-First (Native 26.3 Dialog):** `/menu` (hoặc `/trigger tm_dialog`)",
        "- **Kiểm tra phân tách Plugin vs Datapack:** `/trip status`",
        "- **Xem Cây 4 Tab Thành Tựu (92 mốc / 10 Chương):** Nhấn phím **`L`** → tab **`Trip Monogatari`**",
        "- **6 Ô Phụ Kiện Curios (Hộp Cổ Vật):** Chuột phải vật phẩm `Hộp Cổ Vật` (`curios_pouch`)",
        "- **Tứ Nguyên Tố V3.0 & Skill HUD:** `/trigger tm_spirit` · `/trigger tm_skill_cfg`",
        "- **Waystones 16 Điểm (Khối vật lý):** Chuột phải trực tiếp lên `Lodestone` (Dialog 26.3)",
        "- **Rank Bàn Tế I–III & Hình Nhân Đo DPS (Datapack):** `/trigger tm_rank set 1` · `/trigger tm_dummy set 1` (`set 2` để dọn)",
        "- **Ba Lô 6 Bậc (`9 → 180` Ô · Plugin Kernel) & Bia Mộ GravesX:** Chuột phải / `Shift + Chuột Phải` Ba Lô · `/graves` (`/trip grave`)",
        "- **Test 16 Mắt Ender 3D & EndPortalGuard:** `/loot give @s loot trip_monogatari:item/eye/all_16_bundle` → thử chuột phải Mắt Ender thường lên khung (phải bị chặn & hoàn trả), sau đó lắp 12 Mắt 3D khác nhau!",
        "- **Test 20 Boss 3D (100% Datapack):** `/tmtest spawn void_worm` · `/tmtest spawn witch_sister` · `/tmtest spawn tremorzilla` · `/tmtest clean`",
        "- **Test WHQ V2 Bàn Tế Rèn 3D & Nhân Bản Template:** Ném Đồ Netherite gốc + Template + Core lên Bàn Tế Rèn 3D (hoặc 1 Template + 1 Catalyst + 7 Kim Cương → 2 Template)",
        "- **Kiểm tra tĩnh & biên dịch plugin:** `python tests/validate.py` và `gradle test build` (JDK 25) trong `plugin-source/TripMonogatariCore/` & `TripMonogatariTestSuite/`.",
    ]
    (ROOT / "INSTALL_PAPER_26_3.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    q_count = build_5_chapter_quests()
    rel = package_release()
    write_install_guide(rel)
    print(f"[OK] Built 5-Chapter Quest Tree ({q_count} advancements + Dialog Quest Book)")
    print(f"[OK] Packaged dist/datapacks/ ({rel['dp_total']} zips, core={rel['tm_dp_size']:,} bytes)")
    print(f"[OK] Unified RP (Zero-Shader): {rel['rp_files']} files, {rel['rp_size']/1024/1024:.2f} MB, SHA1={rel['rp_sha1']}")
    print("[OK] Wrote INSTALL_PAPER_26_3.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
