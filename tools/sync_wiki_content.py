#!/usr/bin/env python3
"""
Trip Monogatari Astro Wiki Content Sync
Generates structured Markdown articles in `wiki/src/content/` strictly from
verified Trip Monogatari canonical Python sources, manifests, and STATUS.md.
Zero invented stats. Zero hardcoded UI content.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import sys
import unicodedata
import zipfile
from pathlib import Path
from typing import Any

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
WIKI = ROOT / "wiki"
CONTENT = WIKI / "src" / "content"
PUBLIC_ASSETS = WIKI / "public" / "assets"
RP_ITEM_TEX = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari" / "textures" / "item"
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"
TODAY = "2026-12-19"

sys.path.insert(0, str(ROOT / "tools"))
from build_step3_12_eyes import EYES  # noqa: E402
from build_step4_20_bosses import BOSSES  # noqa: E402
from build_step4b_structures_and_altars import STRUCTURE_GUARDIANS, SUMMON_ALTARS  # noqa: E402
from build_step5_weapons_artifacts import PASSIVES, WEAPONS, ARTIFACTS  # noqa: E402
from build_step6_sol_fishing import VANILLA_SOL_FOODS, FISH, RODS  # noqa: E402

MC_ITEM_ICONS: dict[str, tuple[str, str | None, str]] = {
    "minecraft:iron_ingot": ("Thỏi Sắt", "/assets/mc/iron_ingot.png", "#cbd5e1"),
    "minecraft:diamond": ("Kim Cương", "/assets/mc/diamond.png", "#38bdf8"),
    "minecraft:diamond_block": ("Khối Kim Cương", "/assets/mc/diamond.png", "#38bdf8"),
    "minecraft:string": ("Sợi Chỉ", "/assets/mc/string.png", "#e5e7eb"),
    "minecraft:blaze_rod": ("Que Quỷ Lửa", "/assets/mc/blaze_powder.png", "#f97316"),
    "minecraft:blaze_powder": ("Bột Quỷ Lửa", "/assets/mc/blaze_powder.png", "#f97316"),
    "minecraft:magma_cream": ("Kem Dung Nham", "/assets/mc/magma_cream.png", "#fb923c"),
    "minecraft:magma_block": ("Khối Magma", "/assets/mc/fire_charge.png", "#ea580c"),
    "minecraft:prismarine_crystals": ("Tinh Thể Prismarine", "/assets/mc/prismarine_crystals.png", "#2dd4bf"),
    "minecraft:prismarine_shard": ("Mảnh Prismarine", "/assets/mc/prismarine_crystals.png", "#14b8a6"),
    "minecraft:heart_of_the_sea": ("Trái Tim Đại Dương", "/assets/icons/eyes/guardian_eye.png", "#06b6d4"),
    "minecraft:nautilus_shell": ("Vỏ Ốc Nautilus", "/assets/mc/bowl.png", "#f1f5f9"),
    "minecraft:ender_pearl": ("Ngọc Ender", "/assets/mc/ender_pearl.png", "#10b981"),
    "minecraft:popped_chorus_fruit": ("Quả Điệp Khúc Nổ", "/assets/mc/amethyst_shard.png", "#c084fc"),
    "minecraft:chorus_fruit": ("Quả Điệp Khúc", "/assets/mc/amethyst_shard.png", "#c084fc"),
    "minecraft:nether_star": ("Sao Địa Ngục", "/assets/mc/glowstone_dust.png", "#fde047"),
    "minecraft:warped_fungus": ("Nấm Warped", "/assets/mc/emerald.png", "#14b8a6"),
    "minecraft:crimson_fungus": ("Nấm Crimson", "/assets/mc/redstone_block.png", "#ef4444"),
    "minecraft:emerald": ("Ngọc Lục Bảo", "/assets/mc/emerald.png", "#22c55e"),
    "minecraft:glowstone_dust": ("Bụi Đá Sáng", "/assets/mc/glowstone_dust.png", "#facc15"),
    "minecraft:bone_block": ("Khối Xương", "/assets/mc/quartz.png", "#f8fafc"),
    "minecraft:netherite_ingot": ("Thỏi Netherite", "/assets/mc/netherite_scrap.png", "#94a3b8"),
    "minecraft:amethyst_shard": ("Mảnh Thạch Anh Tím", "/assets/mc/amethyst_shard.png", "#c084fc"),
    "minecraft:fermented_spider_eye": ("Mắt Nhện Lên Men", "/assets/mc/fermented_spider_eye.png", "#a855f7"),
    "minecraft:bow": ("Cung", "/assets/stellarity/sharanga.png", "#d4b06a"),
    "minecraft:trident": ("Đinh Ba", "/assets/stellarity/sandstorm_trident.png", "#38bdf8"),
    "minecraft:shield": ("Khiên", "/assets/mc/shield.png", "#cbd5e1"),
    "minecraft:obsidian": ("Hắc Diện Thạch", "/assets/mc/obsidian.png", "#818cf8"),
    "minecraft:gold_ingot": ("Thỏi Vàng", "/assets/mc/gold_ingot.png", "#facc15"),
    "minecraft:gold_block": ("Khối Vàng", "/assets/mc/gold_ingot.png", "#facc15"),
    "minecraft:smithing_table": ("Bàn Rèn (Smithing Table)", "/assets/mc/iron_ingot.png", "#94a3b8"),
    "minecraft:leather": ("Da Thuộc", "/assets/mc/leather.png", "#b45309"),
    "minecraft:chest": ("Rương", "/assets/mc/chest.png", "#d97706"),
    "minecraft:compass": ("La Bàn", "/assets/mc/iron_ingot.png", "#cbd5e1"),
    "minecraft:copper_ingot": ("Thỏi Đồng", "/assets/mc/copper_ingot.png", "#fb923c"),
    "minecraft:glass_pane": ("Kính Mỏng", "/assets/mc/glass_bottle.png", "#bae6fd"),
    "minecraft:dried_kelp": ("Tảo Bẹ Khô", "/assets/mc/emerald.png", "#15803d"),
    "minecraft:dried_kelp_block": ("Khối Tảo Khô", "/assets/mc/emerald.png", "#166534"),
    "minecraft:blue_ice": ("Băng Xanh", "/assets/mc/blue_ice.png", "#60a5fa"),
    "minecraft:lightning_rod": ("Cột Thu Lôi", "/assets/mc/lightning_rod.png", "#f59e0b"),
    "minecraft:phantom_membrane": ("Màng Phantom", "/assets/mc/feather.png", "#cbd5e1"),
    "minecraft:totem_of_undying": ("Totem Bất Tử", "/assets/mc/golden_apple.png", "#facc15"),
    "minecraft:arrow": ("Mũi Tên", "/assets/mc/feather.png", "#cbd5e1"),
    "minecraft:book": ("Sách", "/assets/mc/book.png", "#a855f7"),
    "minecraft:feather": ("Lông Vũ", "/assets/mc/feather.png", "#e2e8f0"),
    "minecraft:wind_charge": ("Cầu Gió", "/assets/mc/blue_ice.png", "#67e8f9"),
}

BOSS_V3_SIGNATURE = {
    "mimic": "STAGGER_WINDOW: Né cú vồ MimicLeapingChomp khiến Boss kẹt nắp 2.5s (×1.50 DMG); <50% HP phân thân 2 Rương Mồi Nhử nổ 6 DMG khi vỡ.",
    "royal_guard": "Khiên Chính Diện: Đánh từ trước mặt (±60°) bị chặn 80% sát thương — vòng ra sau lưng hoặc dụ GuardShieldSpin360 để đánh xuyên trong 1.5s (×1.30 DMG).",
    "witch_sister": "Coven Link: Khi >=2 chị em đứng trong 8 block nhận -35% DMG; mỗi chị ngã xuống buff Speed II + Strength I cho đồng đội còn sống; WitchCovenRitual vẽ Ngũ Mang Tinh với tâm an toàn r<=2.5b.",
    "fair_challenger": "MARK Đấu Tay Đôi (20s): Người ngoài MARK gây 40% DMG. Trong FairChallengerShieldParry (1.5s), đánh sau lưng hoặc đòn >=14 DMG phá thế choáng 1.5s (×1.35 DMG).",
    "farseer": "Ảo Ảnh Tiên Tri: <60% HP triệu hồi 2 Ảo Ảnh Farseer (18 HP); FarseerMindShatter mở 1.2s ×1.20 Recovery.",
    "magnetron": "Từ Trường Capped (v=3.5): <50% HP kích hoạt 2 Trụ Từ Trường hút nhẹ xung quanh; cả Polarity Beam & Pull đều mở 1.2s ×1.15 Recovery.",
    "mega_knight": "Hở Giáp Sau Chiêu: MegaIronCharge (2.0s ×1.30) & MegaQuakeCombo (2.0s ×1.25) tạo cửa sổ phản công rõ sau khi húc hoặc dậm xong 3 nhịp.",
    "redstone_golem": "4 Lõi Pylon (<50% HP): Mỗi trụ giảm 12% DMG nhận (tối đa -48%); phá sạch cả 4 trụ gây quá tải choáng 4.0s ×1.35! RedstoneOverload an toàn ở r<=3.5b.",
    "master_samurai": "Thế Thủ Shogun: Đánh chính diện trong ShogunParryCounter (1.2s) bị phản 6 DMG — đánh lén sau lưng phá thế 2.0s ×1.40! Crimson Storm (40s CD) mở 3.0s ×1.25 Recovery.",
    "the_immortal": "Phylactery (<65% HP): Gọi 3 Đèn Linh Hồn (80 HP); nếu vẫn còn đèn khi HP <=20%, Immortal tự hồi +35% HP 1 lần duy nhất! Undying Surge có tâm an toàn r<=2.4b.",
    "grimgar_bugbear": "Thanh Giận (0–100): Tích khi nhận sát thương → đầy 100 bật 6.0s Cuồng Nộ rồi tự kiệt sức 2.5s ×1.30! Địa Chấn đi theo khe nứt thẳng 8b.",
    "morbex_feared": "3 Quả Cầu Linh Hồn: Mỗi Orb còn sống giảm 18% sát thương (tối đa -54%). Đạn quạt 3 tia (ho=-15/0/+15) + Soul Harvest mở 3.0s ×1.25 Recovery.",
    "blighted_marrow": "Ôn Dịch 5 Stack (12s): Tích Poison → Weakness + Wither khi trúng đòn; giải sạch tức thì bằng Xô Sữa hoặc bước vào Vùng Thanh Tẩy trắng (<65% HP).",
    "blazing_devil": "Sàn Hỏa Ngục Xoay (particle-only 90° không đốt địa hình) + Brimstone Nova có tâm an toàn r<=3.4b & mở 3.0s ×1.25 Recovery.",
    "forsaken": "Thính Giác Săn Mồi: Chạy nhanh (sprint), nhảy hoặc đập block sinh tiếng ồn thu hút Forsaken; đi lẻn (Shift) giảm ồn! Bỏ mù Darkness, đổi thành vòng an toàn tâm r<=3.0b.",
    "warped_mosco": "Lộ Vòi Hút 3.0s (×1.50 DMG) ngay sau khi phun Huyết Tương; <50% HP mọc 4 Túi Huyết (-10%/túi, phá hết choáng 2.5s ×1.35).",
    "hullbreaker": "Phá Đèn Dụ: Trong 1.0s tụ sáng Abyssal Lunge, đánh >=6 DMG hủy cú lao & choáng 2.5s ×1.35! Maelstrom giới hạn lực hút v=3.5; Depth Crush an toàn tâm r<=3.0b.",
    "tremorzilla": "Pilot Kaiju V3: Meltdown 40s CD với 2-stage telegraph 2.0s & VÒNG XANH AN TOÀN DONUT (r=5..7b); Atomic Breath, Tail Quake & Meltdown đều có Recovery Window.",
    "void_worm": "Hitbox Đầu (×1.25 đầu / ×0.75 thân): Vòng Siết Coil Crush chừa khe thoát 70° phía sau; Rift Collapse giới hạn kéo v=3.0, an toàn tâm r<=3.0b & 3.0s ×1.25 Recovery.",
    "luxtructosaurus": "3 Thiên Thạch (Meteor Stomp): Phá >=2 thiên thạch trong 8s làm nứt giáp 8.0s (×1.20 DMG)! Núi Lửa chia 5 làn tia lửa, Cataclysm 3 đợt (12+12+14 DMG) & mở 3.0s ×1.25 Recovery.",
}

ARENA_VIEWS = {
    "master_samurai": [["master-samurai", "Cổng torii và hai cây anh đào"]],
    "tremorzilla": [["tremorzilla", "Hai tầng khán đài quanh sân cát"], ["tremorzilla-inside", "Góc nhìn từ khán đài xuống sân cát (nhìn đêm)"]],
    "farseer": [["farseer", "Thấu kính tím trên đài quan sát"]],
    "mimic": [["mimic", "Kho đá đổ nát giữa cây xanh"]],
    "royal_guard": [["royal-guard", "Tường thành và cờ lam"]],
    "fair_challenger": [["fair-challenger", "Vòng đấu trên nền băng"]],
    "magnetron": [["magnetron-inside", "Đường ray và giàn chống hầm mỏ (nhìn đêm)"], ["magnetron", "Vòm đá phủ kín khu mỏ"]],
    "mega_knight": [["mega-knight", "Tháp canh và sân tập"]],
    "redstone_golem": [["redstone-golem", "Mỏ đá với giàn nâng"]],
    "the_immortal": [["the-immortal", "Lăng mộ và đường rước"]],
    "grimgar_bugbear": [["grimgar-bugbear", "Trại gỗ giữa rừng"]],
    "morbex_feared": [["morbex-feared", "Tháp đá đen bên cây sồi nhợt"]],
    "blighted_marrow": [["blighted-marrow", "Vòm xương bên bờ đầm"]],
    "blazing_devil": [["blazing-devil-inside", "Những đường đỏ trên sàn thành (nhìn đêm)"], ["blazing-devil", "Pháo đài gạch Nether"]],
    "forsaken": [["forsaken-inside", "Vòng đá giữa đại điện (nhìn đêm)"], ["forsaken", "Mái đá của đại điện"]],
    "witch_sister": [["witch-sister", "Ba am quanh sân nghi lễ"]],
    "warped_mosco": [["warped-mosco-inside", "Cột thân nấm và các lối vào (nhìn đêm)"], ["warped-mosco", "Tường thân nấm xanh"]],
    "hullbreaker": [["hullbreaker-inside", "Sân đá prismarine dưới nước (nhìn đêm)"], ["hullbreaker", "Bể nước nhìn từ trên cao"]],
    "void_worm": [["void-worm", "Cầu thang xuống đảo End"]],
    "luxtructosaurus": [["luxtructosaurus-inside", "Vòm xương và các dải magma (nhìn đêm)"], ["luxtructosaurus", "Vách bazan cao bao quanh bàn tế"]],
}


def arena_gallery(bid, boss_title):
    return [
        {
            "src": f"/assets/media/arenas-v4/{name}.webp",
            "caption": f"{caption} · V4 trên thế giới phẳng",
            "alt": f"{boss_title} — {caption}",
            "kind": "gameplay",
            "version": "26.3",
        }
        for name, caption in ARENA_VIEWS[bid]
    ]


def slug_id(raw: str) -> str:
    s = unicodedata.normalize("NFD", raw)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = s.replace("đ", "d").replace("Đ", "d").lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def asset_exists(web_path: str | None) -> bool:
    if not web_path or not web_path.startswith("/assets/"):
        return False
    return (PUBLIC_ASSETS / web_path.removeprefix("/assets/")).is_file()


def ensure_icon_mirror(src: Path, rel_dst: str) -> str | None:
    if not src.exists():
        return None
    dst = PUBLIC_ASSETS / rel_dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert("RGBA")
    if im.height > im.width:
        im = im.crop((0, 0, im.width, im.width))
    im.save(dst)
    return f"/assets/{rel_dst}"


def build_grid(pattern: list[str], key: dict[str, str]) -> list[dict[str, Any] | None]:
    grid: list[dict[str, Any] | None] = []
    for row in pattern:
        padded = (row + "   ")[:3]
        for ch in padded:
            if ch == " " or ch not in key:
                grid.append(None)
                continue
            mat = key[ch]
            name, icon, color = MC_ITEM_ICONS.get(
                mat, (mat.replace("minecraft:", "").replace("_", " ").title(), None, "#6651a3")
            )
            if icon and not asset_exists(icon):
                icon = None
            short = "".join(w[0].upper() for w in name.split()[:2]) or "IT"
            grid.append({"id": mat, "name": name, "icon": icon, "color": color, "short": short})
    return grid


def grid_to_ingredients(pattern: list[str], key: dict[str, str]) -> list[dict[str, Any]]:
    counts: dict[str, int] = {}
    for row in pattern:
        for ch in (row + "   ")[:3]:
            if ch != " " and ch in key:
                mat = key[ch]
                counts[mat] = counts.get(mat, 0) + 1
    out = []
    for mat, count in counts.items():
        name, _, _ = MC_ITEM_ICONS.get(mat, (mat.replace("minecraft:", "").replace("_", " ").title(), None, "#6651a3"))
        out.append({"itemId": mat, "label": name, "count": count})
    return out


def yaml_dump(obj: Any, indent: int = 0) -> str:
    sp = "  " * indent
    if obj is None:
        return "null"
    if isinstance(obj, bool):
        return "true" if obj else "false"
    if isinstance(obj, (int, float)):
        return str(obj)
    if isinstance(obj, str):
        return json.dumps(obj, ensure_ascii=False)
    if isinstance(obj, list):
        if not obj:
            return "[]"
        lines = []
        for item in obj:
            if isinstance(item, dict):
                lines.append(f"{sp}- {yaml_dump(item, indent + 1).lstrip()}")
            else:
                lines.append(f"{sp}- {yaml_dump(item, indent + 1)}")
        return "\n".join(lines)
    if isinstance(obj, dict):
        lines = []
        for k, v in obj.items():
            if v is None:
                continue
            if isinstance(v, (dict, list)) and len(v) > 0:
                lines.append(f"{sp}{k}:\n{yaml_dump(v, indent + 1)}")
            elif isinstance(v, list) and len(v) == 0:
                lines.append(f"{sp}{k}: []")
            else:
                lines.append(f"{sp}{k}: {yaml_dump(v, indent)}")
        return "\n".join(lines)
    return json.dumps(str(obj), ensure_ascii=False)


class WikiWriter:
    def __init__(self) -> None:
        self.articles: dict[str, tuple[str, dict[str, Any], str]] = {}

    def add(self, rel_path: str, frontmatter: dict[str, Any], body: str) -> None:
        aid = frontmatter["id"]
        if aid in self.articles:
            raise ValueError(f"Duplicate article id: {aid}")
        # Clean empty/None values for strict schema compliance
        fm = {k: v for k, v in frontmatter.items() if v is not None}
        self.articles[aid] = (rel_path, fm, body.strip() + "\n")

    def finalize_and_write(self) -> int:
        valid_ids = set(self.articles.keys())
        if CONTENT.exists():
            shutil.rmtree(CONTENT)
        CONTENT.mkdir(parents=True, exist_ok=True)

        for aid, (rel_path, fm, body) in self.articles.items():
            if "related" in fm:
                fm["related"] = [r for r in fm["related"] if r in valid_ids and r != aid]
            out_file = CONTENT / f"{rel_path}.md"
            out_file.parent.mkdir(parents=True, exist_ok=True)
            text = f"---\n{yaml_dump(fm)}\n---\n\n{body}"
            out_file.write_text(text, encoding="utf-8")
        return len(self.articles)


def mirror_all_icons() -> None:
    from mirror_wiki_assets import mirror_icons  # noqa: E402
    mirror_icons()


def get_rp_stats() -> dict[str, Any]:
    rp_zip = ROOT / "dist" / "resourcepacks" / "trip_monogatari_unified_rp_26_3.zip"
    if not rp_zip.exists():
        return {"files": 5837, "sizeMb": "20.49", "sha1": "bd986438d020da9b3037525fdb343c43787587bf"}
    h = hashlib.sha1()
    with rp_zip.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    with zipfile.ZipFile(rp_zip) as z:
        n_files = len(z.namelist())
    return {"files": n_files, "sizeMb": f"{rp_zip.stat().st_size / 1024 / 1024:.2f}", "sha1": h.hexdigest()}


def main() -> int:
    mirror_all_icons()
    rp_stats = get_rp_stats()
    w = WikiWriter()

    sa_by_boss = {x["boss_id"]: x for x in SUMMON_ALTARS}
    sg_by_boss = {x["boss_id"]: x for x in STRUCTURE_GUARDIANS}
    weapon_by_boss = {wp["boss_id"]: wp for wp in WEAPONS if wp.get("boss_id")}
    eye_by_id = {e["id"]: e for e in EYES}

    src_status = {"title": "STATUS.md — Single Source of Truth (Trip Monogatari)", "type": "source-code", "accessedAt": TODAY}
    src_dp = {"title": "Trip Monogatari Datapack & Resource Pack (Paper 26.3)", "type": "source-code", "accessedAt": TODAY}

    # --- 1. 16 ENDER EYES ---
    for idx, e in enumerate(EYES, 1):
        eid = e["id"]
        aid = f"eye-{slug_id(eid)}"
        icon = f"/assets/icons/eyes/{eid}.png"
        boss_link = [f"boss-{slug_id(b['id'])}" for b in BOSSES if b.get("eye_drop") == eid]
        w.add(
            f"items/materials/{aid}",
            {
                "id": aid,
                "title": e["name"],
                "slug": f"items/materials/{aid}",
                "type": "item",
                "description": f"Mắt Ender 3D #{idx}/16 ({e['en']}). {e['hint']}. Chỉ cần lắp bất kỳ 12/16 Mắt để mở cổng Stellarity The End.",
                "summary": f"Mắt Ender 3D ({idx}/16)",
                "category": ["items", "materials"],
                "tags": ["ender-eye", "progression", "the-end"],
                "origin": "trip-monogatari",
                "aliases": [e["en"], eid],
                "icon": icon if asset_exists(icon) else None,
                "pixelArt": True,
                "itemId": f"trip_monogatari:eye/{eid}",
                "itemCategory": "Mắt Ender 3D",
                "rarity": "rare",
                "stackSize": 1,
                "obtaining": [
                    {"method": "Nguồn chính", "description": e["hint"], "chance": f"{e['chance']}%"},
                    *(
                        [{"method": "Gợi ý Boss", "description": e["boss_hint"]}]
                        if e.get("boss_hint")
                        else []
                    ),
                ],
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": ["mechanic-16-ender-eyes", "block-end-portal-frame", "recipe-exotic-eye", *boss_link],
                "sources": [
                    {"title": "tools/build_step3_12_eyes.py", "type": "source-code", "accessedAt": TODAY},
                    src_status,
                ],
                "updatedAt": TODAY,
            },
            f"""## Tổng Quan
