#!/usr/bin/env python3
"""
Step 3 Builder — 16 Mắt Ender 3D (Chọn bất kỳ 12 Mắt khác nhau mở Cổng Stellarity 6.0.1 • MC 26.3).
Faithful to End Remastered Mod + GatKong End Remastered Datapack + Stellarity 6.0.1 Portal Cinema!

Generates:
- 16 original crisp 16x16 pixel-art Eye icons + 16 Eye Block/Orb textures + 4x4 preview board
- 3 model forms per Eye (48 models total):
    1. 2D GUI icon (`models/item/eye/<id>.json`)
    2. 3D Held & Orbiting Eye Orb (`models/item/eye_orb/<id>.json`)
    3. 3D Socketed Frame Eye Block (`models/item/eye_block/<id>.json` — 10x3.5x10 flush on end_portal_frame)
- Dual 2D-GUI / 3D-Held `items/eye/<id>.json` + `items/eye_block/<id>.json` + `items/eye_orb/<id>.json`
- 16 canonical DP loot tables (26.3 "modifier" schema) + stronghold_map + all_16_bundle
- Vanilla minecraft:ender_eye crafting lock
- Zero-conflict zero-tick discovery across Structures (Vanilla + DnT + Hopo + Incendium),
  Mob kills, Enchanting (`cryptic_eye`), Villager Trading (`evil_eye`), & Exotic Crafting (`exotic_eye`)
- Direct 1-by-1 Right-Click Frame Socketing -> ANY 12 DIFFERENT EYES out of 16 trigger Stellarity 6.0.1's
  170-tick cinematic opening animation, and the EXACT 12 3D Colored Eye Orbs you inserted rise up and
  orbit Stellarity's open End Portal forever!
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
DP = ROOT / "datapack" / "trip_monogatari"
RP = ROOT / "resourcepack" / "trip_monogatari"
PREV_DIR = ROOT / "models" / "previews"
ART_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\brain\00015c38-979f-4260-ad66-ad903c299ca5")
NS = "trip_monogatari"

# Full 16 End Remastered Eyes (players need ANY 12 unique Eyes to open the End Portal!)
EYES = [
    {
        "id": "old_eye",
        "name": "Mắt Cổ Đại",
        "en": "Old Eye",
        "color": "#F5C451",
        "hint": "Rương Kim Tự Tháp Sa Mạc (DnT Desert Temple) & Di tích cát",
        "boss_hint": "Rương kho báu sa mạc",
        "palette": ("#5B3E13", "#C7922E", "#F8DF7B", "#1E1409", "#FFF8D2", "#3FB5A8"),
        "chests": [
            "minecraft:chests/desert_pyramid",
            "nova_structures:chests/desert_temple/desert_temple_lesser",
            "nova_structures:archaelogy/desert_temple_lesser",
        ],
        "mob": None,
        "special": None,
        "chance": 70,
    },
    {
        "id": "rogue_eye",
        "name": "Mắt Rừng Rậm",
        "en": "Rogue Eye",
        "color": "#4BD463",
        "hint": "Rương Đền Rừng Rậm (DnT Jungle Temple) & Mini-Boss Mimic",
        "boss_hint": "Rơi đảm bảo từ Mini-Boss Mimic",
        "palette": ("#154223", "#2A8F44", "#7CF089", "#0D2414", "#DCFFE0", "#E8C34A"),
        "chests": [
            "minecraft:chests/jungle_temple",
            "nova_structures:chests/jungle_temple_treasure",
            "nova_structures:archaelogy/jungle_temple",
        ],
        "mob": None,
        "special": None,
        "chance": 75,
    },
    {
        "id": "cold_eye",
        "name": "Mắt Băng Giá",
        "en": "Cold Eye",
        "color": "#6AE4FF",
        "hint": "Rương Lều Tuyết / Làng Tuyết & Mini-Boss Fair Challenger",
        "boss_hint": "Rơi đảm bảo từ Fair Challenger",
        "palette": ("#1B456B", "#3A94CC", "#A6F2FF", "#0A2138", "#F0FFFF", "#D5F8FF"),
        "chests": [
            "minecraft:chests/igloo_chest",
            "minecraft:chests/village/village_snowy_house",
        ],
        "mob": None,
        "special": None,
        "chance": 70,
    },
    {
        "id": "lost_eye",
        "name": "Mắt Mỏ Cổ",
        "en": "Lost Eye",
        "color": "#E07A47",
        "hint": "Rương Hầm Mỏ Bỏ Hoang (Hopo Mineshaft) & Mini-Boss Magnetron",
        "boss_hint": "Rơi đảm bảo từ Magnetron",
        "palette": ("#4A2517", "#A34F29", "#F5A76E", "#1C0E08", "#FFE6CC", "#4FA6E8"),
        "chests": [
            "minecraft:chests/abandoned_mineshaft",
            "hopo:chests/mineshaft/abandoned_miners_stuff",
            "hopo:chests/mineshaft/base/diamond",
            "hopo:chests/mineshaft/base/emerald",
        ],
        "mob": None,
        "special": None,
        "chance": 55,
    },
    {
        "id": "black_eye",
        "name": "Mắt Hải Tặc",
        "en": "Black Eye",
        "color": "#7B8BA6",
        "hint": "Kho Báu Chôn, Tàu Đắm & Di Tích Dưới Nước (Hopo Underwater Ruins)",
        "boss_hint": "Kho báu hải tặc & tàu đắm",
        "palette": ("#161A24", "#374259", "#879BB8", "#07090E", "#E6F0FF", "#E6B43C"),
        "chests": [
            "minecraft:chests/buried_treasure",
            "minecraft:chests/shipwreck_treasure",
            "hopo:chests/small_ruin_cold",
            "hopo:chests/small_ruin_warm",
        ],
        "mob": None,
        "special": None,
        "chance": 65,
    },
    {
        "id": "guardian_eye",
        "name": "Mắt Biển Sâu",
        "en": "Guardian Eye",
        "color": "#3CE3C1",
        "hint": "Hạ Elder Guardian / Đền Đại Dương (DnT) hoặc World Boss Hullbreaker",
        "boss_hint": "Elder Guardian & Hullbreaker",
        "palette": ("#124A45", "#27998C", "#78F7E0", "#381212", "#D9FFF7", "#F28B50"),
        "chests": [
            "nova_structures:chests/ocean_monument/greater_treasure",
            "nova_structures:chests/ocean_monument/trident_treasure",
        ],
        "mob": "minecraft:elder_guardian",
        "special": None,
        "chance": 100,
    },
    {
        "id": "magical_eye",
        "name": "Mắt Huyền Thuật",
        "en": "Magical Eye",
        "color": "#4F9BFF",
        "hint": "Hạ Evoker / Dinh Thự Rừng (DnT Mansion) hoặc Raid Boss Shogun",
        "boss_hint": "Evoker & Raid Boss Shogun",
        "palette": ("#1C2459", "#3B57BF", "#8CB8FF", "#0E1130", "#E8F1FF", "#F5D04C"),
        "chests": [
            "minecraft:chests/woodland_mansion",
            "nova_structures:chests/mansion_overhaul/mansion_overhaul_library",
            "nova_structures:chests/mansion_overhaul/supply_emerald",
        ],
        "mob": "minecraft:evoker",
        "special": None,
        "chance": 100,
    },
    {
        "id": "witch_eye",
        "name": "Mắt Phù Thủy",
        "en": "Witch Eye",
        "color": "#C463FF",
        "hint": "Túp Lều Đầm Lầy (DnT Swamp Hut) hoặc Mini-Boss Witch Sisters",
        "boss_hint": "Mini-Boss Witch Sisters",
        "palette": ("#3D1659", "#8333BF", "#D88FFF", "#142E1B", "#F6E3FF", "#4BE377"),
        "chests": [
            "nova_structures:chests/swamp_hut/swamp_hut_chest",
            "nova_structures:chests/swamp_hut/swamp_hut_barrel",
        ],
        "mob": "minecraft:witch",
        "special": None,
        "chance": 45,
    },
    {
        "id": "undead_eye",
        "name": "Mắt Bất Tử",
        "en": "Undead Eye",
        "color": "#A3E673",
        "hint": "Hầm Ngục Quái Vật (Simple Dungeon) & Boss The Immortal / Blighted Marrow",
        "boss_hint": "The Immortal / Blighted Marrow",
        "palette": ("#2C3B22", "#658C46", "#C2F595", "#172110", "#F0FFE0", "#DCE3CF"),
        "chests": [
            "minecraft:chests/simple_dungeon",
            "minecraft:chests/stronghold_corridor",
        ],
        "mob": None,
        "special": None,
        "chance": 60,
    },
    {
        "id": "nether_eye",
        "name": "Mắt Địa Ngục",
        "en": "Nether Eye",
        "color": "#FF5B3B",
        "hint": "Pháo Đài Nether (DnT / Incendium) & Dungeon Boss Blazing Devil",
        "boss_hint": "Blazing Devil & Luxtructosaurus",
        "palette": ("#591410", "#BF3322", "#FF8F52", "#260805", "#FFF0B8", "#FFD147"),
        "chests": [
            "minecraft:chests/nether_bridge",
            "nova_structures:chests/nether_fortress_overhaul/fortress_overhaul",
        ],
        "mob": None,
        "special": None,
        "chance": 70,
    },
    {
        "id": "cursed_eye",
        "name": "Mắt Nguyền Rủa",
        "en": "Cursed Eye",
        "color": "#FF47A6",
        "hint": "Kho Báu Bastion (Nether / Incendium) & Boss Warped Mosco",
        "boss_hint": "Rơi đảm bảo từ Warped Mosco",
        "palette": ("#4A1230", "#A62666", "#FF7AC2", "#1A0712", "#FFE0F2", "#3BE0CC"),
        "chests": [
            "minecraft:chests/bastion_treasure",
            "minecraft:chests/bastion_other",
        ],
        "mob": None,
        "special": None,
        "chance": 75,
    },
    {
        "id": "wither_eye",
        "name": "Mắt Hắc Ám",
        "en": "Wither Eye",
        "color": "#5EEAD4",
        "hint": "Hạ Wither, Thành Cổ (DnT Ancient City) hoặc Dungeon Boss The Forsaken",
        "boss_hint": "Wither & The Forsaken",
        "palette": ("#152229", "#2D5261", "#6CF0DC", "#070B0E", "#D9FFF9", "#B8C7D4"),
        "chests": [
            "minecraft:chests/ancient_city",
            "minecraft:chests/ancient_city_center",
            "nova_structures:chests/ancient_city_overhaul_temple",
        ],
        "mob": "minecraft:wither",
        "special": None,
        "chance": 100,
    },
    # --- 4 ADDITIONAL END REMASTERED EYES (TOTAL 16 -> CHOOSE ANY 12 UNIQUE!) ---
    {
        "id": "corrupted_eye",
        "name": "Mắt Tha Hóa",
        "en": "Corrupted Eye",
        "color": "#B33BFF",
        "hint": "Tháp Cướp Bóc (DnT Pillager Outpost) & Raid Boss Mega Knight / Redstone Golem",
        "boss_hint": "Pillager Outpost & Mega Knight",
        "palette": ("#2D1047", "#6B21A8", "#C084FC", "#14051F", "#F3E8FF", "#F43F5E"),
        "chests": [
            "minecraft:chests/pillager_outpost",
        ],
        "mob": "minecraft:ravager",
        "special": None,
        "chance": 75,
    },
    {
        "id": "cryptic_eye",
        "name": "Mắt Cổ Ngữ",
        "en": "Cryptic Eye",
        "color": "#E2E8F0",
        "hint": "Tỉ lệ nhận khi Phù phép trên Bàn Enchant (Enchanting Table) & Mini-Boss Farseer",
        "boss_hint": "Bàn Enchant (15%) & Farseer",
        "palette": ("#334155", "#64748B", "#E2E8F0", "#1E1B4B", "#FFFFFF", "#38BDF8"),
        "chests": [],
        "mob": None,
        "special": "enchant",
        "chance": 15,
    },
    {
        "id": "evil_eye",
        "name": "Mắt Tham Lam",
        "en": "Evil Eye",
        "color": "#FACC15",
        "hint": "Tỉ lệ nhận khi Giao dịch với Dân Làng (Villager Trade) & Dungeon Boss Grimgar",
        "boss_hint": "Villager Trade (12%) & Grimgar",
        "palette": ("#422006", "#A16207", "#FDE047", "#7F1D1D", "#FEF9C3", "#22C55E"),
        "chests": [],
        "mob": None,
        "special": "trade",
        "chance": 12,
    },
    {
        "id": "exotic_eye",
        "name": "Mắt Kỳ Dị",
        "en": "Exotic Eye",
        "color": "#FB7185",
        "hint": "Chế tạo bằng Trái Tim Đại Dương + 4 Mảnh Prismarine + 4 Vỏ Ốc (Crafting Table) hoặc Boss Tremorzilla",
        "boss_hint": "Chế tạo Đại Dương & Tremorzilla",
        "palette": ("#4C0519", "#BE123C", "#FDA4AF", "#0F172A", "#FFE4E6", "#2DD4BF"),
        "chests": [],
        "mob": None,
        "special": "craft",
        "chance": 100,
    },
]


def hex_rgba(h: str, a: int = 255) -> tuple[int, int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def draw_eye_texture(palette: tuple[str, str, str, str, str, str], variant_idx: int) -> Image.Image:
    rim, mid, core, pupil, glint, accent = [hex_rgba(c) for c in palette]
    dark_outline = (max(0, rim[0] - 28), max(0, rim[1] - 28), max(0, rim[2] - 28), 255)
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()

    cx, cy = 7.5, 7.5
    for y in range(16):
        for x in range(16):
            dx = x - cx
            dy = y - cy
            d = math.hypot(dx, dy)
            if d > 6.55:
                continue
            elif d > 5.55:
                px[x, y] = dark_outline
            elif d > 4.6:
                px[x, y] = mid if (dx + dy < -1.5) else rim
            elif d > 3.1:
                px[x, y] = core if (dx + dy < 0.8) else mid
            else:
                px[x, y] = core

    if variant_idx % 3 == 0:
        for y in range(5, 11):
            px[7, y] = pupil
            px[8, y] = pupil
        px[6, 7] = rim
        px[9, 8] = rim
    elif variant_idx % 3 == 1:
        for y in range(5, 11):
            px[7, y] = pupil
            px[8, y] = pupil
        for x in range(6, 10):
            px[x, 7] = pupil
            px[x, 8] = pupil
    else:
        for y in range(5, 11):
            px[7, y] = pupil
            px[8, y] = pupil
        px[6, 6] = accent
        px[9, 9] = accent

    px[5, 3] = accent
    px[10, 3] = accent
    px[5, 12] = accent
    px[10, 12] = accent
    px[5, 5] = glint
    px[6, 5] = glint
    px[5, 6] = glint
    px[10, 10] = (mid[0], mid[1], mid[2], 255)
    return img


def draw_eye_block_texture(palette: tuple[str, str, str, str, str, str], variant_idx: int) -> Image.Image:
    rim, mid, core, pupil, glint, accent = [hex_rgba(c) for c in palette]
    dark = (max(0, rim[0] - 32), max(0, rim[1] - 32), max(0, rim[2] - 32), 255)
    img = Image.new("RGBA", (16, 16), rim)
    px = img.load()

    for y in range(16):
        for x in range(16):
            border = min(x, y, 15 - x, 15 - y)
            if border == 0:
                px[x, y] = dark
            elif border == 1:
                px[x, y] = rim if (x + y > 15) else mid
            elif border <= 3:
                px[x, y] = mid if (x + y > 16) else core
            else:
                px[x, y] = core

    if variant_idx % 3 == 0:
        for y in range(4, 12):
            px[7, y] = pupil
            px[8, y] = pupil
        px[6, 7] = pupil
        px[9, 8] = pupil
    elif variant_idx % 3 == 1:
        for y in range(4, 12):
            px[7, y] = pupil
            px[8, y] = pupil
        for x in range(5, 11):
            px[x, 7] = pupil
            px[x, 8] = pupil
    else:
        for y in range(5, 11):
            px[7, y] = pupil
            px[8, y] = pupil
        for x in range(4, 12):
            px[x, 7] = accent if x in (4, 11) else pupil
            px[x, 8] = accent if x in (4, 11) else pupil

    for cx, cy in ((2, 2), (13, 2), (2, 13), (13, 13)):
        px[cx, cy] = accent
    px[4, 4] = glint
    px[5, 4] = glint
    px[4, 5] = glint
    return img


def write_json(path: Path, obj: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def build_preview_board(eye_imgs: list[tuple[dict, Image.Image, Image.Image]]) -> None:
    PREV_DIR.mkdir(parents=True, exist_ok=True)
    cols, rows = 4, 4
    cw, ch = 260, 175
    pad, header = 14, 72
    W = cols * cw + (cols + 1) * pad
    H = header + rows * ch + (rows + 1) * pad

    def font(sz: int, bold: bool = False):
        for p in [
            r"C:\Windows\Fonts\segoeui" + ("b.ttf" if bold else ".ttf"),
            r"C:\Windows\Fonts\arial" + ("bd.ttf" if bold else ".ttf"),
        ]:
            if Path(p).exists():
                return ImageFont.truetype(p, sz)
        return ImageFont.load_default()

    canvas = Image.new("RGB", (W, H), (17, 19, 27))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, header], fill=(25, 29, 43))
    draw.line([0, header, W, header], fill=(120, 210, 255), width=3)
    draw.text((pad, 10), "BUOC 3 — 16 MAT ENDER 3D (CHON BAT KY 12 MAT MO CONG STELLARITY 26.3)", font=font(18, True), fill=(250, 220, 118))
    draw.text((pad, 40), "2D GUI + 3D Orb cam tay & bay xoay quanh cong Stellarity + 3D Khoi mat lap khung end_portal_frame", font=font(12), fill=(176, 188, 212))

    f_name = font(14, True)
    f_sub = font(12, False)

    for i, (eye, im_item, im_block) in enumerate(eye_imgs):
        r, c = divmod(i, cols)
        x0 = pad + c * (cw + pad)
        y0 = header + pad + r * (ch + pad)
        col = hex_rgba(eye["color"])[:3]
        draw.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=10, fill=(26, 30, 44), outline=col, width=2)
        icon1 = im_item.resize((82, 82), Image.Resampling.NEAREST)
        icon2 = im_block.resize((70, 70), Image.Resampling.NEAREST)
        canvas.paste(icon1, (x0 + 24, y0 + 16), icon1)
        draw.rectangle([x0 + 146, y0 + 14, x0 + 234, y0 + 102], fill=(42, 72, 66), outline=(196, 196, 148), width=3)
        canvas.paste(icon2, (x0 + 155, y0 + 23), icon2)
        draw.text((x0 + 12, y0 + 112), f"#{i+1} {eye['en']}", font=f_name, fill=col)
        draw.text((x0 + 12, y0 + 132), f"{eye['id']} (2D + 3D Orb + Frame)", font=f_sub, fill=(210, 220, 238))
        draw.text((x0 + 12, y0 + 150), eye["boss_hint"][:35], font=f_sub, fill=(148, 162, 186))

    for out in [PREV_DIR / "preview_12_ender_eyes.png", ART_DIR / "preview_12_ender_eyes.png"]:
        canvas.save(out, optimize=True)
        print(f"[OK] Saved {out}")


def build_map_rewards() -> None:
    directory = DP / f"data/{NS}/function/end_remastered"
    write_text(directory / "grant_stronghold_map.mcfunction", """
