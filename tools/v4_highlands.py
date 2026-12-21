"""Open-air V4 courts. Each builder receives a perimeter-only Border."""

from itertools import product
from math import hypot


def quarry(b):
    # Quarry benches rise away from a continuous two-block haul road.
    for z in range(-15, 16):
        if abs(z) < 4:
            continue
        for x in range(16, 22):
            d = hypot(x, z)
            if d <= 19:
                continue
            h = min(8, 1 + int(d - 19) + (z < -5))
            if x == 21 and z % 6 in (0, 1):
                h += 1
            b.pillar(-x, z, h, "tuff" if z % 5 else "andesite")
            b.put(-x, h, z, "tuff_bricks" if h % 3 else "polished_tuff")
    for x, z in product(range(-19, 20), repeat=2):
        if 17 < hypot(x, z) <= 19:
            b.put(x, 0, z, "polished_tuff" if (x + z) % 5 else "andesite")
    # Oak winch with a copper pulley and a load hanging over a stone landing.
    for x, z in product((-15, -12), (-20, -18)):
        b.pillar(x, z, 11, "dark_oak_wood")
        for y in (3, 8):
            b.put(x, y, z, "waxed_cut_copper")
    for y in (5, 11):
        for x, z in product(range(-15, -11), range(-20, -17)):
            b.put(x, y, z, "spruce_planks")
    for x in range(-17, -4):
        for y in (12, 13):
            b.put(x, y, -19, "stripped_spruce_wood" if (x + y) % 3 else "waxed_cut_copper")
    for y in range(6, 12):
        b.put(-6, y, -19, "dark_oak_wood")
    for x, z in product(range(-7, -4), range(-20, -17)):
        b.put(x, 4, z, "chiseled_tuff")
        b.put(x, 5, z, "waxed_cut_copper" if x == -6 else "spruce_planks")
    # A retaining wall and tapered buttresses below the eastern ledge.
    for z in range(-14, 15):
        if abs(z) < 3:
            continue
        b.pillar(20, z, 3, "tuff_bricks")
        b.put(20, 4, z, "polished_tuff")
        if abs(z) in (4, 9, 14):
            for x, h in ((19, 2), (20, 5), (21, 3)):
                b.pillar(x, z, h, "chiseled_tuff")
            b.put(20, 5, z, "ochre_froglight")


def glacier(b):
    # Curving ice terraces. Keep a continuous, non-ice apron around the duel.
    for x, z in product(range(-19, 20), repeat=2):
        d = hypot(x, z)
        if d <= 17.5 or min(abs(x), abs(z)) < 3:
            continue
        if z < 0 and d <= 21 and abs(x) <= 17:
            tier = int(d - 17.5)
            h = 1 + tier + int(abs(x) < 11 and tier > 0)
            b.pillar(x, z, h, "packed_ice")
            b.put(x, h, z, "snow_block" if tier == 3 else "blue_ice")
        elif z > 0 and d <= 19.5:
            h = 1 + int(x < -5) + int(x < -10 and d > 18.5)
            b.pillar(x, z, h, "snow_block")
    # Split ice crest, high on the windward side and broken on the other.
    for x, z, peak in (
        (-15, -13, 6),
        (-12, -16, 9),
        (-8, -18, 12),
        (-4, -19, 8),
        (4, -19, 7),
        (9, -17, 6),
        (14, -14, 5),
    ):
        for dx in (-1, 0, 1):
            h = peak - 2 * abs(dx)
            b.pillar(x + dx, z, h, "packed_ice")
            b.put(x + dx, h, z, "snow_block")
            if dx == 0:
                b.put(x, h - 1, z, "sea_lantern")
    for x in (-3, 3):
        b.pillar(x, 18, 2, "blue_ice")
        b.put(x, 3, 18, "sea_lantern")


