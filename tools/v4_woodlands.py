"""Shared V4 perimeter terrain and hand-built woodland landmarks."""

from itertools import product
from math import hypot

from v4_highlands import OPEN_COURTS


class Border:
    """Write outside the fight disc only. Ground level is y=0 in every template."""

    def __init__(self, blocks, radius, rim, ground, deep):
        self.blocks = blocks
        self.radius = radius
        self.rim = rim
        self.ground = ground
        self.deep = deep

    def ground_at(self, x, z, tile):
        if (x, 0, z) not in self.blocks:
            self.blocks[x, -1, z] = self.ground
            if self.deep:  # two layers under the witch altar
                self.blocks[x, -2, z] = "mud_bricks"
            for y in range(1, 17):
                self.blocks[x, y, z] = "air"
        self.blocks[x, 0, z] = tile

    def put(self, x, y, z, tile):
        if hypot(x, z) <= self.radius or max(abs(x), abs(z)) > self.rim or not 0 <= y <= 16:
            raise ValueError(f"Landmark outside perimeter at {(x, y, z)}")
        if y and (x, 0, z) not in self.blocks:
            self.ground_at(x, z, self.ground)
        if y:
            self.blocks[x, y, z] = tile
        else:
            self.ground_at(x, z, tile)

    def pillar(self, x, z, height, tile):
        for y in range(1, height + 1):
            self.put(x, y, z, tile)

    def pool(self, cx, cz, rx, rz):
        # Keep a full-block lip around every water cell, including diagonal shores.
        for dx, dz in product(range(-rx, rx + 1), range(-rz, rz + 1)):
            x, z = cx + dx, cz + dz
            if (dx / rx) ** 2 + (dz / rz) ** 2 > 1 or hypot(x, z) <= self.radius:
                continue
            if abs(x) >= self.rim or abs(z) >= self.rim or min(abs(x), abs(z)) < 3:
                continue
            for a, b in product(range(x - 1, x + 2), range(z - 1, z + 2)):
                if (a, 0, b) not in self.blocks:
                    self.put(a, 0, b, "mud_bricks")
            self.put(x, 0, z, "water")

    def bank(self, cx, cz, spread, material, cap):
        """Low, weathered banks stop short of open gates, water and ruins."""
        for dx, dz in product(range(-spread, spread + 1), repeat=2):
            x, z = cx + dx, cz + dz
            if min(abs(x), abs(z)) <= 2 or hypot(x, z) <= self.radius + 1:
                continue
            if self.blocks.get((x, 1, z)) != "air" or self.blocks[x, 0, z] == "water":
                continue
            erosion = (x * 7 + z * 5 + x * z) % 5
            reach = spread - hypot(dx, dz) - erosion * 0.23
            if reach >= 0:
                top = 1 + int(reach / 1.7)
                self.pillar(x, z, top, material)
                if erosion < 4:
                    self.put(x, top, z, cap)

    def tree(self, x, z, height, wood, leaves):
        self.pillar(x, z, height, wood)
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for distance in (1, 2, 3):
                a, b = x + dx * distance, z + dz * distance
                if min(abs(a), abs(b)) > 2 and hypot(a, b) > self.radius and max(abs(a), abs(b)) <= self.rim:
                    self.pillar(a, b, 4 - distance, wood)
        crown = ((-1, 2), (0, 3), (1, 2), (2, 1))
        if leaves == "spruce_leaves":
            crown = ((-4, 3), (-3, 2), (-2, 1), (-1, 2), (0, 1), (1, 1), (2, 0))
        for dy, spread in crown:
            for dx, dz in product(range(-spread, spread + 1), repeat=2):
                a, b = x + dx, z + dz
                if dx**2 + dz**2 > spread**2 + 1 or max(abs(a), abs(b)) > self.rim:
                    continue
                if hypot(a, b) > self.radius and self.blocks.get((a, height + dy, b), "air") == "air":
                    self.put(a, height + dy, b, leaves)


def coven(b):
    # Each crescent faces along its own shrine's facade.
    for x, z, dx, dz, height in ((5, 19, 1, 0, 7), (-19, -5, 0, 1, 8), (14, -14, 1, 0, 9)):
        b.pillar(x, z, height, "mud_bricks")
        for side in (-1, 1):
            a, c = x + side * dx, z + side * dz
            b.put(a, 1, c, "chiseled_stone_bricks")
            b.put(a, 2, c, "carved_pumpkin")
            b.put(a, height, c, "amethyst_block")
            for h in (0, 1, 2):
                b.put(x + side * 2 * dx, height + h, z + side * 2 * dz, "amethyst_block")
            b.pillar(x + side * 2 * dx, z + side * 2 * dz, 3, "mangrove_wood")
            b.put(x + side * 2 * dx, 4, z + side * 2 * dz, "ochre_froglight")
        b.put(x, height + 1, z, "ochre_froglight")
    b.tree(-14, 15, 9, "mangrove_wood", "mangrove_leaves")
    b.tree(10, -19, 7, "mangrove_wood", "mangrove_leaves")
    for x, z in ((-8, 18), (18, 8), (-10, -17)):
        b.pool(x, z, 3, 2)
    for x, z in ((-19, 7), (13, 16), (19, -6), (-16, -11)):
        b.bank(x, z, 4, "mud_bricks", "moss_block")
    for side in (-1, 1):
        for z in (18, 22):
            b.put(side * 3, 1, z, "mangrove_wood")
            b.put(side * 3, 2, z, "ochre_froglight")


