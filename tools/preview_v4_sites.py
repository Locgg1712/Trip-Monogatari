"""Render a floor-plan atlas from the exported NBT, with no game textures."""

import gzip
import sys
from pathlib import Path
from zipfile import ZipFile

from PIL import Image, ImageDraw, ImageFont
from import_arena_schematic import read_typed_nbt
from v4_guard_courts import COURTS
from v4_terrain import SITES, ROMAN

ROOT = Path(__file__).resolve().parents[1]
GROUPS = (
    (
        "01    BÀN TẾ TRIỆU HỒI",
        [
            ("witch_sister", "Tam Tỷ Phù Thủy"),
            ("warped_mosco", "Warped Mosco"),
            ("hullbreaker", "Hullbreaker"),
            ("tremorzilla", "Tremorzilla"),
            ("void_worm", "Void Worm"),
            ("luxtructosaurus", "Luxtructosaurus"),
        ],
    ),
    (
        "02    SÂN THỦ HỘ",
        [
            ("mimic", "Mimic"),
            ("royal_guard", "Royal Guard"),
            ("fair_challenger", "Fair Challenger"),
            ("farseer", "Farseer"),
            ("magnetron", "Magnetron"),
            ("mega_knight", "Mega Knight"),
            ("redstone_golem", "Redstone Golem"),
            ("master_samurai", "Shogun"),
            ("the_immortal", "The Immortal"),
            ("grimgar_bugbear", "Grimgar"),
            ("morbex_feared", "Morbex"),
            ("blighted_marrow", "Blighted Marrow"),
            ("blazing_devil", "Blazing Devil"),
            ("forsaken", "The Forsaken"),
        ],
    ),
)


def coordinates(dp, group, name):
    key = ("court_" if group else "sanctuary_") + name
    parts = (
        [(key, 0)]
        if name != "tremorzilla"
        else [("tremorzilla_arena_west", 0), ("tremorzilla_arena_east", 26)]
    )
    blocks = {}
    for part, offset in parts:
        data = dp.read(f"data/trip_monogatari/structure/{part}.nbt")
        root = read_typed_nbt(gzip.decompress(data))[1][1]
        palette = [e["Name"][1].split(":")[1] for e in root["palette"][1][1]]
        for e in root["entities"][1][1]:
            if e["nbt"][1]["id"][1] == "minecraft:marker":
                cx, cy, cz = e["blockPos"][1][1]
        for b in root["blocks"][1][1]:
            x, y, z = b["pos"][1][1]
            blocks[x + offset, y, z] = palette[b["state"][1]]
    return {(x - cx, y - cy + 1, z - cz): state for (x, y, z), state in blocks.items()}


def plan(dp, group, name):
    blocks = coordinates(dp, group, name)
    for (x, y, z), floor in blocks.items():
        if y != 0:
            continue
        above = [blocks.get((x, y + i, z)) for i in range(1, 7)]
        high = sum(k not in (None, "air", "water") for k in above)
        yield x, z, high, floor