def fort(b):
    # Only the north-west corner is fortified. Windows face the ring.
    for x, z in product(range(-19, -12), range(-18, -11)):
        edge = max(abs(x + 16), abs(z + 15))
        if edge == 3:
            for y in range(1, 11):
                if y in (7, 8) and (x == -16 or z == -15):
                    continue
                b.put(x, y, z, "polished_andesite" if y in (1, 6, 10) else "stone_bricks")
        b.put(x, 9, z, "spruce_planks")
    for y, reach in ((11, 3), (12, 2), (13, 1), (14, 0)):
        for dx, dz in product(range(-reach, reach + 1), repeat=2):
            b.put(-16 + dx, y, -15 + dz, "dark_oak_planks" if y % 2 else "spruce_planks")
    for x in range(-16, -11):
        b.put(x, 16, -15, "red_wool")
    b.put(-16, 15, -15, "spruce_wood")
    for x in range(-15, -11):
        b.put(x, 15, -15, "red_wool")
    for y in range(3, 9):
        for u in (-14, -17):
            b.put(u, y, -11, "red_wool" if y != 5 else "yellow_wool")
            b.put(-12, y, u, "red_wool" if y != 5 else "yellow_wool")
    for i in range(4, 15):
        for x, z in ((-i, -18), (-18, -i)):
            h = 5 + i % 2
            b.pillar(x, z, h, "stone_bricks")
            b.put(x, h, z, "polished_andesite")
            if i in (4, 10):
                b.put(x, h, z, "glowstone")
    for x, z, h in ((6, -19, 9), (12, -17, 11), (17, -11, 8), (19, -5, 10)):
        b.pillar(x, z, h, "spruce_log")
        for y, reach in ((h - 5, 2), (h - 4, 1), (h - 3, 2), (h - 2, 1), (h - 1, 1), (h, 0)):
            for dx, dz in product(range(-reach, reach + 1), repeat=2):
                if abs(dx) + abs(dz) <= reach and (dx or dz or y == h):
                    b.put(x + dx, y, z + dz, "spruce_leaves")
    # The two training lanes have low, wooden practice dummies.
    for sign in (-1, 1):
        for i, z in product(range(4, 13), range(17, 22)):
            b.put(i * sign, 0, z, "spruce_planks" if i in (4, 12) else "coarse_dirt")
        for x in (6 * sign, 10 * sign):
            b.pillar(x, 20, 3, "spruce_wood")
            for dx in (-1, 1):
                b.put(x + dx, 2, 20, "spruce_planks")
            b.put(x, 3, 20, "red_wool")


def tomb(b):
    # A stepped pylon with a five-wide passage. No decorative soul lights.
    for x, z in product(range(-14, 15), range(-20, -16)):
        h = 12 - abs(x) // 4 - (z + 20)
        for y in range(1, h + 1):
            if abs(x) <= 2 and y < 7:
                continue
            tile = "cut_sandstone"
            if y == h or (y == 7 and abs(x) <= 7):
                tile = "red_sandstone"
            elif y in (2, 6) or abs(x) in (3, 7, 11):
                tile = "chiseled_sandstone"
            b.put(x, y, z, tile)
    # Recessed blue frieze and fluted sandstone piers on the inner facade.
    for side in (-1, 1):
        for u in range(3, 14):
            x = side * u
            b.put(x, 5, -17, "blue_terracotta")
            if u in (4, 8, 12):
                b.pillar(x, -16, 6, "smooth_sandstone")
                for y in (1, 6):
                    b.put(x, y, -16, "red_sandstone")
    for x in range(-3, 4):
        b.put(x, 8, -17, "blue_terracotta" if x else "chiseled_sandstone")
    # Wind-blown sand is a single supported cap on a solid sandstone core.
    for x, z in product(range(-20, -9), range(-18, 15)):
        if abs(z) <= 2 or hypot(x, z) <= 17 or (z <= -17 and x >= -14):
            continue
        h = int(8 - hypot((x + 18) * 1.4, (z + 12) * 0.65))
        if z > 0:
            h = int(4 - hypot(x + 18, (z - 9) * 0.6))
        if h > 0:
            b.pillar(x, z, h, "sandstone")
            b.put(x, h, z, "sand")
    # Processional steps descend on both sides of a level route. One statue
    # is broken at the waist with its carved head half buried beside it.
    for side in (-1, 1):
        for x, z in product(range(3, 10), range(17, 21)):
            b.pillar(side * x, z, z - 16, "smooth_sandstone")
            b.put(side * x, z - 16, z, "red_sandstone" if x == 3 else "cut_sandstone")
        for x in (6, 8):
            b.pillar(side * x, 19, 6, "chiseled_sandstone")
        for x in range(5, 10):
            for y in range(7, 8 if side < 0 else 10):
                b.put(side * x, y, 19, "sandstone" if x in (5, 9) else "chiseled_sandstone")
    for x in range(6, 9):
        for y in (10, 11):
            b.put(x, y, 19, "cut_sandstone" if y == 11 else "chiseled_sandstone")
    for x in (6, 7, 8):
        b.put(x, 9, 19, "blue_terracotta")
        b.put(x, 12, 19, "red_sandstone")
    for x in (-12, -11):
        b.pillar(x, 17, 2, "chiseled_sandstone")


OPEN_COURTS = {
    "coil": (quarry, "tuff", "polished_tuff", (5, 5, 4, 6)),
    "duel": (glacier, "snow_block", "andesite", (4, 5, 5, 5)),
    "fort": (fort, "coarse_dirt", "stone_bricks", (5, 6, 4, 6)),
    "tomb": (tomb, "sandstone", "smooth_sandstone", (4, 6, 5, 6)),
}
