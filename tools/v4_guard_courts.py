"""Additional guardian courts. All coordinates are relative to the fight center."""

from dataclasses import dataclass
from itertools import product
from math import hypot, atan2, cos


@dataclass(frozen=True)
class Court:
    biome: str
    radius: int
    stone: str
    accent: str
    lantern: str
    motif: str
    level: int | None = None


COURTS = {
    "mimic": Court("jungle", 13, "mossy_cobblestone", "chiseled_stone_bricks", "ochre_froglight", "vault"),
    "royal_guard": Court("dark_forest", 15, "stone_bricks", "dark_oak_log", "glowstone", "hall"),
    "fair_challenger": Court("snowy_plains", 15, "andesite", "packed_ice", "sea_lantern", "duel"),
    "farseer": Court(
        "end_highlands", 18, "end_stone_bricks", "purpur_pillar", "pearlescent_froglight", "lens"
    ),
    "magnetron": Court(
        "dripstone_caves", 17, "polished_deepslate", "exposed_copper", "ochre_froglight", "magnet", -15
    ),
    "mega_knight": Court("taiga", 17, "stone_bricks", "polished_andesite", "glowstone", "fort"),
    "redstone_golem": Court("stony_peaks", 17, "tuff_bricks", "chiseled_tuff", "ochre_froglight", "coil"),
    "master_samurai": Court(
        "cherry_grove", 18, "dark_oak_planks", "red_terracotta", "ochre_froglight", "torii"
    ),
    "the_immortal": Court("desert", 16, "cut_sandstone", "chiseled_sandstone", "sea_lantern", "tomb"),
    "grimgar_bugbear": Court("old_growth_pine_taiga", 17, "coarse_dirt", "spruce_log", "shroomlight", "camp"),
    "morbex_feared": Court(
        "pale_garden", 18, "deepslate_tiles", "polished_blackstone_bricks", "pearlescent_froglight", "spire"
    ),
    "blighted_marrow": Court("swamp", 18, "mud_bricks", "bone_block", "verdant_froglight", "ribs"),
    "blazing_devil": Court(
        "soul_sand_valley", 18, "nether_bricks", "red_nether_bricks", "shroomlight", "horns", 58
    ),
    "forsaken": Court("deep_dark", 18, "deepslate_bricks", "sculk", "sea_lantern", "portal", -40),
}


