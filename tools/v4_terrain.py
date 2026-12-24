"""Generate fixed V4 landmarks, preserving original templates outside the trial."""

import gzip
import json
import math
from dataclasses import dataclass
from itertools import product

from build_step4b_structures_and_altars import NS, SUMMON_ALTARS, write_json
from v4_monuments import colosseum
from v4_guard_courts import COURTS, court_blocks
from v4_woodlands import landscape
from v4_caverns import warped_nest, caldera
from import_arena_schematic import (
    read_typed_nbt,
    _wpayload,
    TAG_COMPOUND,
    TAG_INT,
    TAG_STRING,
    TAG_LIST,
    TAG_DOUBLE,
    TAG_FLOAT,
)


@dataclass(frozen=True)
class Site:
    title: str
    biomes: tuple[str, ...]
    base: str
    trim: str
    light: str
    height: int
    spacing: int
    salt: int
    layer: str = "WORLD_SURFACE_WG"


SITES = {
    "witch_sister": Site(
        "Vòng trăng đầm lầy",
        ("swamp", "mangrove_swamp"),
        "mossy_stone_bricks",
        "mud_bricks",
        "amethyst_block",
        16,
        34,
        9127101,
    ),
    "warped_mosco": Site(
        "Tổ ký sinh Warped",
        ("warped_forest",),
        "warped_planks",
        "warped_stem",
        "shroomlight",
        24,
        36,
        9127102,
        "underground",
    ),
    "hullbreaker": Site(
        "Thánh điện vực sâu",
        ("deep_ocean", "deep_cold_ocean", "deep_lukewarm_ocean"),
        "prismarine_bricks",
        "dark_prismarine",
        "sea_lantern",
        24,
        40,
        9127103,
        "OCEAN_FLOOR_WG",
    ),
    "void_worm": Site(
        "Đảo phong ấn",
        ("end_highlands", "end_midlands"),
        "end_stone_bricks",
        "obsidian",
        "purpur_block",
        20,
        42,
        9127104,
    ),
    "luxtructosaurus": Site(
        "Lòng chảo cổ thần",
        ("nether_wastes", "basalt_deltas"),
        "polished_blackstone_bricks",
        "basalt",
        "shroomlight",
        32,
        46,
        9127105,
        "underground",
    ),
}
ROMAN = Site("Đấu trường La Mã", (), "sandstone", "obsidian", "emerald_block", 23, 44, 73918245)
PEDESTAL = {s["boss_id"]: s["pedestal_block"].split(":")[1] for s in SUMMON_ALTARS}


def nbt_list(kind, values):
    return TAG_LIST, (kind, values)


def save(path, root):
    binary = bytes([TAG_COMPOUND, 0, 0]) + _wpayload(TAG_COMPOUND, root)
    path.write_bytes(gzip.compress(binary, mtime=0))


def read(path):
    return read_typed_nbt(gzip.decompress(path.read_bytes()))[1][1]


def torch_bracket(entity):
    """Keep the decorative slab but avoid a hanging entity's absolute block_pos.

    Place the display in the torch cell, against the supporting wall. Vanilla
    rotates both the fractional position and the original yaw with the piece.
    """
    old = entity["nbt"][1]
    if old["Item"][1]["id"][1] != "minecraft:cobblestone_slab":
        raise ValueError("Unexpected functional item in Colosseum frame")
    x, y, z = entity["blockPos"][1][1]
    dx, dz = {2: (0, 1), 3: (0, -1), 4: (1, 0), 5: (-1, 0)}[old["Facing"][1]]
    entity["pos"] = nbt_list(TAG_DOUBLE, [x + 0.5 + dx * 0.36, y + 0.41, z + 0.5 + dz * 0.36])
    identity = nbt_list(TAG_FLOAT, [0, 0, 0, 1])
    entity["nbt"] = (
        TAG_COMPOUND,
        {
            "id": (TAG_STRING, "minecraft:item_display"),
            "Tags": nbt_list(TAG_STRING, ["tm.v4.torch_bracket", "smithed.entity"]),
            "Rotation": old["Rotation"],
            "item": old["Item"],
            "item_display": (TAG_STRING, "fixed"),
            "transformation": (
                TAG_COMPOUND,
                {
                    "translation": nbt_list(TAG_FLOAT, [0, 0, 0]),
                    "scale": nbt_list(TAG_FLOAT, [0.55, 0.55, 0.26]),
                    "left_rotation": identity,
                    "right_rotation": identity,
                },
            ),
        },
    )


