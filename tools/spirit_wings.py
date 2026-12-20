"""Solid wing and aureole geometry for the eight trial rigs, in Blockbench units."""

from math import cos, sin, radians

# Shadow through glint. Each ramp uses its own edge and central shaft on a 16 x 4 strip.
RAMPS = {
    "fire": "651022 a41917 de340e ff7610 ffc441 fff1c8",
    "water": "052366 094db7 1178e3 19b7f2 63edff e6ffff",
    "air": "115568 138d92 2ecab9 8ffbe7 cbf7ff ffffff",
    "earth": "304322 507222 80a726 9bdb21 bdfa4b f3ffa9",
}
GOLD = "83411e d98122 f2ac37 ffd66a fff5bf ffffff"
IVORY = "41668a 5c9cbc 8cbcdc b0e3ec ecfaff ffffff"


def strips(image, x, y, element):
    materials = {}
    for i, (name, ramp, offset) in enumerate(
        [
            ("shade", RAMPS[element], 0),
            ("vane", RAMPS[element], 1),
            ("crest_light", RAMPS[element], 2),
            ("edge", RAMPS[element], 3),
            ("gilt", GOLD, 1),
            ("sun", GOLD, 2),
            ("cloud", IVORY, 2),
            ("ice", IVORY, 3),
        ]
    ):
        colors = [tuple(bytes.fromhex(c)) + (255,) for c in ramp.split()]
        u, v = x, y + i * 4
        materials[name] = [u, v, u + 16, v + 4]
        for k in range(16):
            for row in range(4):
                highlight = (1, 2, 1, 0)[row]
                if k in (2 + row, 9 + row) or k == 15:
                    highlight += 1
                if k == 0 or (row == 2 and k <= 5):
                    highlight -= 1
                image.putpixel((u + k, v + row), colors[min(5, max(0, offset + highlight))])
    return materials


def replace_plane(bone, label):
    return (
        bone == "glow_halo"
        or bone.startswith(("wing_", "fin_", "tail_fin"))
        or label.startswith(
            (
                "ear_fin",
                "temple_fin",
                "collar_gold_wing",
                "paul_gold_wing",
                "paul_fin",
                "arm_r_fin",
                "arm_l_fin",
                "arm_sleeve_plume",
                "head_plume",
                "mantle_leaves",
                "shoulder_frond",
            )
        )
    )


def prepare(bb, owner, nodes):
    obsolete = {
        e["uuid"]
        for e in bb["elements"]
        if e["uuid"] in owner
        and replace_plane(owner[e["uuid"]], e["name"])
        and any(a == b for a, b in zip(e["from"], e["to"]))
    }
    bb["elements"] = [e for e in bb["elements"] if e["uuid"] not in obsolete]
    for node in nodes.values():
        node["children"] = [c for c in node["children"] if not isinstance(c, str) or c not in obsolete]
    # Seat both existing elbow spurs into the new flight feathers.
    for e in bb["elements"]:
        if e["name"] in ("wing_l_elbow_spur", "wing_r_elbow_spur"):
            e["to"][2] = 11.2


