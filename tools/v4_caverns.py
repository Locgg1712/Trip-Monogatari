"""Relief, entrances and sight lines for the four enclosed V4 encounters.

All coordinates are local to the marker's floor. Keep the source shell as
the outer limit, including at the clipped corners of the two guardian courts.
"""

from itertools import product
from math import hypot

DIRECTIONS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def gates(blocks, rim, trim, lamp):
    """A five-wide arch with a one-block sill behind the outside face."""
    for dx, dz in DIRECTIONS:
        for lane in range(-2, 3):
            for offset in (rim - 1, rim):
                x, z = dx * offset - dz * lane, dz * offset + dx * lane
                if offset == rim - 1:
                    blocks[x, 1, z] = trim
                # The inner row needs one extra block above its raised floor.
                lintel = 9 - abs(lane) + int(offset != rim)
                y = lintel
                while (x, y, z) in blocks:
                    blocks[x, y, z] = trim if y == lintel else blocks[x, -1, z]
                    y += 1
            for offset in range(rim - 4, rim - 1):
                if abs(lane) == 2:
                    x, z = dx * offset - dz * lane, dz * offset + dx * lane
                    blocks[x, 0, z] = lamp if offset == rim - 2 else trim
        for side in (-3, 3):
            x, z = dx * (rim - 1) - dz * side, dz * (rim - 1) + dx * side
            for y in range(1, 9):
                blocks[x, y, z] = lamp if y in (2, 7) else trim


