"""Audit structures and dispatch logic from an actual V4 pair, without a server."""

import gzip
import json
import re
import sys
from itertools import product
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from import_arena_schematic import read_typed_nbt
from v4_terrain import COURTS, SITES, PEDESTAL

DATA = "data/trip_monogatari/"
ASSET = "assets/trip_monogatari/"


def unpack(dp, key):
    root = read_typed_nbt(gzip.decompress(dp.read(DATA + f"structure/{key}.nbt")))[1][1]
    size = root["size"][1][1]
    palette = [e["Name"][1].split(":")[1] for e in root["palette"][1][1]]
    for state in root["palette"][1][1]:
        if key == "court_magnetron" and state["Name"][1] == "minecraft:rail":
            assert state["Properties"][1]["shape"][1] == "north_south"
        if key == "court_forsaken" and state["Name"][1] == "minecraft:deepslate_tile_slab":
            assert state["Properties"][1]["type"][1] == "top"
        if state["Name"][1].endswith("_leaves") and key.startswith(("court_", "sanctuary_")):
            assert state["Properties"][1]["persistent"][1] == "true", key
    blocks = {}
    for b in root["blocks"][1][1]:
        p = tuple(b["pos"][1][1])
        assert p not in blocks and all(0 <= i < s for i, s in zip(p, size)), (key, p)
        blocks[p] = palette[b["state"][1]]
        if blocks[p] == "jigsaw":
            assert b["nbt"][1]["final_state"][1] == "minecraft:sandstone"
    markers = []
    for e in root["entities"][1][1]:
        obj = e["nbt"][1]
        if obj["id"][1] == "minecraft:marker":
            p = tuple(e["blockPos"][1][1])
            assert e["pos"][1][1] == [p[0] + 0.5, p[1], p[2] + 0.5]
            markers.append((p, obj["Tags"][1][1]))
    return size, blocks, markers


def check_clearance(dp, name, blocks, center):
    """Evaluate the emitted block checks at four yaw angles, including damaged floors."""
    # Only the members used by these templates are needed from vanilla tags.
    types = {
        "#minecraft:base_stone_overworld": {"stone"},
        "#minecraft:sand": {"sand"},
        "#minecraft:logs": {"warped_stem"},
        "#minecraft:planks": {"dark_oak_planks", "warped_planks"},
    }
    for key in ("floor", "air"):
        values = json.loads(dp.read(DATA + f"tags/block/v4_{key}.json"))["values"]
        types[f"#trip_monogatari:v4_{key}"] = {
            block for value in values for block in types.get(value, {value.removeprefix("minecraft:")})
        }

    def rules(key):
        content = dp.read(DATA + f"function/summon_altar/{key}.mcfunction").decode().splitlines()
        assert content[-1] == "return 1"
        checks = []
        for line in content[:-1]:
            assert line.startswith("execute unless block ") and line.endswith(" run return 0")
            clauses = []
            for piece in line.removesuffix(" run return 0").split(" unless block ")[1:]:
                x, y, z, tag = piece.split()
                clauses.append(
                    (
                        tuple(int(s[1:] or 0) for s in (x, y, z)),
                        types.get(tag, {tag.removeprefix("minecraft:")}),
                    )
                )
            checks.append(clauses)
        return checks

    water = name == "hullbreaker"
    guard = name in COURTS
    base = rules("room_guard" if guard else "spawn_water" if water else "spawn_land")
    cx, cy, cz = center
    for angle in range(4):

        def accepts(checks, damaged=None, dx=0, dz=0):
            def at(point):
                if damaged and point in damaged:
                    return damaged[point]
                x, y, z = point
                x, z = x + dx, z + dz
                for _ in range(angle):
                    x, z = -z, x
                return blocks.get((cx + x, cy + y, cz + z), "void")

            return all(
                any(at(point) in allowed for point, allowed in alternatives) for alternatives in checks
            )

        case = name, angle * 90
        assert accepts(base), case
        assert not accepts(base, {(1, 2, 1): "stone"}), case
        assert not accepts(base, {(1, -1, 1): "air", (1, -2, 1): "air"}), case
        assert not accepts(base, {(1, -1, 1): "lava", (1, -2, 1): "stone"}), case
        if water:
            assert not accepts(base, {(0, 9, 0): "air"}), case
        if name == "witch_sister":
            for x, z in product((-3, 3), (2, 3)):
                assert accepts(rules("sister_room"), dx=x, dz=z), (case, x, z)