def sculpt(bb, meta, add):
    halo(meta, bb, add)
    for side in (-1, 1):

        def piece(bone, label, x, y, z, w, h, d, angle, color, axis="z"):
            add(
                label + ("_pos" if side > 0 else "_neg"),
                [side * x, y, z],
                [w, h, d],
                color,
                angle if axis == "x" else angle * side,
                axis,
                bone,
            )

        def row(bone, name, shapes):
            for i, dims in enumerate(shapes):
                piece(bone, name + str(i), *dims)

        # Root, overlapping vane, tapered tip. Depth and sweep change independently.
        def feather(bone, name, x, y, z, length, height, depth, angle, color, tip, back=1.5):
            c, s = cos(radians(angle)), sin(radians(angle))
            piece(bone, name, x, y, z, length, height, depth, angle, color)
            # Hook the last joint instead of extending in a straight line.
            reach = length * 0.43
            turn = angle
            if name.startswith(("primary", "phoenix", "tide", "surf")):
                turn = min(45, angle + 22.5)
            elif name in ("underwing", "flight", "fluke", "flare", "flame"):
                turn = max(-45, angle - 22.5)
            c2, s2 = cos(radians(turn)), sin(radians(turn))
            tx = x + c * reach + c2 * length * 0.13
            ty = y + s * reach + s2 * length * 0.13
            piece(
                bone,
                name + "_tip",
                round(tx, 3),
                round(ty, 3),
                z + back,
                length * 0.38,
                max(1.1, height * 0.58),
                max(1.3, depth * 0.68),
                turn,
                tip,
            )
            if length >= 12 and name.startswith(("primary", "phoenix", "tide", "surf", "fluke")):
                # A thin, offset barb finishes each of the long flight feathers.
                piece(
                    bone,
                    name + "_barb",
                    round(tx + c2 * length * 0.235, 3),
                    round(ty + s2 * length * 0.235, 3),
                    z + back + 0.6,
                    length * 0.225,
                    1.15,
                    1.55,
                    turn,
                    "sun" if meta.element == "fire" else "ice",
                )

        n = meta.entity_id
        suffix = "r" if side > 0 else "l"
        mirror = "l" if side > 0 else "r"
        if n == "eternal_flame":
            upper, lower = f"wing_{mirror}_upper", f"wing_{mirror}_lower"
            row(
                upper,
                "kindling",
                [
                    (13, 45, 4, 15, 4, 6, 22.5, "gilt"),
                    (17, 43, 5, 16, 4, 6, 0, "sun"),
                    (14, 39.5, 5, 15, 5, 7, -22.5, "crest_light"),
                    (20, 41, 8, 15, 3, 4, 22.5, "edge"),
                ],
            )
            feather(upper, "flame", 19, 47, 7, 11, 3.5, 4, 22.5, "edge", "sun")
            feather(upper, "flare", 23, 41, 9, 13, 3.5, 4, 0, "sun", "edge")
            # Downward fan, with the bright vane in front of the crimson underwing.
            for i in range(5):
                feather(
                    lower,
                    f"phoenix{i}",
                    21.3 - i * 2,
                    36.5 - i * 3.8,
                    9.5 + i * 1.4,
                    17 - i,
                    5.4,
                    5.5,
                    -22.5 if i < 3 else -45,
                    ("crest_light", "vane", "shade", "shade", "vane")[i],
                    "edge" if i % 2 == 0 else "crest_light",
                    1.1,
                )
            row(
                lower,
                "fire_rib",
                [
                    (17, 37, 6, 12, 2, 3, -22.5, "sun"),
                    (23, 32, 7, 14, 2, 3, -45, "gilt"),
                    (13, 29, 10, 14, 4, 5, -45, "vane"),
                    (11, 25, 12, 13, 3, 5, -45, "shade"),
                    (15, 30, 13, 15, 6, 6, -22.5, "shade"),
                ],
            )
        if n in ("zephyra", "gale_sentinel"):
            spirit = n == "zephyra"
            root = f"wing_{mirror if spirit else suffix}_"
            high = 0 if spirit else 3
            row(
                root + "in",
                "down",
                [
                    (10, 43 + high, 5, 12, 5, 6, -22.5, "cloud"),
                    (13, 39 + high, 7, 11, 4, 6, -45, "vane"),
                    (9, 39 + high, 3, 9, 3, 3, -45, "edge"),
                ],
            )
            row(
                root + "mid",
                "coverts",
                [
                    (21, 48 + high, 9, 15, 5, 6, 22.5, "ice"),
                    (21, 43 + high, 11, 16, 5, 6, 0, "cloud"),
                    (20, 39 + high, 12, 13, 4, 5, -22.5, "vane"),
                    (22, 48 + high, 5.8, 14, 1.6, 2, 22.5, "gilt"),
                ],
            )
            feather(root + "mid", "flight", 24, 43 + high, 13, 14, 4, 5, -22.5, "crest_light", "vane", 1.2)
            feather(root + "mid", "underwing", 19, 37 + high, 11, 12, 3, 4, -45, "vane", "shade")
            # Stagger the tips in Z to give the leading edge a cupped profile.
            lengths = (18, 17, 15, 13, 10) if spirit else (21, 17, 14, 13, 12)
            angles = (45, 22.5, 22.5, 0, -22.5) if spirit else (45, 45, 22.5, 0, -45)
            for i in range(5):
                feather(
                    root + "tip",
                    f"primary{i}",
                    31 + i * 0.6,
                    58 + high - i * 3.6,
                    14 + i * 1.7,
                    lengths[i],
                    5.2,
                    5.5,
                    angles[i],
                    ("ice", "cloud", "edge", "crest_light", "vane")[i],
                    ("ice", "ice", "cloud", "edge", "crest_light")[i],
                    1.2,
                )
            if spirit:
                feather("arm_" + mirror, "sleeve", 12, 36, -3, 11, 3.2, 4, -45, "crest_light", "ice")
                piece("arm_" + mirror, "wrist", 10, 33, -1, 10, 2, 3, -45, "vane")
            else:
                # The sentinel wears a swept brass guard on its leading edge.
                row(
                    root + "tip",
                    "aegis",
                    [
                        (30, 57, 10.8, 14, 2.6, 4, 45, "gilt"),
                        (34, 61.5, 10.1, 9, 1.35, 2.7, 45, "sun"),
                        (30, 54, 10.2, 10, 2.8, 3, 22.5, "shade"),
                        (27, 54, 8.6, 3.3, 3.3, 3.6, 45, "gilt"),
                        (27, 54, 7.2, 2, 2, 2, 45, "edge"),
                    ],
                )
                piece("h_head", "brow", 4.5, 54, 1.6, 6, 2, 3, 45, "ice")
                if side == 1:
                    add("diadem", [0, 60, 3], [1.7, 7, 4], "ice", 22.5, "x", "h_head")
        if n in ("tideborn_warden", "nymara"):
            piece("h_head", "temple", 5, 54, -1.6, 6, 1.8, 2, 22.5, "edge")
            piece("body", "collar", 6, 44, -4.7, 10, 1.4, 2, 22.5, "sun")
        if n == "nymara":
            upper, lower = "fin_upper_" + mirror, "fin_lower_" + mirror
            for i in range(3):
                feather(
                    upper,
                    f"surf{i}",
                    14 + i * 2.7,
                    54.5 - i * 2.6,
                    7 + i * 1.7,
                    16 - i,
                    4.6,
                    5,
                    (22.5, 0, 0)[i],
                    ("vane", "crest_light", "shade")[i],
                    "edge",
                    1.25,
                )
                feather(
                    lower,
                    f"tide{i}",
                    18.7 - i * 3.5,
                    36 - i * 3.9,
                    8 + i * 2,
                    17 - i * 2,
                    5.4,
                    5.5,
                    -22.5,
                    ("crest_light", "vane", "shade")[i],
                    "edge",
                    1.25,
                )
            row(
                upper,
                "surf_ray",
                [(11, 51, 4, 15, 1.6, 3, 22.5, "edge"), (19, 55, 5, 10, 1.3, 2, 22.5, "cloud")],
            )
            row(
                lower,
                "tide_ray",
                [
                    (9, 35, 4, 12, 4, 6, 0, "vane"),
                    (16, 36, 5, 19, 1.6, 2, -22.5, "edge"),
                    (11, 30, 6, 11, 3, 4, -45, "crest_light"),
                ],
            )
            if side == 1:
                add("fluke_stem", [0, 8.6, 8], [2, 8, 3], "crest_light", 0, "z", "tail_fin")
                add("fluke_keel", [0, 5, 8], [3.5, 3.5, 4], "edge", 45, "z", "tail_fin")
            feather("tail_fin", "fluke", 5, 8.5, 9, 12, 4.2, 4, 45, "vane", "edge", 1)
            piece("tail_fin", "fluke_ridge", 6, 7, 7, 10, 1.6, 2, 45, "edge")
        if n == "tideborn_warden":
            shoulder = "pauldron_" + suffix
            feather(shoulder, "epaulet", 14, 51, 2, 10, 2, 4, 22.5, "gilt", "sun")
            feather(shoulder, "swell", 19, 49, 6, 15, 4, 6, 22.5, "crest_light", "edge")
            feather(shoulder, "breaker", 18, 45, 8, 13, 4, 6, 0, "vane", "crest_light")
            feather(shoulder, "curl", 16, 41, 10, 11, 3, 5, -22.5, "shade", "vane")
            feather("forearm_" + suffix, "bracer", 21, 32, -3, 11, 4, 5, 22.5, "vane", "edge")
            piece("forearm_" + suffix, "bracer_hook", 20, 28, -2, 9, 2, 4, 0, "crest_light")
        if n == "terrava":
            for i in range(3):
                feather(
                    "body",
                    f"bough{i}",
                    13 - i * 1.5,
                    43 - i * 3.5,
                    6 + i * 2,
                    12,
                    4,
                    5,
                    -45,
                    ("vane", "shade", "vane")[i],
                    "crest_light",
                )
        if n == "rootwarden":
            row(
                "shoulder_" + suffix,
                "frond",
                [
                    (18, 51, 2, 10, 3, 5, 22.5, "vane"),
                    (22, 49, 4, 9, 3, 4, -22.5, "shade"),
                    (22, 44, 3, 8, 2, 3, -45, "crest_light"),
                ],
            )


