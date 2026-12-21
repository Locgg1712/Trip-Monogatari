"""Isometric comparison of the six woodland NBTs. Colors are illustrative."""

import sys
from zipfile import ZipFile

from PIL import Image, ImageDraw, ImageFont

from preview_v4_sites import ROOT, coordinates

SITES = (
    ("witch_sister", "Tam Tỷ Phù Thủy", "Ba am trăng • cầu gỗ và rễ ngập mặn"),
    ("blighted_marrow", "Blighted Marrow", "Vòm xương sườn • hai nhánh qua đầm"),
    ("mimic", "Mimic", "Kho đá sập mái • rễ cây ôm cửa"),
    ("royal_guard", "Royal Guard", "Thành cờ lam • hành lang gỗ phía tây"),
    ("grimgar_bugbear", "Grimgar", "Hai lều vải • đường kéo gỗ"),
    ("morbex_feared", "Morbex", "Tháp đá đen • cây sồi nhợt"),
)

# Flat swatches keep the comparison independent of RP textures and server lighting.
COLORS = {
    "dark_oak_leaves": "4f793f",
    "spruce_leaves": "426e58",
    "pale_moss_block": "9faaa0",
    "crying_obsidian": "392359",
    "mangrove_wood": "714037",
    "mangrove_planks": "ad544b",
    "mangrove_leaves": "638449",
    "jungle_wood": "815f42",
    "jungle_leaves": "6b9a41",
    "moss_block": "73954e",
    "pale_oak_planks": "d9d1ba",
    "pale_oak_wood": "b4ac9e",
    "pale_oak_leaves": "b7bdb1",
    "dark_oak_planks": "765441",
    "dark_oak_wood": "503931",
    "dark_oak_log": "63463a",
    "spruce_log": "684332",
    "spruce_wood": "765441",
    "spruce_planks": "a97952",
    "coarse_dirt": "9d7456",
    "mud_bricks": "96705a",
    "packed_mud": "897357",
    "bone_block": "e6ddbb",
    "water": "358d96",
    "stone_bricks": "a0a5a3",
    "chiseled_stone_bricks": "858780",
    "cracked_stone_bricks": "91938e",
    "cobblestone": "818685",
    "mossy_cobblestone": "7a895e",
    "mossy_stone_bricks": "88916a",
    "carved_pumpkin": "e08026",
    "deepslate_tiles": "525364",
    "deepslate_bricks": "777688",
    "cracked_deepslate_bricks": "656372",
    "chiseled_deepslate": "858290",
    "polished_blackstone_bricks": "393641",
    "blue_wool": "3964c2",
    "yellow_wool": "f6c659",
    "brown_wool": "966044",
    "red_wool": "cc4b39",
    "orange_wool": "ec8a3b",
    "amethyst_block": "b588e4",
    "glowstone": "ffde8b",
    "ochre_froglight": "ffeb9b",
    "shroomlight": "ffb554",
    "pearlescent_froglight": "ffe7fa",
    "verdant_froglight": "afffca",
}
SCALE = 2


def model(draw, blocks, center):
    occupied = {p: v for p, v in blocks.items() if v != "air"}
    # Project at the same orientation in every panel. Cull the three hidden faces.
    size = 7 * SCALE
    height = 8 * SCALE
    cx, cy = center
    for x, y, z in sorted(occupied, key=lambda p: sum(p)):
        tile = occupied[x, y, z]
        rgb = bytes.fromhex(COLORS[tile])
        noise = ((31 * x + 11 * y + 23 * z + x * z) % 15) - 7

        def shade(factor):
            if tile.endswith("light") or tile == "glowstone":
                factor = max(factor, 0.92)
            return tuple(min(255, max(0, round((v + noise) * factor))) for v in rgb)

        u = cx * SCALE + (x - z) * size
        v = cy * SCALE + (x + z) * 4 * SCALE - (y + 1) * height
        top = (u, v - height // 2)
        left, right = (u - size, v), (u + size, v)
        bottom = (u, v + height // 2)
        base = (u, bottom[1] + height)
        if (x, y, z + 1) not in occupied:
            draw.polygon((left, bottom, base, (left[0], v + height)), shade(0.78))
        if (x + 1, y, z) not in occupied:
            draw.polygon((right, bottom, base, (right[0], v + height)), shade(0.56))
        if (x, y + 1, z) not in occupied:
            shadow = any((x - i, y + i, z) in occupied for i in range(1, 7))
            draw.polygon((top, right, bottom, left), shade(0.80 if shadow else 1.09))


def render(pack):
    image = Image.new("RGB", (1520 * SCALE, 1860 * SCALE), "#0c181d")
    draw = ImageDraw.Draw(image)

    def label(x, y, text, size, color="#f2f8ee", bold=True):
        font = ImageFont.truetype("DejaVuSans" + ("-Bold" if bold else "") + ".ttf", size * SCALE)
        draw.text((x * SCALE, y * SCALE), text, fill=color, font=font, anchor="lt")

    label(
        48,
        36,
        "TRIP MONOGATARI     /     BOSS V4                                     06  KHU VỰC",
        19,
        "#90dfbf",
    )
    label(48, 79, "Đầm lầy và rừng", 44)
    label(
        48,
        146,
        "Phối cảnh từ mẫu NBT  •  Màu minh họa  •  Chưa ghép địa hình ngoài công trình",
        22,
        "#abc6c8",
        False,
    )
    for index, (name, title, caption) in enumerate(SITES):
        x, y = 36 + index % 2 * 737, 202 + index // 2 * 545
        draw.rounded_rectangle(
            (x * SCALE, y * SCALE, (x + 711) * SCALE, (y + 519) * SCALE), radius=18 * SCALE, fill="#14282e"
        )
        label(x + 27, y + 24, f"0{index+1}", 22, "#90dfbf")
        label(x + 83, y + 19, title, 29)
        label(x + 83, y + 65, caption, 20, "#acc9ca", False)
        model(draw, coordinates(pack, name != "witch_sister", name), (x + 355, y + 355))
    return image.resize((1520, 1860), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    folder = "boss_v4_local" if "--local" in sys.argv else "boss_v4"
    with ZipFile(ROOT / "out" / folder / "zzzz_trip_monogatari_26_3.zip") as dp:
        render(dp).save(ROOT / "boss_studio/dam-lay-va-rung-V4.png", optimize=True)