def check_water_columns(blocks, center):
    """Each soul sand source needs a continuous 12-block shaft above it."""
    cx, cy, cz = center
    sources = [(x, y, z) for (x, y, z), block in blocks.items() if block == "soul_sand"]
    assert len(sources) == 2
    assert {(x - cx, z - cz) for x, _, z in sources} == {(7, 16), (-7, -16)}
    for x, y, z in sources:
        assert y == cy - 1 and (x - cx) ** 2 + (z - cz) ** 2 > 17**2
        for height in range(1, 13):
            assert blocks.get((x, y + height, z)) == "water", ("hullbreaker", x, y + height, z)


# Combat radius, rim distance and sill block for each enclosed encounter.
SILLS = {
    "magnetron": (17, 21, "waxed_cut_copper"),
    "forsaken": (18, 22, "polished_deepslate"),
    "blazing_devil": (18, 22, "polished_blackstone_bricks"),
    "warped_mosco": (17, 23, "warped_planks"),
    "luxtructosaurus": (17, 23, "polished_blackstone_bricks"),
}


def check_cavern(name, blocks, center):
    cx, cy, cz = center
    radius, _, _ = SILLS[name]

    def at(x, y, z):
        return blocks.get((cx + x, cy - 1 + y, cz + z))

    # The floor and the entire old volume under the roof must remain clear.
    for x, z in product(range(-radius, radius + 1), repeat=2):
        if x * x + z * z > radius**2:
            continue
        height = 15
        if name not in COURTS:
            height = SITES[name].height - max(0, int((x * x + z * z) ** 0.5 - 14))
        assert all(at(x, h, z) == "air" for h in range(1, height + 1)), (name, x, z)
        assert at(x, height + 1, z) not in (None, "air"), (name, "missing ceiling", x, z)

    if name == "magnetron":
        assert "iron_block" not in blocks.values()
        assert list(blocks.values()).count("rail") == 20
        for x in (-19, 19):
            for z in range(-13, -3):
                assert at(x, 1, z) == "rail"
                assert at(x, 0, z) in ("spruce_planks", "cobbled_deepslate")
                assert at(x, 2, z) == at(x, 3, z) == "air"
    elif name == "forsaken":
        for x, z in product((19, 20), range(4, 15)):
            assert at(x, 1, z) == "air"
            assert at(x, 2, z) == ("deepslate_tile_slab" if 6 <= z <= 12 else "air")
        for x, z in product(range(13, 20), (13, 14)):
            assert at(x, 1, z) == at(x, 2, z) == "air"
    elif name == "warped_mosco":
        assert at(0, 11, -18) == "warped_hyphae"
        assert "warped_wart_block" in blocks.values() and "nether_wart_block" not in blocks.values()
    elif name == "luxtructosaurus":
        assert "bone_block" in blocks.values() and "magma_block" in blocks.values()
        for (x, y, z), tile in blocks.items():
            if tile == "magma_block":
                assert min(abs(x - cx), abs(z - cz)) >= 5 and blocks[x, y + 1, z] == "air"

    # Reject a disconnected roof ring or decoration. All solids connect to the
    # floor through face neighbours, even when the vault drops by one block.
    solid = {p for p, tile in blocks.items() if tile != "air"}
    stack = [(cx, cy - 1, cz)]
    while stack:
        x, y, z = stack.pop()
        if (x, y, z) not in solid:
            continue
        solid.remove((x, y, z))
        stack.extend(
            ((x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z), (x, y, z + 1), (x, y, z - 1))
        )
    assert not solid, (name, "disconnected", len(solid), min(solid))


def check_shell(name, blocks, center):
    """Only intentional five-wide gates may touch unplaced terrain.

    A fluid above the roof or just outside any diagonal step must meet a
    solid block first. Test from the interior to include omitted NBT cells.
    """
    cx, cy, cz = center
    leaks = []
    for (x, y, z), block in blocks.items():
        if block != "air":
            continue
        if (x, y + 1, z) not in blocks:
            leaks.append((x - cx, y - cy + 1, z - cz, "roof"))
        lane = min(abs(x - cx), abs(z - cz))
        if lane <= 2 and max(abs(x - cx), abs(z - cz)) == SILLS[name][1] and y - cy + 1 <= 8 - lane:
            continue
        if any((x + dx, y, z + dz) not in blocks for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1))):
            leaks.append((x - cx, y - cy + 1, z - cz, "side"))
    assert not leaks, (name, len(leaks), leaks[:3])