def inlay(motif, x, z, d, r):
    """Patterns are flush with the floor and leave the marker a plain 5x5 pad."""
    if d < 3 or d > r:
        return False
    u, v = sorted((abs(x), abs(z)), reverse=True)
    match motif:
        case "vault":
            return u in (5, 10) or (v == 2 and u > 10)
        case "hall":
            return abs(x) in (3, 4) or (abs(x) >= 7 and abs(z) in (5, 10))
        case "duel":
            return int(d) in (5, r - 2) or u == v
        case "lens":
            return int(d) in (5, 14) or abs(d - 10 - 4 * cos(4 * atan2(z, x))) < 0.55
        case "magnet":
            return abs(x) in (5, 10) and abs(z) < 7 or z in (-7, 7) and 5 <= abs(x) <= 10
        case "fort":
            return u == 9 or (u >= 9 and v in (0, 5))
        case "coil":
            return (u in (6, 11) and v < u - 2) or (u > 4 and u - v == 2)
        case "torii":
            return abs(d - 9 - 4 * cos(5 * atan2(z, x))) < 0.65 or int(d) == r - 2
        case "tomb":
            return u + v in (7, 13, 18) or v == 0
        case "camp":
            return abs(x) == abs(z) or (abs(z) % 6 == 0 and abs(x) in range(6, 12))
        case "spire":
            return abs(d - 11 - 4 * cos(8 * atan2(z, x))) < 0.85 or int(d) == 6
        case "ribs":
            return x == 0 or (abs(x) < 11 and (abs(z) + abs(x) // 3) % 5 == 0)
        case "horns":
            return v == 2 or (u - v == 5 and v < 9)
        case "portal":
            return int(hypot(x, z * 1.6)) in (8, 14) or (x == 0 and abs(z) > 9)
        case _:
            raise ValueError(motif)


def court_blocks(c):
    """Four approaches with mirrored gatehouses and a clear inner disc."""
    blocks = {}
    r = c.radius
    rim = r + 4
    buried = c.level is not None
    bevel = 2 * rim - 6
    for x, z in product(range(-rim, rim + 1), repeat=2):
        edge, axis = sorted((abs(x), abs(z)), reverse=True)
        if edge + axis > bevel:
            continue
        d = hypot(x, z)
        seam = inlay(c.motif, x, z, d, r)
        # Leave the archways on straight sections. Curve the low parapet at
        # the corners, with broken stone on the far side rather than a sheer wall.
        if c.motif in ("lens", "duel", "spire", "torii", "ribs"):
            bank = d > r + 0.75
        elif c.motif in ("portal", "horns", "tomb", "coil"):
            bank = edge + 0.42 * axis > r * 1.1
        else:
            bank = edge > r
        blocks[x, -1, z] = c.stone
        blocks[x, 0, z] = c.accent if seam or edge > r else c.stone
        if edge > r and axis <= 2:
            blocks[x, 0, z] = c.stone
        if bank and axis > 2:
            # At the bevel, an interior column can border unplaced terrain
            # even when neither coordinate reaches the square rim.
            exterior = edge == rim or edge + axis == bevel
            limit = 15 if buried and exterior else 1 + ((x * 3 + z * 7) % 5 == 0)
        else:
            limit = 0
        for y in range(1, 17):
            # Close the space above each buried entrance. Leave six blocks
            # clear at both jambs, rising to eight at the center of the arch.
            if buried and edge == rim and axis <= 2 and y > 8 - axis:
                blocks[x, y, z] = c.accent if y == 9 - axis else c.stone
            else:
                blocks[x, y, z] = c.stone if y <= limit or (buried and y == 16) else "air"

    for direction in range(4):

        def put(u, y, v, material):
            x, z = ((u, v), (-v, u), (-u, -v), (v, -u))[direction]
            blocks[x, y, z] = material

        def beam(y, width, material):
            for u in range(-width, width + 1):
                put(u, y, r + 2, material)

        for sign in (-1, 1):
            u = 4 * sign
            for y in range(1, 7):
                put(u, y, r + 2, c.accent)
            put(u, 7, r + 2, c.lantern)
            if c.motif in ("vault", "tomb"):
                for tier in range(4):
                    for offset in range(4 - tier):
                        put(u + offset * sign, 8 + tier, r + 2, c.stone)
                put(u, 6, r + 1, "chiseled_sandstone" if c.motif == "tomb" else "carved_pumpkin")
            elif c.motif in ("magnet", "coil"):
                for y in (3, 5, 7):
                    put(u, y, r + 2, "cut_copper")
                    put(u, y, r + 1, c.lantern)
                    put(u + sign, y, r + 2, "cut_copper")
                if c.motif == "magnet":
                    for i in range(3):
                        put(u - sign * i, 8, r + 2, "iron_block")
            elif c.motif in ("horns", "ribs", "spire"):
                for j in range(6):
                    step = j // 2 if c.motif == "ribs" else -j // 2 if c.motif == "horns" else 0
                    put(u - sign * step, 8 + j, r + 2, c.accent)
                if c.motif == "spire":
                    put(u, 14, r + 2, "amethyst_block")
            elif c.motif == "camp":
                for j in range(4):
                    for v in range(r + 1, r + 4):
                        put(u + sign * j, 6 - j, v, "red_wool" if j % 2 else "brown_wool")
            elif c.motif in ("fort", "hall"):
                for j in range(6):
                    for y in range(2, 7 + (j % 2)):
                        put(u + sign * j, y, r + 2, c.stone if j else c.accent)
                for y in range(3, 6):
                    put(u + sign, y, r + 1, "blue_wool" if c.motif == "hall" else "red_wool")
            elif c.motif == "duel":
                for i in range(4):
                    put(u + sign * i, 5 - i, r + 2, "blue_ice")
        if c.motif == "horns":
            # Raised sill one block behind the arch. Tie it into both jambs
            # so a shallow flow cannot skirt around the end of the sill.
            for u in range(-3, 4):
                put(u, 1, rim - 1, "polished_blackstone_bricks" if abs(u) < 3 else "basalt")
            for sign in (-1, 1):
                # Ribbed buttress with a pale inlay toward the dry side.
                for y in range(1, 7):
                    put(sign * 3, y, rim - 1, "bone_block" if y in (2, 5) else "polished_basalt")
                put(sign * 3, 7, rim - 1, c.lantern)
                put(sign * 2, 8, rim - 1, c.accent)
        if c.motif == "torii":
            beam(6, 5, c.accent)
            beam(8, 7, c.accent)
            beam(9, 7, "blackstone")
            for u in (-7, 7):
                put(u, 10, r + 2, "blackstone")
        if c.motif in ("portal", "hall", "vault", "tomb", "lens"):
            beam(8, 4, c.stone)
            beam(9, 5, c.accent)
        if c.motif in ("portal", "lens"):
            for u in range(-3, 4):
                y = 3 - abs(u)
                for j in (-1, 1):
                    put(u, 11 + j * y, r + 2, c.accent if c.motif == "lens" else "chiseled_deepslate")
            put(0, 11, r + 2, "sea_lantern")
    return blocks
