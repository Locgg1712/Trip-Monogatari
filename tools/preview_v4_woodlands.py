"""Isometric comparison of regional NBTs. Colors are illustrative."""

import argparse
from zipfile import ZipFile

from PIL import Image, ImageDraw, ImageFont

from preview_v4_sites import ROOT, coordinates
from v4_terrain import COURTS, SITES as ALTARS

SITES = (
    ("witch_sister", "Tam Tỷ Phù Thủy", "Ba am trăng • cầu gỗ và rễ ngập mặn"),
    ("blighted_marrow", "Blighted Marrow", "Vòm xương sườn • hai nhánh qua đầm"),
    ("mimic", "Mimic", "Kho đá sập mái • rễ cây ôm cửa"),
    ("royal_guard", "Royal Guard", "Thành cờ lam • hành lang gỗ phía tây"),
    ("grimgar_bugbear", "Grimgar", "Hai lều vải • đường kéo gỗ"),
    ("morbex_feared", "Morbex", "Tháp đá đen • cây sồi nhợt"),
)

CAVERNS = (
    ("magnetron", "Magnetron", "Hai đường ray • giàn chống gỗ và mạch đồng"),
    ("forsaken", "Forsaken", "Vòm gãy • lối đi khom dọc vách đông"),
    ("warped_mosco", "Warped Mosco", "Cửa thân nấm • tán phát sáng ven vách"),
    ("luxtructosaurus", "Luxtructosaurus", "Sáu xương sườn • cột bazan và bờ magma"),
)

HIGHLANDS = (
    ("redstone_golem", "Redstone Golem", "Mỏ bậc thang • giàn nâng và tường chống"),
    ("fair_challenger", "Fair Challenger", "Khán đài băng • đường vòng trên tuyết"),
    ("mega_knight", "Mega Knight", "Tháp canh • bãi tập và hàng thông"),
    ("the_immortal", "The Immortal", "Lăng bán vùi • tượng gãy và đường rước"),
)