def widen(data):
    """Insert five rows on each side of the central axis. Never duplicate the
    west/east jigsaw connector, stair ring, block entities or frame entities."""
    for side in ("west", "east"):
        path = data / f"structure/tremorzilla_arena_{side}.nbt"
        root = read(path)
        size = root["size"][1][1]
        if size[2] != 37:
            raise ValueError("V4 expects an unmodified 37-block Colosseum")
        size[2] += 10
        palette = [s["Name"][1] for s in root["palette"][1][1]]
        blocks = root["blocks"][1][1]
        for b in list(blocks):
            p = b["pos"][1][1]
            x, y, z = p
            # Split the sand floor away from the central 3x3 dais.
            p[2] += 0 if z < 14 else 5 if z <= 22 else 10
            if z in (14, 22):
                state = b["state"]
                if "nbt" in b or palette[state[1]] == "minecraft:jigsaw":
                    raise ValueError("Cannot stretch a block entity")
                for d in range(1, 6):
                    blocks.append(
                        {"pos": nbt_list(TAG_INT, [x, y, p[2] + (-d if z == 14 else d)]), "state": state}
                    )
        for e in root["entities"][1][1]:
            z = e["blockPos"][1][1][2]
            for field in ("pos", "blockPos"):
                e[field][1][1][2] += 0 if z < 14 else 5 if z <= 22 else 10
            if e["nbt"][1]["id"][1] == "minecraft:item_frame":
                torch_bracket(e)
        cells = {tuple(b["pos"][1][1]): b for b in blocks}
        states = root["palette"][1][1]
        plain = {v["Name"][1]: i for i,v in enumerate(states) if "Properties" not in v}
        for (x,y,z),tile in colosseum().items():
            pos = (x - (26 if side=="east" else 0),y,z)
            if not 0<=pos[0]<size[0]:
                continue
            name = "minecraft:"+tile
            if name not in plain:
                plain[name]=len(states)
                states.append({"Name":(TAG_STRING,name)})
            entry = cells.get(pos)
            if entry is None:
                entry = {"pos":nbt_list(TAG_INT,list(pos))}
                blocks.append(entry)
            entry.pop("nbt",None)
            entry["state"]=(TAG_INT,plain[name])
        save(path, root)
    quest = data / "advancement/quests/ch6_tremorzilla_arena.json"
    content = json.loads(quest.read_bytes())
    content["display"]["description"]["text"] = "Khám phá đấu trường La Mã V4 (51×47) của Tremorzilla."
    write_json(quest, content)
    return root["DataVersion"]


def sunken_approach(blocks):
    """Two terraced aisles around an unobstructed five-wide swimming lane."""
    for sign in (-1, 1):
        for z in range(18, 24):
            width = 8 - (z - 18) // 2
            for offset in range(3, width + 1):
                x = sign * offset
                top = (23 - z) // 2
                # Blend into the old column bases without filling over the vents.
                if z <= 19 and offset >= 6:
                    continue
                for y in range(-2, top + 1):
                    blocks[x, y, z] = "dark_prismarine" if y < top else "prismarine_bricks"
                for y in range(top + 1, 13):
                    blocks[x, y, z] = "water"
                if offset == 3 and z % 2 == 0:
                    blocks[x, top, z] = "sea_lantern"
        # Paired, staggered ruins framing the approach, with broken crowns.
        for z, height in ((20, 6 + sign), (22, 3 - sign)):
            for y in range(1, height + 1):
                blocks[5 * sign, y, z] = "dark_prismarine"
            blocks[5 * sign, height, z] = "sea_lantern"
            blocks[6 * sign, height, z] = "prismarine"
        # A dark backing helps distinguish a vent from the lit pillars.
        for dx, dz in ((-1, 0), (1, 0), (0, 1)):
            blocks[(7 + dx) * sign, 0, (16 + dz) * sign] = "dark_prismarine"