def halo(meta, bb, add):
    # Tangent segments overlap at the mitres. A shallow sweep keeps them joined
    # in depth. The keystones stand proud on both sides of the luminous band.
    name = meta.entity_id
    _, y, z = next(g["origin"] for g in bb["groups"] if g["name"] == "glow_halo")
    radius, start, end = {
        "eternal_flame": (12.6, -8, 7),
        "ignis_warden": (15.8, -5, 5),
        "nymara": (12.2, 3, 13),
        "tideborn_warden": (11.4, -8, 7),
        "zephyra": (11, -8, 7),
        "gale_sentinel": (13.5, -8, 7),
        "terrava": (13.6, -8, 7),
        "rootwarden": (16, -5, 5),
    }[name]
    if name == "nymara":
        y += 6
        z += 2
    for k in range(start, end + 1):
        t = radians(k * 22.5)
        # Reduce a tangent to the legal Java range by rotating the cross section.
        degrees = -k * 22.5
        a = (degrees + 45) % 90 - 45

        def link(label, r, w, h, d, offset, color, angle=a):
            x, dy = round(r * sin(t), 3), round(r * cos(t), 3)
            center = [x, round(y + dy, 3), round(z + dy * 0.27 + offset, 3)]
            if (degrees - angle) % 180 == 90:
                w, h = h, w
            add(label + str(k), center, [w, h, d], color, angle, "z", "glow_halo")

        band = "sun" if meta.element != "earth" or k % 2 == 0 else "gilt"
        link("ring_", radius, round(radius * 0.41 + 0.25, 2), 1.45, 3.4, 0, band)
        if k % 4 == 0 or (name == "nymara" and k in (3, 13)):
            link("seal_", radius, 2.4, 3.8, 5.2, 0, "crest_light", 45)
        elif k % 2 == 0 and name != "ignis_warden":
            link("rune_", radius, 1.7, 2.9, 4.5, 0, "vane", 45)
        if name == "eternal_flame" and abs(k) % 2 == 1:
            link("ray_", radius + 1.45, 1.25, 3.8, 2.5, 0.6, "edge")
        if name == "terrava" and abs(k) in (1, 3, 5, 7):
            link("bud_", radius + 0.9, 1.5, 3.6, 2.3, 1.1, "vane")
        if name == "rootwarden" and abs(k) in (0, 2, 4):
            link("leaf_", radius, 3, 4, 4, 1.2, "vane", 45)
        if name == "zephyra" and abs(k) in (1, 2, 3):
            link("wind_", radius + 2.1, 5.7, 1.05, 1.75, 0.9, "edge")
        if name in ("gale_sentinel", "tideborn_warden") and abs(k) in (1, 2, 5, 6):
            link("arc_", radius + 2, round((radius + 2) * 0.43, 2), 1.05, 1.7, 1.6, "edge")