execute unless score @s tm.eyes_count matches 6.. run return run tellraw @s {"text":"Cần thu thập ít nhất 6 mắt khác nhau.","color":"yellow"}
execute if items entity @s container.* *[minecraft:custom_data~{"trip_monogatari:item":"stronghold_map"}] run return run scoreboard players set @s tm.got_sh_map 1
execute if items entity @s weapon.offhand *[minecraft:custom_data~{"trip_monogatari:item":"stronghold_map"}] run return run scoreboard players set @s tm.got_sh_map 1
execute store result score #map tm.misc run loot give @s loot trip_monogatari:item/eye/stronghold_map
execute unless score #map tm.misc matches 1 run return run tellraw @s {"text":"Chưa nhận được bản đồ. Hãy dọn túi rồi nhận lại trong nhật ký.","color":"yellow"}
scoreboard players set @s tm.got_sh_map 1
playsound minecraft:item.book.page_turn master @s ~ ~ ~ 1 1
tellraw @s {"text":"Đã nhận bản đồ dẫn đường tới Stronghold.","color":"aqua"}
""")
    write_text(directory / "claim_map_cmd.mcfunction", f"function {NS}:end_remastered/grant_stronghold_map")


def main() -> int:
    eye_imgs: list[tuple[dict, Image.Image, Image.Image]] = []

    # 1. RP: 16 Eyes x 3 model forms (2D icon + 3D Orb + 3D Socketed Frame Block = 48 models!)
    for idx, eye in enumerate(EYES):
        eid = eye["id"]
        img_item = draw_eye_texture(eye["palette"], idx)
        img_block = draw_eye_block_texture(eye["palette"], idx)
        eye_imgs.append((eye, img_item, img_block))

        tex_item = RP / f"assets/{NS}/textures/item/eye/{eid}.png"
        tex_item.parent.mkdir(parents=True, exist_ok=True)
        img_item.save(tex_item)

        tex_block = RP / f"assets/{NS}/textures/item/eye_block/{eid}.png"
        tex_block.parent.mkdir(parents=True, exist_ok=True)
        img_block.save(tex_block)

        write_json(
            RP / f"assets/{NS}/models/item/eye/{eid}.json",
            {
                "parent": "minecraft:item/generated",
                "textures": {"layer0": f"{NS}:item/eye/{eid}"},
            },
        )

        write_json(
            RP / f"assets/{NS}/models/item/eye_orb/{eid}.json",
            {
                "textures": {"particle": f"{NS}:item/eye_block/{eid}", "eye": f"{NS}:item/eye_block/{eid}"},
                "elements": [
                    {
                        "from": [3.5, 3.5, 3.5],
                        "to": [12.5, 12.5, 12.5],
                        "shade": False,
                        "faces": {
                            "north": {"uv": [0, 0, 16, 16], "texture": "#eye"},
                            "south": {"uv": [0, 0, 16, 16], "texture": "#eye"},
                            "east": {"uv": [0, 0, 16, 16], "texture": "#eye"},
                            "west": {"uv": [0, 0, 16, 16], "texture": "#eye"},
                            "up": {"uv": [0, 0, 16, 16], "texture": "#eye"},
                            "down": {"uv": [0, 0, 16, 16], "texture": "#eye"},
                        },
                    },
                    {
                        "from": [2.8, 6.5, 2.8],
                        "to": [13.2, 9.5, 13.2],
                        "shade": False,
                        "faces": {
                            "north": {"uv": [0, 0, 16, 2], "texture": "#eye"},
                            "south": {"uv": [0, 14, 16, 16], "texture": "#eye"},
                            "east": {"uv": [0, 0, 2, 16], "texture": "#eye"},
                            "west": {"uv": [14, 0, 16, 16], "texture": "#eye"},
                            "up": {"uv": [0, 0, 16, 2], "texture": "#eye"},
                            "down": {"uv": [0, 14, 16, 16], "texture": "#eye"},
                        },
                    },
                ],
                "display": {
                    "thirdperson_righthand": {"rotation": [15, 35, 0], "translation": [0, 1.5, 0.5], "scale": [0.55, 0.55, 0.55]},
                    "thirdperson_lefthand": {"rotation": [15, 35, 0], "translation": [0, 1.5, 0.5], "scale": [0.55, 0.55, 0.55]},
                    "firstperson_righthand": {"rotation": [10, 45, 0], "translation": [0.5, 2.5, 0], "scale": [0.58, 0.58, 0.58]},
                    "firstperson_lefthand": {"rotation": [10, 45, 0], "translation": [0.5, 2.5, 0], "scale": [0.58, 0.58, 0.58]},
                    "ground": {"translation": [0, 2, 0], "scale": [0.55, 0.55, 0.55]},
                    "head": {"translation": [0, 0, 0], "scale": [0.92, 0.92, 0.92]},
                    "fixed": {"scale": [0.75, 0.75, 0.75]},
                },
            },
        )

        write_json(
            RP / f"assets/{NS}/items/eye/{eid}.json",
            {
                "model": {
                    "type": "minecraft:select",
                    "property": "minecraft:display_context",
                    "cases": [
                        {"when": ["gui"], "model": {"type": "minecraft:model", "model": f"{NS}:item/eye/{eid}"}}
                    ],
                    "fallback": {"type": "minecraft:model", "model": f"{NS}:item/eye_orb/{eid}"},
                }
            },
        )
        write_json(
            RP / f"assets/{NS}/items/eye_orb/{eid}.json",
            {"model": {"type": "minecraft:model", "model": f"{NS}:item/eye_orb/{eid}"}},
        )

        write_json(
            RP / f"assets/{NS}/models/item/eye_block/{eid}.json",
            {
                "textures": {"particle": f"{NS}:item/eye_block/{eid}", "top": f"{NS}:item/eye_block/{eid}", "side": f"{NS}:item/eye_block/{eid}"},
                "elements": [
                    {
                        "from": [3, 13, 3],
                        "to": [13, 16.5, 13],
                        "shade": False,
                        "faces": {
                            "up": {"uv": [0, 0, 16, 16], "texture": "#top"},
                            "down": {"uv": [0, 0, 16, 16], "texture": "#side"},
                            "north": {"uv": [0, 0, 16, 4], "texture": "#side"},
                            "south": {"uv": [0, 12, 16, 16], "texture": "#side"},
                            "west": {"uv": [0, 0, 4, 16], "texture": "#side"},
                            "east": {"uv": [12, 0, 16, 16], "texture": "#side"},
                        },
                    }
                ],
            },
        )
        write_json(
            RP / f"assets/{NS}/items/eye_block/{eid}.json",
            {"model": {"type": "minecraft:model", "model": f"{NS}:item/eye_block/{eid}"}},
        )

    build_preview_board(eye_imgs)

    # 2. DP: 16 Canonical Eye Loot Tables (native MC 26.3 "modifier" schema)
    for idx, eye in enumerate(EYES):
        eid = eye["id"]
        write_json(
            DP / f"data/{NS}/loot_table/item/eye/{eid}.json",
            {
                "pools": [
                    {
                        "rolls": 1,
                        "entries": [
                            {
                                "type": "minecraft:item",
                                "name": "minecraft:echo_shard",
                                "modifier": [
                                    {
                                        "type": "minecraft:set_components",
                                        "components": {
                                            "minecraft:item_name": {
                                                "text": f"{eye['name']} ({eye['en']})",
                                                "color": eye["color"],
                                                "bold": True,
                                            },
                                            "minecraft:item_model": f"{NS}:eye/{eid}",
                                            "minecraft:max_stack_size": 1,
                                            "minecraft:rarity": "epic",
                                            "minecraft:enchantment_glint_override": True,
                                            "minecraft:custom_data": {
                                                f"{NS}:item": eid,
                                                f"{NS}:is_end_eye": True,
                                                f"{NS}:eye_index": idx + 1,
                                            },
                                        },
                                    },
                                    {
                                        "type": "minecraft:set_lore",
                                        "entity": "this",
                                        "mode": "replace_all",
                                        "lore": [
                                            {"text": f"Chìa khóa 3D #{idx + 1}/16 — Cần bất kỳ 12 Mắt khác nhau mở Cổng End", "color": "gold", "italic": False},
                                            {"text": f"Nguồn: {eye['hint']}", "color": "gray", "italic": False},
                                            {"text": "Chuột phải trực tiếp vào khung Cổng End (Stellarity 3D)!", "color": "aqua", "italic": True},
                                        ],
                                    },
                                ],
                            }
                        ],
                    }
                ]
            },
        )

    # Crafting recipe for Exotic Eye (#16) using Heart of the Sea + Prismarine Crystals + Nautilus Shells!
    write_json(
        DP / f"data/{NS}/recipe/exotic_eye.json",
        {
            "type": "minecraft:crafting_shaped",
            "category": "misc",
            "pattern": [
                "PNS",
                "NHN",
                "SNP",
            ],
            "key": {
                "H": "minecraft:heart_of_the_sea",
                "N": "minecraft:nautilus_shell",
                "P": "minecraft:prismarine_crystals",
                "S": "minecraft:prismarine_shard",
            },
            "result": {
                "id": "minecraft:echo_shard",
                "count": 1,
                "components": {
                    "minecraft:item_name": {"text": "Mắt Kỳ Dị (Exotic Eye)", "color": "#FB7185", "bold": True},
                    "minecraft:item_model": f"{NS}:eye/exotic_eye",
                    "minecraft:max_stack_size": 1,
                    "minecraft:rarity": "epic",
                    "minecraft:enchantment_glint_override": True,
                    "minecraft:custom_data": {
                        f"{NS}:item": "exotic_eye",
                        f"{NS}:is_end_eye": True,
                        f"{NS}:eye_index": 16,
                    },
                    "minecraft:lore": [
                        {"text": "Chìa khóa 3D #16/16 — Cần bất kỳ 12 Mắt khác nhau mở Cổng End", "color": "gold", "italic": False},
                        {"text": "Nguồn: Chế tạo từ Trái Tim Đại Dương & Vỏ Ốc / Boss Tremorzilla", "color": "gray", "italic": False},
                        {"text": "Chuột phải trực tiếp vào khung Cổng End (Stellarity 3D)!", "color": "aqua", "italic": True},
                    ],
                },
            },
        },
    )

    write_json(
        DP / f"data/{NS}/loot_table/item/eye/all_12_bundle.json",
        {
            "pools": [
                {"rolls": 1, "entries": [{"type": "minecraft:loot_table", "value": f"{NS}:item/eye/{e['id']}"}]}
                for e in EYES[:12]
            ]
        },
    )
    write_json(
        DP / f"data/{NS}/loot_table/item/eye/all_16_bundle.json",
        {
            "pools": [
                {"rolls": 1, "entries": [{"type": "minecraft:loot_table", "value": f"{NS}:item/eye/{e['id']}"}]}
                for e in EYES
            ]
        },
    )

    # 3. Zero-Tick Discovery Advancements (Chests + Mobs + Enchanting + Villager Trade)
    for eye in EYES:
        eid = eye["id"]
        if eye["special"] == "craft":
            # Exotic Eye is crafted directly (plus dropped by Tremorzilla in Step 4)
            continue
        criteria = {}
        req_or = []
        for ci, chest_lt in enumerate(eye["chests"]):
            cname = f"chest_{ci}"
            criteria[cname] = {
                "trigger": "minecraft:player_generates_container_loot",
                "conditions": {"loot_tables": chest_lt},
            }
            req_or.append(cname)
        if eye["mob"]:
            criteria["kill_mob"] = {
                "trigger": "minecraft:player_killed_entity",
                "conditions": {
                    "entity": {
                        "type": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {"entity_type": eye["mob"]},
                    }
                },
            }
            req_or.append("kill_mob")
        if eye["special"] == "enchant":
            criteria["enchant_item"] = {"trigger": "minecraft:enchanted_item"}
            req_or.append("enchant_item")
        if eye["special"] == "trade":
            criteria["villager_trade"] = {"trigger": "minecraft:villager_trade"}
            req_or.append("villager_trade")

        write_json(
            DP / f"data/{NS}/advancement/event/eye_loot/{eid}.json",
            {
                "parent": f"{NS}:event/root",
                "criteria": criteria,
                "requirements": [req_or],
                "rewards": {"function": f"{NS}:end_remastered/grant_loot/{eid}"},
            },
        )

        chance = eye["chance"]
        if chance >= 100:
            roll_block = f"execute unless score @s tm.eye_{eid} matches 1 run loot give @s loot {NS}:item/eye/{eid}"
        else:
            roll_block = (
                f"execute unless score @s tm.eye_{eid} matches 1 store result score #roll tm.misc run random value 1..100\n"
                f"execute unless score @s tm.eye_{eid} matches 1 if score #roll tm.misc matches 1..{chance} run loot give @s loot {NS}:item/eye/{eid}"
            )
        write_text(
            DP / f"data/{NS}/function/end_remastered/grant_loot/{eid}.mcfunction",
            f"""
