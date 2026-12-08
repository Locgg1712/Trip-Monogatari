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
    qdir = DP / f"data/{NS}/advancement/quests"

    # Root Quest Tab
    write_json(
        qdir / "root.json",
        {
            "display": {
                "icon": {"id": "minecraft:nether_star"},
                "title": {"text": "Trip Monogatari — Hành Trình Nguyên Sơ", "color": "gold", "bold": True},
                "description": {"text": "5 Chương Nhiệm Vụ chính (gom từ 32 chương FTB Quests gốc). Gõ /trigger tm_dialog để mở Sổ Tay & /trip để mở Phụ Kiện!", "color": "gray"},
                "background": "minecraft:block/deepslate_tiles",
                "show_toast": True,
                "announce_to_chat": False,
            },
            "criteria": {"enter_world": {"trigger": "minecraft:tick"}},
        },
    )

    quests = [
        # --- CHƯƠNG I: KHỞI ĐẦU & SINH TỒN ---
        {
            "id": "ch1_first_axe",
            "parent": f"{NS}:quests/root",
            "icon": {"id": "minecraft:iron_axe"},
            "title": "Chương I.1 — Bước Chân Đầu Tiên",
            "color": "#4ADE80",
            "desc": "Chế tạo Rìu Sắt (chặt cây bằng Timber + lá tự rụng nhanh!).",
            "frame": "task",
            "xp": 60,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": "minecraft:iron_axe"}]}}},
        },
        {
            "id": "ch1_waystone",
            "parent": f"{NS}:quests/ch1_first_axe",
            "icon": {"id": "minecraft:lodestone"},
            "title": "Chương I.2 — Đá Dịch Chuyển Waystone",
            "color": "#38BDF8",
            "desc": "Sở hữu Lodestone — Shift+Chuột phải vào Lodestone để lưu Waystone (/trip waystone).",
            "frame": "goal",
            "xp": 120,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": "minecraft:lodestone"}]}}},
        },
        {
            "id": "ch1_iron_rod",
            "parent": f"{NS}:quests/ch1_first_axe",
            "icon": {"id": "minecraft:fishing_rod", "components": {"minecraft:item_model": f"{NS}:rods/iron_fishing_rod"}},
            "title": "Chương I.3 — Cần Thủ Khởi Nghiệp",
            "color": "#E2E8F0",
            "desc": "Chế tạo Cần Câu Sắt (Aquaculture) để săn cá đặc sản theo Biome.",
            "frame": "task",
            "xp": 100,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": "minecraft:fishing_rod", "predicates": {"minecraft:custom_data": {f"{NS}:item": "iron_fishing_rod"}}}]}}},
        },
        {
            "id": "ch1_nether_enter",
            "parent": f"{NS}:quests/ch1_waystone",
            "icon": {"id": "minecraft:obsidian"},
            "title": "Chương I.4 — Địa Ngục Incendium",
            "color": "#F97316",
            "desc": "Bước chân vào chiều không gian The Nether đầy rẫy Pháo đài & Boss.",
            "frame": "goal",
            "xp": 200,
            "criteria": {"c": {"trigger": "minecraft:changed_dimension", "conditions": {"to": "minecraft:the_nether"}}},
        },

        # --- CHƯƠNG II: NÔNG NGHIỆP, ẨM THỰC & CÂU CÁ ---
        {
            "id": "ch2_first_fish",
            "parent": f"{NS}:quests/ch1_iron_rod",
            "icon": {"id": "minecraft:cooked_salmon", "components": {"minecraft:item_model": f"{NS}:fish/rainbow_trout"}},
            "title": "Chương II.1 — Mẻ Cá Đặc Sản Đầu Tiên",
            "color": "#38BDF8",
            "desc": "Câu được 1 trong 16 loài Cá đặc sản (Aquaculture / Nether Depths).",
            "frame": "task",
            "xp": 120,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": "minecraft:cooked_salmon", "predicates": {"minecraft:custom_data": {f"{NS}:is_custom_fish": True}}}]}}},
        },
        {
            "id": "ch2_lava_rod",
            "parent": f"{NS}:quests/ch2_first_fish",
            "icon": {"id": "minecraft:fishing_rod", "components": {"minecraft:item_model": f"{NS}:rods/lava_fishing_rod"}},
            "title": "Chương II.2 — Câu Cá Trên Biển Dung Nham",
            "color": "#EA580C",
            "desc": "Chế tạo Cần Câu Dung Nham Nether để câu 6 loài Cá Địa Ngục.",
            "frame": "goal",
            "xp": 250,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": "minecraft:fishing_rod", "predicates": {"minecraft:custom_data": {f"{NS}:is_lava_rod": True}}}]}}},
        },
        {
            "id": "ch2_nether_fish",
            "parent": f"{NS}:quests/ch2_lava_rod",
            "icon": {"id": "minecraft:cooked_salmon", "components": {"minecraft:item_model": f"{NS}:fish/blazefish"}},
            "title": "Chương II.3 — Thợ Săn Cá Lửa",
            "color": "#F59E0B",
            "desc": "Câu được một loài Cá Dung Nham Nether (Blazefish, Obsidianfish, Soulsucker...).",
            "frame": "challenge",
            "xp": 350,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": "minecraft:cooked_salmon", "predicates": {"minecraft:custom_data": {f"{NS}:fish_zone": "nether_lava"}}}]}}},
        },
        {
            "id": "ch2_neptunium_rod",
            "parent": f"{NS}:quests/ch2_first_fish",
            "icon": {"id": "minecraft:fishing_rod", "components": {"minecraft:item_model": f"{NS}:rods/neptunium_fishing_rod"}},
            "title": "Chương II.4 — Cần Câu Hải Thần",
            "color": "#2DD4BF",
            "desc": "Chế tạo Cần Câu Hải Thần Neptunium (+4 May Mắn, 65% cá đặc sản!).",
            "frame": "challenge",
            "xp": 400,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": "minecraft:fishing_rod", "predicates": {"minecraft:custom_data": {f"{NS}:item": "neptunium_fishing_rod"}}}]}}},
        },

        # --- CHƯƠNG III: TRANG BỊ 3D & CỔ VẬT ---
        {
            "id": "ch3_first_artifact",
            "parent": f"{NS}:quests/root",
            "icon": {"id": "minecraft:turtle_helmet", "components": {"minecraft:item_model": f"{NS}:hat/swimming_goggles"}},
            "title": "Chương III.1 — Kho Báu Cổ Vật",
            "color": "#FACC15",
            "desc": "Tìm thấy 1 trong 16 Cổ Vật / Phụ Kiện (từ Mimic hoặc rương kho báu) và đeo qua /trip curios!",
            "frame": "goal",
            "xp": 160,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:is_artifact": True}}}]}}},
        },
        {
            "id": "ch3_first_trophy",
            "parent": f"{NS}:quests/ch3_first_artifact",
            "icon": {"id": "minecraft:heavy_core"},
            "title": "Chương III.2 — Chiến Tích Hạ Boss Đầu Tiên",
            "color": "#F59E0B",
            "desc": "Thu thập Chiến Lợi Phẩm đầu tiên từ 1 trong 20 Boss 3D.",
            "frame": "goal",
            "xp": 280,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:boss_trophy": True}}}]}}},
        },
        {
            "id": "ch3_first_boss_weapon",
            "parent": f"{NS}:quests/ch3_first_trophy",
            "icon": {"id": "minecraft:netherite_sword", "components": {"minecraft:item_model": f"{NS}:weapon/muramasa"}},
            "title": "Chương III.3 — Thần Binh 3D Khai Quang",
            "color": "#EF4444",
            "desc": "Rèn tại Bàn Tế (/trigger tm_dialog) hoặc nhặt được Vũ Khí Boss 3D đầu tiên!",
            "frame": "goal",
            "xp": 450,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:is_boss_weapon": True}}}]}}},
        },
        {
            "id": "ch3_tier4_weapon",
            "parent": f"{NS}:quests/ch3_first_boss_weapon",
            "icon": {"id": "minecraft:netherite_sword", "components": {"minecraft:item_model": f"{NS}:weapon/sunbreak"}},
            "title": "Chương III.4 — Đỉnh Cao Chiến Binh (Tier 4–5)",
            "color": "#F97316",
            "desc": "Sở hữu Vũ Khí World Boss cấp Tier 4 hoặc Tier 5.",
            "frame": "challenge",
            "xp": 900,
            "criteria": {
                "t4": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:tier": 4}}}]}},
                "t5": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:tier": 5}}}]}},
            },
            "requirements": [["t4", "t5"]],
        },

        # --- CHƯƠNG IV: 16 MẮT ENDER 3D & SĂN BOSS ---
        {
            "id": "ch4_first_eye",
            "parent": f"{NS}:quests/root",
            "icon": {"id": "minecraft:echo_shard", "components": {"minecraft:item_model": f"{NS}:eye/old_eye"}},
            "title": "Chương IV.1 — Ánh Nhìn Từ Hư Không",
            "color": "#C084FC",
            "desc": "Tìm thấy viên Mắt Ender 3D đầu tiên trong 16 Mắt End Remastered.",
            "frame": "task",
            "xp": 150,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": "minecraft:echo_shard", "predicates": {"minecraft:custom_data": {f"{NS}:is_end_eye": True}}}]}}},
        },
        {
            "id": "ch4_stronghold_map",
            "parent": f"{NS}:quests/ch4_first_eye",
            "icon": {"id": "minecraft:filled_map"},
            "title": "Chương IV.2 — Bản Đồ Stronghold (6/16 Mắt)",
            "color": "#38BDF8",
            "desc": "Thu thập đủ 6 Mắt Ender 3D khác nhau để nhận Bản Đồ Dẫn Đường Stronghold.",
            "frame": "goal",
            "xp": 350,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": "minecraft:map", "predicates": {"minecraft:custom_data": {f"{NS}:item": "stronghold_map"}}}]}}},
        },
        {
            "id": "ch4_summon_relic",
            "parent": f"{NS}:quests/ch4_first_eye",
            "icon": {"id": "minecraft:chorus_fruit"},
            "title": "Chương IV.3 — Nghi Thức Triệu Hồi World Boss",
            "color": "#A855F7",
            "desc": "Chế tạo 1 trong 6 Vật Phẩm Triệu Hồi Boss (Void Worm, Tremorzilla, Hullbreaker, Luxtructosaurus, Warped Mosco, Witch Sisters).",
            "frame": "goal",
            "xp": 400,
            "criteria": {
                "s1": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:summon_boss": "TRIP_BOSS_VOID_WORM"}}}]}},
                "s2": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:summon_boss": "TRIP_BOSS_WARPED_MOSCO"}}}]}},
                "s3": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:summon_boss": "TRIP_BOSS_TREMORZILLA"}}}]}},
                "s4": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:summon_boss": "TRIP_BOSS_HULLBREAKER"}}}]}},
                "s5": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:summon_boss": "TRIP_BOSS_LUXTRUCTOSAURUS"}}}]}},
                "s6": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:summon_boss": "TRIP_BOSS_WITCH_KAIDAIA"}}}]}},
            },
            "requirements": [["s1", "s2", "s3", "s4", "s5", "s6"]],
        },
        {
            "id": "ch4_exotic_eye",
            "parent": f"{NS}:quests/ch4_stronghold_map",
            "icon": {"id": "minecraft:echo_shard", "components": {"minecraft:item_model": f"{NS}:eye/exotic_eye"}},
            "title": "Chương IV.4 — Mắt Kỳ Dị Đại Dương",
            "color": "#FB7185",
            "desc": "Chế tạo Mắt Kỳ Dị từ Trái Tim Đại Dương & Vỏ Ốc (hoặc săn Tremorzilla).",
            "frame": "goal",
            "xp": 300,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": "minecraft:echo_shard", "predicates": {"minecraft:custom_data": {f"{NS}:item": "exotic_eye"}}}]}}},
        },

        # --- CHƯƠNG V: CHINH PHỤC THE END (STELLARITY × NULLSCAPE) ---
        {
            "id": "ch5_enter_end",
            "parent": f"{NS}:quests/ch4_stronghold_map",
            "icon": {"id": "minecraft:end_portal_frame"},
            "title": "Chương V.1 — Vượt Cổng Stellarity × Nullscape",
            "color": "#D946EF",
            "desc": "Lắp đủ 12 Mắt Ender 3D khác nhau & bước vào The End đại tu!",
            "frame": "challenge",
            "xp": 600,
            "criteria": {"c": {"trigger": "minecraft:changed_dimension", "conditions": {"to": "minecraft:the_end"}}},
        },
        {
            "id": "ch5_void_worm",
            "parent": f"{NS}:quests/ch5_enter_end",
            "icon": {"id": "minecraft:netherite_sword", "components": {"minecraft:item_model": f"{NS}:weapon/edgeoftheastralplane"}},
            "title": "Chương V.2 — Kẻ Diệt Cự Xà Hư Vô",
            "color": "#A855F7",
            "desc": "Đánh bại World Boss Void Worm và thu thập Hàm Răng Cự Xà Hư Vô.",
            "frame": "challenge",
            "xp": 1000,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:item": "trophy_void_worm"}}}]}}},
        },
        {
            "id": "ch5_apex_lux",
            "parent": f"{NS}:quests/ch5_enter_end",
            "icon": {"id": "minecraft:netherite_sword", "components": {"minecraft:item_model": f"{NS}:weapon/sunbreak"}},
            "title": "Chương V.3 — Chinh Phục Bạo Chúa Dung Nham",
            "color": "#F97316",
            "desc": "Đánh bại World Boss Tier 5 Luxtructosaurus và thu thập Mảnh Kiến Tạo Địa Chấn.",
            "frame": "challenge",
            "xp": 1200,
            "criteria": {"c": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:item": "trophy_luxtructosaurus"}}}]}}},
        },
        {
            "id": "ch5_master",
            "parent": f"{NS}:quests/ch5_void_worm",
            "icon": {"id": "minecraft:dragon_head"},
            "title": "Chương V.4 — Huyền Thoại Trip Monogatari",
            "color": "#FDE047",
            "desc": "Chinh phục đồng thời Void Worm, Luxtructosaurus và The Forsaken — hoàn tất hành trình!",
            "frame": "challenge",
            "xp": 2500,
            "criteria": {
                "vw": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:item": "trophy_void_worm"}}}]}},
                "lux": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:item": "trophy_luxtructosaurus"}}}]}},
                "fs": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"predicates": {"minecraft:custom_data": {f"{NS}:item": "trophy_forsaken"}}}]}},
            },
            "requirements": [["vw"], ["lux"], ["fs"]],
        },
    ]

    for q in quests:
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
        write_json(qdir / f"{q['id']}.json", adv)

    # Dialog Quest Book (`dialog/quest_book.json`) & wire into `dialog/main.json`
    write_json(
        DP / f"data/{NS}/dialog/quest_book.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "Sổ Tay Nhiệm Vụ — 5 Chương Trip Monogatari", "color": "gold", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Nhấn phím [L] (Advancements → Trip Monogatari) để theo dõi cây 20 nhiệm vụ thuộc 5 Chương:\n• Chương I: Khởi đầu, Timber, Waystones & Nether\n• Chương II: Nông nghiệp Crop & Kettle, 40 món SOL (+10 Tim) & Câu cá Biome/Lava\n• Chương III: 16 Cổ Vật (/trip curios) & 24 Vũ Khí Boss 3D\n• Chương IV: 16 Mắt Ender 3D & Bàn Tế Triệu Hồi 20 Boss\n• Chương V: Chinh phục The End (Stellarity × Nullscape) & World Boss Tier 5!",
                        "color": "gray",
                    },
                }
            ],
            "columns": 1,
            "actions": [
                {"label": {"text": "Xem Tiến Trình 16 Mắt Ender", "color": "light_purple"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 31"}},
                {"label": {"text": "Xem Tiến Độ Ăn Đa Dạng (SOL) & Câu Cá", "color": "green"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 61"}},
                {"label": {"text": "← Quay Lại Menu Chính", "color": "gray"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 1"}},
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
                        "text": "Chào mừng tới Trip Monogatari (Paper 26.3)! Gõ /trip để mở Khoang Phụ Kiện Curios, phím [L] để xem cây Nhiệm Vụ, hoặc chọn mục bên dưới:",
                        "color": "gray",
                    },
                }
            ],
            "columns": 2,
            "actions": [
                {"label": {"text": "📖 Sổ Tay 5 Chương Nhiệm Vụ", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 70"}},
                {"label": {"text": "16 Mắt Ender 3D & Cổng End", "color": "light_purple"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 30"}},
                {"label": {"text": "20 Boss 3D & Bàn Tế Triệu Hồi", "color": "red"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 40"}},
                {"label": {"text": "⚒ Bàn Tế Rèn Vũ Khí Boss 3D", "color": "yellow"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 50"}},
                {"label": {"text": "Ẩm Thực (SOL) & Câu Cá", "color": "green"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 60"}},
                {"label": {"text": "Xem Trạng Thái & Rụng Lá Nhanh", "color": "aqua"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 20"}},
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

    return len(quests) + 1


def zip_dir(src_dir: Path, dst_zip: Path) -> None:
    dst_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dst_zip, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(src_dir.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(src_dir).as_posix())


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

    # Unified MC 26.3 pack.mcmeta
    suffix_label = " (No-Shader Safe)" if strip_shaders else ""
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

    # 1. Copy all 25 validated external 26.3 Datapacks + package zzzz_trip_monogatari_26_3.zip (loads LAST!)
    ext_count = 0
    for zp in sorted(EXT_DP.glob("*.zip")):
        shutil.copy2(zp, dist_dp / zp.name)
        ext_count += 1
    tm_dp_zip = dist_dp / "zzzz_trip_monogatari_26_3.zip"
    zip_dir(DP, tm_dp_zip)

    # 2. Build both Unified 26.3 RP variants (full + zero-shader Vulkan/Oraxen safe!)
    full_rp = dist_rp / "trip_monogatari_unified_rp_26_3.zip"
    noshader_rp = dist_rp / "trip_monogatari_unified_rp_26_3_noshaders.zip"
    n_full, sha1_full = build_unified_rp(full_rp, strip_shaders=False)
    n_ns, sha1_ns = build_unified_rp(noshader_rp, strip_shaders=True)

    # 3. Copy BetterModel & MythicMobs configs
    shutil.copytree(CFG, dist_cfg)

    return {
        "dp_total": ext_count + 1,
        "tm_dp_size": tm_dp_zip.stat().st_size,
        "full_rp_files": n_full,
        "full_rp_size": full_rp.stat().st_size,
        "full_rp_sha1": sha1_full,
        "noshader_rp_files": n_ns,
        "noshader_rp_size": noshader_rp.stat().st_size,
        "noshader_rp_sha1": sha1_ns,
    }


def write_install_guide(rel: dict) -> None:
    lines = [
        "# HƯỚNG DẪN CÀI ĐẶT & VẬN HÀNH SERVER — TRIP MONOGATARI (PAPER 26.3)",
        "",
        "> **Phiên bản đích:** **Paper 26.3 (Java 25 LTS)** · **Client Vanilla 26.3 sạch (không cần cài mod!)**  ",
        "> **Thư mục phát hành trọn gói:** [`dist/`](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/dist/)",
        "",
        "---",
        "",
        "## 1. Cài đặt Server trong 4 Bước Nhanh",
        "",
        "### Bước A — Cài Plugins (`plugins/`)",
        "1. Chép toàn bộ 9 plugin `.jar` từ [`server-plugins/`](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/server-plugins/) vào `plugins/`:",
        "   - `MythicMobs-5.14.0.jar`, `bettermodel-3.8.0-paper.jar`, `oraxen-1.221.0.jar`, `EssentialsX-2.22.0.jar`, `PlaceholderAPI-2.12.3.jar`, `VaultUnlocked-2.20.3.jar`, `multiverse-core-5.8.2.jar`, `Chunky-Paper-1.5.66.jar`, `SkinsRestorer.jar`.",
        "2. Build Java Plugin [`plugin-source/TripMonogatariCore/`](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/plugin-source/TripMonogatariCore/README.md) trên JDK 25 (`gradle build`) rồi chép `TripMonogatariCore-1.0.0.jar` vào `plugins/`.",
        "3. Chép cấu hình từ `dist/plugin-config/BetterModel/` → `plugins/BetterModel/` và `dist/plugin-config/MythicMobs/` → `plugins/MythicMobs/`.",
        "",
        "### Bước B — Cài Bộ Datapack 26.3 (`world/datapacks/`)",
        f"- Chép toàn bộ **{rel['dp_total']} file `.zip`** trong `dist/datapacks/` vào `<world>/datapacks/` **(tạo world MỚI để Terralith + Incendium + Stellarity × Nullscape + Dungeons & Taverns sinh địa hình sạch 100%!)**.",
        "- Thứ tự ưu tiên đã được đảm bảo tự động nhờ tiền tố tên file:",
        "  1. 24 Datapack Modrinth 26.3 (`Terralith`, `Incendium`, `Nullscape`, `Stellarity`, `Dungeons & Taverns` + 8 Overhauls, `Towns & Towers`, `Tidal Towns`, `Hopo` x3, `Structory` + `Towers`, `Explorify`, `Katters Structures`, `Crop & Kettle`, `Timber`)",
        "  2. `zzz_trip_stellarity_nullscape_compat_26_3.zip` *(cầu nối gộp 28 biome The End + material rules + recipes)*",
        "  3. `zzzz_trip_monogatari_26_3.zip` *(lõi Trip Monogatari: 16 Mắt Ender 3D × Stellarity, 24 Vũ khí Boss 3D, 16 Cổ Vật, 40 món SOL: Carrot, 16 loài Cá & Câu Dung Nham, 5 Chương Nhiệm Vụ)*",
        "",
        "### Bước C — Cài Unified Resource Pack 26.3 (`server.properties` hoặc Oraxen)",
        "Đã đóng gói sẵn **2 phiên bản RP thống nhất** (gộp `Crop & Kettle RP` + `Stellarity RP` + `Trip Monogatari RP`, không xung đột `font/default.json`):",
        "",
        "| Phiên bản | File | Số file / Dung lượng | SHA-1 (dán vào `server.properties`) |",
        "|---|---|---|---|",
        f"| **Bản Đầy Đủ (Native 26.3)** | `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` | `{rel['full_rp_files']}` files · `{rel['full_rp_size']/1024/1024:.2f} MB` | `{rel['full_rp_sha1']}` |",
        f"| **Bản 0-Shader (Vulkan / Oraxen Safe)** | `dist/resourcepacks/trip_monogatari_unified_rp_26_3_noshaders.zip` | `{rel['noshader_rp_files']}` files · `{rel['noshader_rp_size']/1024/1024:.2f} MB` | `{rel['noshader_rp_sha1']}` |",
        "",
        "> **Gợi ý:** Nếu gộp qua Oraxen (`pack.import.exclude: ['**/shaders/**']`) hoặc gặp cảnh báo shader trên client, dùng ngay bản **`_noshaders.zip`** để đảm bảo client 26.3 tải pack sạch 100%!",
        "",
        "### Bước D — Khởi Động & Nạp Model",
        "1. Khởi động Paper 26.3 → chạy `/bm reload` (nạp 20 model `.bbmodel` của BetterModel) → `/mm reload` (nạp 22 Boss & 84 Skills).",
        "2. Dùng `Chunky` pre-gen bán kính `2000–3000` block Overworld để chạy mượt 20 TPS cho tổ đội.",
        "",
        "---",
        "",
        "## 2. Lệnh Kiểm Thử Nhanh Trong Game (Admin QA Checklist)",
        "- **Mở Sổ Tay & Cấu hình (Native 26.3 Dialog):** `/trigger tm_dialog`",
        "- **Xem Cây 5 Chương Nhiệm Vụ:** Nhấn phím **`L`** → tab **`Trip Monogatari`**",
        "- **Mở Khoang 6 Ô Phụ Kiện & Cổ Vật:** `/trip` hoặc `/curios`",
        "- **Test 16 Mắt Ender 3D × Cổng Stellarity:** `/loot give @s loot trip_monogatari:item/eye/all_16_bundle` → chuột phải 12 viên khác nhau vào 12 khung Stronghold!",
        "- **Test 20 Boss 3D:** `/mm mobs spawn TRIP_BOSS_VOID_WORM` · `/mm mobs spawn TRIP_BOSS_WITCH_KAIDAIA` · `/mm mobs spawn TRIP_BOSS_TREMORZILLA`",
        "- **Test Vũ khí 3D & Cổ Vật:** `/loot give @s loot trip_monogatari:item/weapon/astral_void_blade` · `/loot give @s loot trip_monogatari:item/artifact/random_artifact`",
        "- **Test Câu Dung Nham & SOL:** `/loot give @s loot trip_monogatari:item/rods/lava_fishing_rod` · `/loot give @s loot trip_monogatari:fishing/nether_lava`",
        "- **Kiểm tra tĩnh lại sau mỗi lần chỉnh sửa:** `python tests/validate.py`",
    ]
    (ROOT / "INSTALL_PAPER_26_3.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    q_count = build_5_chapter_quests()
    rel = package_release()
    write_install_guide(rel)
    print(f"[OK] Built 5-Chapter Quest Tree ({q_count} advancements + Dialog Quest Book)")
    print(f"[OK] Packaged dist/datapacks/ ({rel['dp_total']} zips, core={rel['tm_dp_size']:,} bytes)")
    print(f"[OK] Unified RP (Full)     : {rel['full_rp_files']} files, {rel['full_rp_size']/1024/1024:.2f} MB, SHA1={rel['full_rp_sha1']}")
    print(f"[OK] Unified RP (NoShader) : {rel['noshader_rp_files']} files, {rel['noshader_rp_size']/1024/1024:.2f} MB, SHA1={rel['noshader_rp_sha1']}")
    print("[OK] Wrote INSTALL_PAPER_26_3.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