# Flat swatches keep the comparison independent of RP textures and server lighting.
COLORS = {
    "blue_terracotta": "404782",
    "tuff_bricks": "81887f",
    "polished_tuff": "95a097",
    "chiseled_tuff": "606962",
    "andesite": "959898",
    "polished_andesite": "acb1b4",
    "packed_ice": "85b4ec",
    "blue_ice": "5489de",
    "snow_block": "eaf6fd",
    "chiseled_sandstone": "cc9e59",
    "cut_sandstone": "eac689",
    "smooth_sandstone": "f6db9c",
    "sandstone": "d8ba7a",
    "sand": "f2da9a",
    "red_sandstone": "be6034",
    "exposed_copper": "bc8668",
    "polished_deepslate": "595965",
    "cobbled_deepslate": "51515b",
    "stripped_spruce_wood": "865e41",
    "deepslate_copper_ore": "9d6b53",
    "waxed_exposed_copper": "b78065",
    "dripstone_block": "9b7866",
    "rail": "e6dcc2",
    "tuff": "70746d",
    "waxed_cut_copper": "d67a51",
    "reinforced_deepslate": "737767",
    "sea_lantern": "b5fff6",
    "sculk": "0c3940",
    "cyan_terracotta": "577877",
    "deepslate_tile_slab": "525364",
    "warped_planks": "26847e",
    "warped_hyphae": "53364d",
    "warped_wart_block": "1cada1",
    "warped_stem": "24666b",
    "magma_block": "f26522",
    "blackstone": "39333d",
    "gilded_blackstone": "b58744",
    "basalt": "54505a",
    "smooth_basalt": "727179",
    "polished_basalt": "646475",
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
MONUMENTS = (
    ("master_samurai", "Shogun", "Cổng torii và sân kiếm giữa hai tán anh đào"),
    ("farseer", "Farseer", "Mắt thạch anh tím trên đài quan sát hai tầng"),
    ("tremorzilla", "Tremorzilla · Cổng Tây", "Khải hoàn môn ba vòm nhìn từ ngoài sân"),
    ("tremorzilla", "Tremorzilla · Khán đài Đông", "Mặt cắt qua phần khán đài sập và đường dốc"),
)
for color, tiles in {
    "ddd9d3": "diorite polished_diorite white_banner calcite",
    "fff1d9": "quartz_pillar quartz_bricks smooth_quartz",
    "e3be69": "sandstone_stairs gold_block",
    "ae4231": "red_banner red_terracotta red_concrete",
    "bd6739": "red_sandstone_slab resin_brick_slab",
    "342e40": "polished_blackstone black_concrete cherry_log",
    "f097b2": "cherry_leaves cherry_planks",
    "785133": "spruce_wall_sign spruce_trapdoor spruce_slab spruce_stairs spruce_fence",
    "543c2b": "dark_oak_wall_sign dark_oak_trapdoor",
    "929298": "stone stone_stairs stone_button cobblestone_wall andesite_stairs",
    "b5b4b3": "smooth_stone smooth_stone_slab stone_brick_stairs stone_brick_slab",
    "829848": "grass_block",
    "ffbc54": "wall_torch",
    "211737": "obsidian",
    "943fd9": "purple_stained_glass",
    "ad77ad": "purpur_pillar purpur_block",
    "e6e6b3": "end_stone_bricks",
}.items():
    for tile in tiles.split():
        COLORS.setdefault(tile, color)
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
        if tile == "rail":
            for a, b in ((left, top), (bottom, right)):
                draw.line([(px, py + height - SCALE) for px, py in (a, b)], fill=shade(1), width=SCALE)
            continue
        if tile == "deepslate_tile_slab":
            height_side = height // 2
            base = (u, bottom[1] + height_side)
        else:
            height_side = height
        if (x, y, z + 1) not in occupied:
            draw.polygon((left, bottom, base, (left[0], v + height_side)), shade(0.78))
        if (x + 1, y, z) not in occupied:
            draw.polygon((right, bottom, base, (right[0], v + height_side)), shade(0.56))
        if occupied.get((x, y + 1, z)) in (None, "rail"):
            shadow = any((x - i, y + i, z) in occupied for i in range(1, 7))
            draw.polygon((top, right, bottom, left), shade(0.80 if shadow else 1.09))


def cutaway(blocks, name):
    # Hide the ceiling, the near wall and the upper part of the rear shell.
    def visible(x, y, z):
        if y <= 2 or blocks[x, y, z] == "bone_block":
            return True
        if x + z > 5:
            return y <= 4 and max(abs(x), abs(z)) <= 20 and abs(x) + abs(z) < 36
        if name in COURTS:
            return y < 16 and (y <= 10 or (max(abs(x), abs(z)) < 22 and min(abs(x), abs(z)) <= 14))
        r = (x * x + z * z) ** 0.5
        return y <= ALTARS[name].height - max(0, int(r - 14)) and (
            y <= 12 or r < 20 or blocks[x, y, z] in ("polished_basalt", "smooth_basalt", "warped_wart_block")
        )

    return {p: tile for p, tile in blocks.items() if visible(*p)}


def render(pack, sites, title):
    caves = sites is CAVERNS
    row = 545 if sites is SITES else 610
    if sites is MONUMENTS:
        row = 675
    height = 225 + row * (len(sites) // 2)
    image = Image.new("RGB", (1520 * SCALE, height * SCALE), "#0c181d")
    draw = ImageDraw.Draw(image)

    def label(x, y, text, size, color="#f2f8ee", bold=True):
        font = ImageFont.truetype("DejaVuSans" + ("-Bold" if bold else "") + ".ttf", size * SCALE)
        draw.text((x * SCALE, y * SCALE), text, fill=color, font=font, anchor="lt")

    label(
        48,
        36,
        f"TRIP MONOGATARI     /     BOSS V4                                     {len(sites):02d}  {'GÓC NHÌN' if sites is MONUMENTS else 'KHU VỰC'}",
        19,
        "#90dfbf",
    )
    label(48, 79, title, 44)
    label(
        48,
        146,
        (
            "Mặt cắt từ mẫu NBT  •  Ẩn trần và một phần vách hang  •  Màu minh họa"
            if caves
            else "Phối cảnh từ mẫu NBT  •  Màu minh họa  •  Chưa ghép địa hình ngoài công trình"
        ),
        22,
        "#abc6c8",
        False,
    )
    for index, (name, title, caption) in enumerate(sites):
        x, y = 36 + index % 2 * 737, 202 + index // 2 * row
        draw.rounded_rectangle(
            (x * SCALE, y * SCALE, (x + 711) * SCALE, (y + row - 26) * SCALE),
            radius=18 * SCALE,
            fill="#14282e",
        )
        label(x + 27, y + 24, f"0{index+1}", 22, "#90dfbf")
        label(x + 83, y + 19, title, 29)
        label(x + 83, y + 65, caption, 20, "#acc9ca", False)
        blocks = coordinates(pack, name in COURTS, name)
        if caves:
            blocks = cutaway(blocks, name)
        if sites is MONUMENTS and name == "tremorzilla":
            if index == 2:
                blocks = {(-x, y, -z): v for (x, y, z), v in blocks.items() if v != "jigsaw"}
            else:
                blocks = {p: v for p, v in blocks.items()
                          if v != "jigsaw" and not (p[0] >= 11 and p[2] >= 4 and p[1] > 7)}
        bottom = 242 if sites is MONUMENTS else (208 if caves else 190)
        model(draw, blocks, (x + 355, y + row - bottom))
    return image.resize((1520, height), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--caves", action="store_true")
    group.add_argument("--highlands", action="store_true")
    group.add_argument("--monuments", action="store_true")
    args = parser.parse_args()
    folder = "boss_v4_local" if args.local else "boss_v4"
    if args.caves:
        sites, title, output = CAVERNS, "Hang động và Nether", "hang-va-nether-V4.png"
    elif args.monuments:
        sites, title, output = MONUMENTS, "Ba đấu trường đặc biệt", "dau-truong-dac-biet-V4.png"
    elif args.highlands:
        sites, title, output = HIGHLANDS, "Sườn núi và đồng trống", "suon-nui-va-dong-trong-V4.png"
    else:
        sites, title, output = SITES, "Đầm lầy và rừng", "dam-lay-va-rung-V4.png"
    with ZipFile(ROOT / "out" / folder / "zzzz_trip_monogatari_26_3.zip") as dp:
        render(dp, sites, title).save(ROOT / "boss_studio" / output, optimize=True)
