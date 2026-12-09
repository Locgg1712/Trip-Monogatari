#!/usr/bin/env python3
"""
Generate Trip Monogatari Wiki data (`wiki/data.js`) and copy real pixel-art icons
+ 3D boss preview boards into `wiki/assets/` directly from the single-source-of-truth
project modules.
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
WIKI = ROOT / "wiki"
ASSETS = WIKI / "assets"
RP = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari" / "textures" / "item"
PREV_DIR = ROOT / "models" / "previews"
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"

sys.path.insert(0, str(ROOT / "tools"))
from build_step3_12_eyes import EYES
from build_step4_20_bosses import BOSSES
from build_step5_weapons_artifacts import PASSIVES, WEAPONS, ARTIFACTS
from build_step6_sol_fishing import FISH, RODS, VANILLA_SOL_FOODS


def copy_square_icon(src: Path, dst: Path) -> str | None:
    if not src.exists():
        return None
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert("RGBA")
    # Crop first square frame if animated vertical strip (e.g. magical_eye, wither_eye)
    if im.height > im.width:
        im = im.crop((0, 0, im.width, im.width))
    im.save(dst)
    return dst.relative_to(WIKI).as_posix()


def main() -> int:
    ASSETS.mkdir(parents=True, exist_ok=True)

    # 1. Copy Preview Boards (for Wiki Gallery & Lightbox!)
    preview_specs = [
        ("preview_bosses_custom_v4.png", "6 World & Dungeon Boss V4 (Void Worm, Warped Mosco, The Forsaken, Tremorzilla, Hullbreaker, Luxtructosaurus)"),
        ("preview_bosses_group_c.png", "4 Gravestone Dungeon Bosses (Blazing Devil, Grimgar, The Blighted Marrow, Morbex)"),
        ("preview_bosses_group_c2.png", "4 Mini-Boss Chuẩn Vanilla MC (Magnetron, Farseer, Mimic, Witch Sisters)"),
        ("preview_fair_challenger.png", "Mini-Boss Fair Challenger — Skin Nhà Vua + Vương Miện & Đại Kiếm 3D"),
        ("preview_bosses_jar_ready.png", "5 Boss/Elite Từ JAR (Redstone Golem, Mega Knight, Shogun, Royal Guard, The Immortal)"),
        ("preview_bosses_flight_death.png", "Kiểm Chứng Hoạt Ảnh Bay Cánh & Gục Ngã Tự Nhiên (62 Clips — 0 Lỗi)"),
        ("preview_12_ender_eyes.png", "16 Mắt Ender 3D (Art Gốc End Remastered × Hoạt Ảnh Cổng Stellarity 6.0.1)"),
        ("preview_step6_fishing.png", "16 Loài Cá Đặc Sản (Aquaculture + Nether Lava) & 4 Cần Câu Nâng Cấp"),
    ]
    gallery = []
    for fname, cap in preview_specs:
        src = PREV_DIR / fname
        if src.exists():
            dst = ASSETS / "previews" / fname
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            gallery.append({"src": f"assets/previews/{fname}", "caption": cap})

    # 2. Export 16 Official End Remastered Eye Icons
    eyes_data = []
    for idx, e in enumerate(EYES, 1):
        eid = e["id"]
        icon = copy_square_icon(RP / "eye" / f"{eid}.png", ASSETS / "icons" / "eyes" / f"{eid}.png")
        eyes_data.append(
            {
                "index": idx,
                "id": eid,
                "name": e["name"],
                "en": e["en"],
                "color": e["color"],
                "hint": e["hint"],
                "bossHint": e["boss_hint"],
                "chance": e["chance"],
                "special": e["special"],
                "icon": icon,
            }
        )

    # 3. Export 16 Official Fish Icons & 4 Official Rod Icons
    fish_data = []
    for f in FISH:
        fid = f["id"]
        icon = copy_square_icon(RP / "fish" / f"{fid}.png", ASSETS / "icons" / "fish" / f"{fid}.png")
        eff_label = f"{f['effect'][0].replace('minecraft:', '')} ({f['effect'][1] // 20}s)" if f["effect"] else "Hồi no cao"
        fish_data.append(
            {
                "id": fid,
                "name": f["name"],
                "en": f["en"],
                "zone": f["zone"],
                "color": f["color"],
                "nutrition": f["nutrition"],
                "saturation": f["sat"],
                "effect": eff_label,
                "icon": icon,
            }
        )

    rods_data = []
    for r in RODS:
        rid = r["id"]
        icon = copy_square_icon(RP / "rods" / f"{rid}.png", ASSETS / "icons" / "rods" / f"{rid}.png")
        rods_data.append(
            {
                "id": rid,
                "name": r["name"],
                "color": r["color"],
                "luck": r["luck"],
                "durability": r["durability"],
                "lore": r["lore"],
                "pattern": r["pattern"],
                "key": r["key"],
                "icon": icon,
            }
        )

    # 4. Build 20 Bosses Data (linked to Preview Board + Drops + Summon Recipe!)
    boss_group_preview = {
        "4a": "assets/previews/preview_bosses_jar_ready.png",
        "4b": "assets/previews/preview_bosses_custom_v4.png",
        "4c": "assets/previews/preview_bosses_group_c.png",
        "4d": "assets/previews/preview_bosses_group_c2.png",
    }
    weapon_by_boss = {w["boss_id"]: w for w in WEAPONS if w.get("boss_id")}
    eye_by_id = {e["id"]: e for e in eyes_data}

    bosses_data = []
    for idx, b in enumerate(BOSSES, 1):
        tier_key = "WORLD_BOSS" if "WORLD_BOSS" in b["tier"] else (
            "RAID_BOSS" if "RAID_BOSS" in b["tier"] else (
                "DUNGEON_BOSS" if "DUNGEON_BOSS" in b["tier"] else "MINI_BOSS"
            )
        )
        sig_w = weapon_by_boss.get(b["id"])
        eye_obj = eye_by_id.get(b["eye_drop"]) if b["eye_drop"] else None
        preview_img = (
            "assets/previews/preview_fair_challenger.png"
            if b["id"] == "fair_challenger"
            else boss_group_preview[b["group"]]
        )
        skills_list = [
            {"name": b["skill1"][0], "damage": b["skill1"][4], "radius": b["skill1"][5], "cooldown": round(b["skill1"][6] / 20, 1), "type": "Skill 1"},
            {"name": b["skill2"][0], "damage": b["skill2"][4], "radius": b["skill2"][5], "cooldown": round(b["skill2"][6] / 20, 1), "type": "Skill 2"},
        ]
        if b["ultimate"]:
            skills_list.append(
                {"name": b["ultimate"][0], "damage": b["ultimate"][4], "radius": b["ultimate"][5], "cooldown": round(b["ultimate"][6] / 20, 1), "type": "Ultimate (Phase 3)"}
            )
        bosses_data.append(
            {
                "index": idx,
                "id": b["id"],
                "mmId": b["mm_id"],
                "modelId": f"trip_{b['id']}",
                "title": b["title"],
                "tier": b["tier"],
                "tierKey": tier_key,
                "hp": b["hp"],
                "dmg": b["dmg"],
                "armor": b["armor"],
                "speed": b["speed"],
                "kbRes": b["kb_res"],
                "fireImmune": b["fire_immune"],
                "trophyName": b["trophy_name"],
                "trophyColor": b["trophy_color"],
                "eyeDrop": eye_obj["name"] if eye_obj else None,
                "eyeDropId": b["eye_drop"],
                "signatureWeapon": sig_w["name"] if sig_w else None,
                "signatureWeaponId": sig_w["id"] if sig_w else None,
                "spawnNote": b["spawn_note"],
                "summon": b["summon"],
                "skills": skills_list,
                "preview": preview_img,
                "hasPhases": b["ultimate"] is not None,
            }
        )

    # 5. Build 24 Weapons Data
    weapons_data = []
    for w in WEAPONS:
        p = PASSIVES.get(w["passive"]) if w["passive"] else None
        weapons_data.append(
            {
                "id": w["id"],
                "name": w["name"],
                "bossId": w["boss_id"],
                "color": w["color"],
                "tier": w["tier"],
                "base": w["base"].replace("minecraft:", ""),
                "model": w["model"],
                "dmg": w["dmg"],
                "spd": w["spd"],
                "passiveName": p["name"] if p else "Chỉ số Giáp / Tầm xa",
                "passiveDesc": p["desc"] if p else w["lore"],
                "passiveColor": p["color"] if p else w["color"],
                "lore": w["lore"],
                "shieldArmor": w.get("shield_armor"),
                "shieldKb": w.get("shield_kb"),
                "shieldHp": w.get("shield_hp"),
            }
        )

    # 6. Build 16 Artifacts Data
    artifacts_data = []
    for a in ARTIFACTS:
        artifacts_data.append(
            {
                "id": a["id"],
                "name": a["name"],
                "color": a["color"],
                "slot": a["slot"],
                "base": a["base"].replace("minecraft:", ""),
                "is3dHat": a["model"] is not None,
                "desc": a["desc"],
            }
        )

    # 7. Read 5-Chapter Quest Advancements directly from datapack!
    quests_data = []
    qdir = DP / "advancement" / "quests"
    for qf in sorted(qdir.glob("ch*.json")):
        qd = json.loads(qf.read_text(encoding="utf-8"))
        ch_num = int(qf.stem[2])
        disp = qd["display"]
        quests_data.append(
            {
                "id": qf.stem,
                "chapter": ch_num,
                "title": disp["title"]["text"],
                "color": disp["title"].get("color", "#f59e0b"),
                "desc": disp["description"]["text"],
                "frame": disp.get("frame", "task"),
                "xp": (qd.get("rewards") or {}).get("experience", 0),
            }
        )

    # 8. Read External 26.3 Datapacks Manifest
    manifest_path = ROOT / "external-packs" / "MANIFEST_26_3.json"
    ext_packs = []
    if manifest_path.exists():
        m = json.loads(manifest_path.read_text(encoding="utf-8"))
        for d in m.get("datapacks", []):
            if "stronghold" in d.get("slug", ""):
                continue  # quarantined in Step 1 to preserve Stellarity Stronghold
            ext_packs.append(
                {
                    "slug": d["slug"],
                    "category": d["category"],
                    "version": d.get("version_number", "26.3"),
                    "replaces": d.get("replaces", ""),
                    "source": d.get("source", ""),
                }
            )

    wiki_data = {
        "meta": {
            "name": "Trip Monogatari",
            "version": "v1.0.0 • Paper 26.3",
            "repoUrl": "https://github.com/Locgg1712/Trip-Monogatari",
            "counts": {
                "bosses": len(bosses_data),
                "eyes": len(eyes_data),
                "weapons": len(weapons_data),
                "artifacts": len(artifacts_data),
                "fish": len(fish_data),
                "rods": len(rods_data),
                "quests": len(quests_data),
                "datapacks": len(ext_packs) + 2,
                "solFoods": len(VANILLA_SOL_FOODS) + len(fish_data),
            },
        },
        "gallery": gallery,
        "bosses": bosses_data,
        "eyes": eyes_data,
        "weapons": weapons_data,
        "artifacts": artifacts_data,
        "fish": fish_data,
        "rods": rods_data,
        "vanillaSolFoods": VANILLA_SOL_FOODS,
        "quests": quests_data,
        "datapacks": ext_packs,
        "commands": [
            {"cmd": "/trigger tm_dialog", "role": "Người chơi", "desc": "Mở Sổ Tay & Bảng Điều Khiển Native 26.3 (5 Chương Nhiệm Vụ, 16 Mắt Ender, Triệu hồi Boss, Bàn Tế Rèn, SOL & Câu cá)"},
            {"cmd": "Phím L (Advancements)", "role": "Người chơi", "desc": "Mở cây 5 Chương Nhiệm Vụ Trip Monogatari & tiến độ 16 Mắt Ender 3D"},
            {"cmd": "/trip hoặc /curios", "role": "Người chơi", "desc": "Mở GUI 6 Ô Phụ Kiện & Cổ Vật (Curios) chống dupe lưu SQLite"},
            {"cmd": "/trip waystone [tên]", "role": "Người chơi", "desc": "Xem danh sách hoặc dịch chuyển tới Waystone (Shift + Chuột phải Lodestone để lưu)"},
            {"cmd": "/trip grave", "role": "Người chơi", "desc": "Nhận lại toàn bộ đồ & 75% EXP từ Mộ Giữ Đồ gần nhất (trong vòng 6 block)"},
            {"cmd": "/mm mobs spawn TRIP_BOSS_<ID>", "role": "Admin", "desc": "Triệu hồi nhanh bất kỳ Boss nào trong 20 Boss 3D"},
            {"cmd": "/loot give @s loot trip_monogatari:item/eye/all_16_bundle", "role": "Admin", "desc": "Nhận thử cả 16 Mắt Ender 3D để test mở cổng Stellarity"},
        ],
    }

    WIKI.mkdir(parents=True, exist_ok=True)
    out_js = WIKI / "data.js"
    out_js.write_text(
        "// Auto-generated by tools/build_wiki.py — Single Source of Truth for Trip Monogatari Wiki\n"
        "window.TM_WIKI_DATA = " + json.dumps(wiki_data, indent=2, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
    print(
        f"[OK] Built wiki/data.js ({out_js.stat().st_size:,} bytes) | "
        f"{len(gallery)} previews, {len(eyes_data)} eye icons, {len(fish_data)} fish icons, {len(rods_data)} rod icons!"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