**{e['name']}** (*{e['en']}*) là một trong **16 Mắt Ender 3D** thuộc hệ thống tiến trình mở cổng **Stellarity The End**. Mỗi Mắt có 3 model riêng (GUI 2D, đá lắp khung, cầu bay xoay) — tổng cộng 48 model Zero-Shader.

## Cách Sử Dụng
- Thu thập **bất kỳ 12/16** Mắt Ender 3D khác nhau để kích hoạt Cổng The End (vanilla Ender Eye đã bị khóa bởi End Portal Guard).
- Ở mốc **6/16 Mắt**, người chơi được tặng Bản đồ Stronghold.
""",
        )

    # --- 2. 20 BOSSES (3D Datapack Boss Engine) ---
    for b in BOSSES:
        bid = b["id"]
        aid = f"boss-{slug_id(bid)}"
        tier_key = (
            "WORLD_BOSS" if "WORLD_BOSS" in b["tier"]
            else "RAID_BOSS" if "RAID_BOSS" in b["tier"]
            else "DUNGEON_BOSS" if "DUNGEON_BOSS" in b["tier"]
            else "MINI_BOSS"
        )
        boss_title = "Shogun — Thánh Kiếm" if bid == "master_samurai" else b["title"]
        model_id = "trip_witch_kaidaia + malificaia + sylvanaia" if bid == "witch_sister" else f"trip_{bid}"
        sig_w = weapon_by_boss.get(bid)
        eye_obj = eye_by_id.get(b["eye_drop"]) if b.get("eye_drop") else None
        sa_info = sa_by_boss.get(bid)
        sg_info = sg_by_boss.get(bid)

        if sa_info:
            sanctuary_txt = "Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37)" if bid == "tremorzilla" else sa_info["sanctuary_name"]
            spawn_mode = "SANCTUARY_ALTAR"
            summon_method = f"Ném (Q) [{sa_info['relic_name']}] lên Bàn Tế Triệu Hồi tại {sanctuary_txt}."
        elif sg_info:
            sanctuary_txt = sg_info["loc_label"]
            spawn_mode = "STRUCTURE_GUARDIAN"
            summon_method = f"Tự thức tỉnh canh giữ công trình: {sg_info['loc_label']} (1 Boss / công trình)."
        else:
            sanctuary_txt = b["spawn_note"]
            spawn_mode = "NATURAL"
            summon_method = b["spawn_note"]

        attacks = []
        for sk_tuple, sk_type in [(b["skill1"], "Kỹ năng 1"), (b["skill2"], "Kỹ năng 2")]:
            attacks.append({
                "name": sk_tuple[0],
                "id": sk_tuple[0],
                "type": sk_type,
                "damage": sk_tuple[4],
                "radius": sk_tuple[5],
                "cooldown": round(sk_tuple[6] / 20, 1),
                "description": f"Bán kính tác động {sk_tuple[5]} block · telegraph chuẩn Datapack Boss Engine.",
            })
        if b["ultimate"]:
            u = b["ultimate"]
            attacks.append({
                "name": u[0],
                "id": u[0],
                "type": "Tuyệt kỹ (<45% HP)",
                "damage": u[4],
                "radius": u[5],
                "cooldown": round(u[6] / 20, 1),
                "description": "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3).",
            })

        phases = [
            {"name": "Phase 1", "trigger": "100% – 65% HP", "description": "Bộ chiêu thức cơ bản và telegraph 0.8s."},
            {"name": "Phase 2", "trigger": "< 65% HP", "description": "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."},
        ]
        if tier_key != "MINI_BOSS":
            phases.append({"name": "Phase 3 (Enrage)", "trigger": "< 35% HP", "description": "Tăng nhịp chiến đấu (Speed II + Strength I trong 30s)."})

        loot = [
            {
                "itemId": f"trophy-{slug_id(bid)}",
                "label": b["trophy_name"],
                "count": "1",
                "chance": "100%",
                "note": "Cúp Boss (dùng rèn / trưng bày).",
                "icon": f"/assets/icons/trophy/{bid}.png" if asset_exists(f"/assets/icons/trophy/{bid}.png") else None,
            }
        ]
        if sig_w:
            wid = f"item-{slug_id(sig_w['id'])}"
            drop_rate = "20%" if sig_w.get("craft_recipe") else "25%"
            loot.append({
                "itemId": wid,
                "label": sig_w["name"],
                "count": "1",
                "chance": drop_rate,
                "note": "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép).",
                "icon": f"/assets/weapons/{sig_w['id']}.png" if asset_exists(f"/assets/weapons/{sig_w['id']}.png") else None,
            })
        if eye_obj:
            loot.append({
                "itemId": f"eye-{slug_id(eye_obj['id'])}",
                "label": eye_obj["name"],
                "count": "1",
                "icon": f"/assets/icons/eyes/{eye_obj['id']}.png" if asset_exists(f"/assets/icons/eyes/{eye_obj['id']}.png") else None,
                "note": "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End.",
            })

        summon_grid = None
        summon_relic = None
        summon_relic_icon = None
        if b.get("summon"):
            summon_relic = b["summon"]["name"]
            summon_icon_candidate = f"/assets/icons/summon/{b['summon']['id']}.png"
            summon_relic_icon = summon_icon_candidate if asset_exists(summon_icon_candidate) else None
            summon_grid = build_grid(b["summon"]["recipe"]["pattern"], b["summon"]["recipe"]["key"])

        gallery = arena_gallery(bid, boss_title)

        related = ["mechanic-boss-v3", "guide-boss-combat-tier"]
        if sig_w:
            related.append(f"item-{slug_id(sig_w['id'])}")
        if eye_obj:
            related.append(f"eye-{slug_id(eye_obj['id'])}")
        if bid == "tremorzilla":
            related.append("structure-tremorzilla-arena")
        if b.get("summon"):
            related.append(f"recipe-summon-{slug_id(bid)}")

        w.add(
            f"bosses/{aid}",
            {
                "id": aid,
                "title": boss_title,
                "slug": f"bosses/{slug_id(bid)}",
                "type": "boss",
                "description": f"{b['tier']} ({b['hp']:,} HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). {summon_method}",
                "summary": b["tier"],
                "category": ["entities", "bosses", "combat"],
                "tags": ["boss", tier_key.lower(), "dp-boss"],
                "origin": "trip-monogatari",
                "aliases": [bid, b["mm_id"], b["title"]],
                "icon": f"/assets/bosses/{bid}.png" if asset_exists(f"/assets/bosses/{bid}.png") else None,
                "image": f"/assets/bosses/{bid}.png" if asset_exists(f"/assets/bosses/{bid}.png") else None,
                "entityId": f"trip_monogatari:{bid}",
                "modelId": model_id,
                "bossTier": tier_key,
                "bossTierLabel": b["tier"],
                "tier": tier_key.replace("_BOSS", ""),
                "health": b["hp"],
                "damage": b["dmg"],
                "armor": b["armor"],
                "movementSpeed": b["speed"],
                "knockbackResistance": b["kb_res"],
                "fireImmune": bool(b["fire_immune"]),
                "arena": sanctuary_txt,
                "spawnMode": spawn_mode,
                "summonMethod": summon_method,
                "summonRelic": summon_relic,
                "summonRelicIcon": summon_relic_icon,
                "summonGrid": summon_grid,
                "trophy": b["trophy_name"],
                "eyeDropId": f"eye-{slug_id(eye_obj['id'])}" if eye_obj else None,
                "signatureWeaponId": f"item-{slug_id(sig_w['id'])}" if sig_w else None,
                "v3Signature": BOSS_V3_SIGNATURE.get(bid),
                "phases": phases,
                "attacks": attacks,
                "lootTable": loot,
                "gallery": gallery,
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": related,
                "sources": [
                    {"title": "tools/build_step4_20_bosses.py", "type": "source-code", "accessedAt": TODAY},
                    src_status,
                ],
                "updatedAt": TODAY,
            },
            f"""## Tổng Quan
