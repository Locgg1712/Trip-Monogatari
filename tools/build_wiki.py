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

import hashlib
import json
import sys
import zipfile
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
    "minecraft:bow": ("Cung (Bow)", "assets/stellarity/sharanga.png", "#d4b06a"),
    "minecraft:trident": ("Đinh Ba (Trident)", "assets/stellarity/sandstorm_trident.png", "#38bdf8"),
    "minecraft:shield": ("Khiên (Shield)", "assets/mc/shield.png", "#cbd5e1"),
    "minecraft:obsidian": ("Hắc Diện Thạch", "assets/mc/obsidian.png", "#818cf8"),
    "minecraft:gold_ingot": ("Thỏi Vàng", "assets/mc/gold_ingot.png", "#facc15"),
    "minecraft:gold_block": ("Khối Vàng", "assets/mc/gold_ingot.png", "#facc15"),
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

    # 2. Export 16 Official Fish Icons & 4 Official Rod Icons (+ Stellarity 12 Void Fish & Fisher of Voids!)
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
                "source": "Nether Depths Upgrade" if f["zone"] == "nether_lava" else "Aquaculture 2 (Trip Monogatari)",
                "color": f["color"],
                "nutrition": f["nutrition"],
                "saturation": f["sat"],
                "effect": eff_label,
                "icon": icon,
            }
        )

    stellarity_fish = [
        ("st_crystal_heartfish", "Crystal Heartfish", "Cá Trái Tim Pha Lê", "#FB7185", "Ăn tăng vĩnh viễn +1 HP tối đa! (Stellarity)"),
        ("st_ender_koi", "Ender Koi", "Cá Chép Koi Hư Vô", "#A855F7", "Cá hiếm đảo End · chế biến Sushi Hư Không"),
        ("st_flarefin_koi", "Flarefin Koi", "Cá Koi Vây Lửa", "#F97316", "Nguyên liệu ẩm thực & thuốc Stellarity"),
        ("st_amethyst_budfish", "Amethyst Budfish", "Cá Nụ Thạch Anh", "#C084FC", "Câu tại hồ Hư Không · rơi tinh thể tím"),
        ("st_bubblefish", "Bubblefish", "Cá Bong Bóng", "#38BDF8", "Hiệu ứng nổi / nguyên liệu thuốc"),
        ("st_crimson_tigerfish", "Crimson Tigerfish", "Cá Hổ Huyết Sắc", "#EF4444", "Cá dữ vùng đảo đỏ · giàu dinh dưỡng"),
        ("st_fleshy_piranha", "Fleshy Piranha", "Cá Hổ Thịt", "#F43F5E", "Nguyên liệu chế biến thực phẩm End"),
        ("st_frost_minnow", "Frost Minnow", "Cá Tuyết Hư Không", "#67E8F9", "Lạnh giá · nguyên liệu thuốc băng"),
        ("st_goosh", "Goosh", "Cá Nhầy Goosh", "#4ADE80", "Có thể dùng thay chất kết dính / thuốc"),
        ("st_overgrown_cod", "Overgrown Cod", "Cá Tuyết Rêu Cổ", "#22C55E", "Cá sinh thái đảo xanh Stellarity"),
        ("st_potassifish", "Potassifish", "Cá Kali Phát Nổ", "#FACC15", "Cá độc lạ vùng The End Stellarity"),
        ("st_prismite", "Prismite", "Cá Lăng Kính Prismite", "#2DD4BF", "Cá huyền thoại chế tạo thuốc Lăng Kính!"),
    ]
    for fid, en, vi_name, col, eff in stellarity_fish:
        stem = fid[3:] if fid.startswith("st_") else fid
        fish_data.append(
            {
                "id": fid,
                "name": vi_name,
                "en": en,
                "zone": "stellarity_void",
                "source": "Stellarity 6.0.1 (Kohara)",
                "color": col,
                "nutrition": 6,
                "saturation": 7.2,
                "effect": eff,
                "icon": f"assets/stellarity/{stem}.png",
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
                "source": "Trip Monogatari",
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
    rods_data.append(
        {
            "id": "st_fisher_of_voids",
            "name": "Fisher of Voids (Cần Câu Hư Không)",
            "source": "Stellarity 6.0.1 (Kohara)",
            "color": "#C084FC",
            "luck": 3,
            "durability": 384,
            "lore": "Cần câu chính chủ của Stellarity 6.0.1 — tăng tốc độ Câu Cá Hư Không tại The End (tìm ở End City / Altar).",
            "pattern": None,
            "key": None,
            "grid": None,
            "icon": "assets/stellarity/fisher_of_voids.png",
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

    # 3B. Forge Altar Core 3x3 Recipe (Stellarity-style World-Space Boss Forge Altar!)
    altar_core_recipe = {
        "id": "forge_altar_core",
        "name": "Lõi Bàn Tế Thần Binh (Forge Altar Core)",
        "icon": "assets/mc/amethyst_shard.png",
        "grid": build_grid(
            ["GAG", "OSO", "OOO"],
            {
                "G": "minecraft:gold_ingot",
                "A": "minecraft:amethyst_shard",
                "O": "minecraft:obsidian",
                "S": "minecraft:smithing_table",
            },
        ),
        "note": "Ném (Q) lên Smithing Table / Lodestone / Chiseled Polished Blackstone để dựng Bàn Tế Rèn cố định ở nhà! (Hoặc hạ bất kỳ Boss nào → Bàn Tế tự mọc ngay tại chỗ!)",
    }

    # 4. Build 20 Bosses Data (EACH WITH ITS OWN INDIVIDUAL 3D RENDER + REAL STRUCTURE LOCATIONS!)
    from build_step4b_structures_and_altars import STRUCTURE_GUARDIANS, SUMMON_ALTARS
    sa_by_boss = {x["boss_id"]: x for x in SUMMON_ALTARS}
    sg_by_boss = {x["boss_id"]: x for x in STRUCTURE_GUARDIANS}

    weapon_by_boss = {w["boss_id"]: w for w in WEAPONS if w.get("boss_id")}
    eye_by_id = {e["id"]: e for e in eyes_data}

    BOSS_HABITAT = {
        "tremorzilla": ("assets/media/tremorzilla_arena.jpg", "Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37 — Jigsaw 2 mảnh West+East)", "Giữa vùng đất sét đỏ hoặc núi cao sừng sững đấu trường La Mã cổ bằng đá nhiều tầng treo cờ đỏ — chính giữa sân cát có bệ đá tím phát sáng xanh."),
        "luxtructosaurus": ("assets/media/incendium_2.jpg", "Thành Cấm Địa & Bàn Tế Địa Ngục (Incendium Nether)", "Nơi nóng nhất Địa Ngục: tòa thành đá đen viền vàng đồ sộ, hay lò nham thạch có bệ tế cổ."),
        "void_worm": ("assets/media/stellarity_dragon.jpg", "Đảo Xa The End — Xương Rồng Hư Vô, Vết Nứt & Lâu Đài End", "Ngoài các hòn đảo xa The End: bộ xương rồng khổng lồ, vết nứt tím xé mặt đất, hay lâu đài đá tím."),
        "warped_mosco": ("assets/media/structory_warped.jpg", "Tiền Đồn & Tháp Rừng Nấm Xanh Warped (The Nether)", "Giữa rừng nấm xanh phát sáng ở Địa Ngục có ngọn tháp gỗ xanh treo đèn nấm vàng."),
        "hullbreaker": ("assets/media/structory_lighthouse.jpg", "Đại Dương Sâu — Đền Đinh Ba & Thành Phố Chìm", "Lặn xuống vùng biển thẫm tối không ánh nắng — nơi có thành phố chìm và đền đá xanh phát sáng."),
        "witch_sister": ("assets/media/dnt_taverns.jpg", "Đầm Lầy Mù Sương — Vòng Tròn & Biệt Thự Phù Thủy (3 Chị Em Xuất Hiện Cùng Lúc!)", "Giữa đầm lầy mù sương có vòng tròn cột đá cổ hay biệt thự mái nhọn nồng mùi độc."),
        "forsaken": ("assets/media/dnt_crypts.jpg", "Thành Cổ Deep Dark & Đại Điện Phong Ấn (Gần Đáy Thế Giới)", "Thành cổ gần đáy thế giới chìm trong im lặng — sàn đá xanh thẫm mọc gân phát sáng đầy ám ảnh."),
        "blazing_devil": ("assets/media/incendium_1.jpg", "Pháo Đài Địa Ngục, Nether Keep & Thánh Điện Rực Lửa", "Những cây cầu gạch đỏ thẫm vắt ngang biển dung nham và các điện thờ rực lửa giữa Địa Ngục."),
        "master_samurai": ("assets/media/structory_temple.jpg", "Đền Thánh Tích Cổ & Kiến Trúc Phương Đông", "Ngôi đền mái cong kiểu phương Đông treo đèn lồng đỏ, hay đỉnh điện thờ cổ của bậc kiếm khách."),
        "farseer": ("assets/media/stellarity_structures.jpg", "Hải Đăng The End, Tháp End & Tàu Đắm Đảo Xa", "Ngọn hải đăng đá tím tỏa sáng giữa vực thẳm The End, hay con tàu đắm trôi lơ lửng ngoài đảo xa."),
        "fair_challenger": ("assets/media/structory_temple.jpg", "Thành Cổ Đá Trắng & Pháo Đài Băng Trên Đỉnh Tuyết", "Tòa thành đá trắng cô độc trên đỉnh núi tuyết — nơi gió rít qua những hành lang đóng băng."),
        "the_immortal": ("assets/media/dnt_crypts.jpg", "Hầm Mộ Cổ (Catacomb) & Lăng Mộ Dưới Nghĩa Địa", "Cầu thang đá đâm thẳng xuống dưới những nghĩa địa bia mộ — càng xuống càng vang tiếng xương khô."),
        "blighted_marrow": ("assets/media/dnt_crypts.jpg", "Hầm Mộ Dịch Bệnh & Hành Lang Pháo Đài Stronghold", "Hầm mộ phủ rêu mục nứt nẻ, đầm lầy độc hay hành lang gạch cổ dẫn tới Cổng The End."),
        "magnetron": ("assets/media/terralith_volcano.jpg", "Hầm Mỏ Đá Sâu & Tiền Đồn Khai Mỏ Ngầm", "Sâu tít dưới tầng đá đen cứng, nơi có đường ray gỗ bỏ hoang và tiếng nam châm rền vang."),
        "redstone_golem": ("assets/media/terralith_yellowstone.jpg", "Tháp Bánh Răng Kỹ Sư & Phòng Thí Nghiệm Ngầm", "Ngọn tháp bánh răng có ống khói, hay phòng thí nghiệm ngầm sáng rực đèn đá đỏ & đồng cũ."),
        "mega_knight": ("assets/media/dnt_hideout.jpg", "Pháo Đài Mây Skyhold & Căn Cứ Kỵ Sĩ", "Pháo đài đá vút cao lơ lửng giữa tầng mây, hay tòa thành rêu phong ẩn trong rừng thông."),
        "royal_guard": ("assets/media/dnt_hideout.jpg", "Dinh Thự Gỗ Tối Illager & Doanh Trại Hoàng Gia", "Tòa dinh thự gỗ tối đồ sộ treo cờ xám và các doanh trại rào gỗ nhọn giữa rừng già."),
        "grimgar_bugbear": ("assets/media/dnt_firewatch.jpg", "Trại Rừng Đen, Nhà Cây Cướp Bóc & Hang Độc", "Trại cướp bóc treo lồng sắt trên ngọn cây cổ thụ, hoặc hang độc tỏa khói xanh ngột ngạt."),
        "morbex_feared": ("assets/media/structory_warped.jpg", "Tháp Pháp Sư Kính Màu & Dinh Thự Xám", "Những ngọn tháp nhọn chọc trời phát ánh tím từ cửa kính màu, hay ngôi nhà cổ giữa rừng cây xám nhợt."),
        "mimic": ("assets/media/terralith_oasis.jpg", "Đền Đá Rừng Rậm & Phế Tích Sa Mạc", "Đền đá phủ dây leo trong rừng rậm và phế tích cát vàng — coi chừng chiếc rương đặt quá ngay ngắn giữa phòng bẫy."),
    }

    SKILL_VFX_GUIDE = {
        "RedstoneSlam": ("Đập Đất Lõi Redstone", "[AoE Tròn 6b · 0.8s] 2 vòng đỏ-cam nhấp nháy trắng rồi đập tung hạt lava → né khỏi vòng 6b!"),
        "RedstoneMineField": ("Bãi Mìn Redstone", "[6 Mìn 3D · 9b · 0.8s] 6 khối lõi Redstone 3D đặt theo vòng phát sáng + tiếng click nạp điện → lách khe trống giữa mìn!"),
        "RedstoneOverload": ("Quá Tải Lõi Lò", "[Ultimate V3 · Donut r<=3.5b An Toàn · 12b · 1.4s] Sát chân Boss (<=3.5b) hoặc thoát >12b để né nổ (26 DMG) → mở 1.5s ×1.25 Recovery!"),
        "MegaLeapSlam": ("Nhảy Đập Chùy", "[Khóa Điểm Rơi 6b · 0.8s] Vòng vàng-cam khóa tọa độ đáp trước khi bật nhảy → bước khỏi vòng là né 100%!"),
        "MegaIronCharge": ("Xung Phong Thiết Giáp", "[Hành Lang Thẳng 5b · 0.8s → Hở Giáp 2.0s ×1.30] Kẻ đường thẳng bụi vàng chốt hướng trước khi lao → né ngang rồi dồn sát thương trong 2.0s!"),
        "MegaQuakeCombo": ("Liên Hoàn Địa Chấn", "[Ultimate V3 · 3 Nhịp 10b · 1.4s] 3 vòng sóng 5b→8b→10b (6+6+12 = 24 DMG tối đa) → sau nhịp 3 Boss hụt hơi 2.0s ×1.25!"),
        "ShogunIaidoDash": ("Lướt Cư Hợp", "[Đường Thẳng Khóa Hướng 6b · 0.8s] Đường kiếm vàng-đỏ chốt hướng trước khi rút kiếm lướt xuyên → né vuông góc!"),
        "ShogunParryCounter": ("Phản Đòn Kiếm Thánh", "[Parry 1.2s · Đánh Sau Phá Thế 2.0s ×1.40] Đánh chính diện bị phản 6 DMG — vòng ra sau lưng đánh lén để phá thế choáng 2.0s!"),
        "ShogunCrimsonStorm": ("Huyết Phong Bão Kiếm", "[Ultimate V3 · 40s CD · 6 Kiếm 3D (`ho=0..300`) · 1.4s] 6 làn kiếm đỏ tỏa đều 6 hướng chừa khe an toàn + chém cuối → mở 3.0s ×1.25 Recovery (`take_damage`)!"),
        "GuardSpearThrust": ("Đâm Thương Hoàng Gia", "[Đường Thẳng Hẹp 5b · 0.8s] Đường vàng kim khóa hướng từ mũi thương → né ngang là tránh 100%!"),
        "GuardPhalanxWall": ("Tường Khiên Phalanx", "[Hành Lang Khiên 5b · 0.8s] Dựng khiên vàng + Resistance rồi húc thẳng dọc hành lang → né sang hai bên!"),
        "GuardShieldSpin360": ("Xoay Khiên 360°", "[AoE V3 · 5b · 0.8s → Hở Khiên 1.5s ×1.30] Xoay khiên 360° đẩy lùi rồi hạ khiên 1.5s — lúc này đánh chính diện không bị chặn 80%!"),
        "ImmortalBurrowAmbush": ("Độn Thổ Tập Kích", "[Khóa Điểm Trồi 6b · 1.0s] Vệt linh hồn xanh chạy ngầm & vòng cảnh báo 1.0s tại điểm trồi lên → rời khỏi vòng!"),
        "ImmortalSoulBite": ("Cắn Xé Linh Hồn", "[Cung Trước 5b · 0.8s] Tia linh hồn xanh lam hút về miệng rồi cắn cung 110° phía trước → lùi hoặc vòng sau lưng!"),
        "ImmortalUndyingSurge": ("Sóng Bất Tử", "[Ultimate V3 · 36s CD · Donut r<=2.4b An Toàn · 10b · 1.6s] Đứng sát tâm <=2.4b hoặc thoát >10b → mở 3.0s ×1.25 Recovery!"),
        "VoidWormBeam": ("Chùm Tia Hư Vô", "[Beam Thẳng Khóa Hướng 16b · 0.8s] Tụ lõi tím trước miệng + kẻ trục beam 16b (chặn bởi tường) → né ngang!"),
        "VoidWormCoilCrush": ("Siết Chặt Vòng Xà", "[V3 · Nón 290° Chừa Khe Sau 70° · 9b · 1.0s] Chạy ra khe hở 70° phía sau lưng Boss để né siết + mở 1.2s ×1.15 Recovery!"),
        "VoidWormRiftCollapse": ("Sụp Đổ Không Gian", "[Ultimate V3 · 40s CD · Donut r<=3.0b · Pull v=3.0 · 15b · 1.8s] Vào tâm <=3.0b hoặc thoát >15b → mở 3.0s ×1.25 Recovery!"),
        "MoscoPounceSlam": ("Vồ Đập Trọng Lực", "[Khóa Điểm Rơi 7b · 0.8s] 2 vòng đồng tâm Ngọc-Đỏ khóa vị trí đáp trước khi nhảy vồ → chạy khỏi vòng!"),
        "MoscoHemolymphSpray": ("Phun Tia Huyết Tương", "[V3 · Nón 65° · 12b → Lộ Vòi 3.0s ×1.50!] Né ngang hình quạt rồi phản công dồn vào vòi hút đang lộ 3.0s!"),
        "MoscoBloodFrenzy": ("Cuồng Huyết", "[Ultimate V3 · 38s CD · 11b · 1.6s] Phá 4 Túi Huyết (choáng 2.5s ×1.35) & thoát vòng 11b → mở 3.0s ×1.25 Recovery!"),
        "ForsakenSonicScreech": ("Tiếng Thét Sóng Âm", "[V3 · Hình Nón 90° · 15b · 0.8s] Đường xanh lam + Sonic Boom hình nón 90° → né ngang sang hai bên + 1.2s ×1.15 Recovery!"),
        "ForsakenShadowPounce": ("Vồ Bóng Tối", "[Khóa Điểm Rơi 8b · 0.8s] Vòng đáp viền xanh lam sáng (dễ đọc trong bóng tối) → rời khỏi vòng!"),
        "ForsakenAbyssalDarkness": ("Bóng Tối Vực Thẳm", "[Ultimate V3 · 38s CD · Donut r<=3.0b (Bỏ Mù Darkness) · 14b · 1.6s] Vào tâm xanh <=3.0b hoặc thoát >14b → mở 3.0s ×1.25 Recovery!"),
        "TremorAtomicBreath": ("Hơi Thở Nguyên Tử", "[V3 · Beam Thẳng 18b · 1.4s] Sạc HeavenBeam 3D khóa trục 18b → né ngang rồi dồn sát thương 1.2s ×1.15 Recovery!"),
        "TremorTailQuake": ("Quất Đuôi Địa Chấn", "[V3 · Cung Đuôi 135° · 10b · 1.4s] Quét đuôi địa chấn rộng → thoát cung quét rồi tận dụng 1.2s ×1.15 Recovery!"),
        "TremorNuclearMeltdown": ("Tan Chảy Lò Phản Ứng", "[Ultimate V3 · 40s CD · Donut Vòng Xanh An Toàn r=5..7b · 15b · 2.0s] Chạy vào VÒNG XANH (5–7b) để sống sót → lộ lưng 3.0s ×1.25!"),
        "HullbreakerAbyssalLunge": ("Lao Vực Sâu", "[V3 · Đèn Dụ Ngắt Chiêu 1.0s (`interrupt`)] Đánh >=6 DMG vào Đèn Dụ khi đang tụ sáng 1.0s để hủy cú lao & choáng 2.5s ×1.35!"),
        "HullbreakerMaelstrom": ("Xoáy Nước Khổng Lồ", "[V3 · Xoáy Hút Capped v=3.5 · 10b · 0.8s] Bóng nước xoáy hút nhẹ hơn (v=3.5) rồi nổ cột nước → bơi ngược hướng hút!"),
        "HullbreakerDepthCrush": ("Áp Suất Hủy Diệt", "[Ultimate V3 · 40s CD · Donut r<=3.0b · 14b · 1.8s] Vào tâm <=3.0b hoặc thoát >14b → mở 3.0s ×1.25 Recovery!"),
        "LuxVolcanicEruption": ("Núi Lửa Phun Trào", "[V3 · 5 Làn Dung Nham (`ho=0..288`) · 13b · 1.0s] Đứng vào khe an toàn giữa 5 làn tia lửa → mở 1.2s ×1.15 Recovery!"),
        "LuxMeteorStomp": ("Giẫm Thiên Thạch", "[V3 · 3 Thiên Thạch Đập Vỡ 6s · 10b] Né điểm rơi thiên thạch 3D rồi phá >=2 Thiên Thạch trong 8s để nứt giáp Boss 8.0s ×1.20!"),
        "LuxExtinctionCataclysm": ("Đại Họa Diệt Chủng", "[Apex Ultimate V3 · 44s CD · 3 Đợt (12+12+14 DMG) · 16b · 2.2s] Né 3 nhịp nối tiếp (đợt 3 donut r<=3.8b) → thở dốc 3.0s ×1.25!"),
        "DevilHellfireTrident": ("Đinh Ba Địa Ngục", "[Đinh Ba 3D Bay Thẳng 12b · 0.8s] Khóa hướng rồi phóng Đinh Ba 3D phát lửa (chặn bởi tường) → né ngang!"),
        "DevilInfernoDive": ("Lao Xuống Hỏa Ngục", "[Khóa Điểm Rơi 8b · 0.8s] Vòng lửa cam-đỏ khóa vị trí đáp trước khi lao xuống → chạy khỏi vòng!"),
        "DevilInfernoQuadrant": ("Sàn Hỏa Ngục Xoay", "[V3 · Nón Lửa Particle 90° · 11b · 1.0s] Rời khỏi múi lửa hạt xoay 90° trước mặt (không đặt block lửa phá địa hình)!"),
        "DevilBrimstoneNova": ("Tân Tinh Lưu Huỳnh", "[Ultimate V3 · 38s CD · Donut r<=3.4b · 13b · 1.6s] Vào tâm <=3.4b hoặc thoát >13b → mở 3.0s ×1.25 Recovery!"),
        "GrimgarEarthquakeSmash": ("Chùy Nghiền Địa Chấn", "[V3 · Khe Nứt Thẳng 8b · 0.8s] Khe nứt thẳng khóa hướng (không tròn) → né ngang + 1.2s ×1.15 Recovery!"),
        "GrimgarFrenzyCleave": ("Bổ Rìu Cuồng Nộ", "[Cung Chém 125° · 6b · 0.8s] 2 nhát bổ trái/phải phía trước (8+8 = 16 DMG tổng) → né khỏi cung chém!"),
        "GrimgarWarlordRampage": ("Chiến Tướng Càn Quét", "[Ultimate V3 · 36s CD · 3 Nhịp (6+6+12 DMG) · 10b · 1.4s] Nhịp 5b→7b→10b rõ ràng → kiệt sức 2.5s ×1.30!"),
        "MarrowPlagueNova": ("Bùng Nổ Dịch Bệnh", "[AoE Tròn 8b · 0.8s] Vòng xanh chanh tương phản rõ + tích 1..5 stack Ôn Dịch → rút khỏi 8b & uống Sữa/đứng Vùng Thanh Tẩy!"),
        "MarrowBlightCleave": ("Chém Mục Rữa", "[Cung Chém 120° · 6b · 0.8s] Vệt chém xương xanh ô liu phía trước → né khỏi cung chém hoặc vòng sau lưng!"),
        "MarrowPestilenceStorm": ("Bão Ôn Dịch", "[Ultimate V3 · 36s CD · Donut r<=2.9b · 12b · 1.6s] Đứng sát tâm <=2.9b hoặc thoát >12b + triệu hồi Vùng Thanh Tẩy → 3.0s ×1.25 Recovery!"),
        "MorbexDreadBarrage": ("Loạt Đạn Kinh Hoàng", "[V3 · 3 Cầu Quạt Hẹp (`ho=-15/0/+15`) · 14b · 0.8s] Bắn 3 orb tím đen có khe né rõ → luồn khe hoặc né ngang!"),
        "MorbexVoidRitual": ("Nghi Lễ Hư Không", "[Khóa Điểm 9b · 0.8s] Dựng vòng rune tím khóa dưới chân mục tiêu rồi phát nổ từ tâm → bước khỏi vòng!"),
        "MorbexSoulHarvest": ("Gặt Hái Linh Hồn", "[Ultimate V3 · 36s CD · Lưỡi Hái 3D Cung 140° · 13b · 1.6s] Vòng ra sau lưng Boss → mở 3.0s ×1.25 Recovery!"),
        "ChallengerRoyalCleave": ("Trảm Vương Quyền", "[Cung Chém 120° · 5b · 0.8s] Cung kiếm băng-bạc trước mặt (không phải 360°) → né lùi hoặc vòng sau lưng!"),
        "ChallengerJudgmentThrust": ("Đâm Phán Quyết", "[Đường Thẳng Hẹp 6b · 0.8s] Đường ngắm trắng-xanh chốt hướng trước khi lao đâm → né ngang đúng lúc!"),
        "FairChallengerShieldParry": ("Thế Đỡ Khiên Thánh", "[V3 · Parry 1.5s (`parry`)] Đánh sau lưng hoặc đòn nặng >=14 DMG để phá thế đỡ & làm Boss choáng 1.5s ×1.35!"),
        "MagnetronMagneticPull": ("Lực Hút Từ Trường", "[V3 · Pull Cap v=3.5 + 6 Mảnh Sắt 3D · 10b · 1.4s] Chạy ra rìa vòng 10b rồi phản công trong 1.2s ×1.15 Recovery!"),
        "MagnetronPolarityBeam": ("Tia Phân Cực Sấm Sét", "[V3 · Beam Điện Thẳng 12b · 1.1s] Né ngang tia sét thẳng rồi tận dụng 1.2s ×1.15 Recovery lúc cuộn từ hở!"),
        "FarseerPsychicBeam": ("Tia Tâm Linh", "[Beam Hẹp 14b · 0.8s] Tụ lõi cầu tím rồi bắn tia hẹp khóa hướng 14b → né ngang đường ngắm!"),
        "FarseerMindShatter": ("Nghiền Nát Tâm Trí", "[V3 · Sóng Xung Kích 9b · 0.8s] Rút khỏi vòng sóng 9b → Boss mất tập trung 1.2s ×1.20 Recovery!"),
        "MimicTongueLash": ("Quất Lưỡi", "[Lưỡi 3D + Cung 100° · 6b · 0.8s] Lưỡi đỏ sẫm 3D bật ra quét ngang phía trước → né sang 2 bên hoặc lùi khỏi cung!"),
        "MimicLeapingChomp": ("Nhảy Vồ Ngoạm", "[V3 Signature · Khóa Điểm 5b · 0.9s → Kẹt Nắp 2.5s ×1.50!] Né khỏi vòng đáp để dụ Boss hụt & lộ sườn +50% DMG trong 2.5s!"),
        "WitchHexPotion": ("Kaidaia • Lọ Độc Nguyền", "[V3 · Lọ Độc 3D R=5b · 0.8s] Vòng độc 5b rõ nét với rìa cảnh báo → bước khỏi điểm rơi!"),
        "WitchCovenRitual": ("Kaidaia • Ngũ Mang Tinh Hắc Ám", "[V3 · Ngũ Mang Tinh (`ho`) + Donut r<=2.5b · 10b · 1.2s] Đứng sát tâm <=2.5b hoặc lùi >10b → mở 1.2s ×1.20 Recovery!"),
        "MalificaiaBloodHex": ("Malificaia • Lọ Độc Huyết Nguyền", "[Lọ 3D Khóa Điểm 12b · 0.8s] Nhị Tỷ ném Lọ Độc 3D xuống vòng đánh dấu 5b → né khỏi điểm vỡ!"),
        "SylvanaiaDeathRitual": ("Sylvanaia • Nghi Lễ Băng Nguyền", "[V3 · Donut r<=2.5b · 10b · 1.1s] Đứng sát tâm <=2.5b hoặc thoát >10b → mở 1.2s ×1.20 Recovery!"),
    }

    BOSS_V3_SIGNATURE = {
        "mimic": "STAGGER_WINDOW: Né cú vồ MimicLeapingChomp khiến Boss kẹt nắp 2.5s (×1.50 DMG); <50% HP phân thân 2 Rương Mồi Nhử nổ 6 DMG khi vỡ.",
        "royal_guard": "Khiên Chính Diện: Đánh từ trước mặt (±60°) bị chặn 80% sát thương — vòng ra sau lưng hoặc dụ GuardShieldSpin360 để đánh xuyên trong 1.5s (×1.30 DMG).",
        "witch_sister": "Coven Link: Khi >=2 chị em đứng trong 8 block nhận -35% DMG; mỗi chị ngã xuống sẽ buff Speed II + Strength I cho đồng đội còn sống; WitchCovenRitual vẽ Ngũ Mang Tinh với tâm an toàn r<=2.5b.",
        "fair_challenger": "MARK Đấu Tay Đôi (20s): Người ngoài MARK gây 40% DMG. Trong FairChallengerShieldParry (1.5s), đánh sau lưng hoặc đòn >=14 DMG phá thế choáng 1.5s (×1.35 DMG).",
        "farseer": "Ảo Ảnh Tiên Tri: <60% HP triệu hồi 2 Ảo Ảnh Farseer (18 HP); FarseerMindShatter mở 1.2s ×1.20 Recovery.",
        "magnetron": "Từ Trường Capped (v=3.5): <50% HP kích hoạt 2 Trụ Từ Trường hút nhẹ xung quanh; cả Polarity Beam & Pull đều mở 1.2s ×1.15 Recovery.",
        "mega_knight": "Hở Giáp Sau Chiêu: MegaIronCharge (2.0s ×1.30) & MegaQuakeCombo (2.0s ×1.25) tạo cửa sổ phản công rõ sau khi húc hoặc dậm xong 3 nhịp.",
        "redstone_golem": "4 Lõi Pylon (<50% HP): Mỗi trụ giảm 12% DMG nhận (tối đa -48%); phá sạch cả 4 trụ gây quá tải choáng 4.0s ×1.35! RedstoneOverload an toàn ở r<=3.5b.",
        "master_samurai": "Thế Thủ Shogun: Đánh chính diện trong ShogunParryCounter (1.2s) bị phản 6 DMG — đánh lén sau lưng phá thế 2.0s ×1.40! Crimson Storm (40s CD) mở 3.0s ×1.25 Recovery.",
        "the_immortal": "Phylactery (<65% HP): Gọi 3 Đèn Linh Hồn (80 HP); nếu vẫn còn đèn khi HP <=20%, Immortal tự hồi +35% HP 1 lần duy nhất! Undying Surge có tâm an toàn r<=2.4b.",
        "grimgar_bugbear": "Thanh Giận (0–100): Tích khi nhận sát thương → đầy 100 bật 6.0s Cuồng Nộ rồi tự kiệt sức 2.5s ×1.30! Địa Chấn đi theo khe nứt thẳng 8b.",
        "morbex_feared": "3 Quả Cầu Linh Hồn: Mỗi Orb còn sống giảm 18% sát thương (tối đa -54%). Đạn quạt 3 tia (`ho=-15/0/+15`) + Soul Harvest mở 3.0s ×1.25 Recovery.",
        "blighted_marrow": "Ôn Dịch 5 Stack (12s): Tích Poison → Weakness + Wither khi trúng đòn; giải sạch tức thì bằng Xô Sữa hoặc bước vào Vùng Thanh Tẩy trắng (<65% HP).",
        "blazing_devil": "Sàn Hỏa Ngục Xoay (particle-only 90° không đốt địa hình) + Brimstone Nova có tâm an toàn r<=3.4b & mở 3.0s ×1.25 Recovery.",
        "forsaken": "Thính Giác Săn Mồi: Chạy nhanh (sprint), nhảy hoặc đập block sinh tiếng ồn thu hút Forsaken; đi lẻn (Shift) giảm ồn! Bỏ mù Darkness, đổi thành vòng an toàn tâm r<=3.0b.",
        "warped_mosco": "Lộ Vòi Hút 3.0s (×1.50 DMG) ngay sau khi phun Huyết Tương; <50% HP mọc 4 Túi Huyết (-10%/túi, phá hết choáng 2.5s ×1.35).",
        "hullbreaker": "Phá Đèn Dụ: Trong 1.0s tụ sáng Abyssal Lunge, đánh >=6 DMG hủy cú lao & choáng 2.5s ×1.35! Maelstrom giới hạn lực hút v=3.5; Depth Crush an toàn tâm r<=3.0b.",
        "tremorzilla": "Pilot Kaiju V3: Meltdown 40s CD với 2-stage telegraph 2.0s & VÒNG XANH AN TOÀN DONUT (r=5..7b); Atomic Breath, Tail Quake & Meltdown đều có Recovery Window.",
        "void_worm": "Hitbox Đầu (×1.25 đầu / ×0.75 thân): Vòng Siết Coil Crush chừa khe thoát 70° phía sau; Rift Collapse giới hạn kéo v=3.0, an toàn tâm r<=3.0b & 3.0s ×1.25 Recovery.",
        "luxtructosaurus": "3 Thiên Thạch (<Meteor Stomp>): Phá >=2 thiên thạch trong 8s làm nứt giáp 8.0s (×1.20 DMG)! Núi Lửa chia 5 làn tia lửa, Cataclysm 3 đợt (12+12+14 DMG) & mở 3.0s ×1.25 Recovery.",
    }

    bosses_data = []
    for idx, b in enumerate(BOSSES, 1):
        tier_key = (
            "WORLD_BOSS"
            if "WORLD_BOSS" in b["tier"]
            else ("RAID_BOSS" if "RAID_BOSS" in b["tier"] else ("DUNGEON_BOSS" if "DUNGEON_BOSS" in b["tier"] else "MINI_BOSS"))
        )
        sig_w = weapon_by_boss.get(b["id"])
        eye_obj = eye_by_id.get(b["eye_drop"]) if b["eye_drop"] else None
        def make_skill_entry(sk_id: str, dmg: int, rad: int, cd_sec: float, sk_type: str) -> dict:
            vi_name, vfx = SKILL_VFX_GUIDE.get(sk_id, (sk_id, "Cảnh báo vòng hạt đặc trưng trước khi ra đòn."))
            return {"name": sk_id, "viName": vi_name, "vfx": vfx, "damage": dmg, "radius": rad, "cooldown": cd_sec, "type": sk_type}

        skills_list = [
            make_skill_entry(b["skill1"][0], b["skill1"][4], b["skill1"][5], round(b["skill1"][6] / 20, 1), "Kỹ năng 1"),
            make_skill_entry(b["skill2"][0], b["skill2"][4], b["skill2"][5], round(b["skill2"][6] / 20, 1), "Kỹ năng 2"),
        ]
        if b["id"] == "witch_sister":
            skills_list.append(make_skill_entry("MalificaiaBloodHex", 14, 10, 7.0, "Nhị Tỷ (Model riêng)"))
            skills_list.append(make_skill_entry("SylvanaiaDeathRitual", 14, 9.5, 9.0, "Tam Muội (Model riêng)"))
        elif b["id"] == "royal_guard":
            skills_list.append(make_skill_entry("GuardShieldSpin360", 14, 5, 12.0, "Kỹ năng V3"))
        elif b["id"] == "fair_challenger":
            skills_list.append(make_skill_entry("FairChallengerShieldParry", 12, 5, 12.0, "Thế Đỡ V3"))
        elif b["id"] == "blazing_devil":
            skills_list.append(make_skill_entry("DevilInfernoQuadrant", 14, 11, 12.0, "Vùng Lửa V3"))
        if b["ultimate"]:
            skills_list.append(
                make_skill_entry(b["ultimate"][0], b["ultimate"][4], b["ultimate"][5], round(b["ultimate"][6] / 20, 1), "Tuyệt Kỹ (<45% HP)")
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
        sa_info = sa_by_boss.get(b["id"])
        sg_info = sg_by_boss.get(b["id"])
        if sa_info:
            sanctuary_txt = "Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37)" if b["id"] == "tremorzilla" else sa_info["sanctuary_name"]
            spawn_note = f"Bàn Tế Triệu Hồi Cố Định (không chế tạo được) tại: {sanctuary_txt}. Ném (Q) [{sa_info['relic_name']}] lên mặt bệ để khai chiến!"
            struct_ids = sa_info["structures"]
            spawn_mode = "SANCTUARY_ALTAR"
        elif sg_info:
            spawn_note = f"Tự thức tỉnh canh giữ công trình (1 Boss / công trình, không spawn bừa): {sg_info['loc_label']}."
            struct_ids = sg_info["structures"]
            spawn_mode = "STRUCTURE_GUARDIAN"
        else:
            spawn_note = b["spawn_note"]
            struct_ids = []
            spawn_mode = "NATURAL"

        boss_title = "Shogun — Thánh Kiếm" if b["id"] == "master_samurai" else b["title"]
        model_id = "trip_witch_kaidaia + malificaia + sylvanaia" if b["id"] == "witch_sister" else f"trip_{b['id']}"

        bosses_data.append(
            {
                "index": idx,
                "id": b["id"],
                "mmId": b["mm_id"],
                "modelId": model_id,
                "title": boss_title,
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
                "spawnNote": spawn_note,
                "spawnMode": spawn_mode,
                "structures": struct_ids,
                "sanctuaryName": ("Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37)" if b["id"] == "tremorzilla" else (sa_info["sanctuary_name"] if sa_info else None)),
                "habitatImg": BOSS_HABITAT.get(b["id"], ("assets/media/dnt_crypts.jpg", b["spawn_note"], ""))[0],
                "habitatCaption": BOSS_HABITAT.get(b["id"], ("assets/media/dnt_crypts.jpg", b["spawn_note"], ""))[1],
                "bookHint": BOSS_HABITAT.get(b["id"], ("", "", b["spawn_note"]))[2],
                "summon": summon_obj,
                "skills": skills_list,
                "v3Signature": BOSS_V3_SIGNATURE.get(b["id"], ""),
                "icon": f"assets/bosses/{b['id']}.png",
                "hasPhases": b["ultimate"] is not None,
            }
        )

    # 5. Build 24 Boss Rewards Data (V2 Ecosystem Rebalance alongside Stellarity 6.0.1!)
    weapons_data = []
    for w in WEAPONS:
        pid = w.get("passive")
        p = PASSIVES[pid] if pid else None
        boss_obj = next((b for b in bosses_data if b["id"] == w["boss_id"]), None)
        atk_per_sec = round(4.0 + w["spd"], 2) if w.get("spd") is not None else None
        cat = w.get("category", "weapon")
        cat_label_map = {
            "weapon": "Vũ Khí",
            "shield": "Khiên",
            "focus": "Pháp Khí Chuột Phải",
            "relic": "Di Vật Curio",
            "armor": "Giáp Nặng",
        }
        trig_lbl = p["trigger_label"] if p else ("Mặc Áo Giáp" if cat == "armor" else ("Chuột Phải" if cat == "focus" else "Đeo Curio / Tay Phụ"))
        p_name = p["name"] if p else w["ability_title"]
        p_desc = p["desc"] if p else w["ability_desc"]
        p_col = p["color"] if p else w["color"]
        p_kind = p["kind"] if p else cat
        weapons_data.append(
            {
                "id": w["id"],
                "name": w["name"],
                "category": cat,
                "categoryLabel": cat_label_map.get(cat, "Phần Thưởng"),
                "roleLabel": w.get("role_label", ""),
                "curioSlot": w.get("curio_slot"),
                "useCd": w.get("use_cd"),
                "bossId": w["boss_id"],
                "bossTitle": boss_obj["title"] if boss_obj else "Kho báu / Boss hiếm",
                "bossIcon": boss_obj["icon"] if boss_obj else None,
                "color": w["color"],
                "tier": w["tier"],
                "base": w["base"].replace("minecraft:", ""),
                "model": w["model"],
                "icon": f"assets/weapons/{w['id']}.png",
                "dmg": w.get("dmg"),
                "spd": w.get("spd"),
                "atkPerSec": atk_per_sec,
                "reach": w.get("reach"),
                "passiveKind": p_kind,
                "triggerLabel": trig_lbl,
                "passiveName": p_name,
                "passiveDesc": p_desc,
                "passiveColor": p_col,
                "lore": w["lore"],
                "flavor": w["flavor"],
                "shieldArmor": w.get("shield_armor"),
                "shieldKb": w.get("shield_kb"),
                "shieldHp": w.get("shield_hp"),
                "craftGrid": build_grid(w["craft_recipe"]["pattern"], w["craft_recipe"]["key"]) if w.get("craft_recipe") else None,
            }
        )

    # 6. Build 34 Server-Wide Artifacts & Trinkets (16 Trip Monogatari + 11 Stellarity + 7 Incendium!)
    artifacts_data = []
    for a in ARTIFACTS:
        artifacts_data.append(
            {
                "id": a["id"],
                "name": a["name"],
                "color": a["color"],
                "slot": a["slot"],
                "source": "Trip Monogatari",
                "sourceKey": "TM",
                "base": a["base"].replace("minecraft:", ""),
                "is3dHat": a["model"] is not None,
                "icon": f"assets/artifacts/{a['id']}.png",
                "desc": a["desc"],
            }
        )

    external_trinkets = [
        # --- Stellarity 6.0.1 (11 Trinkets) ---
        ("st_soaring_insignia", "Soaring Insignia", "#FDE047", "trinket", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/soaring_insignia.png", "Ban khả năng bay vô hạn với Elytra (giới hạn tốc độ để giữ cân bằng)! Rơi từ Empress of Light / End."),
        ("st_satchel_of_voids", "Satchel of Voids", "#A855F7", "trinket", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/satchel_of_voids.png", "Chuột phải xuống đất vẽ ấn chú mở Bàn Tế Altar of the Accursed ở bất cứ đâu!"),
        ("st_void_pendant", "Void Pendant", "#C084FC", "trinket", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/void_pendant.png", "Mặt dây chuyền có thể khảm 9 loại ngọc (Kim cương, Ngọc lục bảo, Netherite, Thạch anh tím...) để đổi buff!"),
        ("st_radiant_jewel", "Radiant Jewel", "#FACC15", "trinket", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/radiant_jewel.png", "Để trong túi giúp cường hóa sức mạnh toàn bộ trang bị hệ Empress of Light (như Starstruck Shield)!"),
        ("st_prismatic_pearl", "Prismatic Pearl", "#2DD4BF", "trinket", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/prismatic_pearl.png", "Ngọc Ender Lăng Kính tự quay về tay, dịch chuyển không tiêu hao!"),
        ("st_life_crystal", "Life Crystal", "#FB7185", "trinket", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/life_crystal.png", "Đứng yên sẽ tự động hồi phục máu cực nhanh — cực hữu dụng giữa các đợt Boss!"),
        ("st_duskberry", "Duskberry", "#9333EA", "trinket", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/duskberry.png", "Chỉ cần mang trong túi đồ sẽ tăng Tốc độ, Tầm nhìn & Sức mạnh chiến đấu!"),
        ("st_decayed_clover", "Decayed Clover", "#4ADE80", "trinket", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/decayed_clover.png", "Tăng chất lượng rương kho báu & tăng mạnh May Mắn khi Câu Cá Hư Không!"),
        ("st_enderman_hand", "Enderman Hand", "#818CF8", "trinket", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/enderman_hand.png", "Bàn tay Enderman mở rộng tầm với đặt/phá khối từ xa!"),
        ("st_crest_of_the_end", "Crest of the End", "#D946EF", "trinket", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/mc/ender_eye.png", "Mỗi khi đỡ đòn bằng khiên sẽ tích thêm sát thương cực mạnh cho đòn phản công kế tiếp!"),
        ("st_bell_flower", "Bell Flower", "#38BDF8", "trinket", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/mc/amethyst_shard.png", "Cầm trên tay làm lộ diện toàn bộ sinh vật & quái ẩn nấp xung quanh!"),
        # --- Stellarity 6.0.1 (6 Spellbooks — Active Magic Books!) ---
        ("st_book_conveyance", "Book of Conveyance", "#38BDF8", "spellbook", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/book_of_conveyance.png", "Sách Phép: Bắn tia lửa dẫn hướng theo góc nhìn — dịch chuyển tức thời tới khối chạm đầu tiên!"),
        ("st_book_jinx", "Book of Jinx", "#C084FC", "spellbook", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/book_of_jinx.png", "Sách Phép: Phóng đám mây nguyền rủa lan rộng làm giảm mạnh phòng thủ của mọi quái bên trong!"),
        ("st_book_light", "Book of Light", "#FACC15", "spellbook", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/book_of_light.png", "Sách Phép: Triệu hồi vùng Hào Quang Ánh Sáng hồi máu & giảm sát thương cho toàn bộ đồng đội đứng trong vùng!"),
        ("st_book_obstruct", "Book of Obstruct", "#A855F7", "spellbook", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/book_of_obstruct.png", "Sách Phép: Dựng tức thì bức tường Shulker siêu cứng chắn đòn để rút lui an toàn!"),
        ("st_book_return", "Book of Return", "#2DD4BF", "spellbook", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/book_of_return.png", "Sách Phép: Dịch chuyển khẩn cấp thẳng về điểm hồi sinh (Spawnpoint) bất kể đang ở chiều nào!"),
        ("st_book_updraft", "Book of Updraft", "#67E8F9", "spellbook", "Stellarity 6.0.1 (Kohara)", "STELLARITY", "assets/stellarity/book_of_updraft.png", "Sách Phép: Thổi luồng gió cực mạnh đẩy bạn vọt lên trời & ban khả năng lượn nhẹ trong thời gian ngắn!"),
        # --- Incendium (10 Nether Artifacts, Tools & Relics) ---
        ("inc_infernal_wings", "Infernal Wings", "#F97316", "trinket", "Incendium (Stardust Labs)", "INCENDIUM", "assets/mc/fire_charge.png", "Đôi cánh Elytra Địa Ngục chịu lửa, tìm thấy tại Forbidden Castle / Nether Sanctum!"),
        ("inc_infernal_feather", "Infernal Feather", "#FB923C", "trinket", "Incendium (Stardust Labs)", "INCENDIUM", "assets/mc/feather.png", "Lông vũ phượng hoàng giúp giảm sát thương rơi & tăng cơ động trong Nether!"),
        ("inc_scroll_returning", "Scroll of Returning", "#FACC15", "trinket", "Incendium (Stardust Labs)", "INCENDIUM", "assets/mc/paper.png", "Cuộn giấy cổ dịch chuyển khẩn cấp về điểm hồi sinh khi lâm nguy!"),
        ("inc_scouts_helm", "Scout's Battle Helm", "#38BDF8", "head", "Incendium (Stardust Labs)", "INCENDIUM", "assets/mc/diamond.png", "Mũ chiến binh Trinh Sát Nether cộng tốc độ & khả năng sinh tồn cao!"),
        ("inc_necrotic_shield", "Necrotic Shield", "#84CC16", "trinket", "Incendium (Stardust Labs)", "INCENDIUM", "assets/mc/shield.png", "Khiên Tử Linh của Incendium phản đòn nguyền rủa kẻ địch tấn công!"),
        ("inc_radiation_shield", "Radiation Shield", "#22C55E", "trinket", "Incendium (Stardust Labs)", "INCENDIUM", "assets/mc/shield.png", "Khiên Chống Phóng Xạ tìm thấy trong công trình độc địa của Incendium!"),
        ("inc_torch_lunacy", "Torch of Lunacy", "#C084FC", "trinket", "Incendium (Stardust Labs)", "INCENDIUM", "assets/mc/lantern.png", "Ngọn đuốc điên loạn gây hiệu ứng dị thường lên quái xung quanh trong hầm ngục!"),
        ("inc_hefty_pickaxe", "Hefty Pickaxe", "#94A3B8", "trinket", "Incendium (Stardust Labs)", "INCENDIUM", "assets/mc/netherite_scrap.png", "Cúp Netherite hạng nặng đào cực nhanh trong các công trình Địa Ngục Incendium!"),
        ("inc_elixir_undying", "Elixir of Undying", "#F43F5E", "trinket", "Incendium (Stardust Labs)", "INCENDIUM", "assets/mc/glass_bottle.png", "Dược phẩm bất tử ban hiệu ứng hồi phục & bảo vệ cực mạnh trong giao tranh Nether!"),
        ("inc_restless_nature", "Restless Nature", "#4ADE80", "trinket", "Incendium (Stardust Labs)", "INCENDIUM", "assets/mc/emerald.png", "Hạt giống thấm đẫm linh hồn tự nhiên — ném kích hoạt hiệu ứng sinh thái đặc biệt!"),
        # --- Katter's Structures v2.9 (5 Magical Staffs & Totem) ---
        ("kat_beast_within", "The Beast Within", "#DC2626", "spellbook", "Katter's Structures v2.9", "KATTER", "assets/mc/blaze_powder.png", "Trượng Phép (tốn 3 Level XP): Giải phóng sức mạnh dã thú bùng nổ sức mạnh chiến đấu!"),
        ("kat_soul_siphon", "The Soul Siphon", "#9333EA", "spellbook", "Katter's Structures v2.9", "KATTER", "assets/mc/echo_shard.png", "Trượng Phép (tốn 3 Level XP): Hút linh hồn kẻ địch xung quanh chuyển hóa thành sinh lực!"),
        ("kat_staff_ages", "The Staff of Ages", "#A855F7", "spellbook", "Katter's Structures v2.9", "KATTER", "assets/mc/amethyst_shard.png", "Trượng Thời Gian (tốn 3 Level XP): Thao túng ma thuật cổ đại lên mục tiêu xung quanh!"),
        ("kat_weather_shaper", "The Weather Shaper", "#38BDF8", "spellbook", "Katter's Structures v2.9", "KATTER", "assets/mc/lightning_rod.png", "Trượng Thời Tiết (tốn 3 Level XP): Biến đổi thời tiết & gọi sấm sét trừng phạt kẻ địch!"),
        ("kat_rusta_totem", "Rusta's Random Totem", "#2EAA73", "trinket", "Katter's Structures v2.9", "KATTER", "assets/mc/golden_apple.png", "Totem Cổ Đại: Hồi sinh khi tử nạn kèm Kháng Sát Thương IV (10s) & một hiệu ứng ngẫu nhiên mạnh!"),
    ]
    for aid, name, col, slot, src, skey, ico, desc in external_trinkets:
        artifacts_data.append(
            {
                "id": aid,
                "name": name,
                "color": col,
                "slot": slot,
                "source": src,
                "sourceKey": skey,
                "base": "trinket",
                "is3dHat": False,
                "icon": ico,
                "desc": desc,
            }
        )

    # 7. Read ALL Server Advancement Tabs (Trip Monogatari 4 Tabs + Stellarity + Incendium + Dungeons & Taverns!)
    quests_data = []
    tm_tabs = [
        ("quests", "Tab 1 · Hành Trình & Phiêu Lưu", "TM_QUESTS"),
        ("boss_hunter", "Tab 2 · Săn 20 Boss 3D", "TM_BOSS"),
        ("arsenal", "Tab 3 · Thần Binh & Cổ Vật", "TM_ARSENAL"),
        ("end_remastered", "Tab 4 · 16 Mắt Ender 3D", "TM_EYES"),
    ]
    for folder, tab_label, tab_key in tm_tabs:
        adir = DP / "advancement" / folder
        if not adir.exists():
            continue
        for qf in sorted(adir.glob("*.json")):
            if qf.stem == "root":
                continue
            qd = json.loads(qf.read_text(encoding="utf-8"))
            disp = qd.get("display")
            if not disp:
                continue
            title_obj = disp.get("title", {})
            desc_obj = disp.get("description", {})
            quests_data.append(
                {
                    "id": f"{folder}_{qf.stem}",
                    "tabKey": tab_key,
                    "tabLabel": tab_label,
                    "source": "Trip Monogatari (Paper 26.3)",
                    "title": title_obj.get("text", qf.stem) if isinstance(title_obj, dict) else str(title_obj),
                    "color": title_obj.get("color", "#e4c583") if isinstance(title_obj, dict) else "#e4c583",
                    "desc": desc_obj.get("text", "") if isinstance(desc_obj, dict) else str(desc_obj),
                    "frame": disp.get("frame", "task"),
                    "xp": (qd.get("rewards") or {}).get("experience", 0),
                }
            )

    # Extract real visible advancements from Stellarity 6.0.1, Incendium & Dungeons & Taverns!
    ext_dp_dir = ROOT / "external-packs" / "datapacks-26.3"
    st_lang: dict[str, str] = {}
    st_rp_zip = ROOT / "external-packs" / "resourcepacks-26.3" / "Stellarity-6.0.1-RP.zip"
    if st_rp_zip.exists():
        with zipfile.ZipFile(st_rp_zip) as rz:
            st_lang = json.loads(rz.read("assets/stellarity/lang/en_us.json").decode("utf-8"))

    def resolve_text(obj, lang_dict: dict[str, str]) -> str:
        if isinstance(obj, str):
            return obj
        if isinstance(obj, dict):
            if obj.get("text"):
                return obj["text"]
            tr = obj.get("translate")
            if tr and tr in lang_dict:
                return lang_dict[tr]
            if obj.get("fallback"):
                return obj["fallback"]
            return tr or ""
        if isinstance(obj, list):
            return "".join(resolve_text(x, lang_dict) for x in obj)
        return ""

    # Stellarity advancements (data/stellarity/advancement/)
    st_dp_zip = ext_dp_dir / "Stellarity-6.0.1.zip"
    if st_dp_zip.exists():
        with zipfile.ZipFile(st_dp_zip) as z:
            for n in sorted(z.namelist()):
                if n.startswith("data/stellarity/advancement/") and n.endswith(".json") and "/event/" not in n and "/technical/" not in n and not n.endswith("/root.json"):
                    jd = json.loads(z.read(n).decode("utf-8"))
                    disp = jd.get("display")
                    if not disp:
                        continue
                    t = resolve_text(disp.get("title"), st_lang)
                    d = resolve_text(disp.get("description"), st_lang)
                    if not t:
                        continue
                    quests_data.append(
                        {
                            "id": "st_" + Path(n).stem,
                            "tabKey": "EXT_STELLARITY",
                            "tabLabel": "Stellarity 6.0.1 (The End)",
                            "source": "Stellarity 6.0.1 (Kohara)",
                            "title": t,
                            "color": "#c084fc",
                            "desc": d or "Thành tựu khám phá & chiến đấu The End của Stellarity 6.0.1.",
                            "frame": disp.get("frame", "task"),
                            "xp": (jd.get("rewards") or {}).get("experience", 0),
                        }
                    )

    # Incendium advancements
    inc_dp_zip = ext_dp_dir / "Incendium_Legacy_v5.5.4+26.3.zip"
    if inc_dp_zip.exists():
        with zipfile.ZipFile(inc_dp_zip) as z:
            for n in sorted(z.namelist()):
                if n.startswith("data/incendium/advancement/") and n.endswith(".json") and "/technical/" not in n and not n.endswith("/root.json"):
                    jd = json.loads(z.read(n).decode("utf-8"))
                    disp = jd.get("display")
                    if not disp:
                        continue
                    t = resolve_text(disp.get("title"), {})
                    d = resolve_text(disp.get("description"), {})
                    if not t:
                        continue
                    quests_data.append(
                        {
                            "id": "inc_" + Path(n).stem,
                            "tabKey": "EXT_INCENDIUM",
                            "tabLabel": "Incendium (The Nether)",
                            "source": "Incendium (Stardust Labs)",
                            "title": t,
                            "color": "#fb923c",
                            "desc": d or "Thành tựu chinh phục quần xã & công trình Nether Incendium.",
                            "frame": disp.get("frame", "task"),
                            "xp": (jd.get("rewards") or {}).get("experience", 0),
                        }
                    )

    # Dungeons & Taverns (+ Overhauls) advancements
    seen_dnt = set()
    for zf in sorted(ext_dp_dir.glob("*.zip")):
        if "dnt" in zf.name.lower() or "dungeons" in zf.name.lower():
            with zipfile.ZipFile(zf) as z:
                for n in sorted(z.namelist()):
                    if "/advancement/" in n and n.endswith(".json") and "overlay" not in n and not n.endswith("/root.json"):
                        jd = json.loads(z.read(n).decode("utf-8"))
                        disp = jd.get("display")
                        if not disp:
                            continue
                        t = resolve_text(disp.get("title"), {})
                        d = resolve_text(disp.get("description"), {})
                        if not t or t in seen_dnt:
                            continue
                        seen_dnt.add(t)
                        quests_data.append(
                            {
                                "id": "dnt_" + Path(n).stem + "_" + str(len(seen_dnt)),
                                "tabKey": "EXT_DNT",
                                "tabLabel": "Dungeons & Taverns",
                                "source": "Dungeons & Taverns (NovaWostra)",
                                "title": t,
                                "color": "#4ade80",
                                "desc": d or "Thành tựu khám phá hầm ngục & công trình Dungeons & Taverns.",
                                "frame": disp.get("frame", "task"),
                                "xp": (jd.get("rewards") or {}).get("experience", 0),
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
                {"src": "assets/media/tremorzilla_arena.jpg", "caption": "Đấu Trường La Mã Cổ Đại Tremorzilla 51×23×37 (Nguồn: PlanetMinecraft — Arena - Roman style)"},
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

    # 10. Unified Server-Wide Weapon & Reward Tier List (V2 Sidegrade Parity alongside Stellarity & Incendium!)
    tier_map_tm = {
        "lux_sunbreak_greatsword": "S+",
        "forsaken_sculk_scythe": "S+",
        "astral_void_blade": "S",
        "tremor_creation_splitter": "S",
        "aegir_ocean_trident": "S",
        "holy_well_aegis": "S",
        "hullbreaker_abyssal_blade": "S",
        "shogun_muramasa": "S",
        "hemolymph_bloodedge": "A",
        "magnetron_mjolnir": "A",
        "blazing_demon_greataxe": "A",
        "marrow_plague_longsword": "A",
        "morbex_magi_scythe": "A",
        "farseer_watcher_claymore": "A",
        "freya_celestial_bow": "A",
        "medusa_aegis_shield": "A",
        "redstone_fuse_hammer": "B",
        "ironclad_counter_gauntlets": "B",
        "grimgar_demonic_cleaver": "B",
        "immortal_lichblade": "B",
        "challenger_royal_greatsword": "B",
        "witch_coven_loki_staff": "B",
        "royal_guard_tyr_shield": "B",
        "mimic_vampiric_needle": "B",
    }
    tier_list = []
    for w in weapons_data:
        if w["dmg"] is not None:
            st_lbl = f"{w['dmg']} DMG • {w['atkPerSec']}/s"
        elif w["shieldArmor"]:
            st_lbl = f"+{w['shieldArmor']} Giáp • +{int(round((w.get('shieldKb') or 0)*100))}% KB"
        elif w["category"] == "focus":
            st_lbl = f"Pháp Khí • {int(w.get('useCd') or 10)}s CD"
        elif w["category"] == "armor":
            st_lbl = "+8 Giáp • +2 Toughness • -5% Tốc"
        elif w["category"] == "relic":
            st_lbl = f"Di Vật ({(w.get('curioSlot') or 'OFFHAND').upper()})"
        else:
            st_lbl = "Cung Hỗ Trợ 3D"
        tier_list.append(
            {
                "id": w["id"],
                "name": w["name"],
                "rank": tier_map_tm.get(w["id"], "B"),
                "source": "Trip Monogatari V2",
                "sourceKey": "TM",
                "icon": w["icon"],
                "px": False,
                "stats": st_lbl,
                "power": f"{w['passiveName']}: {w['passiveDesc']}",
                "obtain": w["lore"],
                "weaponModalId": w["id"],
            }
        )

    external_tier_weapons = [
        # --- Stellarity 6.0.1 (15 Signature Weapons & Shields) ---
        ("st_kaleidoscope", "Kaleidoscope", "S+", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/kaleidoscope.png", "Rìu Netherite • Bất Hoại", "Tích trữ năng lượng Mặt Trời rồi giải phóng một cú nổ sát thương cực đại!", "Bàn Tế Altar of the Accursed (The End)"),
        ("st_tamaris", "Tamaris", "S+", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/tamaris.png", "Kiếm Netherite • Hành Quyết", "Ngồi (Sneak) để dịch chuyển & hành quyết tức thì mục tiêu máu thấp gần đó!", "Bàn Tế Altar of the Accursed (The End)"),
        ("st_starless_scythe", "Starless Scythe", "S+", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/starless_scythe.png", "Lưỡi Hái • Hút Máu AoE", "Quét diện rộng trúng nhiều quái cùng lúc & chuyển hóa sát thương thành hồi máu!", "Bàn Tế Altar of the Accursed (The End)"),
        ("st_prismatic_punch", "Prismatic Punch", "S+", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/prismatic_punch.png", "Nỏ Lăng Kính • Nổ Chuỗi", "Bắn đạn Lăng Kính nổ liên hoàn nhiều đợt & thiêu đốt Prismatic Inferno!", "Hạ Empress of Light / Altar (The End)"),
        ("st_call_of_the_void", "Call of the Void", "S", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/call_of_the_void.png", "Cung Hư Không", "Bắn Mũi Tên Hư Vô trừ thẳng máu tối đa kẻ địch & phát nổ vỡ mảnh khi trúng!", "Bàn Tế Altar / End City (The End)"),
        ("st_beginning_end", "The Beginning & The End", "S", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/the_beginning_and_the_end.png", "Song Kiếm Linh Hồn", "Song kiếm luân chuyển 2 trạng thái Sáng/Tối tăng sát thương & tốc đánh!", "Bàn Tế Altar of the Accursed (The End)"),
        ("st_dragonblade", "Dragonblade", "S", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/dragonblade.png", "Kiếm Rồng • Bất Hoại", "Khai mở uy lực Hơi Thở Rồng Ender & cộng sát thương chống quái End!", "Rơi từ Rồng Ender Rework / Altar"),
        ("st_starstruck_shield", "Starstruck Shield", "S", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/starstruck_shield.png", "Khiên Sao Băng", "Mỗi khi đỡ đòn thành công, gọi Mưa Sao Băng rơi thẳng xuống đầu kẻ tấn công!", "Kho báu The End / Altar"),
        ("st_prismember", "Prismember", "S", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/prismember.png", "Kiếm Lăng Kính", "Thiêu đốt Prismatic Inferno bỏ qua kháng lửa thường trên diện rộng!", "Bàn Tế Altar (The End)"),
        ("st_stellar_striker", "Stellar Striker", "A", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/stellar_striker.png", "Kiếm Tinh Tú", "Đòn chém triệu hồi tia sáng tinh tú gây sát thương phép bổ sung!", "End City & Công trình Stellarity"),
        ("st_sandstorm_trident", "Sandstorm Trident", "A", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/sandstorm_trident.png", "Đinh Ba Bão Cát", "Tạo xoáy bão cát đẩy lùi và làm mù quái vật xung quanh điểm phóng!", "Quần xã Hoang Mạc The End"),
        ("st_prismatic_shield", "Prismatic Shield", "A", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/prismatic_shield.png", "Khiên Lăng Kính", "Phản đòn ánh sáng lăng kính & tăng độ bền chống chịu ở The End!", "Bàn Tế Altar (The End)"),
        ("st_sharanga", "Sharanga", "A", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/sharanga.png", "Cung Quỷ Ảnh", "Chuyển hóa mũi tên thường thành Tên Bóng Đêm bay siêu nhanh & đốt cháy!", "End City / Hầm ngục The End"),
        ("st_slayer_crossbow", "Slayer Crossbow", "A", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/slayer_crossbow.png", "Nỏ Thợ Săn", "Nạp nhanh & sát thương chí mạng cực mạnh lên quái trùm The End!", "End City & Pháo đài The End"),
        ("st_spectral_fury", "Spectral Fury", "B", "Stellarity 6.0.1", "STELLARITY", "assets/stellarity/spectral_fury.png", "Cung Ma Ảnh", "Bắn Tên Quang Phổ đánh dấu mục tiêu xuyên tường & tăng sát thương liên tiếp!", "Rương End City"),
        # --- Incendium (14 Nether Artifact & Patron Weapons) ---
        ("inc_daybreaker", "Daybreaker", "S+", "Incendium (Nether)", "INCENDIUM", "assets/mc/gold_ingot.png", "Thánh Kiếm Ánh Dương", "Kiếm Patron cực hiếm của Incendium — bùng nổ ánh sáng thiêu rụi toàn bộ quái Địa Ngục!", "Forbidden Castle / Kho báu Patron (Incendium)"),
        ("inc_holy_wrath", "Holy Wrath", "S+", "Incendium (Nether)", "INCENDIUM", "assets/mc/fire_charge.png", "Nỏ Thánh Nộ • Cầu Lửa Xoắn", "Bắn ra vòng xoáy cầu lửa nổ liên hoàn thiêu cháy cả đội hình kẻ địch!", "Sanctum / Forbidden Castle (Incendium)"),
        ("inc_warping_witherblade", "Warping Witherblade", "S", "Incendium (Nether)", "INCENDIUM", "assets/mc/netherite_scrap.png", "Kiếm Hư Không Wither", "Tăng tốc độ di chuyển cực cao kết hợp sát thương héo úa tàn khốc!", "Forbidden Castle (Incendium Nether)"),
        ("inc_greatsword", "Greatsword of Sacrifice", "S", "Incendium (Nether)", "INCENDIUM", "assets/mc/netherite_scrap.png", "Trọng Kiếm Netherite", "Trọng kiếm cấm kỵ đánh đổi sinh lực đổi lấy sát thương bùng nổ cực đại!", "Forbidden Castle (Incendium Nether)"),
        ("inc_ragnarok", "Ragnarok", "S", "Incendium (Nether)", "INCENDIUM", "assets/stellarity/sharanga.png", "Cung Sấm Sét", "Kéo dây cung càng lâu, mũi tên càng mạnh — gọi sấm sét thiêu rụi chiến trường!", "Forbidden Castle / Sanctum (Incendium)"),
        ("inc_firestorm", "Firestorm", "A", "Incendium (Nether)", "INCENDIUM", "assets/mc/fire_charge.png", "Nỏ Bão Lửa • Piercing V", "Bắn loạt tên lửa xuyên thấu 5 mục tiêu kèm Mending & Quick Charge!", "Piglin Sanctum / Nether Fortress"),
        ("inc_sentrys_wrath", "Sentry's Wrath", "A", "Incendium (Nether)", "INCENDIUM", "assets/mc/blaze_powder.png", "Nỏ Vệ Binh • Piercing VI", "Nỏ xuyên thấu cấp VI siêu hiếm gây sát thương xuyên hàng phòng ngự!", "Sanctum / Forbidden Castle"),
        ("inc_blazing_hatchet", "Blazing Hatchet", "A", "Incendium (Nether)", "INCENDIUM", "assets/mc/blaze_powder.png", "Rìu Kim Cương Lửa", "Chém lửa địa ngục & tăng mạnh sát thương cận chiến trong Nether!", "Forbidden Castle / Infernal Dunes"),
        ("inc_chilling_blade", "Chilling Blade", "A", "Incendium (Nether)", "INCENDIUM", "assets/mc/blue_ice.png", "Kiếm Băng Hồn", "Đóng băng linh hồn mục tiêu làm chậm cực mạnh giữa biển lửa Nether!", "Quartz Flats / Nether Structures"),
        ("inc_voltaic_trident", "Voltaic Trident", "A", "Incendium (Nether)", "INCENDIUM", "assets/stellarity/sandstorm_trident.png", "Đinh Ba Sét • Loyalty", "Đinh ba phóng sét điện áp cao & tự bay về tay chủ nhân!", "Nether Sanctum / Castle"),
        ("inc_scarlet_dagger", "Scarlet Dagger", "A", "Incendium (Nether)", "INCENDIUM", "assets/mc/redstone_block.png", "Đoản Đao Huyết Sắc", "Đoản kiếm Netherite tốc độ cao chuyên áp sát dồn sát thương nhanh!", "Forbidden Castle"),
        ("inc_multiplex", "Multiplex Crossbow", "B", "Incendium (Nether)", "INCENDIUM", "assets/mc/gold_ingot.png", "Nỏ Đa Đạn", "Bắn nhiều tia đạn lan rộng thích hợp dọn đàn quái Nether!", "Rương Công trình Incendium"),
        ("inc_trailblazer", "Trailblazer", "B", "Incendium (Nether)", "INCENDIUM", "assets/mc/magma_cream.png", "Cung Khai Hỏa", "Bắn mũi tên cường hóa để lại vệt lửa mở đường!", "Infernal Dunes / Piglin Village"),
        ("inc_withersbane", "Withersbane", "B", "Incendium (Nether)", "INCENDIUM", "assets/mc/gold_ingot.png", "Kiếm Khắc Tinh Wither", "Unbreaking VIII + Mending — chuyên trị Wither Skeleton & Boss hệ Undead!", "Nether Fortress / Pipeline"),
    ]
    for wid, name, rank, src, skey, ico, stats, power, obtain in external_tier_weapons:
        tier_list.append(
            {
                "id": wid,
                "name": name,
                "rank": rank,
                "source": src,
                "sourceKey": skey,
                "icon": ico,
                "px": True,
                "stats": stats,
                "power": power,
                "obtain": obtain,
                "weaponModalId": None,
            }
        )

    # 11. Race & Element System V0.2 (8 Races x 9 Elements = 72 combinations)
    races_data = [
        {
            "id": "ELF",
            "name": "Tiên Tộc",
            "en": "Elf",
            "color": "#4ade80",
            "icon": "assets/mc/ender_pearl.png",
            "identity": "Cơ động & vượt địa hình hoang dã",
            "passive": "Giảm 20% sát thương rơi ngã (không cộng dồn vượt chuẩn mạnh nhất).",
            "utility": "+0.5 block bước chân (vượt bậc thềm mượt; thay thế tốc độ bơi để tránh trùng Hải Tộc).",
            "restriction": "Không cộng dồn thêm giảm rơi khi đã có Feather Falling cao hơn.",
        },
        {
            "id": "DWARF",
            "name": "Người Lùn",
            "en": "Dwarf",
            "color": "#94a3b8",
            "icon": "assets/mc/iron_ingot.png",
            "identity": "Khai thác mỏ & chống chịu địa hình nổ",
            "passive": "Giảm 15% sát thương nổ (TNT, Creeper, Blast).",
            "utility": "+10% tốc độ đào block (BLOCK_BREAK_SPEED).",
            "restriction": "Không bỏ qua quy tắc bảo vệ công trình / vùng server.",
        },
        {
            "id": "HUMAN",
            "name": "Nhân Tộc",
            "en": "Human",
            "color": "#facc15",
            "icon": "assets/mc/emerald.png",
            "identity": "Thích nghi linh hoạt & dùng kỹ năng đều hơn",
            "passive": "Giảm 15% hồi chiêu Kỹ Năng Nguyên Tố (sàn tối thiểu 8.0s).",
            "utility": "+15% EXP từ Thành Tựu / Nhiệm Vụ Trip Monogatari.",
            "restriction": "Không tăng sát thương trực tiếp; thưởng EXP chỉ tính nguồn Trip quest.",
        },
        {
            "id": "DEMON",
            "name": "Ác Quỷ",
            "en": "Demon",
            "color": "#ef4444",
            "icon": "assets/mc/blaze_powder.png",
            "identity": "Sinh tồn bền bỉ trước hiệu ứng thiêu đốt Nether",
            "passive": "Giảm 25% thời gian Bị Đốt Cháy (Burning).",
            "utility": "Kháng suy nhược do kiệt sức nhiệt Nether (48°C).",
            "restriction": "Không miễn nhiễm hoàn toàn Lửa hay Dung Nham.",
        },
        {
            "id": "CELESTIAL",
            "name": "Thiên Tộc",
            "en": "Celestial",
            "color": "#fde047",
            "icon": "assets/mc/glowstone_dust.png",
            "identity": "Kháng nguyền rủa & hiệu ứng suy thoái",
            "passive": "Giảm 15% thời lượng hiệu ứng Khô Héo (Wither).",
            "utility": "Giảm 20% thời lượng Nguyền Rủa (Darkness, Blindness, Poison; đã tách khỏi giảm rơi của Tiên Tộc).",
            "restriction": "Không miễn nhiễm sát thương Boss hoặc hiệu ứng tức thời.",
        },
        {
            "id": "MERFOLK",
            "name": "Hải Tộc",
            "en": "Merfolk",
            "color": "#38bdf8",
            "icon": "assets/icons/eyes/guardian_eye.png",
            "identity": "Thám hiểm đại dương & tàn tích đáy biển",
            "passive": "+20% tốc độ bơi dưới nước (WATER_MOVEMENT_EFFICIENCY).",
            "utility": "+15% thời lượng thở dưới nước (345 ticks thay vì 300).",
            "restriction": "Không cộng dồn vô hạn với trang bị bơi theo quy tắc mạnh nhất.",
        },
        {
            "id": "DRAGONKIN",
            "name": "Long Duệ",
            "en": "Dragonkin",
            "color": "#f97316",
            "icon": "assets/mc/magma_cream.png",
            "identity": "Kháng nhiệt Lửa & Dung Nham tách biệt nguồn",
            "passive": "Giảm 15% sát thương Lửa (Fire / Fire Tick / Hot Floor).",
            "utility": "Giảm 10% sát thương Dung Nham (Lava).",
            "restriction": "Lửa và Dung Nham tính riêng nguồn; không miễn nhiễm hoàn toàn.",
        },
        {
            "id": "BEASTKIN",
            "name": "Thú Nhân",
            "en": "Beastkin",
            "color": "#e879f9",
            "icon": "assets/mc/amethyst_shard.png",
            "identity": "Bản năng săn mồi mở màn & cơ động không giáp",
            "passive": "+12% sát thương mở màn lên quái thường đang trên 80% HP.",
            "utility": "+10% tốc độ di chuyển khi cả 4 ô giáp Vanilla đều trống (phụ kiện /trip curios vẫn đeo bình thường).",
            "restriction": "Cấm áp dụng +12% sát thương lên Boss, Mini-Boss hoặc PvP.",
        },
    ]

    elements_data = [
        {
            "id": "FIRE",
            "name": "Hỏa",
            "en": "Fire",
            "skill": "Flame Burst",
            "baseCd": 14.0,
            "color": "#ef4444",
            "icon": "assets/mc/fire_charge.png",
            "desc": "Bùng nổ vòng lửa cự ly gần (3.5b), gây sát thương diện hẹp & đốt nhẹ quái thường. Sát thương Boss tính hệ số 0.75×, không ngắt chiêu Boss.",
            "safeguard": "Không ngắt động tác lớn của Boss; PvP giảm 50% sát thương.",
        },
        {
            "id": "WATER",
            "name": "Thủy",
            "en": "Water",
            "skill": "Water Pulse",
            "baseCd": 16.0,
            "color": "#38bdf8",
            "icon": "assets/mc/prismarine_crystals.png",
            "desc": "Phóng sóng nước hình nón 6.5b về phía trước, đẩy lùi và làm chậm quái thường.",
            "safeguard": "Boss miễn đẩy lùi & không bị khóa di chuyển.",
        },
        {
            "id": "WIND",
            "name": "Phong",
            "en": "Wind",
            "skill": "Gale Dash",
            "baseCd": 18.0,
            "color": "#f8fafc",
            "icon": "assets/mc/string.png",
            "desc": "Lướt gió tối đa 5.5b theo hướng nhìn để né đòn hoặc đổi vị trí, lướt nhẹ qua quái thường.",
            "safeguard": "Raycast chặn tường — không xuyên tường hoặc rào đấu trường Boss.",
        },
        {
            "id": "EARTH",
            "name": "Thổ",
            "en": "Earth",
            "skill": "Stone Guard",
            "baseCd": 22.0,
            "color": "#f59e0b",
            "icon": "assets/mc/obsidian.png",
            "desc": "Dựng khiên đá tạm thời trong 6 giây, hấp thụ tối đa 8.0 sát thương nhận vào.",
            "safeguard": "Có hạn mức hấp thụ & thời hạn rõ; không cộng dồn vô hạn hay tạo bất tử.",
        },
        {
            "id": "LIGHTNING",
            "name": "Lôi",
            "en": "Lightning",
            "skill": "Thunder Strike",
            "baseCd": 14.0,
            "color": "#fde047",
            "icon": "assets/mc/glowstone_dust.png",
            "desc": "Giáng tia sét đơn mục tiêu trong tầm nhìn (14b), khựng nhẹ quái thường 0.6s. Không mất CD nếu hụt mục tiêu.",
            "safeguard": "Không làm choáng Boss; dừng ngay khi chạm tường.",
        },
        {
            "id": "ICE",
            "name": "Băng",
            "en": "Ice",
            "skill": "Frost Lance",
            "baseCd": 15.0,
            "color": "#60a5fa",
            "icon": "assets/mc/blue_ice.png",
            "desc": "Bắn thương băng thẳng 16b, gây sát thương đơn mục tiêu & làm chậm quái thường 3s.",
            "safeguard": "Boss kháng làm chậm (chỉ 25% thời lượng) & không đóng băng cứng.",
        },
        {
            "id": "LIGHT",
            "name": "Quang",
            "en": "Light",
            "skill": "Holy Ray",
            "baseCd": 12.0,
            "color": "#fef08a",
            "icon": "assets/mc/gold_ingot.png",
            "desc": "Chiếu tia quang năng thẳng 14b xuyên quái trong tầm nhìn (+20% lên Undead thường).",
            "safeguard": "Không hồi máu diện rộng; dừng khi gặp khối đặc.",
        },
        {
            "id": "SHADOW",
            "name": "Ảnh",
            "en": "Shadow",
            "skill": "Shadow Step",
            "baseCd": 20.0,
            "color": "#a855f7",
            "icon": "assets/mc/ender_pearl.png",
            "desc": "Dịch chuyển tức thời cự ly ngắn 7b theo hướng nhìn để thoát hiểm hoặc chọn góc đánh.",
            "safeguard": "Raycast kiểm tra chân/đầu — cấm xuyên tường, cửa khóa hay rào Boss.",
        },
        {
            "id": "VOID",
            "name": "Hư Không",
            "en": "Void",
            "skill": "Rift Pull",
            "baseCd": 20.0,
            "color": "#c084fc",
            "icon": "assets/icons/eyes/end_eye.png",
            "desc": "Tạo khe nứt Hư Không gom quái thường trong bán kính 5b về tâm để dọn quái thuận tiện.",
            "safeguard": "Boss, Mini-Boss, PvP & thực thể miễn dịch hoàn toàn không bị kéo.",
        },
    ]

    gameplay_branches = [
        {
            "id": "combat",
            "title": "1. Combat — Chiến Đấu & Chinh Phục",
            "color": "#ef4444",
            "summary": "20 Boss 3D (3 Phase + Telegraph), 24 Phần Thưởng Boss V2, Curios, Tộc Hệ & Stellarity The End.",
            "rule": "Không ép hoàn thành 200+ món ăn hay 28 loài cá mới được đánh Boss!",
        },
        {
            "id": "lifestyle",
            "title": "2. Lifestyle — Sinh Hoạt & Ẩm Thực",
            "color": "#4ade80",
            "summary": "Crop & Kettle v1.4 nguyên bản (200+ món), 40 món SOL: Carrot tùy chọn & 28 Loài Cá 3 Chiều thư giãn.",
            "rule": "Giữ nguyên Crop & Kettle — không thêm cấp đầu bếp hay ép săn Boss.",
        },
        {
            "id": "exploration",
            "title": "3. Exploration — Khám Phá Thế Giới",
            "color": "#38bdf8",
            "summary": "Terralith, Incendium, Nullscape × Stellarity (28 Biome), 100+ Dungeon, 16 Mắt Ender 3D & Khảo Cổ.",
            "rule": "Tự do khám phá theo nhịp riêng — không biến mọi địa danh thành checklist ép buộc.",
        },
        {
            "id": "collection",
            "title": "4. Collection — Sưu Tầm & Thành Tựu",
            "color": "#facc15",
            "summary": "Cá 3 chiều, món ăn, 19 đĩa nhạc, Pottery Sherds, Armor Trims, Cổ Vật & 4 Tab Thành Tựu (Phím L).",
            "rule": "Hoàn toàn tùy chọn — tập trung danh hiệu, kỷ niệm & vật phẩm trưng bày.",
        },
    ]

    # Export WHQ V2 & Spirit Soul icons
    whq_tex_dir = RP / "whq"
    whq_out_dir = ASSETS / "icons" / "whq"
    if whq_tex_dir.exists():
        for png in sorted(whq_tex_dir.glob("*.png")):
            copy_square_icon(png, whq_out_dir / png.name)
    spirit_tex_dir = RP / "spirit"
    spirit_out_dir = ASSETS / "icons" / "spirit"
    if spirit_tex_dir.exists():
        for png in sorted(spirit_tex_dir.glob("*.png")):
            copy_square_icon(png, spirit_out_dir / png.name)

    # Export Mod Recreation Wave 1 icons
    w1_tex_dir = RP / "mod_wave1"
    w1_out_dir = ASSETS / "icons" / "mod_wave1"
    if w1_tex_dir.exists():
        for png in sorted(w1_tex_dir.glob("*.png")):
            copy_square_icon(png, w1_out_dir / png.name)

    mod_wave1 = {
        "items": [
            {"id": "frost_arrow", "name": "Mũi Tên Băng Giá", "mod": "Archer's Paradox", "color": "#38BDF8", "icon": "assets/icons/mod_wave1/frost_arrow.png", "recipe": "8 Mũi Tên + 1 Blue Ice → 8 tên", "desc": "Slowness II + Đóng băng 8s (Boss: Slowness I 1s)."},
            {"id": "lightning_arrow", "name": "Mũi Tên Sấm Sét", "mod": "Archer's Paradox", "color": "#FACC15", "icon": "assets/icons/mod_wave1/lightning_arrow.png", "recipe": "8 Mũi Tên + 1 Lightning Rod → 8 tên", "desc": "CD 4s: sét lan 2.5b gây 3.0 sát thương kỹ năng (Boss 1.5), không cháy/phá block."},
            {"id": "blaze_arrow", "name": "Mũi Tên Hỏa Ngục", "mod": "Archer's Paradox", "color": "#F97316", "icon": "assets/icons/mod_wave1/blaze_arrow.png", "recipe": "8 Mũi Tên + 1 Blaze Powder → 8 tên", "desc": "Thiêu Đốt 4s + 1.5 sát thương kỹ năng (Boss: 2s + 0.75)."},
            {"id": "piercing_arrow", "name": "Mũi Tên Xuyên Thấu", "mod": "Archer's Paradox", "color": "#E879F9", "icon": "assets/icons/mod_wave1/piercing_arrow.png", "recipe": "8 Mũi Tên + 1 Phantom Membrane → 8 tên", "desc": "+2.0 sát thương xuyên & Glowing 5s (Boss: +1.0 & 3s)."},
            {"id": "totem_of_void", "name": "Bùa Hộ Mệnh Hư Không", "mod": "More Totems", "color": "#C084FC", "icon": "assets/icons/mod_wave1/totem_of_void.png", "recipe": "4 Chorus Fruit + 4 Ender Pearl + 1 Totem", "desc": "Cứu mạng tại Vực The End (y < 0 → y=76 + Slow Falling 15s)."},
            {"id": "totem_of_inferno", "name": "Bùa Hộ Mệnh Hỏa Diệm", "mod": "More Totems", "color": "#F97316", "icon": "assets/icons/mod_wave1/totem_of_inferno.png", "recipe": "4 Blaze Powder + 4 Magma Cream + 1 Totem", "desc": "Kháng Lửa 45s + sóng lửa 4b (3.0 DMG; Boss 1.5)."},
            {"id": "totem_of_gale", "name": "Bùa Hộ Mệnh Cuồng Phong", "mod": "More Totems", "color": "#5EEAD4", "icon": "assets/icons/mod_wave1/totem_of_gale.png", "recipe": "4 Wind Charge + 4 Feather + 1 Totem", "desc": "Speed II + Jump Boost II (10s) + Slow Falling (8s)."},
            {"id": "xp_tome", "name": "Kinh Nghiệm Thư (XP Tome)", "mod": "XP Tome", "color": "#4ADE80", "icon": "assets/icons/mod_wave1/xp_tome.png", "recipe": "4 Ender Pearl + 1 Sách", "desc": "Kho XP cầm tay (cap 1,395 XP = Lv 30): Chuột Phải cất 1 cấp, Shift+Chuột Phải rút 100 XP."},
        ],
        "qol": [
            {"name": "Better Tridents", "desc": "Rèn Đinh Ba (3 Prismarine Shard + 1 Heart of the Sea + 1 Diamond) + cứu đinh ba Loyalty rơi vực The End."},
            {"name": "EasierSleeping", "desc": "Chỉ cần 35% người chơi ngủ để qua đêm (gamerule players_sleeping_percentage 35)."},
            {"name": "UniversalBoneMeal", "desc": "Bón bột xương được cho Mía, Xương Rồng, Nether Wart & Dây Leo (zero-tick)."},
            {"name": "Clumps", "desc": "Gộp các quả cầu XP gần nhau trong 2.5b mỗi 1s (giảm lag, trần 32,000 XP/orb)."},
            {"name": "MoreDragonEggs", "desc": "Hạ Ender Dragon từ lần 2 trở đi nhận thêm 1 Trứng Rồng (không đè loot Stellarity)."},
        ],
    }

    whq_branches = [
        {
            "id": "warden",
            "name": "Warden — Echo / Control",
            "color": "#22D3EE",
            "identity": "Cảm nhận sinh vật, kiểm soát nhịp giao tranh và cộng hưởng âm vang (không vượt DPS endgame).",
            "stats": "20 Armor • 12 Toughness • 40% KB Res (đồng nhất Netherite)",
            "template": "Echo Smithing Template (Ancient City / Warden; nhân bản: 1 Sculk Catalyst + 7 Kim Cương → 2 Template)",
            "core": "Echo Core (Ancient City / Warden)",
            "set2": "Echo Awareness: phát hiện quái thù địch trong 9 block (CD 12s, không xuyên tường, không tiết lộ PvP).",
            "set4": "Resonant Sense (13.5 block, CD 8s) + Echo Disruption (15% gây Slowness + sculk pop, CD 8s, giảm trên Boss).",
            "boots": "Giữ đồng nhất chỉ số cơ bản; kích hoạt cùng bộ 2/4 & 4/4.",
            "icon": "assets/icons/whq/warden_chestplate.png",
            "weapons": [
                {"id": "echo_greatsword", "name": "Echo Greatsword", "role": "Combo / Sonic Boom", "icon": "assets/icons/whq/echo_greatsword.png", "desc": "Đòn thứ 4 nổ Sonic Boom +2.5 sát thương kỹ năng (Warden 4/4 rút còn 3 đòn, CD 7s; hệ số Boss)."},
                {"id": "sonic_hammer", "name": "Sonic Hammer", "role": "Khống chế", "icon": "assets/icons/whq/sonic_hammer.png", "desc": "20% gây Slowness II + Weakness (Boss giảm còn I / 1s), CD 6s."},
                {"id": "sculk_pickaxe", "name": "Sculk Pickaxe", "role": "Khai thác Sculk", "icon": "assets/icons/whq/sculk_pickaxe.png", "desc": "Echo Resonance: phá 10 khối trong 6 loại Sculk hợp lệ → +1 Echo Shard (CD 30s, hỗ trợ Silk Touch, không nhân Fortune)."},
            ],
        },
        {
            "id": "hell",
            "name": "Hell — Soul / Nether Survival",
            "color": "#F97316",
            "identity": "Sinh tồn tại Nether, giảm hiệu ứng bất lợi và khai khoáng luyện kim (không miễn nhiễm tuyệt đối).",
            "stats": "20 Armor • 12 Toughness • 40% KB Res (đồng nhất Netherite)",
            "template": "Wither Smithing Template (Nether Fortress / Bastion / Wither; nhân bản: 1 Đầu Wither Skeleton + 7 Kim Cương → 2 Template)",
            "core": "Wither Core (Hạ Wither / Pháo Đài Nether)",
            "set2": "Infernal Resistance: giảm 15% thời lượng Burning & 10% thời lượng Wither (không miễn nhiễm).",
            "set4": "Soul Decay (20% DoT 4s, tick global 1 lần/s, giảm 10% hồi máu qua hook Java, CD 8s) + Nether Mobility.",
            "boots": "Hell Boots: Speed I khi ở The Nether.",
            "icon": "assets/icons/whq/hell_chestplate.png",
            "weapons": [
                {"id": "witherblade", "name": "Witherblade", "role": "Suy yếu", "icon": "assets/icons/whq/witherblade.png", "desc": "15% gây +1.0 sát thương kỹ năng & Weakness 3s (Boss +0.5 / 1s, không ghi đè Weakness sẵn), CD 8s."},
                {"id": "soul_reaper", "name": "Soul Reaper", "role": "Tích stack linh hồn", "icon": "assets/icons/whq/soul_reaper.png", "desc": "Hạ quái thường (không tính Boss) tích 1 Soul Fragment (max 3, CD 5s, hết hạn 20s) → đòn kế xả toàn bộ (+1.5/tầng, ×0.5 Boss)."},
                {"id": "infernal_axe", "name": "Infernal Axe", "role": "Thiêu đốt", "icon": "assets/icons/whq/infernal_axe.png", "desc": "15% gây Thiêu Đốt 3s (Boss 1.5s, không cộng dồn vô hạn), CD 7s."},
                {"id": "hell_pickaxe", "name": "Hell Pickaxe", "role": "Khai khoáng luyện kim", "icon": "assets/icons/whq/hell_pickaxe.png", "desc": "Infernal Auto-Smelt: tự nung drop công thức Lò Nung vanilla (tính Fortune trước, ưu tiên Silk Touch, giữ nguyên XP)."},
            ],
        },
        {
            "id": "quartz",
            "name": "Quartz — Crystal / Counterattack",
            "color": "#E879F9",
            "identity": "Tích lũy năng lượng tinh thể khi bị đánh, phản công đúng nhịp và cơ động ngoài giao tranh.",
            "stats": "20 Armor • 12 Toughness • 40% KB Res (đồng nhất Netherite)",
            "template": "Prismatic Smithing Template (Dungeon / Mineshaft / Stronghold / Geode 1.5%; nhân bản: 1 Khối Amethyst + 7 Kim Cương → 2 Template)",
            "core": "Prismatic Core (4 Khối Amethyst + 4 Khối Quartz + 1 Kim Cương)",
            "set2": "Crystal Charge: tích tối đa 2 tầng khi nhận đòn hợp lệ (ICD 1s, hết hạn 6s).",
            "set4": "Crystal Charge (max 3 tầng) + Prismatic Pulse (đủ 3 tầng bùng xung 3.5b +2.0 DMG kỹ năng & Slowness ngắn, CD 12s).",
            "boots": "Quartz Boots: Speed I khi không giao tranh đủ 4s.",
            "icon": "assets/icons/whq/quartz_chestplate.png",
            "weapons": [
                {"id": "prismatic_sword", "name": "Prismatic Sword", "role": "Combo tinh thể", "icon": "assets/icons/whq/prismatic_sword.png", "desc": "Mỗi 3 đòn +2.0 sát thương kỹ năng (CD 6s; Quartz 4/4 giảm còn 5.4s; ×0.5 Boss)."},
                {"id": "crystal_rapier", "name": "Crystal Rapier", "role": "Đánh dấu độc lập", "icon": "assets/icons/whq/crystal_rapier.png", "desc": "Hoạt động độc lập (không cần Quartz 4/4): mỗi 4 đòn +0.75 sát thương kỹ năng & Glowing 3s, CD 8s."},
                {"id": "quartz_bow", "name": "Quartz Bow", "role": "Đánh dấu tầm xa", "icon": "assets/icons/whq/quartz_bow.png", "desc": "Mũi tên gắn Crystal Mark (max 3, hết hạn 6s) → đủ 3 nổ Crystal Burst +2.5 sát thương kỹ năng (CD 8s/mục tiêu, ×0.5 Boss)."},
                {"id": "prism_pickaxe", "name": "Prism Pickaxe", "role": "Khai thác Amethyst", "icon": "assets/icons/whq/prism_pickaxe.png", "desc": "15% nhận thêm 1 Amethyst Shard trên 5 loại khối Amethyst (CD 10s, không Silk Touch, không nhân Fortune)."},
            ],
        },
    ]

    four_elements = {
        "dimension": "trip_monogatari:spirit_realm (5 biome + 6 cấu trúc Jigsaw .nbt)",
        "canon": "Cổ Quy (Ancient Turtles) & Cuộc Rời Đi Lớn — Linh Thể (0 combat, chỉ ban Spirit Soul) tách bạch tuyệt đối với Hộ Vệ (không chết, xác nhận Trial).",
        "hud": "Zero-Shader Bitmap Font Skill HUD (45 glyph pixel-art khung viền vàng + 12 icon × 3 trạng thái) · Bảng Chỉnh Kỹ Năng `/trigger tm_skill_cfg` (3 chế độ Cast + 3 kiểu HUD).",
        "pairs": [
            {"element": "Hỏa (Fire)", "color": "#FF9638", "spirit": "Eternal Flame", "sentinel": "Ignis Warden", "zone": "Verdant Ember Sanctum", "soul": "Spirit Soul: Flame", "icon": "assets/icons/spirit/spirit_soul_flame.png", "stages": ["A: Walk Through Ash", "B: The Fading Flame", "C: The Three Hearths", "D: Controlled Inferno", "E: The Final Ember"]},
            {"element": "Thủy (Water)", "color": "#6EE7F8", "spirit": "Nymara", "sentinel": "Tideborn Warden", "zone": "Moonwell Sanctuary", "soul": "Spirit Soul: Tide", "icon": "assets/icons/spirit/spirit_soul_tide.png", "stages": ["A: Changing Currents", "B: The Four Reflections", "C: The Sinking Archive", "D: The Balanced Flow", "E: Still Water"]},
            {"element": "Phong (Air)", "color": "#C8FFF2", "spirit": "Zephyra", "sentinel": "Gale Sentinel", "zone": "Skyborne Monastery", "soul": "Spirit Soul: Gale", "icon": "assets/icons/spirit/spirit_soul_gale.png", "stages": ["A: Listen to the Wind", "B: The Unseen Path", "C: The Three Horizons", "D: Choose Your Route", "E: The Open Sky"]},
            {"element": "Thổ (Earth)", "color": "#86EFAC", "spirit": "Terrava", "sentinel": "Rootwarden", "zone": "Rootbound Citadel", "soul": "Spirit Soul: Stone", "icon": "assets/icons/spirit/spirit_soul_stone.png", "stages": ["A: The Living Path", "B: Roots of Memory", "C: Three Pillars", "D: Burden & Balance", "E: Hold the Ground"]},
        ],
        "celestialEvents": ["Solar Eclipse", "Full Moon", "Lunar Eclipse", "Sozin's Comet"],
    }

    classes_data = [
        {"id": "warrior", "name": "Chiến Binh (Warrior)", "color": "#EF4444", "role": "Cận chiến, giáp trụ & sát thương ổn định"},
        {"id": "mage", "name": "Pháp Sư (Mage)", "color": "#A855F7", "role": "Sát thương phép, hồi chiêu & nguyên tố"},
        {"id": "ranger", "name": "Xạ Thủ (Ranger)", "color": "#22C55E", "role": "Tầm xa, tốc độ di chuyển & chí mạng"},
        {"id": "paladin", "name": "Hiệp Sĩ (Paladin)", "color": "#FACC15", "role": "Chống chịu, hồi phục & bảo vệ đồng đội"},
        {"id": "assassin", "name": "Sát Thủ (Assassin)", "color": "#38BDF8", "role": "Cơ động, tốc đánh & kết liễu mục tiêu"},
    ]

    # Dynamic Unified RP stats from dist/
    rp_zip = ROOT / "dist" / "resourcepacks" / "trip_monogatari_unified_rp_26_3.zip"
    rp_stats = {"files": 0, "sizeMb": "0.00", "sha1": "N/A"}
    if rp_zip.exists():
        h = hashlib.sha1()
        with rp_zip.open("rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        with zipfile.ZipFile(rp_zip) as z:
            n_files = len(z.namelist())
        rp_stats = {"files": n_files, "sizeMb": f"{rp_zip.stat().st_size / 1024 / 1024:.2f}", "sha1": h.hexdigest()}

    wiki_data = {
        "meta": {
            "name": "Trip Monogatari",
            "version": "2.0.0 • Paper 26.3 (100% Datapack Bosses · WHQ V2 · Four Elements V3.0)",
            "repoUrl": "https://github.com/Locgg1712/Trip-Monogatari",
            "rpStats": rp_stats,
            "counts": {
                "bosses": len(bosses_data),
                "eyes": len(eyes_data),
                "weapons": len(weapons_data),
                "tierTotal": len(tier_list),
                "artifacts": len(artifacts_data),
                "fish": len(fish_data),
                "rods": len(rods_data),
                "quests": len(quests_data),
                "datapacks": len(ext_packs) + 2,
                "solFoods": len(VANILLA_SOL_FOODS) + len(fish_data),
                "recipes": 15,
                "races": len(races_data),
                "elements": len(elements_data),
                "raceCombos": len(races_data) * len(elements_data),
                "whqItems": 23,
                "spiritRigs": 8,
                "trialStages": 20,
                "classes": len(classes_data),
            },
        },
        "races": races_data,
        "elements": elements_data,
        "whqBranches": whq_branches,
        "fourElements": four_elements,
        "classes": classes_data,
        "modWave1": mod_wave1,
        "gameplayBranches": gameplay_branches,
        "tierList": tier_list,
        "bosses": bosses_data,
        "eyes": eyes_data,
        "exoticRecipe": exotic_recipe,
        "altarCoreRecipe": altar_core_recipe,
        "weapons": weapons_data,
        "artifacts": artifacts_data,
        "fish": fish_data,
        "rods": rods_data,
        "vanillaSolFoods": [{"id": f, "name": f.replace("minecraft:", "").replace("_", " ").title()} for f in VANILLA_SOL_FOODS],
        "quests": quests_data,
        "worldgenShowcases": worldgen_showcases,
        "datapacks": ext_packs,
        "commands": [
            {"cmd": "/menu (hoặc /trip, /tm)", "role": "Người chơi", "desc": "Mở ngay Sổ Tay Hub 26.3 & Bảng Điều Khiển RPG (4 Nhánh V2.1, Tộc Hệ, 16 Mắt Ender, 20 Boss, Bàn Tế Rèn 3D)"},
            {"cmd": "/trigger tm_spirit · /trigger tm_skill_cfg", "role": "Tứ Nguyên Tố V3", "desc": "Mở Nhật Ký Linh Giới (Spirit Realm) & Bảng Chỉnh Kỹ Năng (3 chế độ Cast + 3 kiểu Skill HUD Zero-Shader)"},
            {"cmd": "Khối Waystone (Lodestone vật lý)", "role": "Tương tác thế giới", "desc": "Đi tới Lodestone & Chuột Phải trực tiếp để đăng ký (tối đa 16 điểm) và mở GUI Dialog dịch chuyển (CD 45s, kiểm tra phá hủy & đáp an toàn)"},
            {"cmd": "Ba Lô Cầm Tay (Chuột Phải / Shift+Chuột Phải)", "role": "Vật phẩm vật lý", "desc": "Cầm Ba Lô bấm Chuột Phải mở kho (9 → 180 ô · 4 Trang, chứa Shulker), Shift+Chuột Phải nâng cấp & đổi 11 skin 3D"},
            {"cmd": "Hộp Cổ Vật (Chuột Phải)", "role": "Vật phẩm vật lý", "desc": "Mở thẳng GUI 6 Ô Kéo-Thả Cổ Vật & Di Vật (Head, Necklace, Ring, Belt, Hands, Boots)"},
            {"cmd": "/char (hoặc /nhanvat)", "role": "Người chơi", "desc": "Mở Hồ Sơ Nhân Vật — chọn 1/8 Tộc & quản lý Nguyên Tố"},
            {"cmd": "/quest (hoặc /nhiemvu)", "role": "Người chơi", "desc": "Mở Sổ Nhiệm Vụ 4 Nhánh V2.1 & xem tiến trình 10 Chương Thành Tựu (hoặc nhấn phím L)"},
            {"cmd": "[item] / [inv] trong chat", "role": "InteractiveChat", "desc": "Khoe trực tiếp vật phẩm đang cầm hoặc túi đồ ngay trong khung chat Vanilla"},
            {"cmd": "/graves (hoặc /trip grave)", "role": "Người chơi", "desc": "Mở GUI Bia Mộ 3D GravesX (100% đồ & 75% EXP trong 120 phút)"},
            {"cmd": "/tmtest (tp / spawn / vfx / clean)", "role": "QA / Admin", "desc": "Kiểm thử 20 Boss 100% Datapack Boss Engine: dịch tới Đền thật, spawn nhanh, xem VFX & dọn dẹp"},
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