def check_approach(name, blocks, center, cfg):
    cx, cy, cz = center

    def at(x, y, z):
        return blocks.get((cx + x, cy - 1 + y, cz + z))

    if name == "hullbreaker":
        for side in (-1, 1):
            for z in range(18, 24):
                y = (23 - z) // 2
                assert at(3 * side, y, z) == ("sea_lantern" if z % 2 == 0 else "prismarine_bricks")
                assert all(at(3 * side, h, z) == "water" for h in range(y + 1, 13))
            for z in (20, 22):
                assert sum(at(5 * side, h, z) == "sea_lantern" for h in range(1, 12)) == 1
    elif name == "void_worm":
        # Previous projection was +4 with nine blocks of foundation.
        assert cfg["start_height"]["absolute"] + cy - 1 == 13 and cy == 14
        for x in range(3, 20):
            floor = max(-13, 3 - x)
            for z in range(19, 24 if x >= 17 else 22):
                assert at(x, floor, z) in ("end_stone_bricks", "purpur_block"), (name, x, floor, z)
                assert all(at(x, floor + h, z) == "air" for h in (1, 2, 3)), (name, x, z)
            if x < 17:
                assert at(x, floor + 1, 22) in ("obsidian", "pearlescent_froglight")
                assert at(x, 1, 18) in ("obsidian", "pearlescent_froglight")
    elif name in SILLS:
        radius, rim, _ = SILLS[name]
        # Conservative reachability at one block of liquid, without flow distance limits.
        # Breaking the center of each sill in turn must expose a route into the arena.
        for u, v in ((1, 0), (0, 1), (-1, 0), (0, -1)):

            def crosses(breach):
                todo = [(u * rim, v * rim)]
                seen = set()
                while todo:
                    x, z = todo.pop()
                    if (x, z) in seen or ((x, z) != breach and at(x, 1, z) != "air"):
                        continue
                    if x * x + z * z <= radius**2:
                        return True
                    seen.add((x, z))
                    todo.extend(((x - 1, z), (x + 1, z), (x, z - 1), (x, z + 1)))
                return False

            assert not crosses(None) and crosses((u * (rim - 1), v * (rim - 1))), (name, u, v)


WOODLANDS = {
    "witch_sister": {"amethyst_block", "mangrove_leaves", "carved_pumpkin", "water"},
    "blighted_marrow": {"bone_block", "dark_oak_planks", "verdant_froglight", "water"},
    "mimic": {"jungle_leaves", "jungle_wood", "moss_block", "ochre_froglight"},
    "royal_guard": {"blue_wool", "yellow_wool", "dark_oak_wood", "cracked_stone_bricks"},
    "grimgar_bugbear": {"red_wool", "brown_wool", "spruce_wood", "packed_mud"},
    "morbex_feared": {"pale_oak_leaves", "pale_oak_wood", "amethyst_block", "chiseled_deepslate"},
}


HIGHLANDS = {
    "redstone_golem": {"chiseled_tuff", "polished_tuff", "waxed_cut_copper", "dark_oak_wood"},
    "fair_challenger": {"snow_block", "blue_ice", "packed_ice", "sea_lantern"},
    "mega_knight": {"spruce_leaves", "spruce_log", "red_wool", "stone_bricks", "coarse_dirt"},
    "the_immortal": {"sand", "smooth_sandstone", "chiseled_sandstone", "blue_terracotta"},
}

LANDSCAPES = WOODLANDS | HIGHLANDS