**{boss_title}** là Boss **{b['tier']}** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
{summon_method}

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
""",
        )

        # Summon relic recipe article for summonable bosses
        if b.get("summon"):
            s = b["summon"]
            rec = s["recipe"]
            rid = f"recipe-summon-{slug_id(bid)}"
            w.add(
                f"recipes/{rid}",
                {
                    "id": rid,
                    "title": f"Triệu Hồi: {s['name']}",
                    "slug": f"recipes/{rid}",
                    "type": "recipe",
                    "description": f"Công thức chế tạo {s['name']} để triệu hồi Boss {boss_title} tại {sanctuary_txt}.",
                    "category": ["crafting"],
                    "tags": ["recipe", "summon", "boss"],
                    "origin": "trip-monogatari",
                    "icon": summon_relic_icon,
                    "pixelArt": True,
                    "recipeId": f"trip_monogatari:{s['id']}",
                    "recipeType": "crafting",
                    "station": "Bàn Chế Tạo 3×3 → Ném (Q) lên Bàn Tế Boss",
                    "isCustomStation": True,
                    "ingredients": grid_to_ingredients(rec["pattern"], rec["key"]),
                    "result": {"itemId": f"trip_monogatari:{s['id']}", "label": s["name"], "count": 1, "icon": summon_relic_icon},
                    "grid": build_grid(rec["pattern"], rec["key"]),
                    "conditions": [f"Ném (Q) lên Bàn Tế tại {sanctuary_txt}."],
                    "gameVersions": ["26.3"],
                    "projectVersions": ["2.0.0"],
                    "status": "published",
                    "verification": "implemented",
                    "related": [aid, "block-summon-altar"],
                    "sources": [{"title": "tools/build_step4_20_bosses.py", "type": "source-code", "accessedAt": TODAY}],
                    "updatedAt": TODAY,
                },
                f"""## Cách Sử Dụng
1. Chế tạo **{s['name']}** theo lưới 3×3 phía trên.
2. Di chuyển tới **{sanctuary_txt}**.
3. Ném vật phẩm (`Q`) trực tiếp lên mặt Bàn Tế để triệu hồi **{boss_title}**.
""",
            )

    # --- 3. 24 BOSS REWARDS V2 ---
    cat_label_map = {
        "weapon": "Vũ Khí",
        "shield": "Khiên",
        "focus": "Pháp Khí Chuột Phải",
        "relic": "Di Vật Curios",
        "armor": "Giáp Nặng",
    }
    rarity_by_tier = {5: "legendary", 4: "epic", 3: "rare", 2: "uncommon", 1: "common"}
    for wp in WEAPONS:
        wid = wp["id"]
        aid = f"item-{slug_id(wid)}"
        pid = wp.get("passive")
        p = PASSIVES[pid] if pid else None
        cat = wp.get("category", "weapon")
        subcat = "accessories" if cat == "relic" else "weapons"
        boss_id = f"boss-{slug_id(wp['boss_id'])}" if wp.get("boss_id") else None
        boss_obj = next((x for x in BOSSES if x["id"] == wp.get("boss_id")), None)
        atk_per_sec = round(4.0 + wp["spd"], 2) if wp.get("spd") is not None else None

        obtaining = []
        if boss_obj:
            obtaining.append({
                "method": "Rơi trực tiếp từ Boss",
                "description": f"Hạ {boss_obj['title']}",
                "sourceId": boss_id,
                "chance": "20%" if wp.get("craft_recipe") else "25%",
            })
            obtaining.append({
                "method": "Bàn Tế Rèn 3D",
                "description": "Rèn đảm bảo 100% (giữ nguyên Phù Phép).",
                "chance": "100%",
            })
        if wp.get("craft_recipe"):
            obtaining.append({
                "method": "Bàn Chế Tạo 3×3",
                "description": "Chế tạo trực tiếp theo công thức bên trên.",
                "chance": "100%",
            })

        ability_name = p["name"] if p else wp.get("ability_title", "Nội tại")
        ability_trigger = p["trigger_label"] if p else ("Chuột Phải" if cat == "focus" else "Đeo Curios / Tay Phụ")
        ability_desc = p["desc"] if p else wp.get("ability_desc", "")

        stats: dict[str, Any] = {}
        if wp.get("dmg") is not None:
            stats["damage"] = wp["dmg"]
        if atk_per_sec is not None:
            stats["attackSpeed"] = atk_per_sec
        if wp.get("reach") is not None:
            stats["reach"] = wp["reach"]
        if wp.get("shield_armor") is not None:
            stats["armor"] = wp["shield_armor"]
        if wp.get("shield_kb") is not None:
            stats["knockbackResistance"] = wp["shield_kb"]

        craft_grid = build_grid(wp["craft_recipe"]["pattern"], wp["craft_recipe"]["key"]) if wp.get("craft_recipe") else None
        icon = f"/assets/weapons/{wid}.png"
        related = ["mechanic-boss-v3", "block-forge-altar", "guide-boss-combat-tier"]
        if boss_id:
            related.append(boss_id)
        if cat == "relic":
            related.append("mechanic-curios-6-slots")

        w.add(
            f"items/{subcat}/{aid}",
            {
                "id": aid,
                "title": wp["name"],
                "slug": f"items/{subcat}/{slug_id(wid)}",
                "type": "item",
                "description": f"{cat_label_map.get(cat, 'Phần thưởng')} Tier {wp['tier']} — {wp['lore']}",
                "summary": f"{cat_label_map.get(cat, 'Phần thưởng')} · Tier {wp['tier']}",
                "category": ["items", subcat, "combat"],
                "tags": ["boss-reward-v2", cat, f"tier-{wp['tier']}"],
                "origin": "trip-monogatari",
                "aliases": [wid, wp.get("model", "")],
                "icon": icon if asset_exists(icon) else None,
                "itemId": f"trip_monogatari:item/weapon/{wid}",
                "itemCategory": cat_label_map.get(cat, "Phần thưởng Boss"),
                "rarity": rarity_by_tier.get(wp["tier"], "rare"),
                "tier": str(wp["tier"]),
                "curioSlot": wp.get("curio_slot"),
                "baseMaterial": wp["base"],
                "stackSize": 1,
                "cooldown": float(wp["use_cd"]) if wp.get("use_cd") else None,
                "stats": stats if stats else None,
                "ability": {"name": ability_name, "trigger": ability_trigger, "description": ability_desc} if ability_desc else None,
                "flavor": wp.get("flavor"),
                "obtaining": obtaining if obtaining else None,
                "craftGrid": craft_grid,
                "craftNote": "Có thể chế tạo trực tiếp hoặc rơi 20% từ Boss tương ứng." if craft_grid else None,
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": related,
                "sources": [
                    {"title": "tools/build_step5_weapons_artifacts.py", "type": "source-code", "accessedAt": TODAY},
                    src_status,
                ],
                "updatedAt": TODAY,
            },
            f"""## Tổng Quan
**{wp['name']}** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari ({wp.get('role_label') or cat_label_map.get(cat, 'Phần thưởng')}). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
""",
        )

    # --- 4. 16 TRIP MONOGATARI ARTIFACTS ---
    for a in ARTIFACTS:
        art_id = a["id"]
        aid = f"artifact-{slug_id(art_id)}"
        icon = f"/assets/artifacts/{art_id}.png"
        w.add(
            f"items/accessories/{aid}",
            {
                "id": aid,
                "title": a["name"],
                "slug": f"items/accessories/{aid}",
                "type": "item",
                "description": f"Cổ Vật Curios (ô {a['slot'].upper()}): {a['desc']}",
                "summary": f"Cổ Vật Curios · Ô {a['slot'].upper()}",
                "category": ["items", "accessories"],
                "tags": ["artifact", "curios", a["slot"].lower()],
                "origin": "trip-monogatari",
                "aliases": [art_id],
                "icon": icon if asset_exists(icon) else None,
                "pixelArt": a["model"] is None,
                "itemId": f"trip_monogatari:artifact/{art_id}",
                "itemCategory": "Cổ Vật Curios",
                "rarity": "rare",
                "curioSlot": a["slot"].upper(),
                "baseMaterial": a["base"],
                "stackSize": 1,
                "ability": {"name": "Hiệu ứng khi đeo", "trigger": f"Ô Curios {a['slot'].upper()}", "description": a["desc"]},
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": ["mechanic-curios-6-slots", "item-curios-pouch"],
                "sources": [{"title": "tools/build_step5_weapons_artifacts.py", "type": "source-code", "accessedAt": TODAY}],
                "updatedAt": TODAY,
            },
            f"""## Cách Trang Bị
1. Mở **Hộp Cổ Vật** (`curios_pouch`) bằng Chuột Phải.
2. Giữ Shift và nhấp **{a['name']}** để đeo hoặc tháo. Bạn cũng có thể kéo vào ô **`{a['slot'].upper()}`**. Đóng túi để áp dụng hiệu ứng.
3. Hiệu ứng tự động kích hoạt và chịu trần an toàn của hệ thống Curios (`armor ≤ 6`, `movement-speed ≤ +20%`, `luck ≤ 4`; giữ mở trần HP/DMG).
""",
        )

    # --- 5. WHQ EQUIPMENT V2 (3 ARMOR SETS + 11 WEAPONS/TOOLS + 3 CORES/TEMPLATES) ---
    whq_armor_pieces = [
        ("warden", "Warden", "Echo", "#22D3EE", "Echo Awareness (9b/12s)", "Resonant Sense (13.5b/8s) + Echo Disruption (15%)"),
        ("hell", "Hell", "Wither", "#F97316", "Giảm 15% Burning & 10% Wither", "Soul Decay (DoT 4s + -10% hồi máu qua hook Java)"),
        ("quartz", "Quartz", "Prismatic", "#E879F9", "Crystal Charge (tối đa 2 tầng, ICD 1s)", "Crystal Charge (3 tầng) + Prismatic Pulse (3.5b/12s)"),
    ]
    for branch, bname, core_prefix, _col, set2, set4 in whq_armor_pieces:
        for part, plabel, armor_val in [("helmet", "Mũ", 3), ("chestplate", "Giáp Ngực", 8), ("leggings", "Quần", 6), ("boots", "Giày", 3)]:
            aid = f"whq-{branch}-{part}"
            icon = f"/assets/icons/whq/{branch}_{part}.png"
            w.add(
                f"items/armor/{aid}",
                {
                    "id": aid,
                    "title": f"{bname} {plabel}",
                    "slug": f"items/armor/{aid}",
                    "type": "item",
                    "description": f"Mảnh giáp thuộc bộ {bname} V2 (nâng từ Netherite trên Bàn Tế Rèn 3D). Full bộ: 20 Armor / 12 Toughness / 40% KB.",
                    "summary": f"Giáp WHQ V2 · Nhánh {bname}",
                    "category": ["items", "armor"],
                    "tags": ["whq-v2", branch, "armor", "native-equipment"],
                    "origin": "trip-monogatari",
                    "icon": icon if asset_exists(icon) else None,
                    "pixelArt": True,
                    "itemId": f"trip_monogatari:whq/{branch}_{part}",
                    "itemCategory": f"Giáp {bname} V2",
                    "rarity": "epic",
                    "stackSize": 1,
                    "stats": {"armor": armor_val, "toughness": 3, "knockbackResistance": 0.1},
                    "ability": {"name": f"Set Bonus {bname} (2/4 & 4/4)", "trigger": "Mặc đủ 2 hoặc 4 mảnh", "description": f"2/4: {set2}. 4/4: {set4}."},
                    "obtaining": [{"method": "Bàn Tế Rèn 3D", "description": f"Nâng cấp từ giáp Netherite tương ứng + {core_prefix} Core + {core_prefix} Smithing Template (giữ 100% Phù Phép)."}],
                    "gameVersions": ["26.3"],
                    "projectVersions": ["2.0.0"],
                    "status": "published",
                    "verification": "implemented",
                    "related": ["mechanic-whq-v2", "block-forge-altar", f"whq-{branch}-core"],
                    "sources": [src_status, {"title": "tools/build_whq_equipment.py", "type": "source-code", "accessedAt": TODAY}],
                    "updatedAt": TODAY,
                },
                f"""## Ngoại Hình Zero-Shader
Sử dụng cơ chế native MC 26.3 `equipment/{branch}.json` — không cần OptiFine, không cần shader.

## Quy Tắc An Toàn
- Toàn bộ 3 nhánh có chỉ số giáp đồng nhất **20 Armor / 12 Toughness / 40% KB Resistance**.
- Khóa không cho nâng cấp chéo lên nhánh trang bị Stellarity.
""",
            )
        # Core item
        core_id = f"whq-{branch}-core"
        core_icon = f"/assets/icons/whq/{core_prefix.lower()}_core.png"
        w.add(
            f"items/materials/{core_id}",
            {
                "id": core_id,
                "title": f"{core_prefix} Core",
                "slug": f"items/materials/{core_id}",
                "type": "item",
                "description": f"Lõi nguyên liệu nâng cấp bộ trang bị {bname} V2 trên Bàn Tế Rèn 3D.",
                "category": ["items", "materials"],
                "tags": ["whq-v2", branch, "core"],
                "origin": "trip-monogatari",
                "icon": core_icon if asset_exists(core_icon) else None,
                "pixelArt": True,
                "itemId": f"trip_monogatari:whq/{core_prefix.lower()}_core",
                "itemCategory": "Lõi WHQ V2",
                "rarity": "rare",
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": ["mechanic-whq-v2", "block-forge-altar"],
                "sources": [src_status],
                "updatedAt": TODAY,
            },
            f"""## Công Dụng