def end_descent(blocks):
    """Wrap a three-wide stair around the outside of the combat disc.

    The first landing joins the south path. The lower landing opens south at
    the projected surface of a flat island. Natural cliffs still need testing.
    """
    for x in range(3, 21):
        step = min(13, x - 3)
        for z in range(18, 24):
            if z == 23 and x < 17:
                continue
            inner = z == 18
            outer = z == 22 and x < 17
            rail = inner or outer or x == 20
            top = 1 if inner else -step + int(rail)
            # Leave the stone core intact and cut through any old apron.
            for y in range(max(-13, -step - 2), top + 1):
                blocks[x, y, z] = "end_stone"
            for y in range(top + 1, 4):
                blocks[x, y, z] = "air"
            tile = "end_stone_bricks"
            if rail:
                tile = "pearlescent_froglight" if x % 4 == 0 else "obsidian"
            elif z == 20 and step % 3 == 0:
                tile = "purpur_block"
            blocks[x, top, z] = tile
    # A broken arch at the head of the stair, clear of both original exits.
    for sign, height in ((-1, 6), (1, 9)):
        x = sign * 3
        for y in range(1, height + 1):
            blocks[x, y, 18] = "obsidian"
        for i in (1, 2):
            blocks[x - sign * i, height, 18] = "purpur_block"
        blocks[x - sign * 2, height - 1, 18] = "pearlescent_froglight"