def marrow(b):
    # Vertebrae behind the northern gate. Pairs of ribs curl over the dry causeway.
    for x in range(-13, 14):
        b.put(x, 0, -20, "bone_block" if x % 3 else "mud_bricks")
    for i, (z, height) in enumerate(((-18, 6), (-20, 9), (-22, 7))):
        for side in (-1, 1):
            for y in range(1, height + 1):
                offset = 6 + i - max(0, y - height + 3)
                b.put(side * offset, y, z, "bone_block")
                if y > height - 3:
                    b.put(side * (offset + 1), y, z, "bone_block")
            b.put(side * (6 + i), 2, z, "verdant_froglight")
    for side in (-1, 1):
        b.pool(side * 10, 17, 4, 3)
        for z in range(18, 23):
            for x in (3, 4):
                b.put(side * x, 0, z, "mud_bricks" if z % 2 else "dark_oak_planks")
            if z % 2 == 0:
                b.pillar(side * 5, z, 2, "bone_block")
                b.put(side * 5, 3, z, "verdant_froglight")
    for x, z in ((17, -11), (-16, -13), (19, 6)):
        b.bank(x, z, 5, "packed_mud", "moss_block")
    # Exposed tail curls out along the western bank.
    for i in range(12):
        x, z = -21 + i // 4, 4 + i
        b.pillar(x, z, 1 + i % 2, "bone_block")
        if i % 3 == 0:
            b.put(x - 1, 1, z, "bone_block")