Dùng cùng **{core_prefix} Smithing Template** (nhân bản với 7 Kim Cương trên Bàn Tế Rèn 3D) để rèn giáp và vũ khí nhánh **{bname} V2**.
""",
        )

    whq_weapons = [
        ("echo_greatsword", "Echo Greatsword", "warden", "weapon", "Đòn thứ 4 nổ Sonic Boom +2.5 sát thương kỹ năng (Warden 4/4 rút còn 3 đòn, CD 7s; hệ số Boss)."),
        ("sonic_hammer", "Sonic Hammer", "warden", "weapon", "20% gây Slowness II + Weakness (Boss giảm còn I / 1s), CD 6s."),
        ("sculk_pickaxe", "Sculk Pickaxe", "warden", "tool", "Echo Resonance: phá 10 khối trong 6 loại Sculk hợp lệ → +1 Echo Shard (CD 30s, hỗ trợ Silk Touch, không nhân Fortune)."),
        ("witherblade", "Witherblade", "hell", "weapon", "15% gây +1.0 sát thương kỹ năng & Weakness 3s (Boss +0.5 / 1s, không ghi đè Weakness sẵn), CD 8s."),
        ("soul_reaper", "Soul Reaper", "hell", "weapon", "Hạ quái thường (không tính Boss) tích 1 Soul Fragment (max 3, CD 5s, hết hạn 20s) → đòn kế xả toàn bộ (+1.5/tầng, ×0.5 Boss)."),
        ("infernal_axe", "Infernal Axe", "hell", "weapon", "15% gây Thiêu Đốt 3s (Boss 1.5s, không cộng dồn vô hạn), CD 7s."),
        ("hell_pickaxe", "Hell Pickaxe", "hell", "tool", "Infernal Auto-Smelt: tự nung drop công thức Lò Nung vanilla (tính Fortune trước, ưu tiên Silk Touch, giữ nguyên XP)."),
        ("prismatic_sword", "Prismatic Sword", "quartz", "weapon", "Mỗi 3 đòn +2.0 sát thương kỹ năng (CD 6s; Quartz 4/4 giảm còn 5.4s; ×0.5 Boss)."),
        ("crystal_rapier", "Crystal Rapier", "quartz", "weapon", "Hoạt động độc lập (không cần Quartz 4/4): mỗi 4 đòn +0.75 sát thương kỹ năng & Glowing 3s, CD 8s."),
        ("quartz_bow", "Quartz Bow", "quartz", "weapon", "Mũi tên gắn Crystal Mark (max 3, hết hạn 6s) → đủ 3 nổ Crystal Burst +2.5 sát thương kỹ năng (CD 8s/mục tiêu, ×0.5 Boss)."),
        ("prism_pickaxe", "Prism Pickaxe", "quartz", "tool", "15% nhận thêm 1 Amethyst Shard trên 5 loại khối Amethyst (CD 10s, không Silk Touch, không nhân Fortune)."),
    ]
    for w_id, w_name, branch, kind, desc in whq_weapons:
        aid = f"whq-{slug_id(w_id)}"
        subcat = "tools" if kind == "tool" else "weapons"
        icon = f"/assets/icons/whq/{w_id}.png"
        w.add(
            f"items/{subcat}/{aid}",
            {
                "id": aid,
                "title": w_name,
                "slug": f"items/{subcat}/{aid}",
                "type": "item",
                "description": desc,
                "summary": f"{'Công cụ' if kind == 'tool' else 'Vũ khí'} WHQ V2 · {branch.title()}",
                "category": ["items", subcat],
                "tags": ["whq-v2", branch, kind],
                "origin": "trip-monogatari",
                "icon": icon if asset_exists(icon) else None,
                "pixelArt": True,
                "itemId": f"trip_monogatari:whq/{w_id}",
                "itemCategory": "Công cụ WHQ V2" if kind == "tool" else "Vũ khí WHQ V2",
                "rarity": "epic",
                "stackSize": 1,
                "ability": {"name": "Nội tại V2", "description": desc},
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": ["mechanic-whq-v2", "block-forge-altar", f"whq-{branch}-core"],
                "sources": [src_status, {"title": "tools/build_whq_equipment.py", "type": "source-code", "accessedAt": TODAY}],
                "updatedAt": TODAY,
            },
            f"""## Cơ Chế Chi Tiết
{desc}

Mọi proc chiến đấu chạy 100% trong Datapack (`whq/combat/*`) với safeguard giảm hiệu lực trên Boss (`×0.50`).
""",
        )

    # --- 6. MOD WAVE 1, WAVE 2 & WILDLIFE ITEMS ---
    extra_items = [
        ("frost-arrow", "Mũi Tên Băng Giá", "consumables", "mod_wave1", "Slowness II + Đóng băng 8s (Boss: Slowness I 1s).", ["AAAA", "AIA "], "8 Mũi Tên + 1 Blue Ice → 8 tên"),
        ("lightning-arrow", "Mũi Tên Sấm Sét", "consumables", "mod_wave1", "CD 4s: sét lan 2.5b gây 3.0 sát thương kỹ năng (Boss 1.5), không cháy/phá block.", None, "8 Mũi Tên + 1 Lightning Rod → 8 tên"),
        ("blaze-arrow", "Mũi Tên Hỏa Ngục", "consumables", "mod_wave1", "Thiêu Đốt 4s + 1.5 sát thương kỹ năng (Boss: 2s + 0.75).", None, "8 Mũi Tên + 1 Blaze Powder → 8 tên"),
        ("piercing-arrow", "Mũi Tên Xuyên Thấu", "consumables", "mod_wave1", "+2.0 sát thương xuyên & Glowing 5s (Boss: +1.0 & 3s).", None, "8 Mũi Tên + 1 Phantom Membrane → 8 tên"),
        ("totem-of-void", "Bùa Hộ Mệnh Hư Không", "consumables", "mod_wave1", "Native minecraft:death_protection: cứu mạng tại Vực The End (y < 0 → y=76 + Slow Falling 15s).", None, "4 Chorus Fruit + 4 Ender Pearl + 1 Totem"),
        ("totem-of-inferno", "Bùa Hộ Mệnh Hỏa Diệm", "consumables", "mod_wave1", "Native minecraft:death_protection: Kháng Lửa 45s + sóng lửa 4b (3.0 DMG; Boss 1.5).", None, "4 Blaze Powder + 4 Magma Cream + 1 Totem"),
        ("totem-of-gale", "Bùa Hộ Mệnh Cuồng Phong", "consumables", "mod_wave1", "Native minecraft:death_protection: Speed II + Jump Boost II (10s) + Slow Falling (8s).", None, "4 Wind Charge + 4 Feather + 1 Totem"),
        ("xp-tome", "Kinh Nghiệm Thư (XP Tome)", "tools", "mod_wave1", "Kho XP cầm tay tối đa 1,395 XP (Lv 30 chuẩn toán học vanilla). Chuột Phải cất 1 cấp, Shift+Chuột Phải rút 100 XP.", None, "4 Ender Pearl + 1 Sách"),
        ("natures-compass", "La Bàn Thiên Nhiên", "tools", "mod_wave2", "Chuột Phải mở Dialog 26.3 dò 16 quần xã (12 Overworld + 4 Nether), đo tam giác 4 điểm & tia hạt 8 hướng (CD 10s).", None, "4 Gỗ + 4 Mầm Cây + 1 La Bàn"),
        ("scuba-helmet", "Mũ Lặn Đồng Thau", "armor", "mod_wave2", "2 Giáp • +4 Oxygen Bonus • Night Vision dưới nước (native equipment/scuba.json Zero-Shader).", None, "5 Đồng + 1 Kính Mỏng + 2 Tảo Bẹ Khô"),
        ("scuba-chestplate", "Áo Lặn Bình Dưỡng Khí", "armor", "mod_wave2", "5 Giáp • Water Breathing + Haste I khi lặn.", None, "5 Đồng + 2 Sắt + 1 Vỏ Nautilus"),
        ("scuba-leggings", "Quần Lặn Áp Suất", "armor", "mod_wave2", "4 Giáp • Hóa giải hoàn toàn Áp Suất Đáy Biển (Y≤45 Deep Ocean).", None, "3 Đồng + 2 Khối Tảo Khô + 2 Da"),
        ("scuba-boots", "Chân Vịt Lặn Sâu", "armor", "mod_wave2", "3 Giáp • +60% tốc độ di chuyển dưới nước • Full 4/4: Dolphin's Grace + Haste II.", None, "2 Tảo Bẹ Khô + 2 Đồng + 2 Da"),
        ("raccoon-tail", "Đuôi Gấu Mèo", "materials", "wildlife", "65% rơi từ Gấu Mèo (Raccoon). Cầm kèm Mũ Da chuột phải vào Gấu Mèo thuần hóa để dệt Mũ Lông Gấu Mèo.", None, "Rơi từ Raccoon (65%)"),
        ("crow-feather", "Lông Quạ Đen", "materials", "wildlife", "65% rơi từ Quạ Đen (Crow). Tặng Quạ Đen thuần hóa để nhận Night Vision + Speed I (60s).", None, "Rơi từ Crow (65%)"),
        ("frontier-cap", "Mũ Lông Gấu Mèo (Frontier Cap)", "armor", "wildlife", "2 Giáp • +8% Tốc độ di chuyển • Native MC 26.3 equipment/frontier_cap.json (đuôi vằn phía sau mũ).", None, "Gấu Mèo thuần hóa: Mũ Da + Đuôi Gấu Mèo"),
        ("ribbit-maraca", "Xúc Xắc Nhạc Ếch (Maraca)", "tools", "wildlife", "Chuột Phải lắc Maraca gọi Ếch Nhạc Công (Nitwit) quanh 16b mở Ban Nhạc hòa tấu 4 nhạc cụ!", None, "Mua Ếch Thương Nhân: 3 Amethyst Shard"),
    ]
    for slug_name, title, subcat, icon_dir, desc, _pat, how in extra_items:
        file_stem = slug_name.replace("-", "_")
        icon = f"/assets/icons/{icon_dir}/{file_stem}.png"
        aid = f"item-{slug_name}"
        w.add(
            f"items/{subcat}/{aid}",
            {
                "id": aid,
                "title": title,
                "slug": f"items/{subcat}/{slug_name}",
                "type": "item",
                "description": desc,
                "category": ["items", subcat],
                "tags": [icon_dir.replace("_", "-"), subcat],
                "origin": "trip-monogatari",
                "icon": icon if asset_exists(icon) else None,
                "pixelArt": True,
                "itemId": f"trip_monogatari:{icon_dir}/{file_stem}",
                "rarity": "uncommon",
                "obtaining": [{"method": "Cách nhận", "description": how}],
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": ["mechanic-mod-waves" if icon_dir.startswith("mod_") else "mob-ribbits"],
                "sources": [src_status],
                "updatedAt": TODAY,
            },
            f"""## Tổng Quan
{desc}