def terrain(name, site):
    """Local (0,0,0) is the solid pedestal. Keep r<=17 free of scenery."""
    blocks = {}
    wet = name == "hullbreaker"
    nether = site.layer == "underground"
    end = name == "void_worm"
    # Circular apron. The tapered substructure and four paths blend the edge
    # into terrain without writing air over the corners of the template.
    for x, z in product(range(-23, 24), repeat=2):
        r = math.hypot(x, z)
        if name == "witch_sister" and r > 17:
            continue
        noise = (31 * x + 17 * z + x * z) % 13
        axis = min(abs(x), abs(z))
        if r > 22 + noise / 10 and axis > 2 and not (nether and axis == 3 and r < 23):
            continue
        depth = 2 if not end else max(2, 9 - int(r / 3))
        for y in range(-depth, 0):
            blocks[x, y, z] = "end_stone" if end else site.trim
        edge = r > 18 and axis > 2
        # Broken tiles, four radial inlays and concentric warning-neutral rings.
        tile = site.trim if noise == 0 or axis == 0 or int(r) in (4, 17) else site.base
        if int(r) in (4, 17) and axis <= 1:
            tile = site.light
        if edge and name == "luxtructosaurus" and int(r) == 19:
            tile = "magma_block"
        if edge and end and r > 21:
            tile = "obsidian"
        blocks[x, 0, z] = tile
        # Open sky above the island and swamp. Keep the existing ocean water
        # column above the temple instead of extending water above sea level.
        top = 12 if wet else site.height
        if nether:
            top -= max(0, int(r - 14))
        for y in range(1, top + 1):
            blocks[x, y, z] = "water" if wet else "air"
        if nether:
            blocks[x, top + 1, z] = site.light if noise == 0 else site.trim
            # Tie stepped roof rings together on their upper face. This keeps
            # the flying clearance and the topmost layer at the original height.
            if top < site.height:
                blocks[x, top + 2, z] = site.trim
            if r >= 20 and axis > 2:
                for y in range(1, top + 1):
                    blocks[x, y, z] = site.trim if noise < 9 else site.base
        if edge and 21 < r < 22 and not nether:
            blocks[x, 1, z] = site.trim
            if noise == 0:
                blocks[x, 2, z] = site.light
    blocks[0, 0, 0] = PEDESTAL[name]
    if name == "witch_sister":
        return landscape(blocks, "coven", 17, 23)
    if nether:
        if name == "warped_mosco":
            warped_nest(blocks)
        else:
            caldera(blocks)
        return blocks
    # Different silhouettes, counts and landmarks for navigation.
    count = 8 if wet else 4
    for i in range(count):
        angle = (i + 0.5) * math.tau / count
        x, z = round(19.5 * math.cos(angle)), round(19.5 * math.sin(angle))
        h = 7 + i % 3
        if wet and i in (3, 7):
            h = 3 if i == 3 else 5
        for y in range(1, h + 1):
            blocks[x, y, z] = site.trim
        if wet:
            for y in (1, h - 1):
                for dx, dz in ((1, 0), (-1, 0), (0, -1), (0, 1)):
                    blocks[x + dx, y, z + dz] = site.base
            blocks[x, h, z] = site.light
            blocks[x, h + 1, z] = "prismarine"
            if i in (1, 5):
                # One block inward from the pillar foot, outside the combat disc.
                blocks[x, 0, z // abs(z) * 16] = "soul_sand"
        elif end:
            for y in range(h + 1, h + 5):
                blocks[x, y, z] = "obsidian"
            for dx, dy in ((0, 0), (-1, 1), (1, 1), (-2, 2), (2, 2), (-1, 3), (1, 3), (0, 4)):
                blocks[x + dx, h + 6 + dy, z] = site.light
            blocks[x, h + 8, z] = "pearlescent_froglight"
    if wet:
        sunken_approach(blocks)
    elif end:
        end_descent(blocks)
    return blocks


def template(name, blocks, version):
    base = -min(y for x, y, z in blocks)
    height = max(y for x, y, z in blocks) + base + 1
    palette = {}
    entries = []
    for (x, y, z), state in blocks.items():
        assert abs(x) <= 23 and abs(z) <= 23
        entries.append(
            {
                "pos": nbt_list(TAG_INT, [x + 23, y + base, z + 23]),
                "state": (TAG_INT, palette.setdefault(state, len(palette))),
            }
        )
    tags = ["tm.marker", "tm.summon_altar", "tm.sa_" + name, "tm.sa_needs_visual", "smithed.entity"]
    if name in COURTS:
        tags = ["tm.marker", "tm.v4.guard", "tm.v4.guard." + name, "smithed.entity"]
    anchor = {
        "blockPos": nbt_list(TAG_INT, [23, base + 1, 23]),
        "pos": nbt_list(TAG_DOUBLE, [23.5, float(base + 1), 23.5]),
        "nbt": (TAG_COMPOUND, {"id": (TAG_STRING, "minecraft:marker"), "Tags": nbt_list(TAG_STRING, tags)}),
    }

    def block_state(block):
        state = {"Name": (TAG_STRING, "minecraft:" + block)}
        if block.endswith("_leaves"):
            state["Properties"] = (TAG_COMPOUND, {"persistent": (TAG_STRING, "true")})
        elif block == "deepslate_tile_slab":
            state["Properties"] = (TAG_COMPOUND, {"type": (TAG_STRING, "top")})
        elif block == "rail":
            state["Properties"] = (TAG_COMPOUND, {"shape": (TAG_STRING, "north_south")})
        return state

    return {
        "DataVersion": version,
        "size": nbt_list(TAG_INT, [47, height, 47]),
        "palette": nbt_list(TAG_COMPOUND, [block_state(k) for k in palette]),
        "blocks": nbt_list(TAG_COMPOUND, entries),
        "entities": nbt_list(TAG_COMPOUND, [anchor]),
    }, base


# When two landmarks target the same biome, give the fixed relic altar
# priority. Only the court references the sanctuary (no recursive exclusions).
# Jigsaw can rotate both structures around their starting corners. Even in
# that case, 50 + 46 blocks fit inside a six-chunk exclusion radius.
COURT_EXCLUSION = {
    "court_blighted_marrow": "sanctuary_witch_sister",
    "court_farseer": "sanctuary_void_worm",
    "court_redstone_golem": "tremorzilla_arena",
}


def register(data, version, key, name, site, blocks, level=None):
    ident = NS + ":" + key
    nbt, depth = template(name, blocks, version)
    save(data / f"structure/{key}.nbt", nbt)
    element = {
        "location": ident,
        "processors": "minecraft:empty",
        "projection": "rigid",
        "element_type": "minecraft:single_pool_element",
    }
    write_json(
        data / f"worldgen/template_pool/{key}.json",
        {"name": ident, "fallback": "minecraft:empty", "elements": [{"weight": 1, "element": element}]},
    )
    cfg = {
        "type": "minecraft:jigsaw",
        "biomes": ["minecraft:" + b for b in site.biomes],
        "spawn_overrides": {},
        "start_pool": ident,
        # Vanilla 26.3 returns before emitting even the starting piece at depth zero.
        "size": 1,
        "max_distance_from_center": 48,
        "step": "surface_structures",
        "terrain_adaptation": "beard_thin",
        "start_height": {"absolute": -depth - 1},
        "use_expansion_hack": False,
    }
    if site.layer == "underground":
        cfg["start_height"] = {"absolute": level - depth}
        cfg["terrain_adaptation"] = "none"
        cfg["step"] = "underground_structures"
    else:
        cfg["project_start_to_heightmap"] = site.layer
        if name in ("void_worm", "farseer"):
            cfg["terrain_adaptation"] = "none"
            # Preserve the old projected floor when the lower landing deepens the NBT.
            cfg["start_height"] = {"absolute": 13 - depth if name == "void_worm" else 4}
        elif name in ("witch_sister", "blighted_marrow"):
            cfg["start_height"] = {"absolute": -depth}
    write_json(data / f"worldgen/structure/{key}.json", cfg)
    placement = {
        "type": "minecraft:random_spread",
        "spacing": site.spacing,
        "separation": 15,
        "salt": site.salt,
    }
    if key in COURT_EXCLUSION:
        placement["exclusion_zone"] = {
            "other_set": f"{NS}:{COURT_EXCLUSION[key]}",
            "chunk_count": 6,
        }
    write_json(
        data / f"worldgen/structure_set/{key}.json",
        {"structures": [{"structure": ident, "weight": 1}], "placement": placement},
    )


def build_sites(data):
    version = widen(data)
    for idx, (name, court) in enumerate(COURTS.items()):
        site = Site(
            name,
            (court.biome,),
            court.stone,
            court.accent,
            court.lantern,
            16,
            52,
            9127200 + idx,
            "underground" if court.level is not None else "WORLD_SURFACE_WG",
        )
        register(data, version, "court_" + name, name, site, court_blocks(court), court.level)
    for name, site in {**SITES, "tremorzilla": ROMAN}.items():
        key = "tremorzilla_arena" if site is ROMAN else "sanctuary_" + name
        ident = NS + ":" + key
        if site is not ROMAN:
            register(data, version, key, name, site, terrain(name, site), level=55)
            legacy = data / f"tags/worldgen/structure/boss_loc/{name}.json"
            tag = json.loads(legacy.read_bytes())
            tag["values"].insert(0, ident)
            write_json(legacy, tag)
        # An explorer map should point to the actual fixed altar. Keep the
        # original boss_loc group for discoveries in already generated chunks.
        write_json(data / f"tags/worldgen/structure/v4_sanctuary/{name}.json", {"values": [ident]})
        path = data / f"loot_table/item/map_sanctuary/{name}.json"
        loot = json.loads(path.read_bytes())
        mods = loot["pools"][0]["entries"][0]["modifier"]
        mods[0]["destination"] = f"#{NS}:v4_sanctuary/{name}"
        mods[1]["components"]["minecraft:lore"][0]["text"] = "Dẫn đường tới: " + site.title
        write_json(path, loot)


def altar_model(assets, name):
    """A single rotating display per altar, using only vanilla block textures."""
    site = SITES.get(name, ROMAN)
    textures = {"rim": site.trim, "gem": site.light, "stone": PEDESTAL[name]}
    # Cubes with multiple side textures have no bare texture under block/<id>.
    textures["stone"] = {"tremorzilla": "polished_blackstone", "luxtructosaurus": "polished_blackstone"}.get(
        name, textures["stone"]
    )
    textures["rim"] = {"luxtructosaurus": "basalt_side"}.get(name, textures["rim"])
    parts = []

    def box(x, y, z, w, h, d, material):
        parts.append(
            {
                "from": [x - w / 2, y, z - d / 2],
                "to": [x + w / 2, y + h, z + d / 2],
                "faces": {
                    face: {"texture": "#" + material, "uv": [0, 0, 16, 16]}
                    for face in ("up", "down", "east", "west", "north", "south")
                },
            }
        )

    box(8, 0, 8, 14, 2, 14, "stone")
    box(8, 2, 8, 12, 1, 12, "rim")
    if name == "witch_sister":
        box(8, 3, 8, 4, 4, 4, "stone")
        box(8, 7, 8, 8, 2, 8, "rim")
        box(8, 9, 8, 10, 2, 10, "stone")
        box(8, 11, 8, 8, 0.5, 8, "gem")
        for x, z, h in [(5, 7, 2), (10, 10, 4), (9, 5, 6)]:
            box(x, 11 + h, z, 1.5, 1.5, 1.5, "gem")
    elif name == "warped_mosco":
        for y, w in [(4, 4), (6, 7), (8, 9), (11, 6), (13, 3)]:
            box(8, y, 8, w, 3 if y == 8 else 2, w, "gem")
        for x, z in ((2, 8), (14, 8), (8, 2), (8, 14)):
            box(x, 3, z, 2, 10, 2, "rim")
            box(x, 13, z, 3, 1, 3, "stone")
    elif name == "hullbreaker":
        box(8, 3, 8, 3, 6, 3, "rim")
        box(8, 9, 8, 13, 2, 3, "gem")
        for x in (3, 8, 13):
            box(x, 11, 8, 2, 6 if x == 8 else 4, 2, "rim")
            box(x, 17 if x == 8 else 15, 8, 1, 2, 1, "gem")
    elif name == "tremorzilla":
        box(8, 4, 8, 6, 10, 6, "gem")
        for x, z in product((3, 13), repeat=2):
            box(x, 3, z, 2, 11, 2, "stone")
        for y in (5, 11, 14):
            box(8, y, 8, 12, 1, 12, "rim")
    elif name == "void_worm":
        for i in range(8):
            x = round(6 * math.cos(i * math.pi / 4), 2)
            y = round(6 * math.sin(i * math.pi / 4), 2)
            box(8 + x, 9 + y, 8, 3, 3, 3, "rim" if i % 2 else "stone")
        box(8, 9, 8, 4, 4, 4, "gem")
    else:
        for x, z in product((3, 13), repeat=2):
            box(x, 3, z, 3, 7, 3, "rim")
            box(x, 10, z, 2, 4, 2, "stone")
            box(x, 14, z, 1, 2, 1, "gem")
        for y, w in ((6, 5), (9, 7), (12, 5), (15, 3)):
            box(8, y, 8, w, 3, w, "gem")
    model_textures = {key: "minecraft:block/" + tex for key, tex in textures.items()}
    model_textures["particle"] = model_textures["stone"]
    write_json(
        assets / f"models/sanctuary/{name}.json",
        {"textures": model_textures, "elements": parts},
    )
    write_json(
        assets / f"items/sanctuary/{name}.json",
        {"model": {"type": "minecraft:model", "model": f"{NS}:sanctuary/{name}"}},
    )