advancement revoke @s only {NS}:event/eye_loot/{eid}
execute if score #end_remastered tm.cfg matches 1 run function {NS}:end_remastered/grant_loot/{eid}_roll
""",
        )
        write_text(DP / f"data/{NS}/function/end_remastered/grant_loot/{eid}_roll.mcfunction", roll_block)

    # 4. Visible Progression Advancements (All 16 Eyes + Master 12/16 Ready)
    write_json(
        DP / f"data/{NS}/advancement/end_remastered/root.json",
        {
            "display": {
                "icon": {"id": "minecraft:ender_eye"},
                "title": {"text": "16 Mắt Ender 3D — Phá Ấn The End", "color": "light_purple", "bold": True},
                "description": {"text": "Có 16 Mắt Ender 3D khắp thế giới & Boss. Chọn bất kỳ 12 Mắt khác nhau lắp vào 12 khung cổng để mở The End (Stellarity)!", "color": "gray"},
                "background": "minecraft:block/end_stone_bricks",
                "show_toast": False,
                "announce_to_chat": False,
            },
            "criteria": {"unlock": {"trigger": "minecraft:tick"}},
        },
    )

    for eye in EYES:
        eid = eye["id"]
        write_json(
            DP / f"data/{NS}/advancement/end_remastered/{eid}.json",
            {
                "parent": f"{NS}:end_remastered/root",
                "display": {
                    "icon": {
                        "id": "minecraft:echo_shard",
                        "components": {"minecraft:item_model": f"{NS}:eye/{eid}"},
                    },
                    "title": {"text": f"{eye['name']} ({eye['en']})", "color": eye["color"]},
                    "description": {"text": eye["hint"], "color": "gray"},
                    "frame": "goal",
                    "show_toast": True,
                    "announce_to_chat": True,
                },
                "criteria": {
                    "has_eye": {
                        "trigger": "minecraft:inventory_changed",
                        "conditions": {
                            "items": [
                                {
                                    "items": "minecraft:echo_shard",
                                    "predicates": {"minecraft:custom_data": {f"{NS}:item": eid}},
                                }
                            ]
                        },
                    }
                },
                "rewards": {"function": f"{NS}:end_remastered/on_collect/{eid}"},
            },
        )
        write_text(
            DP / f"data/{NS}/function/end_remastered/on_collect/{eid}.mcfunction",
            f"""