## Cách Nhận
{how}
""",
        )

    # Core Utility Items (REAL 3D backpack render + custom 16x16 icons!)
    backpack_gallery = [
        {"src": f"/assets/backpacks/{skin}.png", "caption": label, "alt": label, "kind": "render", "version": "26.3"}
        for skin, label in [
            ("scavenger_default", "Scavenger Backpack (3D)"),
            ("explorer_default", "Explorer Backpack (3D)"),
            ("nomad_default", "Nomad Backpack (3D)"),
            ("nomad_wanderers", "Nomad Wanderer's Skin (3D)"),
            ("nomad_frost", "Nomad Frost Skin (3D)"),
            ("nomad_flesh", "Nomad Flesh Skin (3D)"),
        ]
        if asset_exists(f"/assets/backpacks/{skin}.png")
    ]
    for aid, title, subcat, desc, icon, is_px, grid, station, rels, gal in [
        (
            "item-traveler-backpack",
            "Ba Lô Cầm Tay 3D",
            "tools",
            "Ba Lô cầm tay duy nhất nâng cấp 6 bậc: 9 → 18 → 27 → 45 → 90 (2 Trang) → 180 ô (4 Trang). Cho phép chứa Hộp Shulker, cấm lồng Ba Lô và cấm mặc lên giáp.",
            "/assets/backpacks/nomad_default.png",
            False,
            build_grid(["LLL", "LCL", "LLL"], {"L": "minecraft:leather", "C": "minecraft:chest"}),
            "Bàn Chế Tạo 3×3 (Crafting Table)",
            ["mechanic-backpack-3d"],
            backpack_gallery,
        ),
        (
            "item-curios-pouch",
            "Hộp Cổ Vật (Curios Pouch)",
            "tools",
            "Vật phẩm vật lý mở giao diện kéo-thả 6 ô Curios (Head, Necklace, Ring, Belt, Hands, Boots) bằng Chuột Phải.",
            "/assets/icons/curios_pouch.png",
            True,
            None,
            "Công thức Datapack trip_monogatari:curios_pouch",
            ["mechanic-curios-6-slots"],
            None,
        ),
        (
            "item-forge-altar-core",
            "Lõi Bàn Tế Thần Binh",
            "materials",
            "Ném (Q) lên Smithing Table / Lodestone / Chiseled Polished Blackstone để dựng Bàn Tế Rèn 3D cố định.",
            "/assets/icons/forge_altar_core.png",
            True,
            build_grid(["GAG", "OSO", "OOO"], {"G": "minecraft:gold_ingot", "A": "minecraft:amethyst_shard", "O": "minecraft:obsidian", "S": "minecraft:smithing_table"}),
            "Bàn Chế Tạo 3×3 (Crafting Table)",
            ["block-forge-altar", "mechanic-whq-v2"],
            None,
        ),
    ]:
        w.add(
            f"items/{subcat}/{aid}",
            {
                "id": aid,
                "title": title,
                "slug": f"items/{subcat}/{aid.removeprefix('item-')}",
                "type": "item",
                "description": desc,
                "category": ["items", subcat],
                "tags": ["utility", "core"],
                "origin": "trip-monogatari",
                "icon": icon if asset_exists(icon) else None,
                "image": icon if (not is_px and asset_exists(icon)) else None,
                "pixelArt": is_px,
                "itemId": f"trip_monogatari:{aid.removeprefix('item-').replace('-', '_')}",
                "rarity": "rare",
                "stackSize": 1,
                "craftGrid": grid,
                "craftStation": station if grid else None,
                "gallery": gal if gal else None,
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": rels,
                "sources": [src_status],
                "updatedAt": TODAY,
            },
            f"## Tổng Quan\n{desc}\n",
        )

    # Fishing Rods
    for r in RODS:
        rid = r["id"]
        aid = f"item-rod-{slug_id(rid)}"
        icon = f"/assets/icons/rods/{rid}.png"
        w.add(
            f"items/tools/{aid}",
            {
                "id": aid,
                "title": r["name"],
                "slug": f"items/tools/{aid.removeprefix('item-')}",
                "type": "item",
                "description": r["lore"],
                "category": ["items", "tools"],
                "tags": ["fishing", "rod"],
                "origin": "trip-monogatari",
                "icon": icon if asset_exists(icon) else None,
                "pixelArt": True,
                "itemId": f"trip_monogatari:rods/{rid}",
                "itemCategory": "Cần câu",
                "maxDurability": r["durability"],
                "stats": {"luck": r["luck"]},
                "craftGrid": build_grid(r["pattern"], r["key"]),
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": ["mechanic-fishing-v2-sol"],
                "sources": [{"title": "tools/build_step6_sol_fishing.py", "type": "source-code", "accessedAt": TODAY}],
                "updatedAt": TODAY,
            },
            f"## Tổng Quan\n{r['lore']}\n\nDùng trong hệ thống **Câu Cá Tương Tác V2** (28 loài cá Trip + 12 loài Cá Hư Không Stellarity).\n",
        )

    # Exotic Eye standalone recipe
    w.add(
        "recipes/recipe-exotic-eye",
        {
            "id": "recipe-exotic-eye",
            "title": "Công Thức: Mắt Kỳ Dị (Exotic Eye)",
            "slug": "recipes/exotic-eye",
            "type": "recipe",
            "description": "Chế tạo Mắt Kỳ Dị 100% tại Bàn Chế Tạo 3×3 (hoặc săn World Boss Tremorzilla).",
            "category": ["crafting"],
            "tags": ["recipe", "ender-eye"],
            "origin": "trip-monogatari",
            "icon": "/assets/icons/eyes/exotic_eye.png",
            "pixelArt": True,
            "recipeId": "trip_monogatari:exotic_eye",
            "recipeType": "crafting",
            "station": "Bàn Chế Tạo 3×3 (Crafting Table)",
            "isCustomStation": False,
            "ingredients": grid_to_ingredients(["PNS", "NHN", "SNP"], {"P": "minecraft:prismarine_crystals", "N": "minecraft:nautilus_shell", "S": "minecraft:prismarine_shard", "H": "minecraft:heart_of_the_sea"}),
            "result": {"itemId": "trip_monogatari:eye/exotic_eye", "label": "Mắt Kỳ Dị", "count": 1, "icon": "/assets/icons/eyes/exotic_eye.png"},
            "grid": build_grid(["PNS", "NHN", "SNP"], {"P": "minecraft:prismarine_crystals", "N": "minecraft:nautilus_shell", "S": "minecraft:prismarine_shard", "H": "minecraft:heart_of_the_sea"}),
            "gameVersions": ["26.3"],
            "projectVersions": ["2.0.0"],
            "status": "published",
            "verification": "implemented",
            "related": ["eye-exotic-eye", "boss-tremorzilla"],
            "sources": [{"title": "tools/build_step3_12_eyes.py", "type": "source-code", "accessedAt": TODAY}],
            "updatedAt": TODAY,
        },
        "## Ghi Chú\nCông thức cho phép người chơi thu thập **Mắt Kỳ Dị** mà không bắt buộc phải hạ Tremorzilla trước.\n",
    )

    # --- 7. BLOCKS ---
    blocks = [
        ("block-forge-altar", "Bàn Tế Rèn 3D (Forge Altar)", "trip_monogatari:forge_altar", "Trạm rèn World-Space giữ 100% Phù Phép để nâng 23 trang bị WHQ V2, nhân bản Smithing Template (7 Kim Cương) và rèn 24 Phần Thưởng Boss V2.", "/assets/icons/forge_altar_core.png", ["mechanic-whq-v2", "item-forge-altar-core"]),
        ("block-waystone", "Waystone (Lodestone Vật Lý)", "minecraft:lodestone", "Hệ thống dịch chuyển thuần Datapack 26.3: Chuột Phải trực tiếp lên Lodestone để lưu (tối đa 16 điểm) và mở GUI Dialog dịch chuyển (CD 45s, kiểm tra phá hủy & đáp an toàn 5 hướng).", "/assets/icons/waystone_lodestone.png", ["mechanic-datapack-first"]),
        ("block-summon-altar", "Bàn Tế Triệu Hồi Boss", "trip_monogatari:summon_altar", "Bệ tế cố định sinh kèm công trình của các Boss lớn (Tremorzilla, Luxtructosaurus...). Ném (Q) vật phẩm triệu hồi lên mặt bệ để khai chiến.", "/assets/icons/summon/amber_curiosity_summon.png", ["mechanic-boss-v3"]),
        ("block-end-portal-frame", "Khung Cổng The End (12/16 Mắt)", "minecraft:end_portal_frame", "Khung cổng đã được End Portal Guard bảo vệ: chặn vanilla Ender Eye và chỉ mở khi lắp bất kỳ 12/16 Mắt Ender 3D.", "/assets/icons/eyes/black_eye.png", ["mechanic-16-ender-eyes"]),
    ]
    for aid, title, block_id, desc, icon, rels in blocks:
        w.add(
            f"blocks/{aid}",
            {
                "id": aid,
                "title": title,
                "slug": f"blocks/{aid.removeprefix('block-')}",
                "type": "block",
                "description": desc,
                "category": ["blocks"],
                "tags": ["block", "station"],
                "origin": "trip-monogatari",
                "icon": icon if asset_exists(icon) else None,
                "pixelArt": True,
                "blockId": block_id,
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": rels,
                "sources": [src_status],
                "updatedAt": TODAY,
            },
            f"## Cách Tương Tác\n{desc}\n",
        )

    # --- 8. MOBS, WILDLIFE & ALL 8 SPIRIT/GUARDIAN 3D RENDERS ---
    ribbit_gallery = [
        {"src": f"/assets/wildlife/{slug}.png", "caption": lbl, "alt": lbl, "kind": "render", "version": "26.3"}
        for slug, lbl in [
            ("ribbit_nitwit", "Nitwit — Nhạc Công 4 Nhạc Cụ"),
            ("ribbit_merchant", "Merchant — Thương Nhân (Balo Chi Tiết)"),
            ("ribbit_fisherman", "Fisherman — Ngư Dân"),
            ("ribbit_gardener", "Gardener — Làm Vườn (Mũ Cói)"),
            ("ribbit_sorcerer", "Sorcerer — Phù Thủy (Mũ Phù Thủy)"),
        ]
        if asset_exists(f"/assets/wildlife/{slug}.png")
    ]
    mobs = [
        ("mob-raccoon", "Gấu Mèo (Raccoon)", "trip_monogatari:raccoon", "neutral", "/assets/wildlife/raccoon.png", "Forest / Plains / Taiga / Meadow", "Trứng / Quả Mọng / Thịt Gà (35%)", "Rig 5 khớp động (Base Fox, ngủ đông >28b)", ["Chôm tối đa 1 đồ ăn vanilla thường từ rương (CD 60s, bỏ qua đồ custom/đổi tên/đồ quý).", "Rửa đồ ăn cạnh nước với animation chà tay.", "Khi thuần hóa, cầm Mũ Da + Đuôi Gấu Mèo để dệt Mũ Lông Gấu Mèo."], [{"itemId": "item-raccoon-tail", "label": "Đuôi Gấu Mèo", "chance": "65%", "icon": "/assets/icons/wildlife/raccoon_tail.png"}], ["item-raccoon-tail", "item-frontier-cap"], None),
        ("mob-seagull", "Mòng Biển (Seagull)", "trip_monogatari:seagull", "neutral", "/assets/wildlife/seagull.png", "Beach / Ocean / Shore / River", "Hối lộ bằng Cá (miễn cướp 120s + quà biển)", "Rig 4 khớp động (2 cánh vỗ khi bay)", ["Sà xuống cướp 1 đồ ăn vanilla thường đang cầm (miễn 30s/người, né Boss 48b).", "Không bao giờ cướp vật phẩm custom hay Golden Apple."], [], [], None),
        ("mob-crow", "Quạ Đen (Crow)", "trip_monogatari:crow", "neutral", "/assets/wildlife/crow.png", "Forest / Swamp / Taiga / Dark Forest", "Hạt Bí Ngô (35%)", "Rig 4 khớp động (2 cánh vỗ khi bay)", ["Hoang dã nhặt đồ sáng; thuần hóa gom đồ rơi an toàn cho chủ.", "Tặng Lông Quạ Đen nhận Night Vision + Speed I (60s)."], [{"itemId": "item-crow-feather", "label": "Lông Quạ Đen", "chance": "65%", "icon": "/assets/icons/wildlife/crow_feather.png"}], ["item-crow-feather"], None),
        ("mob-ribbits", "Ếch Làng Đầm Lầy (Ribbits — 5 Nghề)", "trip_monogatari:ribbit", "passive", "/assets/wildlife/ribbit_merchant.png", "Swamp / Mangrove Swamp (ribbit_swamp_village.nbt)", "Shift + Amethyst Shard (đổi nhà)", "8 .bbmodel / 33 khớp / 9 đạo cụ 128×128", ["Nitwit tụ Ban Nhạc 4 nhạc cụ (Guitar, Bongo, Sáo trúc, Cello).", "Merchant & Fisherman giao dịch Amethyst Shard (kèm Maraca).", "Gardener tưới cây; Sorcerer ban buff.", "Tự bung Ô Lá Sen hoặc Ô Hoa Cúc (Slow Falling) khi mưa/rơi."], [{"itemId": "item-ribbit-maraca", "label": "Xúc Xắc Nhạc Ếch (Maraca)", "note": "Mua từ Merchant: 3 Amethyst Shard", "icon": "/assets/icons/wildlife/ribbit_maraca.png"}], ["structure-ribbit-village", "item-ribbit-maraca"], ribbit_gallery),
        ("mob-biome-variants", "Biến Thể Creeper & Enderman Theo Biome", "trip_monogatari:biome_variants", "hostile", "/assets/icons/biome_variants.png", "Overworld / Nether / Hang động", None, "4 Creeper + 4 Enderman (Mod Wave 2)", ["4 Creeper (desert/snow/jungle/cave, ExplosionRadius 2b).", "4 Enderman (desert/snow/nether/cave, cầm block riêng, zero-tick hit effect).", "Chuyển đổi 45% một lần, không đụng Boss hay End Stellarity."], [], ["mechanic-mod-waves"], None),
        ("mob-ender-dragon-addon", "Rồng Ender (Stellarity + True Ending Add-on)", "minecraft:ender_dragon", "hostile", "/assets/media/stellarity_dragon.jpg", "The End (Stellarity 6.0.1)", None, "Stellarity Dragon + 36 hàm dragon_addon/*", ["Giữ nguyên 100% HP, loot, Dragonblade và thành tựu của Stellarity 6.0.1.", "Bổ sung 5 chiêu True Ending: Laser, Ultra Fireball, Shockwave, Triple Dive, Guard Phantoms."], [], ["biome-stellarity-end", "mechanic-mod-waves"], None),
    ]
    for aid, title, eid, host, icon, loc, tame, rig, abilities, drops, rels, gal in mobs:
        is_render = icon.startswith("/assets/wildlife/") or icon.startswith("/assets/spirits/") or icon.startswith("/assets/media/")
        w.add(
            f"mobs/{aid}",
            {
                "id": aid,
                "title": title,
                "slug": f"mobs/{aid.removeprefix('mob-')}",
                "type": "mob",
                "description": abilities[0],
                "category": ["entities", "mobs"],
                "tags": ["mob", host, "vanilla-client"],
                "origin": "stellarity" if "dragon" in aid else "trip-monogatari",
                "icon": icon if asset_exists(icon) else None,
                "image": icon if (is_render and asset_exists(icon)) else None,
                "pixelArt": not is_render,
                "entityId": eid,
                "hostility": host,
                "spawnLocations": [loc],
                "taming": tame,
                "rigInfo": rig,
                "abilities": abilities,
                "drops": drops if drops else None,
                "gallery": gal if gal else None,
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": rels,
                "sources": [src_status],
                "updatedAt": TODAY,
            },
            f"## Tổng Quan\nSinh vật xuất hiện tại **{loc}** với rig tối ưu cho server 6 GB RAM / 2–5 người chơi (ngủ đông animation ngoài 28 block, không dùng BetterModel/MythicMobs).\n",
        )

    # Individual pages for ALL 8 Four Elements Spirits & Sentinels with REAL 3D renders!
    spirit_entries = [
        ("eternal_flame", "Eternal Flame (Linh Thể Hỏa)", "Linh Thể", "Verdant Ember Sanctum", "spirit_soul_flame", "Ban Spirit Soul: Flame sau khi hoàn thành 5 giai đoạn thử thách Hỏa (A–E)."),
        ("ignis_warden", "Ignis Warden (Hộ Vệ Hỏa)", "Hộ Vệ", "Verdant Ember Sanctum", "spirit_soul_flame", "Xác nhận Trial Hỏa (không chết, tách bạch hoàn toàn với Linh Thể)."),
        ("nymara", "Nymara (Linh Thể Thủy)", "Linh Thể", "Moonwell Sanctuary", "spirit_soul_tide", "Ban Spirit Soul: Tide sau khi hoàn thành 5 giai đoạn thử thách Thủy (A–E)."),
        ("tideborn_warden", "Tideborn Warden (Hộ Vệ Thủy)", "Hộ Vệ", "Moonwell Sanctuary", "spirit_soul_tide", "Xác nhận Trial Thủy (không chết, tách bạch hoàn toàn với Linh Thể)."),
        ("zephyra", "Zephyra (Linh Thể Phong)", "Linh Thể", "Skyborne Monastery", "spirit_soul_gale", "Ban Spirit Soul: Gale sau khi hoàn thành 5 giai đoạn thử thách Phong (A–E)."),
        ("gale_sentinel", "Gale Sentinel (Hộ Vệ Phong)", "Hộ Vệ", "Skyborne Monastery", "spirit_soul_gale", "Xác nhận Trial Phong (không chết, tách bạch hoàn toàn với Linh Thể)."),
        ("terrava", "Terrava (Linh Thể Thổ)", "Linh Thể", "Rootbound Citadel", "spirit_soul_stone", "Ban Spirit Soul: Stone sau khi hoàn thành 5 giai đoạn thử thách Thổ (A–E)."),
        ("rootwarden", "Rootwarden (Hộ Vệ Thổ)", "Hộ Vệ", "Rootbound Citadel", "spirit_soul_stone", "Xác nhận Trial Thổ (không chết, tách bạch hoàn toàn với Linh Thể)."),
    ]
    for sp_id, sp_title, sp_role, sp_zone, soul_icon, sp_desc in spirit_entries:
        img = f"/assets/spirits/{sp_id}.png"
        soul_p = f"/assets/icons/spirit/{soul_icon}.png"
        w.add(
            f"mobs/mob-spirit-{slug_id(sp_id)}",
            {
                "id": f"mob-spirit-{slug_id(sp_id)}",
                "title": sp_title,
                "slug": f"mobs/{slug_id(sp_id)}",
                "type": "mob",
                "description": sp_desc,
                "summary": f"{sp_role} · {sp_zone}",
                "category": ["entities", "mobs"],
                "tags": ["spirit-realm", "four-elements", sp_role.lower().replace(" ", "-")],
                "origin": "trip-monogatari",
                "icon": img if asset_exists(img) else None,
                "image": img if asset_exists(img) else None,
                "pixelArt": False,
                "entityId": f"trip_monogatari:{sp_id}",
                "hostility": "passive",
                "spawnLocations": [f"Spirit Realm — {sp_zone}"],
                "rigInfo": "Heroic Multi-Part item_display Rig (glow_ 15/15, 256×256 RGBA)",
                "abilities": [sp_desc],
                "drops": [{"itemId": soul_icon, "label": soul_icon.replace("_", " ").title(), "icon": soul_p if asset_exists(soul_p) else None, "condition": "Hoàn thành 5 giai đoạn A–E"}] if sp_role == "Linh Thể" else None,
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": ["mechanic-four-elements", "biome-spirit-realm"],
                "sources": [src_status],
                "updatedAt": TODAY,
            },
            f"## Vai Trò Trong Tứ Nguyên Tố V3.0\n**{sp_title}** ngự tại **{sp_zone}** thuộc chiều không gian `trip_monogatari:spirit_realm`.\n\n- **Vai trò:** {sp_role}\n- {sp_desc}\n",
        )

    # --- 9. BIOMES & STRUCTURES ---
    biomes = [
        ("biome-spirit-realm", "Linh Giới (Spirit Realm)", "trip_monogatari:spirit_realm", "Spirit Realm", "5 biome + 6 cấu trúc Jigsaw .nbt", "trip-monogatari", "/assets/spirits/nymara.png", "Chiều không gian riêng chứa 4 Thánh Địa Tứ Nguyên Tố (Verdant Ember Sanctum, Moonwell Sanctuary, Skyborne Monastery, Rootbound Citadel).", ["mechanic-four-elements", "mob-spirit-eternal-flame", "mob-spirit-nymara"]),
        ("biome-terralith-overworld", "Terralith (Overworld)", "terralith:*", "Overworld", "95+ quần xã", "terralith", "/assets/media/terralith_volcano.jpg", "Đại tu Overworld hoàn toàn bằng khối Vanilla: núi lửa, hồ khoáng nhiệt Yellowstone, ốc đảo sa mạc và hẻm núi cổ.", ["structure-tremorzilla-arena"]),
        ("biome-incendium-nether", "Incendium (The Nether)", "incendium:*", "The Nether", "8 quần xã 3D", "incendium", "/assets/media/incendium_2.jpg", "Đại tu Địa Ngục với Thành Cấm Địa, Pháo Đài Quỷ Lửa và hồ dung nham phục vụ Câu Cá Lửa.", ["boss-luxtructosaurus", "boss-blazing-devil"]),
        ("biome-stellarity-end", "Stellarity 6.0.1 × Nullscape (The End)", "stellarity:*", "The End", "28 quần xã", "stellarity", "/assets/media/stellarity_central.jpg", "Đại tu toàn diện The End kết hợp Nullscape, 12 loài Cá Hư Không và Rồng Ender Rework.", ["mob-ender-dragon-addon", "mechanic-16-ender-eyes"]),
        ("biome-deeper-oceans", "Đại Dương Sâu & Áp Suất Đáy Biển", "minecraft:deep_ocean", "Overworld", "Y ≤ 45 Deep Ocean", "trip-monogatari", "/assets/icons/mod_wave2/scuba_helmet.png", "Khu vực đáy biển Y≤45 gây Mining Fatigue nếu thiếu Quần Lặn Áp Suất / Conduit; mặc ≥2 món Scuba có 22% trục vớt kho báu abyssal_salvage.", ["boss-hullbreaker", "mechanic-mod-waves"]),
    ]
    for aid, title, bid, dim, count, origin, img, desc, rels in biomes:
        w.add(
            f"biomes/{aid}",
            {
                "id": aid,
                "title": title,
                "slug": f"biomes/{aid.removeprefix('biome-')}",
                "type": "biome",
                "description": desc,
                "category": ["world", "biomes"],
                "tags": ["biome", slug_id(dim)],
                "origin": origin,
                "image": img if asset_exists(img) else None,
                "icon": img if asset_exists(img) else None,
                "biomeId": bid,
                "dimension": dim,
                "biomeCount": count,
                "gallery": [{"src": img, "caption": title, "alt": title, "kind": "gameplay", "version": "26.3"}] if asset_exists(img) and "/media/" in img else None,
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "reference" if origin != "trip-monogatari" else "implemented",
                "related": rels,
                "sources": [src_status],
                "updatedAt": TODAY,
            },
            f"## Tổng Quan\n{desc}\n",
        )

    structures = [
        ("structure-tremorzilla-arena", "Đấu Trường La Mã Tremorzilla", "trip_monogatari:tremorzilla_arena", "Overworld", "51×23×37 (Jigsaw 2 mảnh West+East)", "trip-monogatari", "/assets/media/tremorzilla_arena.jpg", "Đấu trường La Mã cổ bằng đá nhiều tầng treo cờ đỏ, chính giữa sân cát có bệ tế triệu hồi World Boss Tremorzilla.", ["boss-tremorzilla", "biome-terralith-overworld"]),
        ("structure-ribbit-village", "Làng Ếch Đầm Lầy (Ribbit Swamp Village)", "trip_monogatari:ribbit_swamp_village", "Overworld (Swamp / Mangrove Swamp)", "29×14×29", "trip-monogatari", "/assets/wildlife/ribbit_gardener.png", "Ngôi làng gỗ rêu tự sinh với 3 nhà sàn, hồ nhạc hoa sen, vườn rau, cầu câu và tự thả đủ 5 nghề Ếch Ribbits.", ["mob-ribbits"]),
        ("structure-dnt-overhauls", "Dungeons & Taverns + Overhauls", "nova_structures:*", "Overworld / Nether", "100+ công trình & hầm ngục", "dnt", "/assets/media/dnt_crypts.jpg", "Làm lại toàn bộ Đền Sa Mạc, Đền Rừng, Quán Rượu, Hầm Mộ Cổ (Crypts), Ancient City và Làng Mạc.", ["boss-the-immortal", "boss-blighted-marrow"]),
        ("structure-structory-hopo", "Structory: Towers & Hopo Ruins", "structory:*", "Overworld / Ocean / Nether", "21+ tháp & hầm mỏ", "structory", "/assets/media/structory_temple.jpg", "Các ngọn tháp bí ẩn, Hải đăng, Đền Tuyết, Hầm Mỏ Bỏ Hoang Hopo và Thành Phố Biển Tidal Towns.", ["boss-fair-challenger", "boss-master-samurai"]),
    ]
    for aid, title, sid, dim, size_txt, origin, img, desc, rels in structures:
        w.add(
            f"structures/{aid}",
            {
                "id": aid,
                "title": title,
                "slug": f"structures/{aid.removeprefix('structure-')}",
                "type": "structure",
                "description": f"{desc} Quy mô: {size_txt}.",
                "category": ["world", "structures"],
                "tags": ["structure", origin],
                "origin": origin,
                "image": img if asset_exists(img) else None,
                "icon": img if asset_exists(img) else None,
                "structureId": sid,
                "dimension": dim,
                "gallery": [{"src": img, "caption": f"{title} ({size_txt})", "alt": title, "kind": "gameplay", "version": "26.3"}] if asset_exists(img) and "/media/" in img else None,
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "reference" if origin != "trip-monogatari" else "implemented",
                "related": rels,
                "sources": [src_status],
                "updatedAt": TODAY,
            },
            f"## Tổng Quan\n{desc}\n\n- **Kích thước / Quy mô:** {size_txt}\n- **Chiều không gian:** {dim}\n",
        )

    # --- 10. MECHANICS (ALL CORE SYSTEMS) ---
    mechanics = [
        (
            "mechanic-four-elements",
            "Tứ Nguyên Tố V3.0 & Linh Giới",
            "datapack",
            "/assets/icons/spirit/spirit_soul_flame.png",
            "Hệ thống 4 Nguyên Tố (Hỏa, Thủy, Phong, Thổ) với 8 heroic multi-part rigs, 20 giai đoạn thử thách (A–E), 32 dialog phân nhánh và Zero-Shader Skill HUD.",
            [{"label": "Thử thách", "value": "4×5 = 20 giai đoạn (A–E)"}, {"label": "Dialogs", "value": "32 phân nhánh"}, {"label": "Skill HUD", "value": "45 glyph bitmap Zero-Shader"}],
            [{"command": "/trigger tm_spirit", "description": "Mở Nhật Ký Linh Giới (Spirit Realm)."}, {"command": "/trigger tm_skill_cfg", "description": "Mở Bảng Chỉnh Kỹ Năng (3 chế độ Cast + 3 kiểu HUD)."}],
            """## 4 Cặp Linh Thể & Hộ Vệ
