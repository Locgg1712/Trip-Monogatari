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
        "tremorzilla": ("assets/media/tremorzilla_arena.png", "Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37 — Jigsaw 2 mảnh West+East)", "Giữa vùng đất sét đỏ hoặc núi cao sừng sững đấu trường La Mã cổ bằng đá nhiều tầng treo cờ đỏ — chính giữa sân cát có bệ đá tím phát sáng xanh."),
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
        "RedstoneSlam": ("Giáng Quyền Lõi Lò", "2 vòng tròn đỏ rực (#FF2222) + tia lửa thu hẹp → né khỏi vòng trước khi nổ & đốt cháy!"),
        "RedstoneMineField": ("Bãi Mìn Đá Redstone", "Đá Redstone xoay quỹ đạo đỏ quanh thân → 2 đợt vòng mìn nổ lan từ 5b → 9.5b!"),
        "RedstoneOverload": ("Quá Tải Lò Phản Ứng", "Cầu năng lượng đỏ-cam tụ ở ngực + vòng báo 12b → lùi xa >12 block để tránh sóng nhiệt!"),
        "MegaLeapSlam": ("Nhảy Nghiền Song Chùy", "Vòng vàng cam (#F59E0B) khóa dưới chân mục tiêu → Boss bật nhảy giáng xuống làm chậm & hất tung!"),
        "MegaIronCharge": ("Xung Phong Thiết Giáp", "Đường thẳng bụi vàng kẻ tới mục tiêu → né ngang trước khi Boss húc xuyên 2 nhịp!"),
        "MegaQuakeCombo": ("Địa Chấn 3 Nhịp", "3 vòng sóng xung kích nối tiếp (5.5b → 8.5b → 11.5b) → chạy xa & nhảy tránh sóng cuối!"),
        "ShogunIaidoDash": ("Thánh Phán Đoạn Không", "Đường kiếm ánh kim vàng-trắng + hạt End Rod khóa mục tiêu → lướt siêu tốc kèm sét đánh!"),
        "ShogunParryCounter": ("Thánh Thuẫn Phản Trảm", "Cầu ánh sáng vàng (Kháng thương 1.2s) → đừng spam đánh gần, lùi khỏi vòng chém 8.5b!"),
        "ShogunCrimsonStorm": ("Vũ Bão Thánh Kiếm", "Lốc xoáy kiếm khí vàng-trắng + 2 đợt sóng quét & sét đánh (7.5b → 11b)!"),
        "GuardSpearThrust": ("Đột Kích Trường Thương", "Tia vàng kẻ thẳng từ mũi thương → né ngang trước khi Cận Vệ lao đâm!"),
        "GuardPhalanxWall": ("Đại Khiên Phản Chấn", "Dựng cầu khiên vàng + Resistance → lùi khỏi vòng 6.5b trước khi bị húc văng!"),
        "ImmortalBurrowAmbush": ("U Hồn Đột Kích", "Khói lửa linh hồn xanh ngọc + tia dẫn hướng → lao áp sát gây Wither!"),
        "ImmortalSoulBite": ("Tử Hồn Hấp Tinh", "Chùm tia xanh ngọc nối vào người chơi → rút sinh lực (tự hồi 28 HP) & gây Suy Yếu!"),
        "ImmortalUndyingSurge": ("Tử Linh Triệu Hồn", "Pháp trận lục bảo xoay quanh thân → nổ sóng linh hồn 10b & hồi 55 HP!"),
        "VoidWormBeam": ("Chùm Tia Hư Vô Xuyên Không", "Tia tím neon (#C084FC) + hơi thở rồng tụ sáng → né ngang chùm laser 2 nhịp & tránh Bay Lơ Lửng!"),
        "VoidWormCoilCrush": ("Xoáy Pha Lê Cuộn Siết", "Vòng pha lê tím xoay 9.5b hút người chơi vào tâm rồi cuộn siết nổ tung!"),
        "VoidWormRiftCollapse": ("Sụp Đổ Khe Nứt Thực Tại", "Cầu cổng tím khổng lồ + sét hư vô → tránh tâm 14b kẻo bị nâng lên cao & Mù Bóng Tối!"),
        "MoscoPounceSlam": ("Bổ Nhào Hút Huyết", "2 vòng đồng tâm Ngọc-Đỏ khóa dưới chân → bổ nhào gây Độc & tự hồi 35 HP!"),
        "MoscoHemolymphSpray": ("Phun Huyết Tương Độc", "Đường tia máu đỏ thẫm (#DC2626) + bào tử Crimson → né ngang để tránh Wither & Đói!"),
        "MoscoBloodFrenzy": ("Bạo Huyết Cuồng Phong", "Đập cánh tạo lốc huyết-ngọc 2 đợt (8b → 12.5b) + hồi 40 HP!"),
        "ForsakenSonicScreech": ("Tiếng Gầm Sóng Âm Sculk", "Tia xanh lam (#06B6D4) + hạt Sculk tụ ngực → bắn chùm Sonic Boom xuyên tường + Darkness!"),
        "ForsakenShadowPounce": ("Hư Ảnh Vồ Mồi", "Phủ Bóng Tối thoáng + giang cánh lao vồ → giơ khiên ngay khi màn hình tối lại!"),
        "ForsakenAbyssalDarkness": ("Vực Thẳm Câm Lặng", "Cầu năng lượng Sculk tụ sáng → 14 tia Sonic Boom tỏa tròn 360° bán kính 13b!"),
        "TremorAtomicBreath": ("Hơi Thở Nguyên Tử Godzilla", "Gai lưng tụ năng lượng xanh lục neon (#4ADE80) 1.1s → quét chùm tia hạt nhân + Sonic Boom + Đốt cháy!"),
        "TremorTailQuake": ("Quét Đuôi Địa Chấn", "2 vòng báo xanh-vàng (6.5b & 11.5b) → quét đuôi nổ địa chấn hất văng cực mạnh!"),
        "TremorNuclearMeltdown": ("Tan Chảy Lò Hạt Nhân", "Gầm tụ cầu phóng xạ xanh neon → 3 đợt sóng hạt nhân mở rộng (7.5b → 12b → 16b) + sét đánh!"),
        "HullbreakerAbyssalLunge": ("Húc Hạm Vực Thẳm", "Vệt bọt biển xanh dương (#0EA5E9) khóa thẳng mục tiêu → húc văng + Mệt Mỏi Khai Thác!"),
        "HullbreakerMaelstrom": ("Xoáy Nước Hấp Thôn", "Vòng xoáy nước xanh lam kéo hút mạnh (13b) vào hàm răng khổng lồ rồi ngoạm mạnh!"),
        "HullbreakerDepthCrush": ("Áp Suất Đáy Biển", "Cầu áp suất xanh thẳm → gọi sét đại dương & 2 đợt sóng thủy triều (9b → 14.5b)!"),
        "LuxVolcanicEruption": ("Hơi Thở Dung Nham", "Đường tia cam rực (#F97316) + phun nham thạch → né ngang cột lửa đốt cháy 5 giây!"),
        "LuxMeteorStomp": ("Giậm Chân Thiên Thạch", "Nhảy cao + 2 vòng vàng-cam (8.5b & 13.5b) → giậm đất nổ 2 tầng dung nham hất tung!"),
        "LuxExtinctionCataclysm": ("Đại Diệt Chủng Núi Lửa", "Gầm tụ cầu magma + sét lửa → 3 đợt sóng tuyệt chủng lan rộng tới 18 block!"),
        "DevilHellfireTrident": ("Phóng Đinh Ba Hỏa Ngục", "Đường tia lửa cam-đỏ nối thẳng mục tiêu → nổ hỏa cầu & đốt cháy 4.5s!"),
        "DevilInfernoDive": ("Hỏa Dục Bổ Nhào", "Vòng lửa khóa điểm rơi → vỗ cánh bổ nhào đập vòng lửa địa ngục 7.5b!"),
        "DevilBrimstoneNova": ("Bão Lưu Huỳnh Hỏa Ngục", "Cầu lửa đỏ thẫm → 2 vòng sóng Flame & Soul Fire lan rộng 6.5b → 11.5b!"),
        "GrimgarEarthquakeSmash": ("Búa Rìu Nứt Đất", "Vòng cam đất (#D97706) + khói bốc lên → giáng đại rìu nứt đất hất tung & làm chậm!"),
        "GrimgarFrenzyCleave": ("Liên Trảm Cuồng Chiến", "Tia báo cam-đỏ → lao áp sát tung 2 nhát chém quét Sweep Attack liên hoàn!"),
        "GrimgarWarlordRampage": ("Bạo Nộ Chiến Tướng", "Khí đỏ-vàng xoay quanh thân + tăng tốc → càn quét vòng rộng 9.5b!"),
        "MarrowPlagueNova": ("Nổ Bào Tử Ôn Dịch", "Vòng khói xanh chanh (#84CC16) phình to → phát tán Poison II & Đói!"),
        "MarrowBlightCleave": ("Lưỡi Hái Xương Độc", "Vệt chém xanh độc → lao tới chém gây Wither & Choáng Váng (Nausea)!"),
        "MarrowPestilenceStorm": ("Bão Bệnh Dịch Cổ Đại", "Lốc xoáy bào tử xanh lục → 2 đợt sóng độc (7.5b → 11.5b) gây Poison II + Weakness II!"),
        "MorbexDreadBarrage": ("Loạt Sóng Kinh Hoàng", "2 tia tím đen (#9333EA) + linh hồn bắn nối tiếp → gây Wither & Mù thoáng!"),
        "MorbexVoidRitual": ("Nghi Thức Triệu Vực", "Pháp trận tím hút nhẹ vào tâm (10b) rồi kích nổ cầu linh hồn & Darkness!"),
        "MorbexSoulHarvest": ("Gặt Hồn Đoạt Mệnh", "Vòng lưỡi hái tím rộng 10.5b → quét Sweep Attack gây Wither II & tự hồi 42 HP!"),
        "ChallengerRoyalCleave": ("Vòng Bài & Hoàng Kiếm Trảm", "Lá bài xanh-vàng xoay quỹ đạo quanh thân → chém vòng rộng 7.5b!"),
        "ChallengerJudgmentThrust": ("Kiếm Phán Xét Hoàng Gia", "Tia băng lam (#6AE4FF) kẻ thẳng mục tiêu → đâm lướt cực nhanh kèm hạt End Rod!"),
        "MagnetronMagneticPull": ("Trường Lực Hút Từ Tính", "Vòng điện từ xanh dương (#3B82F6) + tia lửa điện → kéo mạnh vào tâm rồi giật sét!"),
        "MagnetronPolarityBeam": ("Tia Đảo Cực Điện Từ", "Đường tia điện xanh-trắng → bắn xuyên & hất ngược cực mạnh!"),
        "FarseerPsychicBeam": ("Nhãn Quang Thiên Hà", "Vòng thiên hà tím-trắng tích sáng trên đầu → bắn tia tâm linh 14b gây Bay Lơ Lửng!"),
        "FarseerMindShatter": ("Vỡ Vụn Tâm Trí", "Vòng sao tím hồng xoay quanh mục tiêu → nổ hơi thở rồng gây Choáng & Phát Sáng!"),
        "MimicTongueLash": ("Quất Lưỡi Bắt Mồi", "Tia hồng-đỏ (#F43F5E) vươn thẳng 9b → kéo giật người chơi lại sát hàm răng!"),
        "MimicLeapingChomp": ("Bật Nhảy Ngoạm Vàng", "Vòng vàng kim khóa điểm rơi → bật nhảy cắn mạnh tung mưa hạt vàng!"),
        "WitchHexPotion": ("Kaidaia • Bình Nguyền Hỗn Mang", "Tia thuốc tím (#C084FC) + vòng độc 6.5b tại mục tiêu → gây Độc & Làm Chậm!"),
        "WitchCovenRitual": ("Kaidaia • Pháp Trận Tam Tỷ", "Vòng sao tím xoay quanh Trưởng Tỷ → nổ sóng rồng 10b & hồi 22 HP!"),
        "MalificaiaBloodHex": ("Malificaia • Huyết Hỏa Đốt Hồn", "Tia đỏ thẫm (#EF4444) từ Nhị Tỷ → bùng cột lửa máu gây Cháy + Wither & hút 16 HP!"),
        "SylvanaiaDeathRitual": ("Sylvanaia • Khúc Cầu Hồn Băng Tử", "Vòng lửa linh hồn xanh ngọc (#22D3EE) + tuyết từ Tam Muội → gây Làm Chậm II + Suy Yếu + Darkness!"),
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
                {"src": "assets/media/tremorzilla_arena.png", "caption": "Đấu Trường Lò Phản Ứng Tremorzilla 29×29 (Trip Monogatari Worldgen độc quyền!)"},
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

    # 10. Unified Server-Wide Weapon Tier List (50 Weapons: Trip Monogatari 24 + Stellarity 15 + Incendium 11)
    tier_map_tm = {
        "lux_sunbreak_greatsword": "S+",
        "astral_void_blade": "S+",
        "forsaken_sculk_scythe": "S+",
        "hullbreaker_abyssal_blade": "S",
        "tremor_creation_splitter": "S",
        "holy_well_aegis": "S+",
        "shogun_muramasa": "S",
        "hemolymph_bloodedge": "S",
        "aegir_ocean_trident": "S",
        "magnetron_mjolnir": "A",
        "blazing_demon_greataxe": "A",
        "marrow_plague_longsword": "A",
        "morbex_magi_scythe": "A",
        "farseer_watcher_claymore": "A",
        "freya_celestial_bow": "A",
        "medusa_aegis_shield": "A",
        "redstone_fuse_hammer": "B",
        "megaknight_fuse_blade": "B",
        "grimgar_demonic_cleaver": "B",
        "immortal_lichblade": "B",
        "challenger_royal_greatsword": "B",
        "witch_coven_loki_staff": "B",
        "royal_guard_tyr_shield": "B",
        "mimic_vampiric_needle": "B",
    }
    tier_list = []
    for w in weapons_data:
        tier_list.append(
            {
                "id": w["id"],
                "name": w["name"],
                "rank": tier_map_tm.get(w["id"], "B"),
                "source": "Trip Monogatari",
                "sourceKey": "TM",
                "icon": w["icon"],
                "px": False,
                "stats": f"{w['dmg']} DMG • {w['atkPerSec']}/s" if w["dmg"] is not None else (f"+{w['shieldArmor']} Giáp" if w["shieldArmor"] else "Cung 3D"),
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

    wiki_data = {
        "meta": {
            "name": "Trip Monogatari",
            "version": "1.2.0 • Paper 26.3",
            "repoUrl": "https://github.com/Locgg1712/Trip-Monogatari",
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
            },
        },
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
            {"cmd": "/trigger tm_dialog", "role": "Người chơi", "desc": "Mở Sổ Tay & Bảng Điều Khiển RPG 26.3 (4 Tab Thành Tựu 89 Mốc, 16 Mắt Ender, Triệu Hồi World Boss, Bàn Tế Rèn 3D)"},
            {"cmd": "Phím L (Advancements)", "role": "Người chơi", "desc": "Mở cây 4 Tab Thành Tựu Trip Monogatari (89 Mốc / 10 Chương) cùng Thành Tựu Stellarity, Incendium & Dungeons & Taverns"},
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