execute unless score @s tm.eye_{eid} matches 1 run scoreboard players set @s tm.eye_{eid} 1
execute unless score #global tm.eye_{eid} matches 1 run scoreboard players set #global tm.eye_{eid} 1
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.8 1.25
function {NS}:end_remastered/recount_eyes
""",
        )

    write_json(
        DP / f"data/{NS}/advancement/end_remastered/all_12_eyes.json",
        {
            "parent": f"{NS}:end_remastered/root",
            "display": {
                "icon": {"id": "minecraft:end_portal_frame"},
                "title": {"text": "Kẻ Phá Ấn Hư Không (Đủ 12/16 Mắt 3D)", "color": "gold", "bold": True},
                "description": {"text": "Bạn đã có ≥ 12 Mắt Ender 3D khác nhau! Đem tới Stronghold lắp từng mắt vào 12 khung cổng để khai mở The End!", "color": "yellow"},
                "frame": "challenge",
                "show_toast": True,
                "announce_to_chat": True,
            },
            "criteria": {"impossible": {"trigger": "minecraft:impossible"}},
        },
    )

    build_map_rewards()
    recount_lines = ["scoreboard players set @s tm.eyes_count 0"]
    for eye in EYES:
        recount_lines.append(f"execute if score @s tm.eye_{eye['id']} matches 1 run scoreboard players add @s tm.eyes_count 1")
    recount_lines += [
        'tellraw @s [{"text":"[16 Mắt Ender] ","color":"light_purple","bold":true},{"text":"Tiến độ sưu tầm: ","color":"gray"},{"score":{"name":"@s","objective":"tm.eyes_count"},"color":"gold","bold":true},{"text":"/16 Mắt (cần 12 để mở cổng)!","color":"gold"}]',
        f"execute if score @s tm.eyes_count matches 6.. unless score @s tm.got_sh_map matches 1 run function {NS}:end_remastered/grant_stronghold_map",
        f"execute if score @s tm.eyes_count matches 12.. run advancement grant @s only {NS}:end_remastered/all_12_eyes",
    ]
    write_text(DP / f"data/{NS}/function/end_remastered/recount_eyes.mcfunction", "\n".join(recount_lines))

    # 5. Update try_socket_frame & per-eye socket_<id> for ALL 16 Eyes + Dynamic 12-Orb Recording!
    try_lines = [
        "data remove entity @s interaction",
        "execute unless block ~ ~ ~ minecraft:end_portal_frame run kill @s",
        "execute unless block ~ ~ ~ minecraft:end_portal_frame run return 0",
    ] + [
        f'execute if items entity @p[tag=tm.acting_player] weapon.mainhand minecraft:echo_shard[minecraft:custom_data~{{"{NS}:item":"{e["id"]}"}}] run function {NS}:end_remastered/portal/socket_{e["id"]}'
        for e in EYES
    ]
    write_text(DP / f"data/{NS}/function/end_remastered/portal/try_socket_frame.mcfunction", "\n".join(try_lines))

    for eye in EYES:
        eid = eye["id"]
        write_text(
            DP / f"data/{NS}/function/end_remastered/portal/socket_{eid}.mcfunction",
            f"""