def check_highland(name, blocks, center, radius):
    cx, cy, cz = center

    def at(x, y, z):
        return blocks.get((cx + x, cy - 1 + y, cz + z))

    # Check the full open sky of the combat disc, including the tower roof
    # and leaf tips, then the path outside the ring for the two flanking routes.
    for x, z in product(range(-radius - 2, radius + 3), repeat=2):
        d2 = x * x + z * z
        if d2 <= radius**2:
            assert all(at(x, y, z) == "air" for y in range(1, 17)), (name, x, z)
        elif d2 <= (radius + 2) ** 2 and name in ("redstone_golem", "fair_challenger"):
            path = ("polished_tuff", "andesite") if name == "redstone_golem" else ("snow_block", "andesite")
            assert at(x, 0, z) in path, (name, "path", x, z)
            assert all(at(x, y, z) == "air" for y in (1, 2, 3)), (name, "headroom", x, z)

    if name == "the_immortal":
        for (x, y, z), tile in blocks.items():
            if tile == "sand":
                assert blocks.get((x, y - 1, z)) == "sandstone", (name, "unstable sand", x, y, z)
        for side in (-1, 1):
            for x, z in product((3, 4, 5), range(17, 21)):
                h = z - 16
                assert at(side * x, h, z) in ("red_sandstone", "cut_sandstone")
                assert at(side * x, h + 1, z) == at(side * x, h + 2, z) == "air"
        assert "soul_lantern" not in blocks.values()
    elif name == "redstone_golem":
        assert all(at(-6, h, -19) == "dark_oak_wood" for h in range(6, 12))
        assert not {"redstone_block", "redstone_ore", "tnt"}.intersection(blocks.values())
    elif name == "fair_challenger":
        assert not {"powder_snow", "ice"}.intersection(blocks.values())
        assert at(-8, 12, -18) == "snow_block"
    elif name == "mega_knight":
        assert at(-16, 16, -15) == "red_wool"
        assert sum(tile == "spruce_log" and y == cy for (x, y, z), tile in blocks.items()) == 4


def check_landscape(name, blocks, center, radius, rim):
    """Check the shipped blocks, including all sides of shallow pools and overhangs."""
    cx, cy, cz = center
    assert LANDSCAPES[name] <= set(blocks.values()), name
    if name in HIGHLANDS:
        check_highland(name, blocks, center, radius)
    floor = cy - 1
    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
    solid = {p for p, block in blocks.items() if p[1] >= floor and block not in ("air", "water")}
    clearance = 6 if name in HIGHLANDS else 4
    for u, v in directions:
        for i, lane in product(range(radius, rim + 1), range(-2, 3)):
            x, z = cx + u * i - v * lane, cz + v * i + u * lane
            assert (x, floor, z) in solid, (name, x, z)
            assert all(blocks.get((x, cy + h, z)) == "air" for h in range(clearance)), (name, x, z)

    for (x, y, z), block in blocks.items():
        if block != "water":
            continue
        assert y == floor and (x - cx) ** 2 + (z - cz) ** 2 > radius**2
        assert blocks.get((x, y - 1, z)) not in (None, "air", "water")
        assert all(blocks.get((x + u, y, z + v)) not in (None, "air") for u, v in directions)

    # Every dry block, including tree crowns and arch tops, must have a
    # face-connected chain of solid blocks to the main floor. Ignore the subsoil.
    stack = [(cx, floor, cz)]
    while stack:
        x, y, z = stack.pop()
        if (x, y, z) in solid:
            solid.remove((x, y, z))
            stack.extend((x + u, y, z + v) for u, v in directions)
            stack.extend(((x, y + 1, z), (x, y - 1, z)))
    assert not solid, (name, "isolated blocks", len(solid), min(solid))