def draw(dp):
    img = Image.new("RGB", (1460, 2564), "#0b151f")
    pen = ImageDraw.Draw(img)

    def label(x, y, title, size, color="#eaf2fa", anchor="la"):
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", size)
        pen.text((x, y), title, font=font, fill=color, anchor=anchor)

    label(56, 32, "TRIP MONOGATARI     /     BOSS V4", 21, "#73d6be")
    label(54, 70, "Mặt bằng 20 khu vực chiến đấu", 46)
    label(
        56, 143, "Mỗi ô tương ứng 1 block  ·  Mặt cắt 6 block phía trên nền  ·  Đọc từ mẫu NBT", 21, "#9cb8cd"
    )
    for x, color, title in (
        (57, "#4fb5a5", "Sân và lối vào"),
        (390, "#82b7e8", "Sân dưới nước"),
        (756, "#db9168", "Có vật cản"),
        (1080, "#ffda77", "Tâm triệu hồi"),
    ):
        pen.rectangle((x, 201, x + 19, 220), color)
        label(x + 32, 197, title, 21)
    for group, (caption, entries) in enumerate(GROUPS):
        y0 = 263 if not group else 1190
        label(56, y0, caption, 23, "#75dac2")
        for i, (name, title) in enumerate(entries):
            width, scale = (455, 7) if not group else (341, 5)
            x = 48 + (i % (3 if not group else 4)) * width
            y = y0 + 50 + (i // (3 if not group else 4)) * (432 if not group else 323)
            cx, cz = x + width // 2 - 6, y + (235 if not group else 177)
            pen.rounded_rectangle((x, y, x + width - 12, y + (418 if not group else 309)), 15, "#132433")
            label(cx, y + 17, title, 23 if not group else 20, anchor="ma")
            for a, b, h, floor in plan(dp, group, name):
                u, v = cx + a * scale, cz + b * scale
                if floor == "water":
                    color = "#3993cb"
                elif name == "void_worm" and floor == "air":
                    color = "#bca0ec"
                elif h:
                    color = "#e9af79" if h >= 3 else "#ac634c"
                elif floor == "soul_sand":
                    color = "#ff91e2"
                elif name == "hullbreaker":
                    color = "#507eb0" if "dark" in floor else "#82b7e8"
                else:
                    accent = COURTS[name].accent if group else SITES.get(name, ROMAN).trim
                    color = "#28746f" if floor == accent else "#4fb5a5"
                pen.rectangle((u, v, u + scale - 1, v + scale - 1), color)
            pen.ellipse((cx - 7, cz - 7, cx + 12, cz + 12), "#ffda77", "#332817", 3)
    label(755, 2285, "CÁCH ĐỌC SƠ ĐỒ", 21, "#75dac2")
    label(755, 2338, "Viền cam gồm cả cột, đèn và bậc thấp.", 21)
    label(755, 2376, "Màu xanh đậm thể hiện họa tiết sàn.", 21)
    label(755, 2414, "Địa hình ngoài công trình tùy theo seed.", 21)
    label(755, 2452, "Ô hồng là nguồn bọt ở đền Hullbreaker.", 21, "#ff91e2")
    label(755, 2490, "Tím nhạt là phần thấp hơn sàn đảo End.", 21, "#bca0ec")
    label(755, 2528, "Xanh biển là ao ở hai sân đầm lầy.", 21, "#65b6e7")
    return img


def sections(dp):
    """Cross sections through the three new approaches, relative to the altar floor."""
    img = Image.new("RGB", (1320, 640), "#0b151f")
    pen = ImageDraw.Draw(img)

    def text(x, y, title, size, color="#eaf2fa"):
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", size)
        pen.text((x, y), title, font=font, fill=color, anchor="la")

    text(36, 24, "BOSS V4   /   MẶT CẮT LỐI VÀO", 29)
    text(36, 74, "Mỗi ô là một block trong mẫu NBT. Vạch ngang đánh dấu mặt sàn chiến đấu.", 20, "#9cb8cd")
    views = [
        ("hullbreaker", "Hullbreaker", "Dải đèn bên lối bơi", 0, 13, lambda i: (3, 4 + i)),
        ("blazing_devil", "Blazing Devil", "Ngưỡng cao một block", 1, 16, lambda i: (0, 3 + i)),
        ("void_worm", "Void Worm", "Đường xuống 13 block", 0, 4, lambda i: (1 + i, 20)),
    ]
    for index, (name, title, subtitle, group, top, at) in enumerate(views):
        blocks = coordinates(dp, group, name)
        left = 34 + 428 * index
        pen.rounded_rectangle((left, 124, left + 400, 584), 16, "#142636")
        text(left + 20, 142, title, 24)
        text(left + 20, 181, subtitle, 19, "#a2bed2")
        for i in range(20):
            x, z = at(i)
            for y in range(top, top - 19, -1):
                block = blocks.get((x, y, z))
                if block in (None, "air"):
                    continue
                color = ("#457fb4", "#bb694d", "#9375cd")[index]
                if block == "water":
                    color = "#1e496b"
                elif block in ("sea_lantern", "pearlescent_froglight"):
                    color = "#b8f6ef"
                elif block in ("polished_blackstone_bricks", "purpur_block"):
                    color = "#ffce69"
                a, b = left + 20 + i * 18, 218 + (top - y) * 18
                pen.rectangle((a, b, a + 16, b + 16), color)
        line = 218 + top * 18
        pen.line((left + 12, line - 1, left + 387, line - 1), "#f5fcff", 2)
    text(
        36,
        599,
        "Các lát cắt có cùng tỉ lệ. Địa hình ngoài mẫu phụ thuộc vào seed và gói thế giới.",
        18,
        "#9cb8cd",
    )
    return img


if __name__ == "__main__":
    folder = "boss_v4_local" if "--local" in sys.argv else "boss_v4"
    with ZipFile(ROOT / "out" / folder / "zzzz_trip_monogatari_26_3.zip") as dp:
        draw(dp).save(ROOT / "boss_studio/mat-bang-V4.png", optimize=True)
        sections(dp).save(ROOT / "boss_studio/mat-cat-loi-vao-V4.png", optimize=True)