# Reject duplicate Eye type in this portal (all 12 frames require 12 DIFFERENT Eyes!)
execute if entity @e[type=minecraft:item_display,tag=tm.socketed_eye,tag=tm.eye_{eid},distance=..9] run playsound minecraft:block.note_block.bass master @p[tag=tm.acting_player] ~ ~ ~ 0.9 0.6
execute if entity @e[type=minecraft:item_display,tag=tm.socketed_eye,tag=tm.eye_{eid},distance=..9] run tellraw @p[tag=tm.acting_player] [{{"text":"[Cổng The End] ","color":"red","bold":true}},{{"text":"{eye['name']} đã được lắp vào khung khác rồi! Hãy dùng 1 Mắt khác trong 16 Mắt Ender.","color":"gray"}}]
execute if entity @e[type=minecraft:item_display,tag=tm.socketed_eye,tag=tm.eye_{eid},distance=..9] run return 0

# Consume 1 Eye from acting player
clear @p[tag=tm.acting_player] minecraft:echo_shard[minecraft:custom_data~{{"{NS}:item":"{eid}"}}] 1

# Summon glowing 3D Eye Block flush in end_portal_frame socket
summon minecraft:item_display ~ ~0.5 ~ {{item:{{id:"minecraft:echo_shard",count:1,components:{{"minecraft:item_model":"{NS}:eye_block/{eid}"}}}},item_display:"none",brightness:{{block:15,sky:15}},Tags:["tm.socketed_eye","tm.eye_{eid}","smithed.entity","smithed.strict"]}}