def check_world(dp):
    def load(key):
        return json.loads(dp.read(DATA + key + ".json"))

    salts = set()
    landscape_floors = set()
    landscape_paths = set()
    for n in (*SITES, *COURTS):
        key = ("court_" if n in COURTS else "sanctuary_") + n
        ident = "trip_monogatari:" + key
        placement = load("worldgen/structure_set/" + key)
        assert placement["structures"][0]["structure"] == ident
        salt = placement["placement"]["salt"]
        assert salt not in salts
        salts.add(salt)
        cfg = load("worldgen/structure/" + key)
        assert cfg["start_pool"] == ident and cfg["biomes"]
        assert cfg["size"] == 1, (key, "Vanilla 26.3 omits the starting piece at size 0")
        if n == "hullbreaker":
            assert cfg["project_start_to_heightmap"] == "OCEAN_FLOOR_WG"
        if "project_start_to_heightmap" not in cfg:
            assert cfg["step"] == "underground_structures"
        assert load("worldgen/template_pool/" + key)["elements"][0]["element"]["location"] == ident
        size, blocks, markers = unpack(dp, key)
        assert max(size) <= 48
        (((x, y, z), tags),) = markers
        check_clearance(dp, n, blocks, (x, y, z))
        check_approach(n, blocks, (x, y, z), cfg)
        if n == "hullbreaker":
            check_water_columns(blocks, (x, y, z))
        if cfg["step"] == "underground_structures":
            check_shell(n, blocks, (x, y, z))
            if n != "blazing_devil":
                check_cavern(n, blocks, (x, y, z))
        assert x == z == 23 and "tm.marker" in tags
        if n in COURTS:
            assert "tm.v4.guard." + n in tags
        else:
            assert "tm.sa_" + n in tags and "tm.sa_needs_visual" in tags
            assert blocks[x, y - 1, z] == PEDESTAL[n]
        # All four entrances have a floor and two blocks of headroom.
        radius = COURTS[n].radius if n in COURTS else 17
        medium = "water" if n == "hullbreaker" else "air"
        rim = radius + 4 if n in COURTS else 23
        if n == "farseer":
            assert blocks[x,y+13,z-19]=="sea_lantern"
            assert all(blocks[x+i,y+j,z-20]=="air" for i in range(-2,3) for j in range(4))
            assert all(blocks[x+22*s,y,z+i]=="end_stone_bricks" for s in (-1,1) for i in range(3,17))
        if n == "master_samurai":
            assert blocks[x, y+11, z+20] == "polished_blackstone_bricks"
            assert all(blocks[x+i,y+j,z+20]=="air" for i in range(-2,3) for j in range(8))
        if n in LANDSCAPES:
            check_landscape(n, blocks, (x, y, z), radius, rim)
            surface = frozenset((u, v) for u, h, v in blocks if h == y - 1)
            paths = frozenset(
                (u, v)
                for u, v in surface
                if blocks[u, y - 1, v] != "water" and blocks[u, y, v] == blocks[u, y + 1, v] == "air"
            )
            assert surface not in landscape_floors and paths not in landscape_paths, (n, "duplicate layout")
            landscape_floors.add(surface)
            landscape_paths.add(paths)
        for a, b in product(range(-rim, rim + 1), repeat=2):
            if a * a + b * b > radius**2 and min(abs(a), abs(b)) > 2:
                continue
            assert blocks[x + a, y - 1, z + b] not in ("air", "water", "lava"), (n, a, b)
            clear = 10 if medium == "water" else 6
            height = clear if a * a + b * b <= radius**2 else 2
            if n in SILLS and max(abs(a), abs(b)) == rim:
                height = 8 - min(abs(a), abs(b))
            # The threshold occupies exactly one block and retains six clear blocks above.
            rise = int(n in SILLS and max(abs(a), abs(b)) == rim - 1)
            if rise:
                assert blocks[x + a, y, z + b] == SILLS[n][2]
                height = 6
            for dy in range(rise, rise + height):
                assert blocks[x + a, y + dy, z + b] == medium, (n, a, b, dy)
    assert len(landscape_floors) == len(LANDSCAPES)
    full = {}
    for half, width, offset in (("west", 26, 0), ("east", 25, 26)):
        size, blocks, markers = unpack(dp, "tremorzilla_arena_" + half)
        assert size == [width, 24, 47]
        assert [p for p, v in blocks.items() if v == "jigsaw"] == [
            (25 - offset if half == "west" else 0, 0, 23)
        ]
        if half == "west":
            assert len(markers) == 1 and markers[0][0] == (25, 2, 23) and "tm.sa_tremorzilla" in markers[0][1]
        else:
            assert not markers
        full.update({(x + offset, y, z): v for (x, y, z), v in blocks.items()})
    # The two connectors become sandstone when the Jigsaw pieces join.
    full[25, 0, 23] = full[26, 0, 23] = "sandstone"
    assert all(full[x,y,z]=="air" for x in range(10) for y in range(2,12) for z in range(20,27))
    assert all(full[x,y,z]=="air" for x in range(39,51) for y in range(2,7) for z in range(29,32))
    for x in range(41,51):
        assert max(y for y in range(1,24) if full[x,y,23]!="air")==1+min(7,x-41)
    check_clearance(dp, "tremorzilla", full, (25, 2, 23))
    assert full[25, 1, 23] == "crying_obsidian"
    for x, z in product(range(-15, 16), repeat=2):
        if x * x + z * z <= 15**2:
            for y in (2, 3):
                assert full[25 + x, y, 23 + z] == "air", (x, z, y, full[25 + x, y, 23 + z])