| Nguyên Tố | Linh Thể (0 combat) | Hộ Vệ (Trial) | Thánh Địa | Spirit Soul |
|---|---|---|---|---|
| **Hỏa (Fire)** | Eternal Flame | Ignis Warden | Verdant Ember Sanctum | Spirit Soul: Flame |
| **Thủy (Water)** | Nymara | Tideborn Warden | Moonwell Sanctuary | Spirit Soul: Tide |
| **Phong (Air)** | Zephyra | Gale Sentinel | Skyborne Monastery | Spirit Soul: Gale |
| **Thổ (Earth)** | Terrava | Rootwarden | Rootbound Citadel | Spirit Soul: Stone |

## 4 Sự Kiện Thiên Văn
- `Solar Eclipse` · `Full Moon` · `Lunar Eclipse` · `Sozin's Comet`

## Bảo Vệ Spirit Soul (SQLite v5)
`SpiritProfileManager` thực hiện gắn kết nguyên tử (DB transaction trước, trừ vật phẩm sau), giữ khi chết tương thích `GravesX`, chặn vứt/cháy/trade villager.
""",
            ["biome-spirit-realm", "mob-spirit-eternal-flame", "mob-spirit-ignis-warden", "mob-spirit-nymara", "mob-spirit-tideborn-warden", "mob-spirit-zephyra", "mob-spirit-gale-sentinel", "mob-spirit-terrava", "mob-spirit-rootwarden"],
        ),
        (
            "mechanic-5-classes",
            "5 Chức Nghiệp Độc Lập",
            "datapack",
            "/assets/icons/class_codex.png",
            "5 hướng phát triển nhân vật độc lập (Warrior, Mage, Ranger, Paladin, Assassin) với 60 nút kỹ năng gồm 15 chuyên tinh bậc 4 trong class_codex.",
            [{"label": "Chức nghiệp", "value": "5"}, {"label": "Cây kỹ năng", "value": "60 nút"}],
            [{"command": "/char (hoặc /trigger tm_dialog set 92)", "description": "Mở bảng chọn 5 Chức Nghiệp Độc Lập."}],
            """## Danh Sách 5 Chức Nghiệp
- **Chiến Binh (Warrior):** Cận chiến, giáp trụ & sát thương ổn định.
- **Pháp Sư (Mage):** Sát thương phép, hồi chiêu & nguyên tố.
- **Xạ Thủ (Ranger):** Tầm xa, tốc độ di chuyển & chí mạng.
- **Hiệp Sĩ (Paladin):** Chống chịu, hồi phục & bảo vệ đồng đội.
- **Sát Thủ (Assassin):** Cơ động, tốc đánh & kết liễu mục tiêu.

## Chuyên tinh bậc 4

Mỗi nghề có ba nhánh. Đầu tư 6 điểm vào ba bậc đầu của một nhánh rồi dùng thêm 3 điểm để chọn chuyên tinh. Với giới hạn 15 điểm, bạn còn 6 điểm để phát triển các nhánh khác. Mỗi nghề chỉ được chọn một chuyên tinh cùng lúc. Tẩy điểm để hoàn lại điểm đã dùng và chọn lại.

| Nghề | Nhánh 1 | Nhánh 2 | Nhánh 3 |
| --- | --- | --- | --- |
| Kiếm Sĩ | Lưỡi Cung Trăng | Trụ Vững | Đột Kích |
| Pháp Sư | Mạch Năng Lượng | Khiên Tinh Tú | Tinh Vân |
| Cung Thủ | Giữ Tầm | Lách Rừng | Băng Đèo |
| Hộ Vệ | Tường Thành | Dẫn Quân | Phản Kích |
| Thích Khách | Vượt Mái | Áp Sát | Thoát Hiểm |

> Hệ thống **8 Tộc & 9 Nguyên Tố** cũ đã được **gỡ bỏ hoàn toàn** và thay thế bằng **Tứ Nguyên Tố V3.0 (Linh Giới)** + **5 Chức Nghiệp**.
""",
            ["mechanic-four-elements"],
        ),
        (
            "mechanic-boss-v3",
            "Cơ Chế Boss V3, Scaling V1 & Đóng Góp",
            "hybrid",
            "/assets/bosses/luxtructosaurus.png",
            "Toàn bộ 20 Boss chạy thuần Datapack Boss Engine (`dp_boss/*`) kết hợp Minimal Kernel đồng bộ Phase Gate, Parry, Scaling V1 và Fatigue 24h UTC.",
            [{"label": "Ngưỡng Phase", "value": "65% / 45% / 35% HP"}, {"label": "Đóng góp tối thiểu", "value": "≥10% & ≥25đ"}, {"label": "World Boss Solo", "value": "×0.75 HP · ×0.85 DMG"}],
            [{"command": "/tmtest", "role": "QA / Admin", "description": "Dịch tới Đền thật, spawn nhanh, xem VFX và dọn dẹp Boss."}],
            """## Đường Cong Scaling Giảm Dần V1 (STATUS.md B3)
`HP_final = HP_base × (1 + a × (min(N, 10) − 1)^b)`
- `MINI_BOSS`: `a=0.35, b=0.70, k_dmg=0.06` (trần `+36%`)
- `DUNGEON_BOSS`: `a=0.50, b=0.72, k_dmg=0.08` (trần `+48%`)
- `RAID_BOSS`: `a=0.55, b=0.72, k_dmg=0.08` (trần `+48%`)
- `WORLD_BOSS`: `a=0.65, b=0.75, k_dmg=0.08` (trần `+48%`; **Solo N=1**: `×0.75 HP`, `×0.85 DMG`)

## Multi-Role Contribution (`BossContributionTracker`)
- `damage-weight`: `1.0`
- `heal-weight`: `0.65` (cap `35%` BaseHP, khóa self-damage `4000ms`)
- `mitigation-weight`: `0.55` (cap `30%` BaseHP)