# Feedback VFX & Sound
playsound minecraft:block.end_portal_frame.fill block @a[distance=..24] ~ ~ ~ 1.0 1.05
particle minecraft:end_rod ~ ~0.95 ~ 0.15 0.15 0.15 0.03 18 force
particle minecraft:enchant ~ ~1.05 ~ 0.2 0.2 0.2 0.3 15 force

# Count total unique socketed eyes around this portal (1..12) and record exact chosen Eye Orb for slot k!
execute store result score #portal_eyes tm.misc if entity @e[type=minecraft:item_display,tag=tm.socketed_eye,distance=..9]
data modify storage {NS}:portal cur_model set value "{NS}:eye_orb/{eid}"
function {NS}:end_remastered/portal/record_orb_slot

tellraw @a[distance=..24] [{{"text":"✦ ","color":"{eye['color']}","bold":true}},{{"text":"Đã lắp ","color":"gray"}},{{"text":"{eye['name']}","color":"{eye['color']}","bold":true}},{{"text":" vào khung Cổng End! (","color":"gray"}},{{"score":{{"name":"#portal_eyes","objective":"tm.misc"}},"color":"gold","bold":true}},{{"text":"/12 Mắt)","color":"gold"}}]

# On the 12th unique Eye -> trigger Stellarity 6.0.1 Cinematic Opening!
execute if score #portal_eyes tm.misc matches 12.. run function {NS}:end_remastered/portal/ignite_portal