def check_logic(dp, rp):
    def fn(key):
        return dp.read(DATA + "function/" + key + ".mcfunction").decode()

    paths = set(dp.namelist())
    for path in paths:
        if not path.startswith((DATA + "function/summon_altar/", DATA + "function/structure_boss/")):
            continue
        for target in re.findall(r"function trip_monogatari:([\w/]+)", dp.read(path).decode()):
            assert DATA + "function/" + target + ".mcfunction" in paths, (path, target)
    assert "structure_boss/approach" in fn("loop/marker/main")
    for n in COURTS:
        search = fn("structure_boss/spawn_" + n)
        assert "^" not in search and "claimed" not in search and "probe_" + n in search
        assert "room_guard" in fn("structure_boss/probe_" + n)
        claim = fn("structure_boss/claim_" + n)
        assert claim.index("exec_" + n) < claim.index("tm.bid." + n) < claim.index("tm.guard_claimed_" + n)
        assert "fixed_" + n in fn("structure_boss/ready")
        assert "if entity @s[tag=tm.v4.guard] at @s run summon" in claim
    for n in PEDESTAL:
        key = "tremorzilla_arena" if n == "tremorzilla" else "sanctuary_" + n
        assert json.loads(dp.read(DATA + f"tags/worldgen/structure/v4_sanctuary/{n}.json"))["values"] == [
            "trip_monogatari:" + key
        ]
        assert (
            "#trip_monogatari:v4_sanctuary/" + n
            in dp.read(DATA + f"loot_table/item/map_sanctuary/{n}.json").decode()
        )
        assert "^" not in fn("summon_altar/place_" + n)
        place = fn("summon_altar/place_exec_" + n)
        assert (
            place.index("room_")
            < place.index("run setblock")
            < place.index("unless score #placed")
            < place.index("summon minecraft:marker")
        )
        kind = "water" if n == "hullbreaker" else "land"
        assert "spawn_" + kind in fn("summon_altar/valid_" + n)
        start = fn("summon_altar/trigger_" + n)
        end = fn("summon_altar/cast_" + n)
        assert "add tm.sa_offering" in start and "tag=tm.sa_offering" in end
        assert "v4_fixed/" + n in fn("summon_altar/place_" + n)
        assert "debit" not in start and "consume_one" not in start
        assert start.index("valid_" + n) < start.index("add tm.sa_cast")
        assert (
            end.index("matches ..59")
            < end.index("valid_" + n)
            < end.index("dp_boss/spawn/")
            < end.index("tm.bid.")
            < end.index("/debit")
        )
        assert end.count("/debit") == 1
        assert "debit" not in fn("summon_altar/blocked")
        model = json.loads(rp.read(ASSET + f"items/sanctuary/{n}.json"))["model"]["model"]
        assert model in fn("summon_altar/init_baked_" + n)
        asset = json.loads(rp.read(ASSET + "models/" + model.split(":")[1] + ".json"))
        assert len(asset["elements"]) >= 8
        for e in asset["elements"]:
            assert all(lo < hi for lo, hi in zip(e["from"], e["to"]))
            assert all(f["texture"][1:] in asset["textures"] for f in e["faces"].values())
    for kind, height in (("guard", 4), ("land", 6), ("water", 10)):
        volume = fn("summon_altar/" + ("room_guard" if kind == "guard" else "spawn_" + kind))
        medium = "minecraft:water" if kind == "water" else "#trip_monogatari:v4_air"
        r = 1 if kind == "guard" else 2
        checks = set()
        for line in volume.splitlines():
            if line.startswith("execute unless block ") and line.split()[6] == medium and line.split()[4] != "~-1":
                xyz = " ".join(line.split()[3:6])
                extra = ["minecraft:seagrass", "minecraft:tall_seagrass"] if kind == "water" else (
                    ["minecraft:snow[layers=1]"] if line.split()[4] == "~" else [])
                assert line == "execute" + "".join(
                    f" unless block {xyz} {b}" for b in [medium, *extra]) + " run return 0"
                checks.add(tuple(int(t[1:] or 0) for t in line.split()[3:6]))
        assert checks == set(product(range(-r, r + 1), range(height), range(-r, r + 1)))


if __name__ == "__main__":
    local = "--local" in sys.argv
    out = ROOT / ("out/boss_v4_local" if local else "out/boss_v4")
    with ZipFile(out / "zzzz_trip_monogatari_26_3.zip") as dp, ZipFile(
        out / ("boss_v4_local.zip" if local else "boss_v4_unified.zip")
    ) as rp:
        check_world(dp)
        check_logic(dp, rp)
    print(
        "OK: 20 sites, 21 NBT pieces, four rotations, floor hazards, entrances, vent lights, sills, End descent, six woodland layouts, four highland layouts, four cavern layouts, anchors, 6 altar models, placement and ritual command order"
    )