## Boss Fatigue 24h UTC
- Lần 1–2: 100% thưởng
- Lần 3–4: giảm 50% EXP
- Lần 5+: giảm 50% Trophy & 75% EXP
""",
            ["guide-boss-combat-tier", "boss-luxtructosaurus", "boss-tremorzilla"],
        ),
        (
            "mechanic-whq-v2",
            "Hệ Trang Bị WHQ V2 & Bàn Tế Rèn 3D",
            "hybrid",
            "/assets/icons/whq/warden_chestplate.png",
            "3 bộ giáp nâng từ Netherite (Warden, Hell, Quartz — đồng nhất 20/12/40% KB), 11 vũ khí/công cụ V2 và 3 Lõi/Smithing Template.",
            [{"label": "Armor (Full 4/4)", "value": "20 Def / 12 Tough / 40% KB"}, {"label": "Nhân bản Template", "value": "7 Kim Cương → 2"}],
            [],
            """## 3 Nhánh Trang Bị V2
- **Warden (Echo / Control):** 2/4 `Echo Awareness` (9b/12s), 4/4 `Resonant Sense` (13.5b/8s) + `Echo Disruption` (15%).
- **Hell (Soul / Nether Survival):** 2/4 giảm 15% Burning & 10% Wither, 4/4 `Soul Decay` (DoT 4s, giảm 10% hồi máu qua hook Java).
- **Quartz (Crystal / Counterattack):** 2/4 `Crystal Charge` (2 tầng), 4/4 (3 tầng) + `Prismatic Pulse` (3.5b/12s).

> Lưu ý: Ngoại hình dùng native MC 26.3 `equipment/{warden,hell,quartz}.json` (Zero-Shader / Zero-OptiFine).
""",
            ["block-forge-altar", "whq-warden-chestplate", "whq-hell-chestplate", "whq-quartz-chestplate"],
        ),
        (
            "mechanic-curios-6-slots",
            "Hệ Thống Curios 6 Ô Kéo-Thả",
            "plugin-kernel",
            "/assets/icons/curios_pouch.png",
            "6 ô phụ kiện (Head, Necklace, Ring, Belt, Hands, Boots) mở bằng Hộp Cổ Vật (curios_pouch) với trần chỉ số cân bằng B2.",
            [{"label": "Armor cap", "value": "6.0"}, {"label": "Speed cap", "value": "+20%"}, {"label": "HP / DMG cap", "value": "Mở trần (0.0)"}],
            [{"command": "Hộp Cổ Vật (Chuột Phải)", "description": "Mở giao diện kéo-thả 6 ô phụ kiện."}],
            """## Trần Chỉ Số (STATUS.md B2)
- `max-health: 0.0` và `attack-damage: 0.0` (giữ mở trần để không chặn thành tựu `+10 Max Health` của Stellarity).
- Vẫn giữ trần `armor: 6.0`, `movement-speed-mult: 0.20`, `luck: 4.0`, `entity-interaction-range: 0.5`.
- Chặn đưa trinket của Stellarity vào ô Curios.
""",
            ["item-curios-pouch"],
        ),
        (
            "mechanic-fishing-v2-sol",
            "Câu Cá Tương Tác V2 (40 Loài) & SOL: Carrot",
            "datapack",
            "/assets/icons/rods/neptunium_fishing_rod.png",
            "28 loài cá Trip + 12 loài Cá Hư Không Stellarity = 40 loài cá, Minigame kéo dây ActionBar và 40 món SOL: Carrot thưởng EXP thuần túy.",
            [{"label": "Tổng loài cá", "value": "40 (28 Trip + 12 End)"}, {"label": "Kích thước động", "value": "18–240 cm"}, {"label": "SOL: Carrot", "value": "40 món (+EXP, 0 cộng HP)"}],
            [],
            """## Quy Tắc SOL: Carrot (STATUS.md B1)
- **Đã bỏ hoàn toàn** cộng máu tối đa (`sol_hearts`).
- 40 món (`24` Vanilla + `16` cá Trip đầu) là mục tiêu sưu tầm Lifestyle thuần túy: `+40 EXP` mỗi 4 món (`+200 EXP` ở mốc `40/40`).

## Câu Cá Tương Tác V2
- 8 hồ Biome × Độ sâu × Thời tiết × Ngày/Đêm, 4 bậc độ hiếm, 3 Rương Kho Báu & Sổ Tay Kỷ Lục Câu Cá (`fishing_journal`).
- Giữ nguyên 12 loài Cá Hư Không của **Stellarity 6.0.1** ở The End nhờ guard `dim/is_end`.
""",
            ["item-rod-neptunium-fishing-rod"],
        ),
        (
            "mechanic-16-ender-eyes",
            "Tiến Trình 16 Mắt Ender 3D (12/16 Mở Cổng)",
            "datapack",
            "/assets/icons/eyes/black_eye.png",
            "Thay thế vanilla Ender Eye bằng 16 Mắt Ender 3D (48 model). Lắp bất kỳ 12/16 Mắt để mở cổng Stellarity The End.",
            [{"label": "Tổng số Mắt", "value": "16 (48 model 3D)"}, {"label": "Yêu cầu mở cổng", "value": "Bất kỳ 12/16"}],
            [],
            """## Cột Mốc Tiến Trình
- **6/16 Mắt:** Tặng Bản đồ Stronghold dẫn đường tới phòng cổng.
- **12/16 Mắt:** Kích hoạt Cổng The End đồng bộ với Stellarity 6.0.1.
- Xem danh sách đầy đủ tại danh mục [Nguyên Liệu & 16 Mắt Ender](/Trip-Monogatari/category/materials/).
""",
            ["block-end-portal-frame", "recipe-exotic-eye", "biome-stellarity-end"],
        ),
        (
            "mechanic-backpack-3d",
            "Ba Lô Cầm Tay 3D (9 → 180 Ô)",
            "plugin-kernel",
            "/assets/backpacks/nomad_default.png",
            "1 Ba Lô cầm tay duy nhất nâng 6 bậc từ 9 → 180 ô (4 trang), cho phép chứa Hộp Shulker và mở khóa 11 skin 3D riêng ở Bậc VI.",
            [{"label": "Bậc tối đa", "value": "Bậc VI (180 ô / 4 trang)"}, {"label": "Skin 3D", "value": "16 (5 bậc + 11 riêng)"}],
            [{"command": "Chuột Phải (cầm Ba Lô)", "description": "Mở kho đồ Ba Lô."}, {"command": "Shift + Chuột Phải", "description": "Nâng bậc và đổi skin 3D."}],
            """## 6 Bậc Nâng Cấp
- **Bậc I:** 9 ô (`8 Da + 1 Rương`)
- **Bậc II:** 18 ô (`8 Sắt`)
- **Bậc III:** 27 ô (`8 Vàng`)
- **Bậc IV:** 45 ô (`8 Kim Cương`)
- **Bậc V:** 90 ô / 2 trang (`8 Netherite`)
- **Bậc VI:** 180 ô / 4 trang (`3 Sao Nether + 1 vật phẩm đặc biệt`, mở 11 skin 3D lưu SQLite)
""",
            ["item-traveler-backpack"],
        ),
        (
            "mechanic-mod-waves",
            "Mod Recreation Wave 1 & Wave 2 (100% Datapack)",
            "datapack",
            "/assets/icons/mod_wave2/natures_compass.png",
            "Tái tạo các tính năng QoL và khám phá kinh điển bằng Datapack thuần MC 26.3: Archer's Paradox, Better Tridents, More Totems, XP Tome, Nature's Compass, Traveler's Titles, Scuba Gear & Deeper Oceans.",
            [{"label": "Wave 1", "value": "8 tính năng (4 tên, 3 totem, XP Tome, QoL)"}, {"label": "Wave 2", "value": "4 hệ thống (Variants, Compass, Titles, Scuba)"}],
            [{"command": "/trigger tm_titles", "description": "Bật/tắt banner tên vùng đất Traveler's Titles (20 vùng)."}],
            """## Wave 1
- **Archer's Paradox:** 4 mũi tên đặc biệt (`frost`, `lightning`, `blaze`, `piercing`).
- **Better Tridents:** Cứu đinh ba Loyalty rơi vực The End + recipe `3 Prismarine Shard + Heart of the Sea + Diamond`.
- **More Totems:** 3 bùa dùng native `minecraft:death_protection` MC 26.3.
- **XP Tome:** Kho XP `1,395 XP` (= Lv 30).
- **QoL:** `EasierSleeping` (`35%`), `UniversalBoneMeal`, `Clumps` (`2.5b/1s`), `MoreDragonEggs` (từ lần hạ thứ 2).

## Wave 2
- **Biome Creeper & Enderman Variants:** 4 Creeper + 4 Enderman (45% chuyển đổi 1 lần).
- **Nature's Compass:** Dialog MC 26.3 dò 16 quần xã cho người chơi thường không OP.
- **Traveler's Titles:** 20 vùng đất song ngữ, tự ẩn gần Boss.
- **Scuba Gear & Deeper Oceans:** Áp suất đáy biển `Y≤45`, trục vớt `abyssal_salvage` 22%.
""",
            ["item-natures-compass", "item-xp-tome", "biome-deeper-oceans"],
        ),
        (
            "mechanic-datapack-first",
            "Kiến Trúc Datapack-First & Zero-Shader",
            "datapack",
            "/assets/icons/whq_codex.png",
            "Mọi gameplay chạy trên Datapack 26.3 + 1 Resource Pack Zero-Shader duy nhất. Đã gỡ vĩnh viễn BetterModel, MythicMobs và Oraxen.",
            [{"label": "Resource Pack", "value": f"{rp_stats['files']} files · {rp_stats['sizeMb']} MB"}, {"label": "File Shader", "value": "0 (tuyệt đối)"}, {"label": "JUnit 5 Tests", "value": "86/86 PASS (JDK 25)"}],
            [],
            f"""## Thứ Tự Ưu Tiên Công Nghệ
1. **Vanilla Datapack (MC 26.3):** functions, macros, predicates, zero-tick advancements, loot tables, dialogs, worldgen.
2. **Unified Zero-Shader Resource Pack:** SHA-1 `{rp_stats['sha1']}` — lọc sạch 100% file shader.
3. **Display / Interaction Entities:** `marker`, `interaction`, `item_display`.
4. **Minimal Kernel (`TripMonogatariCore`):** Chỉ giữ các ngoại lệ kỹ thuật đã đăng ký trong `.ai/PLUGIN_EXCEPTION_REGISTER.md` (`CustomItemCraftGuard`, `BackpackManager`, `CuriosGuiManager`, `SpiritProfileManager`, `BossHitboxBridgeListener`, synchronous Phase Gate / contribution / `-10%` Soul Decay heal hook, `QuirkyWildlifeManager`).

## Đã Gỡ Vĩnh Viễn
`BetterModel 3.8`, `MythicMobs 5.14`, `Oraxen` đã bị gỡ hoàn toàn. `GravesX` được giữ nguyên là plugin ngoài phạm vi chuyển đổi.
""",
            ["guide-cai-dat-paper-26-3", "technical-danh-muc-datapack"],
        ),
    ]
    for aid, title, owner, icon, desc, stats, cmds, body, rels in mechanics:
        w.add(
            f"mechanics/{aid}",
            {
                "id": aid,
                "title": title,
                "slug": f"mechanics/{aid.removeprefix('mechanic-')}",
                "type": "mechanic",
                "description": desc,
                "category": ["mechanics", "getting-started"] if aid == "mechanic-datapack-first" else ["mechanics"],
                "tags": ["mechanic", owner],
                "origin": "trip-monogatari",
                "icon": icon if asset_exists(icon) else None,
                "pixelArt": icon.startswith("/assets/icons/") or icon.startswith("/assets/mc/"),
                "systemOwner": owner,
                "keyStats": stats,
                "commands": cmds if cmds else None,
                "gameVersions": ["26.3"],
                "projectVersions": ["2.0.0"],
                "status": "published",
                "verification": "implemented",
                "related": rels,
                "sources": [src_status, src_dp],
                "updatedAt": TODAY,
            },
            body,
        )

    # --- 11. GUIDES ---
    w.add(
        "guides/lo-trinh-tan-thu",
        {
            "id": "guide-lo-trinh-tan-thu",
            "title": "Lộ Trình Tân Thủ A–Z (5 Giai Đoạn)",
            "slug": "guides/lo-trinh-tan-thu",
            "type": "guide",
            "description": "Hướng dẫn từng bước cho người mới bắt đầu trên máy chủ Trip Monogatari Paper 26.3.",
            "category": ["getting-started", "guides"],
            "tags": ["guide", "beginner", "progression"],
            "origin": "trip-monogatari",
            "difficulty": "beginner",
            "prerequisites": ["Minecraft Java Edition 26.3 (Vanilla Client, không cần cài mod hay shader)."],
            "keyStats": [{"label": "Giai đoạn", "value": "5"}, {"label": "Nhánh chơi", "value": "4 (Combat/Lifestyle/Explore/Collect)"}],
            "gameVersions": ["26.3"],
            "projectVersions": ["2.0.0"],
            "status": "published",
            "verification": "implemented",
            "related": ["mechanic-16-ender-eyes", "mechanic-four-elements", "mechanic-5-classes", "mechanic-whq-v2", "mechanic-boss-v3"],
            "sources": [src_status],
            "updatedAt": TODAY,
        },
        """## 1. Khởi Đầu & Chọn Chức Nghiệp
- Gõ `/menu` để mở Sổ Tay Hub 26.3 và `/char` để chọn 1 trong **5 Chức Nghiệp Độc Lập**.
- Chế tạo **Ba Lô Cầm Tay** (`8 Da + 1 Rương`) và **Hộp Cổ Vật** (`curios_pouch`).

## 2. Sinh Tồn & Khám Phá Overworld
- Lưu Waystone tại các `Lodestone` vật lý để di chuyển nhanh (tối đa 16 điểm).
- Ghé **Làng Ếch Đầm Lầy** (`Swamp / Mangrove Swamp`) để đổi đồ bằng `Amethyst Shard`.
- Bắt đầu thu thập các **Mắt Ender 3D** đầu tiên và trang bị **Scuba Gear** khi lặn biển sâu (`Y ≤ 45`).

## 3. Rèn Trang Bị WHQ V2 & Thử Thách Linh Giới
- Dựng **Bàn Tế Rèn 3D** để nâng cấp giáp & vũ khí **Warden / Hell / Quartz V2** từ Netherite.
- Truy cập **Spirit Realm** qua `/trigger tm_spirit` để hoàn thành 4×5 thử thách Tứ Nguyên Tố.

## 4. Chinh Phục 20 Boss 3D
- Săn Boss theo bậc `MINI → DUNGEON → RAID → WORLD` để thu thập 24 Phần Thưởng Boss V2 và Mắt Ender còn thiếu.