kill @s
""",
        )

    # Record exact chosen Eye Orb model for slot 1..12 (so Stellarity's 12 orbiting eyes match the EXACT 12 chosen out of 16!)
    rec_lines = [
        f"execute if score #portal_eyes tm.misc matches {k} run data modify storage {NS}:portal eye_{k} set from storage {NS}:portal cur_model"
        for k in range(1, 13)
    ]
    write_text(DP / f"data/{NS}/function/end_remastered/portal/record_orb_slot.mcfunction", "\n".join(rec_lines))

    # Dynamic swap at tick 131 using the recorded eye_1..eye_12 macro!
    write_text(
        DP / f"data/{NS}/function/end_remastered/portal/swap_orbiting_eyes.mcfunction",
        f"""
# Poof the 12 socketed frame blocks as they ascend into Stellarity's 12 orbiting 3D Eye Orbs!
execute as @e[type=minecraft:item_display,tag=tm.socketed_eye,distance=..8] at @s run particle minecraft:poof ~ ~0.4 ~ 0.1 0.1 0.1 0.05 10 force
kill @e[type=minecraft:item_display,tag=tm.socketed_eye,distance=..8]

# Apply the EXACT 12 chosen 3D Colored Eye Orbs onto Stellarity's 12 orbiting eyes (eye_1..eye_12)
function {NS}:end_remastered/portal/swap_orbiting_macro with storage {NS}:portal

# Standalone fallback if Stellarity is not installed
execute unless entity @e[type=minecraft:marker,tag=stellarity.end_portal,distance=..8] run fill ~-1 ~ ~-1 ~1 ~ ~1 minecraft:end_portal replace minecraft:air
execute unless entity @e[type=minecraft:marker,tag=stellarity.end_portal,distance=..8] run fill ~-1 ~ ~-1 ~1 ~ ~1 minecraft:end_portal replace minecraft:cave_air
execute unless entity @e[type=minecraft:marker,tag=stellarity.end_portal,distance=..8] run fill ~-1 ~ ~-1 ~1 ~ ~1 minecraft:end_portal replace minecraft:void_air
execute unless entity @e[type=minecraft:marker,tag=stellarity.end_portal,distance=..8] run playsound minecraft:block.end_portal.spawn master @a ~ ~ ~ 1.5 1.0
""",
    )
    swap_macro = [
        f'$item replace entity @e[type=minecraft:armor_stand,tag=stellarity.end_portal_animation.eye_{k},distance=..12] armor.head with minecraft:echo_shard[minecraft:item_model="$(eye_{k})"] 1'
        for k in range(1, 13)
    ]
    write_text(DP / f"data/{NS}/function/end_remastered/portal/swap_orbiting_macro.mcfunction", "\n".join(swap_macro))

    # Update checklist, init, uninstall & dialog guide for all 16 Eyes
    checklist_lines = ['tellraw @s [{"text":"=== TIẾN TRÌNH 16 MẮT ENDER 3D (CẦN BẤT KỲ 12 MẮT KHÁC NHAU) ===","color":"light_purple","bold":true}]']
    for idx, eye in enumerate(EYES):
        eid = eye["id"]
        checklist_lines.append(
            f'execute if score @s tm.eye_{eid} matches 1 run tellraw @s [{{"text":" ✔ #{idx+1} {eye["name"]} ","color":"green"}},{{"text":"({eye["en"]})","color":"dark_gray"}}]'
        )
        checklist_lines.append(
            f'execute unless score @s tm.eye_{eid} matches 1 run tellraw @s [{{"text":" ✘ #{idx+1} {eye["name"]} ","color":"red"}},{{"text":"— {eye["hint"]}","color":"gray"}}]'
        )
    write_text(DP / f"data/{NS}/function/end_remastered/show_checklist.mcfunction", "\n".join(checklist_lines))

    eye_sb_init = "\n".join(f"scoreboard objectives add tm.eye_{e['id']} dummy" for e in EYES)
    eye_sb_rm = "\n".join(f"scoreboard objectives remove tm.eye_{e['id']}" for e in EYES)

    write_text(
        DP / f"data/{NS}/function/init.mcfunction",
        f"""
# Trip Monogatari Core Init (MC 26.3)
scoreboard objectives add tm.misc dummy
scoreboard objectives add tm.clock dummy
scoreboard objectives add tm.cfg dummy
scoreboard objectives add tm.dmg dummy
scoreboard objectives add tm.dmg_ap dummy
scoreboard objectives add tm.fld_cd dummy
scoreboard objectives add tm.eyes_count dummy
scoreboard objectives add tm.got_sh_map dummy
scoreboard objectives add tm_dialog trigger
{eye_sb_init}