def vault(b):
    # Half of the stepped roof is missing. Root buttresses cross the remaining lintel.
    for x in range(-10, 10):
        for z in range(-17, -13):
            if abs(x) > 3:
                height = 7 if x < 0 or x == 4 else max(1, 9 - x + z % 2)
                b.pillar(x, z, height, "mossy_stone_bricks")
                b.put(x, height, z, "moss_block")
            if x <= 4 and (x < 0 or z == -15):
                b.put(x, 7, z, "chiseled_stone_bricks")
    for tier in range(4):
        for x in range(-10 + tier, -tier):
            for z in range(-17, -13):
                b.put(x, 8 + tier, z, "moss_block" if (x + z) % 3 else "mossy_cobblestone")
    b.tree(-7, -15, 13, "jungle_wood", "jungle_leaves")
    for x, h in ((-6, 11), (-5, 10), (-4, 9)):
        b.pillar(x, -14, h, "jungle_wood")
    for side in (-1, 1):
        for y in (2, 5):
            b.put(side * 4, y, -14, "ochre_froglight")
        for x in range(4, 9):
            b.pillar(side * x, 14, 1 + (x - 4) // 2, "mossy_cobblestone")
    b.tree(12, 11, 8, "jungle_wood", "jungle_leaves")
    for x, z in ((-14, 8), (13, -9), (9, 14), (-9, -13)):
        b.bank(x, z, 4, "mossy_cobblestone", "moss_block")


def keep(b):
    # A single gatehouse and an open-sided gallery along the west wall.
    for x in range(-9, 10):
        for z in (-18, -17):
            if abs(x) >= 4:
                b.pillar(x, z, 9, "stone_bricks")
            for y in (8, 9):
                b.put(x, y, z, "dark_oak_wood" if y == 8 else "stone_bricks")
            if x % 2 == 0:
                b.put(x, 10, z, "stone_bricks")
        if abs(x) in (5, 6, 7):
            for y in range(3 + (x % 2), 9):
                b.put(x, y, -16, "yellow_wool" if y == 6 else "blue_wool")
        if abs(x) == 4:
            b.put(x, 5, -16, "glowstone")
    for z in range(-12, 13):
        for x in (-19, -18, -17, -16):
            if z % 4 == 0 and z != 0 and x in (-19, -16):
                b.pillar(x, z, 5, "dark_oak_wood")
                b.put(x, 4, z, "glowstone")
            b.put(x, 6, z, "dark_oak_planks")
            if x in (-18, -17):
                b.put(x, 7, z, "dark_oak_wood")
    b.tree(-12, 13, 10, "dark_oak_wood", "dark_oak_leaves")
    for x, z in ((14, -10), (9, 14), (14, 8)):
        b.bank(x, z, 4, "cobblestone", "cracked_stone_bricks")
    for i in range(12):
        b.pillar(16, i + 4, max(1, 6 - i // 2), "cracked_stone_bricks")


def camp(b):
    for x, z, height in ((-9, -17, 11), (-13, -15, 8), (15, 11, 10)):
        b.tree(x, z, height, "spruce_log", "spruce_leaves")
    for x, z in ((-17, 6), (17, -7), (11, 16)):
        b.bank(x, z, 4, "coarse_dirt", "moss_block")
    for side, cloth in ((-1, "red_wool"), (1, "brown_wool")):
        # The two ridge poles flank the supply track at opposite corners.
        cx, cz = side * 15, -side * 15
        for dz in range(-2, 3):
            if abs(dz) == 2:
                b.pillar(cx, cz + dz, 5, "spruce_log")
            for dx in range(-3, 4):
                roof = 5 - abs(dx)
                b.put(cx + dx, roof, cz + dz, cloth if dz else "orange_wool")
                if abs(dx) == 3:
                    b.put(cx + dx, 1, cz + dz, "spruce_wood")
                elif dx:
                    b.put(cx + dx, roof + 1, cz + dz, cloth)
            b.put(cx, 6, cz + dz, "spruce_wood")
        for i in range(6):
            b.pillar(side * (12 + i), side * 14, 1 + (i * 3 + side) % 5, "spruce_log")
        for x in range(4, 10):
            b.pillar(side * x, 19, 2 if x in (5, 6, 7) else 1, "spruce_wood")
        b.pillar(side * 4, -19, 3, "spruce_log")
        b.put(side * 4, 4, -19, "shroomlight")
        # Double wheel ruts in the outer dirt.
        for z in range(18, 22):
            b.put(side * 2, 0, z, "packed_mud")


def spire(b):
    # Dark stepped belfry with tall pale windows, well behind the fighting line.
    for dx, dz in product(range(-2, 3), repeat=2):
        edge = max(abs(dx), abs(dz))
        x, z = -12 + dx, -18 + dz
        b.pillar(x, z, (16, 13, 10)[edge], "polished_blackstone_bricks")
        if edge == 2:
            for y in (3, 9):
                b.put(x, y, z, "chiseled_deepslate")
            if not dx or not dz:
                for y in range(5, 9):
                    b.put(x, y, z, "pale_oak_planks")
                b.put(x, 8, z, "pearlescent_froglight")
    b.put(-12, 16, -18, "amethyst_block")
    for x in range(4, 17):
        for z in (-19, -18):
            b.put(x, 0, z, "cracked_deepslate_bricks")
        if x not in (8, 9, 13):
            b.pillar(x, -19, 1 + (17 - x) // 3, "deepslate_bricks")
    b.tree(15, 15, 9, "pale_oak_wood", "pale_oak_leaves")
    b.tree(-18, 9, 8, "pale_oak_wood", "pale_oak_leaves")
    for x, z in ((-17, -10), (-13, 15), (17, -10)):
        b.bank(x, z, 5, "deepslate_bricks", "pale_moss_block")
    for i in range(11):
        x, z = 19 - i // 4, 4 + i
        b.pillar(x, z, 1 + i // 5, "pale_oak_wood")
        if i in (3, 7):
            for h in (1, 2):
                b.put(x + 1, h + i // 5, z, "pale_oak_wood")
    for side in (-1, 1):
        for x in (3, 6):
            b.pillar(x * side, 19, 2, "chiseled_deepslate")
            b.put(x * side, 3, 19, "pearlescent_froglight")


# Perimeter reach varies by quadrant. Keep every axis five blocks wide.
LANDMARKS = {
    **OPEN_COURTS,
    "coven": (coven, "moss_block", "mangrove_planks", (5, 3, 5, 4)),
    "ribs": (marrow, "packed_mud", "dark_oak_planks", (3, 6, 4, 5)),
    "vault": (vault, "mossy_cobblestone", "stone_bricks", (5, 3, 4, 5)),
    "hall": (keep, "cobblestone", "stone_bricks", (3, 4, 6, 5)),
    "camp": (camp, "coarse_dirt", "spruce_planks", (5, 6, 4, 5)),
    "spire": (spire, "deepslate_tiles", "pale_oak_planks", (4, 3, 6, 5)),
}


def landscape(blocks, motif, radius, rim):
    decorate, ground, path, lobes = LANDMARKS[motif]
    b = Border(blocks, radius, rim, ground, motif == "coven")
    for x, z in product(range(-rim, rim + 1), repeat=2):
        distance = hypot(x, z)
        if distance <= radius:
            continue
        axis = min(abs(x), abs(z))
        reach = lobes[2 * (x < 0) + (z < 0)]
        wear = (x * 31 + z * 17 + x * z) % 13
        if axis <= 2:
            tile = "mossy_stone_bricks" if wear < 2 and motif in ("vault", "coven") else path
        elif distance <= radius + reach + wear / 12:
            tile = "moss_block" if wear < 3 and motif in ("coven", "vault", "ribs") else ground
        else:
            continue
        b.ground_at(x, z, tile)
    decorate(b)
    return blocks
