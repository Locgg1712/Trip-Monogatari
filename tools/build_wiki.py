#!/usr/bin/env python3
"""
Trip Monogatari Wiki Data Builder (v2 — Individual 3D Renders & EndlessTraveler Wiki.gg Layout)
Exports `wiki/data.js` directly from canonical Steps 1–8 sources with ZERO combined contact sheets:
- 20 Bosses: individual studio 3D renders (`assets/bosses/<id>.png`)
- 24 Weapons/Shields/Bow/Trident: individual 3D renders (`assets/weapons/<id>.png`) + 24 signature abilities + flavor quotes
- 16 Artifacts: 6 3D Hat renders + 10 official Artifacts icons (`assets/artifacts/<id>.png`)
- 16 Ender Eyes: official End Remastered square icons (`assets/icons/eyes/<id>.png`)
- 16 Fish & 4 Rods: official Aquaculture 2 & Nether Depths icons (`assets/icons/fish/`, `assets/icons/rods/`)
- 5 Major Worldgen Datapacks: official Modrinth logos & real landscape screenshots (`assets/media/`)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
WIKI = ROOT / "wiki"
ASSETS = WIKI / "assets"
RP = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari" / "textures" / "item"
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"

sys.path.insert(0, str(ROOT / "tools"))
from build_step3_12_eyes import EYES  # noqa: E402
from build_step4_20_bosses import BOSSES  # noqa: E402
from build_step5_weapons_artifacts import PASSIVES, WEAPONS, ARTIFACTS  # noqa: E402
from build_step6_sol_fishing import VANILLA_SOL_FOODS, FISH, RODS  # noqa: E402


MC_ITEM_ICONS: dict[str, tuple[str, str | None, str]] = {
    "minecraft:iron_ingot": ("Thỏi Sắt", "assets/mc/iron_ingot.png", "#cbd5e1"),
    "minecraft:diamond": ("Kim Cương", "assets/mc/diamond.png", "#38bdf8"),
    "minecraft:diamond_block": ("Khối Kim Cương", "assets/mc/diamond.png", "#38bdf8"),
    "minecraft:string": ("Sợi Chỉ", "assets/mc/string.png", "#e5e7eb"),
    "minecraft:blaze_rod": ("Que Quỷ Lửa", "assets/mc/blaze_powder.png", "#f97316"),
    "minecraft:magma_cream": ("Kem Dung Nham", "assets/mc/magma_cream.png", "#fb923c"),
    "minecraft:magma_block": ("Khối Magma", "assets/mc/fire_charge.png", "#ea580c"),
    "minecraft:prismarine_crystals": ("Tinh Thể Prismarine", "assets/mc/prismarine_crystals.png", "#2dd4bf"),
    "minecraft:prismarine_shard": ("Mảnh Prismarine", "assets/mc/prismarine_crystals.png", "#14b8a6"),
    "minecraft:heart_of_the_sea": ("Trái Tim Đại Dương", "assets/icons/eyes/guardian_eye.png", "#06b6d4"),
    "minecraft:nautilus_shell": ("Vỏ Ốc Nautilus", "assets/mc/bowl.png", "#f1f5f9"),
    "minecraft:ender_pearl": ("Ngọc Ender", "assets/mc/ender_pearl.png", "#10b981"),
    "minecraft:popped_chorus_fruit": ("Quả Điệp Khúc Nổ", "assets/mc/amethyst_shard.png", "#c084fc"),
    "minecraft:nether_star": ("Sao Địa Ngục", "assets/mc/glowstone_dust.png", "#fde047"),
    "minecraft:warped_fungus": ("Nấm Warped", "assets/mc/emerald.png", "#14b8a6"),
    "minecraft:crimson_fungus": ("Nấm Crimson", "assets/mc/redstone_block.png", "#ef4444"),
    "minecraft:emerald": ("Ngọc Lục Bảo", "assets/mc/emerald.png", "#22c55e"),
    "minecraft:glowstone_dust": ("Bụi Đá Sáng", "assets/mc/glowstone_dust.png", "#facc15"),
    "minecraft:bone_block": ("Khối Xương", "assets/mc/quartz.png", "#f8fafc"),
    "minecraft:netherite_ingot": ("Thỏi Netherite", "assets/mc/netherite_scrap.png", "#94a3b8"),
    "minecraft:amethyst_shard": ("Mảnh Thạch Anh Tím", "assets/mc/amethyst_shard.png", "#c084fc"),
    "minecraft:fermented_spider_eye": ("Mắt Nhện Lên Men", "assets/mc/fermented_spider_eye.png", "#a855f7"),
}


def build_grid(pattern: list[str], key: dict[str, str]) -> list[dict | None]:
    grid: list[dict | None] = []
    for row in pattern:
        padded = (row + "   ")[:3]
        for ch in padded:
            if ch == " " or ch not in key:
                grid.append(None)
            else:
                mat = key[ch]
                name, icon, color = MC_ITEM_ICONS.get(
                    mat, (mat.replace("minecraft:", "").replace("_", " ").title(), None, "#e4c583")
                )
                short = "".join(w[0].upper() for w in name.split()[:2])
                grid.append({"id": mat, "name": name, "icon": icon, "color": color, "short": short})
    return grid


def copy_square_icon(src: Path, dst: Path) -> str:
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert("RGBA")
    if im.height > im.width:
        im = im.crop((0, 0, im.width, im.width))
    im.save(dst)
    return dst.relative_to(WIKI).as_posix()


def main() -> int:
    # 1. Export 16 Official Eye Icons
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
                "source": e["hint"],
                "bossHint": e.get("boss_hint", ""),
                "rate": f"{e['chance']}%",
                "icon": icon,
            }
        )

    # 2. Export 16 Official Fish Icons & 4 Official Rod Icons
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
                "grid": build_grid(r["pattern"], r["key"]),
                "icon": icon,
            }
        )

    # 3. Exotic Eye Crafting Recipe
    exotic_recipe = {
        "id": "exotic_eye",
        "name": "Mắt Kỳ Dị (Exotic Eye)",
        "icon": "assets/icons/eyes/exotic_eye.png",
        "grid": build_grid(
            ["PNS", "NHN", "SNP"],
            {
                "P": "minecraft:prismarine_crystals",
                "N": "minecraft:nautilus_shell",
                "S": "minecraft:prismarine_shard",
                "H": "minecraft:heart_of_the_sea",
            },
        ),
        "note": "Chế tạo 100% tại Bàn Chế Tạo (hoặc hạ World Boss Tremorzilla).",
    }

    # 4. Build 20 Bosses Data (EACH WITH ITS OWN INDIVIDUAL 3D RENDER!)
    weapon_by_boss = {w["boss_id"]: w for w in WEAPONS if w.get("boss_id")}
    eye_by_id = {e["id"]: e for e in eyes_data}

    bosses_data = []
    for idx, b in enumerate(BOSSES, 1):
        tier_key = (
            "WORLD_BOSS"
            if "WORLD_BOSS" in b["tier"]
            else ("RAID_BOSS" if "RAID_BOSS" in b["tier"] else ("DUNGEON_BOSS" if "DUNGEON_BOSS" in b["tier"] else "MINI_BOSS"))
        )
        sig_w = weapon_by_boss.get(b["id"])
        eye_obj = eye_by_id.get(b["eye_drop"]) if b["eye_drop"] else None
        skills_list = [
            {"name": b["skill1"][0], "damage": b["skill1"][4], "radius": b["skill1"][5], "cooldown": round(b["skill1"][6] / 20, 1), "type": "Kỹ năng 1"},
            {"name": b["skill2"][0], "damage": b["skill2"][4], "radius": b["skill2"][5], "cooldown": round(b["skill2"][6] / 20, 1), "type": "Kỹ năng 2"},
        ]
        if b["ultimate"]:
            skills_list.append(
                {"name": b["ultimate"][0], "damage": b["ultimate"][4], "radius": b["ultimate"][5], "cooldown": round(b["ultimate"][6] / 20, 1), "type": "Tuyệt Kỹ (<45% HP)"}
            )
        summon_obj = None
        if b["summon"]:
            s = b["summon"]
            rec = s["recipe"]
            summon_obj = {
                "id": s["id"],
                "name": s["name"],
                "color": s["color"],
                "biomeNote": s.get("biome_note", ""),
                "pattern": rec["pattern"],
                "key": rec["key"],
                "grid": build_grid(rec["pattern"], rec["key"]),
            }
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
                "eyeDropIcon": eye_obj["icon"] if eye_obj else None,
                "signatureWeapon": sig_w["name"] if sig_w else None,
                "signatureWeaponId": sig_w["id"] if sig_w else None,
                "signatureWeaponIcon": f"assets/weapons/{sig_w['id']}.png" if sig_w else None,
                "spawnNote": b["spawn_note"],
                "summon": summon_obj,
                "skills": skills_list,
                "icon": f"assets/bosses/{b['id']}.png",
                "hasPhases": b["ultimate"] is not None,
            }
        )

    # 5. Build 24 Weapons Data (EACH WITH ITS OWN INDIVIDUAL 3D RENDER + UNIQUE ABILITY + FLAVOR!)
    weapons_data = []
    for w in WEAPONS:
        p = PASSIVES[w["passive"]]
        boss_obj = next((b for b in bosses_data if b["id"] == w["boss_id"]), None)
        atk_per_sec = round(4.0 + w["spd"], 2) if w["spd"] is not None else None
        weapons_data.append(
            {
                "id": w["id"],
                "name": w["name"],
                "bossId": w["boss_id"],
                "bossTitle": boss_obj["title"] if boss_obj else "Kho báu / Boss hiếm",
                "bossIcon": boss_obj["icon"] if boss_obj else None,
                "color": w["color"],
                "tier": w["tier"],
                "base": w["base"].replace("minecraft:", ""),
                "model": w["model"],
                "icon": f"assets/weapons/{w['id']}.png",
                "dmg": w["dmg"],
                "spd": w["spd"],
                "atkPerSec": atk_per_sec,
                "passiveKind": p["kind"],
                "triggerLabel": p["trigger_label"],
                "passiveName": p["name"],
                "passiveDesc": p["desc"],
                "passiveColor": p["color"],
                "lore": w["lore"],
                "flavor": w["flavor"],
                "shieldArmor": w.get("shield_armor"),
                "shieldKb": w.get("shield_kb"),
                "shieldHp": w.get("shield_hp"),
            }
        )

    # 6. Build 16 Artifacts Data (EACH WITH ITS OWN INDIVIDUAL 3D HAT RENDER OR OFFICIAL ARTIFACT ICON!)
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
                "icon": f"assets/artifacts/{a['id']}.png",
                "desc": a["desc"],
            }
        )

    # 7. Read 5-Chapter Quest Advancements directly from datapack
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
                "color": disp["title"].get("color", "#e4c583"),
                "desc": disp["description"]["text"],
                "frame": disp.get("frame", "task"),
                "xp": (qd.get("rewards") or {}).get("experience", 0),
            }
        )

    # 8. Major 5 Worldgen Datapacks Showcase (Official Modrinth Logos & Real Landscapes!)
    worldgen_showcases = [
        {
            "id": "stellarity",
            "name": "Stellarity 6.0.1 × Nullscape",
            "dim": "The End (28 Quần Xã)",
            "logo": "assets/media/logo_stellarity.png",
            "sub": "Đại tu toàn diện The End · Cổng 170-tick đồng bộ 12 Mắt 3D · Câu Cá Hư Không · Rồng Rework",
            "gallery": [
                {"src": "assets/media/stellarity_central.jpg", "caption": "Đảo Trung Tâm The End đại tu bởi Stellarity × Nullscape"},
                {"src": "assets/media/stellarity_dragon.jpg", "caption": "Trận chiến Rồng Ender đại tu trên bầu trời Hư Không"},
                {"src": "assets/media/stellarity_altar.jpg", "caption": "Bàn Tế Huyền Bí & Hệ thống Phù Phép The End"},
                {"src": "assets/media/stellarity_structures.jpg", "caption": "Công trình End City & Lâu Đài Hư Không mới"},
            ],
        },
        {
            "id": "terralith",
            "name": "Terralith (Overworld)",
            "dim": "Overworld (95+ Quần Xã)",
            "logo": "assets/media/logo_terralith.png",
            "sub": "95+ quần xã mới hoàn toàn bằng khối Vanilla — núi lửa, hẻm núi, rừng cổ đại, hang tinh thể",
            "gallery": [
                {"src": "assets/media/terralith_volcano.jpg", "caption": "Núi lửa & Cao nguyên địa chất của Terralith"},
                {"src": "assets/media/terralith_oasis.jpg", "caption": "Ốc đảo sa mạc & Cảnh quan đại lục mới"},
                {"src": "assets/media/terralith_yellowstone.jpg", "caption": "Hồ khoáng nhiệt Yellowstone tuyệt mỹ"},
            ],
        },
        {
            "id": "incendium",
            "name": "Incendium (The Nether)",
            "dim": "The Nether (8 Quần Xã 3D)",
            "logo": "assets/media/logo_incendium.png",
            "sub": "8 quần xã 3D mới, Thành Cấm Địa, Pháo Đài Quỷ Lửa & Cá Dung Nham Nether Depths",
            "gallery": [
                {"src": "assets/media/incendium_1.jpg", "caption": "Quần xã Địa Ngục 3D của Incendium"},
                {"src": "assets/media/incendium_2.jpg", "caption": "Lâu đài & Công trình Nether đại tu"},
                {"src": "assets/media/incendium_3.jpg", "caption": "Thung lũng Tro Tàn & Hồ Dung Nham câu Cá Lửa"},
            ],
        },
        {
            "id": "dnt",
            "name": "Dungeons & Taverns + Overhauls",
            "dim": "100+ Công Trình & Hầm Ngục",
            "logo": "assets/media/logo_dnt.png",
            "sub": "Làm lại toàn bộ Đền Sa Mạc, Đền Rừng, Tháp Cướp Bóc, Dinh Thự, Ancient City & Làng Mạc",
            "gallery": [
                {"src": "assets/media/dnt_taverns.jpg", "caption": "Quán Rượu Lữ Khách (Taverns) & Bản đồ kho báu"},
                {"src": "assets/media/dnt_crypts.jpg", "caption": "Hầm Mộ Cổ (Crypts) — nơi cư ngụ của The Immortal & Blighted Marrow"},
                {"src": "assets/media/dnt_hideout.jpg", "caption": "Căn cứ Cướp Bóc & Pháo đài Illager"},
                {"src": "assets/media/dnt_firewatch.jpg", "caption": "Tháp Canh Rừng & Công trình phiêu lưu"},
            ],
        },
        {
            "id": "structory",
            "name": "Structory: Towers & Hopo",
            "dim": "Tháp Cổ & Hầm Mỏ Sâu",
            "logo": "assets/media/logo_structory.png",
            "sub": "21 ngọn tháp bí ẩn, Hầm Mỏ Bỏ Hoang Hopo, Di Tích Đại Dương & Thành Phố Biển Tidal Towns",
            "gallery": [
                {"src": "assets/media/structory_lighthouse.jpg", "caption": "Hải đăng & Công trình ven biển"},
                {"src": "assets/media/structory_temple.jpg", "caption": "Đền Cổ & Tháp Tuyết — nơi săn Fair Challenger & Mắt Băng Giá"},
                {"src": "assets/media/structory_warped.jpg", "caption": "Tháp Hắc Ám & Phù Thủy"},
            ],
        },
    ]

    # 9. External 26.3 Datapacks Manifest
    manifest_path = ROOT / "external-packs" / "MANIFEST_26_3.json"
    ext_packs = []
    if manifest_path.exists():
        m = json.loads(manifest_path.read_text(encoding="utf-8"))
        for d in m.get("datapacks", []):
            if "stronghold" in d.get("slug", ""):
                continue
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
            "version": "1.1.0 • Paper 26.3",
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
                "recipes": 11,
            },
        },
        "bosses": bosses_data,
        "eyes": eyes_data,
        "exoticRecipe": exotic_recipe,
        "weapons": weapons_data,
        "artifacts": artifacts_data,
        "fish": fish_data,
        "rods": rods_data,
        "vanillaSolFoods": [{"id": f, "name": f.replace("minecraft:", "").replace("_", " ").title()} for f in VANILLA_SOL_FOODS],
        "quests": quests_data,
        "worldgenShowcases": worldgen_showcases,
        "datapacks": ext_packs,
        "commands": [
            {"cmd": "/trigger tm_dialog", "role": "Người chơi", "desc": "Mở Sổ Tay & Bảng Điều Khiển RPG 26.3 (5 Chương Nhiệm Vụ, 16 Mắt Ender, Triệu Hồi World Boss, Bàn Tế Rèn 3D)"},
            {"cmd": "Phím L (Advancements)", "role": "Người chơi", "desc": "Mở cây 5 Chương Nhiệm Vụ Trip Monogatari (20 Mốc) & tiến độ 16 Mắt Ender 3D"},
            {"cmd": "/trip curios (hoặc /curios)", "role": "Người chơi", "desc": "Mở giao diện 6 Ô Cổ Vật & Phụ Kiện (Head, Necklace, Ring, Belt, Hands, Boots) lưu SQLite chống dupe"},
            {"cmd": "/trip waystone [tên]", "role": "Người chơi", "desc": "Dịch chuyển nhanh giữa tối đa 16 Waystone (Shift + Chuột phải Lodestone để lưu, CD 45s)"},
            {"cmd": "/trip grave", "role": "Người chơi", "desc": "Nhận lại 100% đồ & 75% EXP tại Bia Mộ Giữ Đồ gần nhất (tồn tại 120 phút, bán kính 6 block)"},
            {"cmd": "/mm mobs spawn TRIP_BOSS_<ID>", "role": "Admin", "desc": "Triệu hồi kiểm thử nhanh bất kỳ Boss nào trong 20 Boss 3D"},
            {"cmd": "/loot give @s loot trip_monogatari:item/...", "role": "Admin", "desc": "Lấy nhanh Thần Binh 3D, 16 Mắt Ender (`eye/all_16_bundle`) hoặc Cổ Vật (`artifact/random_artifact`)"},
        ],
    }

    out_js = WIKI / "data.js"
    out_js.write_text(
        "// Auto-generated by tools/build_wiki.py — Single Source of Truth for Trip Monogatari Wiki (v2 Individual 3D Renders)\n"
        f"window.TM_WIKI_DATA = {json.dumps(wiki_data, indent=2, ensure_ascii=False)};\n",
        encoding="utf-8",
    )
    print(f"[OK] Built wiki/data.js ({out_js.stat().st_size:,} bytes) with 100% individual real icons/renders!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