def mine(blocks):
    """Two independent ore wagon sidings with timber bents and copper veins."""
    for side in (-1, 1):
        x = side * 19
        for z in range(-14, 14):
            for u in range(x - 1, x + 2):
                blocks[u, 0, z] = "spruce_planks" if z % 3 == 0 else "cobbled_deepslate"
                blocks[u, 1, z] = blocks[u, 2, z] = "air"
        for z in range(-13, -3):
            blocks[x, 1, z] = "rail"
        blocks[x, 1, -14] = "stripped_spruce_wood"
        blocks[x, 1, -3] = "waxed_cut_copper"
        for z in (-12, -7, 6):
            for u in range(x - 1, x + 2):
                blocks[u, 6, z] = "spruce_wood"
                if u != x:
                    for y in range(1, 6):
                        blocks[u, y, z] = "stripped_spruce_wood"
            blocks[x, 5, z] = "ochre_froglight"
        # Follow the wall up to the ceiling without projecting over the combat disc.
        for y in range(1, 16):
            z = 8 + (y // 3) * side
            for width in (0, 1):
                blocks[side * 20, y, z + width] = "waxed_exposed_copper" if width else "deepslate_copper_ore"
            if y in (4, 10, 14):
                blocks[side * 19, y, z] = "ochre_froglight"
        for u in range(18, 21):
            blocks[side * u, 15, 8 + 5 * side] = "waxed_cut_copper"
    # Stepped, interrupted dripstone banks on the far end of the mine.
    for x in range(-14, 15):
        if abs(x) >= 5:
            height = 2 + (x * x + 3 * x) % 7
            for y in range(1, height + 1):
                blocks[x, y, -19] = "dripstone_block" if y == height else "tuff"
    gates(blocks, 21, "waxed_cut_copper", "ochre_froglight")


def echo_chamber(blocks):
    """An echo portal, broken second arch and optional low side passage."""
    for z, peak in ((-19, 14), (-21, 11)):
        for x in range(-10, 11):
            height = peak - abs(x) // 2
            if abs(x) >= 7:
                if z == -21 and x > 0:
                    height = 3 + x % 3
                for y in range(1, height + 1):
                    blocks[x, y, z] = "sculk" if y % 4 == 0 else "reinforced_deepslate"
            if z == -19 or x < 2:
                for y in (height, height + 1):
                    blocks[x, y, z] = "chiseled_deepslate" if x % 3 else "sculk"
        blocks[-7, 4, z] = "sea_lantern"
    # The slab's upper half leaves 1.5 blocks below it. Both ends open onto
    # standing-height landings, independent of the four full-height approaches.
    for z in range(3, 16):
        for x in range(19, 22):
            for y in range(1, 5):
                blocks[x, y, z] = "air"
            blocks[x, 0, z] = "cyan_terracotta" if x == 20 else "deepslate_tiles"
        if 6 <= z <= 12:
            for x in (19, 20):
                blocks[x, 2, z] = "deepslate_tile_slab"
                blocks[x, 3, z] = "deepslate_tiles"
            for y in range(1, 4):
                blocks[21, y, z] = "sea_lantern" if y == 1 and z in (6, 12) else "sculk"
        if z in (13, 14):
            for x in range(13, 19):
                for y in range(1, 4):
                    blocks[x, y, z] = "air"
    # A partly collapsed acoustic screen on the opposite side.
    for i in range(6):
        z = (-12, -8, -4, 4, 8, 12)[i]
        height = (5, 9, 12, 10, 6, 3)[i]
        for y in range(1, height + 1):
            blocks[-20, y, z] = "sculk" if y == height else "chiseled_deepslate"
    gates(blocks, 22, "polished_deepslate", "sea_lantern")


def warped_nest(blocks):
    """A hollow stem over the north door with shelf fungi along the sides."""
    for x in range(-10, 11):
        for y in range(1, 16):
            width = 5 if y <= 3 else 4 if y <= 8 else 3 if y <= 10 else 0
            if abs(x) >= width and abs(x) <= 6 + int(y < 4):
                blocks[x, y, -18] = "warped_hyphae" if (x + y) % 5 else "warped_stem"
        # Overlapping caps, with a luminous underside well above the entrance.
        for z in (-18, -19):
            height = 16 - (x + 2) ** 2 // 24
            for y in range(height - 1, height + 1):
                blocks[x, y, z] = "warped_wart_block"
            if x % 3 == 0:
                blocks[x, height - 2, z] = "shroomlight"
    for side, z, h in ((-1, -5, 8), (-1, 4, 12), (-1, 9, 6), (1, -7, 10), (1, 6, 5)):
        for y in range(1, h):
            blocks[side * 18, y, z] = "warped_stem"
        for u, v in product(range(17, 21), range(z - 3, z + 4)):
            if abs(v) <= 2 or not 17 < hypot(u, v) < 20 or (u - 19) ** 2 + (v - z) ** 2 > 10:
                continue
            blocks[side * u, h, v] = "warped_wart_block"
            if (u + v) % 4 == 0:
                blocks[side * u, h - 1, v] = "shroomlight"
    for side in (-1, 1):
        for offset in range(4, 12):
            x = side * (18 - offset // 6)
            for y in range(1, 2 + offset % 3):
                blocks[x, y, offset] = "warped_hyphae"
            blocks[x, 2 + offset % 3, offset] = "warped_wart_block"
    gates(blocks, 23, "warped_planks", "shroomlight")


def caldera(blocks):
    """Basalt organ pipes, a fan of fossil ribs and a lower eroded bank."""
    for z in range(-11, 12):
        if abs(z) < 4:
            continue
        for x in (18, 19):
            height = 7 + (z * 7 + x * 5) % 12
            for y in range(1, height + 1):
                blocks[-x, y, z] = "smooth_basalt" if y == height else "polished_basalt"
            for y in range(1, 1 + (x - 17) * 2 + z % 2):
                blocks[x, y, z] = "blackstone" if y < 3 else "basalt"
    # Anchor each arch to the north wall. The open tips point toward the gate.
    for side in (-1, 1):
        for index, reach in enumerate((6, 10, 14)):
            z = -19 + index * 2
            height = 13 + index * 3
            for y in range(1, height + 1):
                x = side * reach
                blocks[x, y, z] = "bone_block" if y >= 5 else "basalt"
            for step in range(1, 6):
                x = side * (reach - step)
                for y in (height + (step - 1) // 2, height + step // 2):
                    blocks[x, y, z] = "bone_block"
    # Keep the safe dark path distinct from the hot rim. No new lava sources.
    for (x, y, z), tile in blocks.items():
        if y == 0 and tile == "magma_block" and (min(abs(x), abs(z)) < 5 or blocks[x, 1, z] != "air"):
            blocks[x, y, z] = "blackstone"
    gates(blocks, 23, "polished_blackstone_bricks", "sea_lantern")