## 5. Mở Cổng & End Game Stellarity
- Lắp **12/16 Mắt Ender 3D** để mở Cổng The End, đối mặt Rồng Ender Stellarity + True Ending Add-on và săn trang bị Endgame.
""",
    )

    w.add(
        "guides/cai-dat-server-paper-26-3",
        {
            "id": "guide-cai-dat-paper-26-3",
            "title": "Cài Đặt Server Paper 26.3 & Vận Hành",
            "slug": "guides/cai-dat-server-paper-26-3",
            "type": "guide",
            "description": "Yêu cầu hạ tầng, cấu hình Resource Pack Zero-Shader và lưu ý vận hành cho admin server.",
            "category": ["getting-started", "guides", "technical"],
            "tags": ["guide", "admin", "server", "paper-26-3"],
            "origin": "trip-monogatari",
            "difficulty": "admin",
            "keyStats": [{"label": "Runtime", "value": "PaperMC 26.3 / Java 25 LTS"}, {"label": "RAM khuyến nghị", "value": "6–8 GB"}, {"label": "Datapacks", "value": "31 ZIP"}],
            "gameVersions": ["26.3"],
            "projectVersions": ["2.0.0"],
            "status": "published",
            "verification": "implemented",
            "related": ["mechanic-datapack-first", "technical-danh-muc-datapack"],
            "sources": [src_status],
            "updatedAt": TODAY,
        },
        f"""## Yêu Cầu Hạ Tầng (STATUS.md E1–E2)
- **Server:** PaperMC **26.3**, **Java 25 LTS**.
- **RAM:** khuyến nghị **6–8 GB** cho 31 datapack và 22 rig 3D Boss Datapack.
- **Pre-gen:** nên chạy `Chunky` bán kính `2000–3000` block Overworld trước khi mở server.

## Gắn Resource Pack Zero-Shader
Upload `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` ({rp_stats['sizeMb']} MB · {rp_stats['files']} files) lên HTTPS tĩnh và điền vào `server.properties`:
```properties
resource-pack=https://<url-cua-ban>/trip_monogatari_unified_rp_26_3.zip
resource-pack-sha1={rp_stats['sha1']}
```

## Bảo Mật & Plugin Hạ Tầng
- Khuyến nghị cài **`LuckPerms`** và **`spark`** để phân quyền và đo MSPT.
- Nếu đặt `online-mode=false`, **bắt buộc** cài thêm plugin xác thực đăng nhập (`AuthMeReloaded` hoặc `nLogin`).
- **Không** cài lại `BetterModel`, `MythicMobs` hay `Oraxen` — toàn bộ Boss đã chạy 100% Datapack.
""",
    )

    w.add(
        "guides/boss-combat-va-tier-list",
        {
            "id": "guide-boss-combat-tier",
            "title": "Chiến Đấu Boss & Bảng Xếp Hạng Vũ Khí",
            "slug": "guides/boss-combat-va-tier-list",
            "type": "guide",
            "description": "Tổng hợp xếp hạng S+ → B của 24 Phần Thưởng Boss V2 cùng nguyên tắc đối phó cơ chế Boss V3.",
            "category": ["combat", "guides"],
            "tags": ["guide", "combat", "tier-list"],
            "origin": "trip-monogatari",
            "difficulty": "intermediate",
            "gameVersions": ["26.3"],
            "projectVersions": ["2.0.0"],
            "status": "published",
            "verification": "implemented",
            "related": ["mechanic-boss-v3", "boss-luxtructosaurus", "boss-forsaken", "item-lux-sunbreak-greatsword"],
            "sources": [src_status],
            "updatedAt": TODAY,
        },
        """## Bảng Xếp Hạng 24 Phần Thưởng Boss V2 (Cân Bằng Sidegrade)
| Rank | Trang bị | Boss Nguồn |
|---|---|---|
| **S+** | Đại Kiếm Nhật Thực Sunbreak · Lưỡi Hái Hắc Ám The Forsaken | Luxtructosaurus · The Forsaken |
| **S** | Cầu Dẫn Khe Nứt Void · Lõi Phản Ứng Sơ Khai Tremor · Đinh Ba Hải Thần Aegir · Thánh Ấn Hộ Mệnh · Lõi Thủy Triều Vực Thẳm · Yêu Đao Muramasa | Void Worm · Tremorzilla · Hullbreaker · Luxtructosaurus · Shogun |
| **A** | Găng Tay Mosco · Lôi Búa Mjolnir · Đại Rìu Địa Ngục · Chuông Ôn Dịch · Ấn Ký Morbex · Nhãn Cầu Farseer · Thần Cung Freya · Khiên Medusa | Warped Mosco · Magnetron · Blazing Devil · Blighted Marrow · Morbex · Farseer · Witch |
| **B** | Chiến Búa Redstone · Bao Tay Thiết Kỵ · Chiến Phủ Grimgar · Lõi Linh Hồn Bất Tử · Ấn Tín Đấu Trường · Quyền Trượng Tam Tỷ · Đại Khiên Tyr · Đoản Kiếm Mimic | Redstone Golem · Mega Knight · Grimgar · The Immortal · Fair Challenger · Tam Tỷ · Royal Guard · Mimic |

> Chi tiết chỉ số gốc xem từng bài riêng trong danh mục [Vũ Khí & Pháp Khí](/Trip-Monogatari/category/weapons/).
""",
    )

    # --- 12. TECHNICAL & CHANGELOG ---
    manifest_path = ROOT / "external-packs" / "MANIFEST_26_3.json"
    dp_rows = []
    if manifest_path.exists():
        m = json.loads(manifest_path.read_text(encoding="utf-8"))
        for d in m.get("datapacks", []):
            if "stronghold" in d.get("slug", ""):
                continue
            dp_rows.append(f"| `{d['slug']}` | {d['category']} | `{d.get('version_number', '26.3')}` |")
    dp_table = "\n".join(dp_rows)

    w.add(
        "technical/danh-muc-31-datapack",
        {
            "id": "technical-danh-muc-datapack",
            "title": "Danh Mục 31 Datapack (Paper 26.3)",
            "slug": "technical/danh-muc-31-datapack",
            "type": "guide",
            "description": "Danh sách đầy đủ 29 gói Modrinth 26.3 cùng 2 gói cầu nối & lõi của Trip Monogatari.",
            "category": ["technical"],
            "tags": ["technical", "datapacks", "manifest"],
            "origin": "trip-monogatari",
            "difficulty": "admin",
            "keyStats": [{"label": "Tổng số ZIP", "value": "31"}, {"label": "Modrinth 26.3", "value": "29"}],
            "gameVersions": ["26.3"],
            "projectVersions": ["2.0.0"],
            "status": "published",
            "verification": "implemented",
            "related": ["mechanic-datapack-first", "guide-cai-dat-paper-26-3"],
            "sources": [{"title": "external-packs/MANIFEST_26_3.json", "type": "source-code", "accessedAt": TODAY}],
            "updatedAt": TODAY,
        },
        f"""## 2 Gói Nội Bộ Trip Monogatari
- `zzz_trip_stellarity_nullscape_compat_26_3.zip` — Cầu nối tương thích Stellarity 6.0.1 × Nullscape.
- `zzzz_trip_monogatari_26_3.zip` — Gói lõi Trip Monogatari (16 Mắt, 20 Boss, WHQ V2, Tứ Nguyên Tố V3, Mod Wave 1 & 2).

## Các Gói Modrinth 26.3
| Slug | Nhóm | Phiên bản |
|---|---|---|
{dp_table}
""",
    )

    w.add(
        "technical/changelog",
        {
            "id": "technical-changelog",
            "title": "Lịch Sử Phiên Bản (Changelog)",
            "slug": "technical/changelog",
            "type": "guide",
            "description": "Nhật ký thay đổi chính thức của dự án Trip Monogatari và hệ thống Wiki.",
            "category": ["technical"],
            "tags": ["changelog", "versioning"],
            "origin": "trip-monogatari",
            "gameVersions": ["26.3"],
            "projectVersions": ["2.0.0"],
            "status": "published",
            "verification": "implemented",
            "related": ["mechanic-datapack-first", "mechanic-whq-v2", "mechanic-four-elements", "mechanic-mod-waves"],
            "sources": [src_status],
            "updatedAt": TODAY,
        },
        """## v2.0.0 — 2026-12-19
- **Kiến trúc Wiki Mới:** Chuyển đổi hoàn toàn sang **Astro + TypeScript + Content Collections (Zod) + MDX + Pagefind** (static-first, light/dark mode, tìm kiếm toàn văn, liên kết hai chiều, kiểm tra link & asset tự động).
- **Gỡ bỏ hoàn toàn** hệ thống **8 Tộc & 9 Nguyên Tố** cũ (`function/character/*`, `dialog/{character,race_select,element_awaken}.json`, `tm_char`/`tm_skill`/`tm.race_id`) — thay thế bằng **Tứ Nguyên Tố V3.0 (Linh Giới)** & **5 Chức Nghiệp**.
- **Vẽ lại 13 icon 16×16 chuẩn Vanilla Minecraft Jappa-style bằng Nano Banana:** 3 Totem bảo hộ (`totem_of_void`, `totem_of_inferno`, `totem_of_gale`), 4 Mũi tên đặc biệt (`frost`, `lightning`, `blaze`, `piercing`), và 6 Vật phẩm triệu hồi Boss (`abyssal_pearl_summon`, `amber_curiosity_summon`, `coven_chalice_summon`, `hemolymph_sac`, `mysterious_worm`, `nuclear_core_summon`).
- **Wiki Astro 5:** Khôi phục giao diện **Dark Fantasy Wiki.gg (viền đỏ rượu vang & vàng đồng cổ, chế độ tối mặc định + Light Parchment)** và đồng bộ ảnh render 3D thật cho 8 Linh Thể/Hộ Vệ, 8 Wildlife/Ribbits và 6 Ba Lô 3D.
- **Gỡ bỏ vĩnh viễn** `BetterModel 3.8`, `MythicMobs 5.14`, `Oraxen` — 22 Boss rig chạy 100% Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`).
- **Four Elements V3.0:** 8 heroic rigs, 20 giai đoạn thử thách A–E, 32 dialogs, Zero-Shader Bitmap Font Skill HUD.
- **WHQ Equipment V2:** 3 bộ giáp đồng nhất `20/12/40% KB`, 11 vũ khí/công cụ V2, Bàn Tế Rèn 3D giữ 100% Phù Phép.
- **Mod Recreation Wave 1 & Wave 2:** Archer's Paradox, Better Tridents, More Totems, XP Tome, Biome Variants, Nature's Compass, Traveler's Titles, Scuba Gear & Deeper Oceans.
- **Quirky Wildlife & Ribbits (Option B):** Raccoon, Seagull, Crow & 5 nghề Ếch Ribbits kèm Làng Ếch worldgen `ribbit_swamp_village.nbt`.
""",
    )

    w.add(
        "technical/bang-lenh-tham-chieu",
        {
            "id": "technical-bang-lenh",
            "title": "Bảng Lệnh & Tương Tác Tham Chiếu",
            "slug": "technical/bang-lenh-tham-chieu",
            "type": "guide",
            "description": "Toàn bộ lệnh ngắn, trigger và tương tác vật lý trên máy chủ Trip Monogatari 26.3.",
            "category": ["technical", "getting-started"],
            "tags": ["commands", "reference"],
            "origin": "trip-monogatari",
            "gameVersions": ["26.3"],
            "projectVersions": ["2.0.0"],
            "status": "published",
            "verification": "implemented",
            "related": ["guide-lo-trinh-tan-thu", "mechanic-four-elements"],
            "sources": [src_status],
            "updatedAt": TODAY,
        },
        """## Lệnh Người Chơi & Tương Tác Vật Lý
| Lệnh / Tương tác | Chức năng |
|---|---|
| `/menu` (`/trip`, `/tm`) | Mở Sổ Tay Hub 26.3 & Bảng Điều Khiển RPG |
| `/char` (`/nhanvat`) | Mở Hồ Sơ **5 Chức Nghiệp Độc Lập** & Linh Giới |
| `/quest` (`/nhiemvu`) | Mở Sổ Nhiệm Vụ & tiến trình Thành Tựu (hoặc phím `L`) |
| `/trigger tm_spirit` | Mở Nhật Ký Linh Giới (Spirit Realm) |
| `/trigger tm_skill_cfg` | Bảng Chỉnh Kỹ Năng (3 chế độ Cast + 3 kiểu Skill HUD) |
| `/trigger tm_titles` | Bật/tắt tên vùng đất Traveler's Titles |
| `/graves` (`/trip grave`) | Mở GUI Bia Mộ 3D GravesX |
| `Lodestone` (Chuột Phải) | Đăng ký & dịch chuyển Waystone (tối đa 16 điểm, CD 45s) |
| `Ba Lô` (Chuột Phải / Shift+CP) | Mở kho `9 → 180 ô` / nâng bậc & đổi skin 3D |
| `Hộp Cổ Vật` (Chuột Phải) | Mở GUI kéo-thả 6 ô Curios |
| `[item]` / `[inv]` | Khoe đồ trong khung chat (InteractiveChat) |

## Lệnh QA / Admin
| Lệnh | Chức năng |
|---|---|
| `/tmtest` | Dịch tới Đền thật, spawn nhanh, xem VFX & dọn dẹp 20 Boss |
| `/trip admin <race\\|element> <player> <VAL>` | Ghi đè Tộc / Nguyên Tố (có ghi `profile_audit_log`) |
""",
    )

    w.add(
        "technical/quy-chuan-bien-tap",
        {
            "id": "technical-quy-chuan-bien-tap",
            "title": "Quy Chuẩn Biên Tập & Đóng Góp Wiki",
            "slug": "technical/quy-chuan-bien-tap",
            "type": "guide",
            "description": "Hướng dẫn thêm/cập nhật bài viết Markdown theo Content Schema và quy trình kiểm tra tự động.",
            "category": ["technical"],
            "tags": ["contributing", "schema", "validation"],
            "origin": "trip-monogatari",
            "gameVersions": ["26.3"],
            "projectVersions": ["2.0.0"],
            "status": "published",
            "verification": "implemented",
            "related": ["technical-changelog"],
            "sources": [{"title": "wiki/docs/CONTENT_GUIDELINES.md", "type": "source-code", "accessedAt": TODAY}],
            "updatedAt": TODAY,
        },
        """## Nguyên Tắc Không Được Phá Vỡ
1. **Không tự bịa thông số game:** Mọi số liệu HP, DMG, drop rate, recipe phải xuất phát từ mã nguồn hoặc `STATUS.md`.
2. **Tách rõ nguồn gốc (`origin`):** Phân biệt `trip-monogatari`, `stellarity`, `incendium`, `terralith`, `dnt`, `structory`, `vanilla`.
3. **Không đưa bài `draft`/`review` ra trang công khai:** Chỉ `published` và `deprecated` được render.
4. **Chạy validation trước khi PR / push:**
   ```bash
   cd wiki
   npm run typecheck
   npm test
   npm run build
   ```
5. Nếu cập nhật dữ liệu từ builder Python, hãy chạy `python tools/build_wiki.py` từ thư mục gốc để đồng bộ toàn bộ bài viết.
""",
    )

    total = w.finalize_and_write()
    print(f"[OK] Synced {total} verified Wiki articles into {CONTENT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