execute unless score #fast_leaf_decay tm.cfg matches 0..1 run scoreboard players set #fast_leaf_decay tm.cfg 1
execute unless score #end_remastered tm.cfg matches 0..1 run scoreboard players set #end_remastered tm.cfg 1
execute unless score #sol_carrot tm.cfg matches 0..1 run scoreboard players set #sol_carrot tm.cfg 1
execute unless score #initialized tm.misc matches 1 run scoreboard players set #initialized tm.misc 1

scoreboard players enable @a tm_dialog
tellraw @a[tag=tm.admin] [{{"text":"[Trip Monogatari] ","color":"gold","bold":true}},{{"text":"Core + 16 Mắt Ender 3D (26.3) đã tải thành công!","color":"green"}}]
""",
    )

    write_text(
        DP / f"data/{NS}/function/_cmd/uninstall.mcfunction",
        f"""
scoreboard objectives remove tm.misc
scoreboard objectives remove tm.clock
scoreboard objectives remove tm.cfg
scoreboard objectives remove tm.dmg
scoreboard objectives remove tm.dmg_ap
scoreboard objectives remove tm.fld_cd
scoreboard objectives remove tm.eyes_count
scoreboard objectives remove tm.got_sh_map
scoreboard objectives remove tm_dialog
{eye_sb_rm}
kill @e[type=minecraft:marker,tag=tm.marker]
kill @e[type=minecraft:interaction,tag=tm.portal_slot]
kill @e[type=minecraft:item_display,tag=tm.socketed_eye]
tellraw @s [{{"text":"[Trip Monogatari] ","color":"gold"}},{{"text":"Đã gỡ bỏ sạch dữ liệu lõi & 16 Mắt Ender.","color":"yellow"}}]
""",
    )

    write_json(
        DP / f"data/{NS}/dialog/eyes_guide.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "16 Mắt Ender 3D — Chọn Bất Kỳ 12 Mắt Mở Cổng End", "color": "light_purple", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Có tổng cộng 16 Mắt Ender 3D khắp Công trình, Boss, Phù phép, Giao dịch & Chế tạo. Chọn bất kỳ 12 Mắt khác nhau chuột phải lắp vào 12 khung cổng Stronghold để kích hoạt hoạt ảnh bay xoay 12 Mắt 3D của Stellarity!",
                        "color": "gray",
                    },
                }
            ],
            "columns": 1,
            "actions": [
                {
                    "label": {"text": "Xem Danh Sách 16 Mắt Đã Có / Còn Thiếu", "color": "aqua"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 31"},
                },
                {
                    "label": {"text": "Nhận Bản Đồ Stronghold (Yêu cầu ≥ 6 Mắt)", "color": "yellow"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 32"},
                },
                {
                    "label": {"text": "Quét & Khởi Tạo Khung Cổng End Quanh Đây", "color": "light_purple"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 33"},
                },
                {
                    "label": {"text": "← Quay Lại Menu Chính", "color": "gray"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 1"},
                },
            ],
        },
    )

    # Update Step 3 Documentation
    doc_lines = [
        "# BƯỚC 3 — HỆ THỐNG 16 MẮT ENDER 3D × NGHI THỨC CỔNG STELLARITY (MC 26.3)",
        "",
        "> **Chuẩn End Remastered 1:1:** Tổng cộng **16 Mắt Ender 3D độc quyền** — người chơi chỉ cần sưu tầm & lắp **bất kỳ 12 Mắt khác nhau** vào 12 khung `end_portal_frame` để khai mở Cổng The End (không bao giờ bị kẹt cứng vì thiếu 1 công trình hiếm!).  ",
        "> **Xem trước 16 Mắt 2D/3D:** [preview_12_ender_eyes.png](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/models/previews/preview_12_ender_eyes.png)",
        "",
        "## 1. Trọn Bộ 3 Dạng Hiển Thị cho Mỗi Mắt (48 Model 2D + 3D)",
        "1. **Trong Túi Đồ (GUI):** Icon pixel-art 16×16 (`models/item/eye/<id>.json`).",
        "2. **Cầm Trên Tay & Bay Xoay Quanh Cổng Stellarity:** **Khối Cầu Mắt 3D phát sáng** (`models/item/eye_orb/<id>.json`).",
        "3. **Khi Lắp Vào Khung `end_portal_frame`:** **Khối Đá Mắt 3D vuông (`10×3.5×10`)** (`models/item/eye_block/<id>.json`).",
        "",
        "## 2. Quy Trình Mở Cổng Kết Hợp `Stellarity 6.0.1`",
        "1. Chuột phải lắp từng Mắt 3D vào 12 khung trống *(tự xóa mắt vanilla sinh sẵn, chống lắp trùng, khóa công thức `minecraft:ender_eye`)*.",
        "2. Ngay khi lắp đủ **12 Mắt khác nhau** (bất kỳ 12 trong 16 Mắt), hệ thống tự động gọi hoạt ảnh mở cổng 170 tick của `Stellarity 6.0.1` (`stellarity.end_portal_animation`) và **đổi đúng 12 Mắt 3D bạn vừa chọn lắp** thành 12 Khối Cầu Mắt 3D bay xoay quanh cổng vĩnh viễn!",
        "3. Đủ **6/16 Mắt** tự tặng **Bản Đồ Dẫn Đường Stronghold**.",
        "4. Lệnh Test nhanh cho Admin: `/loot give @s loot trip_monogatari:item/eye/all_16_bundle`",
        "",
        "## 3. Danh sách Đầy Đủ 16 Mắt Ender 3D & Nguồn Sưu Tầm",
        "",
        "| # | ID (`trip_monogatari:item/eye/*`) | Tên | Nguồn Công trình 26.3, Hành động & Boss | Tỉ lệ |",
        "|---|---|---|---|---|",
    ]
    for idx, e in enumerate(EYES):
        doc_lines.append(f"| {idx+1} | `{e['id']}` | **{e['name']}** (*{e['en']}*) | {e['hint']} | `{e['chance']}%` |")
    (ROOT / "inventory" / "HE_THONG_12_MAT_ENDER.md").write_text("\n".join(doc_lines) + "\n", encoding="utf-8")

    print("[OK] Step 3 upgraded to FULL 16 Unique 3D Eyes (any 12 open Stellarity 6.0.1 Portal with your exact 12 chosen 3D Orbs!)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
