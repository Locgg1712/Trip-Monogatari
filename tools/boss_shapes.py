"""Silhouette pass for four trial bosses. Preserve rig UUIDs and animation ownership."""

from math import floor, ceil
from PIL import Image

PAINT = {
    "bone": "57485d 968895 c4b9b9 f4eddb",
    "void": "160f27 30204c 563771 9563b8",
    "soul": "4c106e 9227cf d48cff f5e4ff",
    "brass": "682f1d c37625 f1b545 fff2a0",
    "iron": "0f1220 282436 45384d 876354",
    "coal": "862619 d94318 ff8c27 ffe79d",
    "silver": "314868 799ab9 c1dbea fffef3",
    "sea": "071f43 104583 1685c3 82efff",
}


class Sculpt:
    def __init__(self, b, uid):
        self.model = b
        self.uid = uid
        self.nodes = {}
        self.groups = {g["uuid"]: g for g in b["groups"]}
        self.cubes = {e["uuid"]: e for e in b["elements"]}

        def walk(node):
            self.nodes[self.groups[node["uuid"]]["name"]] = node
            for c in node["children"]:
                if isinstance(c, dict):
                    walk(c)

        walk(b["outliner"][0])
        self.colors = {}

    def move(self, bone, offset, recursive=True):
        def shift(obj, key):
            if key in obj:
                obj[key] = [round(x + d, 4) for x, d in zip(obj[key], offset)]

        node = self.nodes[bone]
        shift(self.groups[node["uuid"]], "origin")
        for child in node["children"]:
            if isinstance(child, dict):
                if recursive:
                    self.move(self.groups[child["uuid"]]["name"], offset)
            else:
                for k in ("from", "to", "origin", "position"):
                    shift(self.cubes[child], k)

    def drop(self, *prefixes):
        for node in self.nodes.values():
            for c in node["children"].copy():
                if isinstance(c, str) and self.cubes[c]["name"].startswith(prefixes):
                    node["children"].remove(c)
                    self.model["elements"].remove(self.cubes.pop(c))

    def box(self, bone, name, pos, size, color, angle=0, axis="z"):
        key = self.uid(self.model["name"] + "/" + name)
        rot = [0, 0, 0]
        rot["xyz".index(axis)] = angle
        cube = dict(
            name=name,
            uuid=key,
            type="cube",
            origin=pos,
            rotation=rot,
            inflate=0,
            box_uv=False,
            autouv=0,
            rescale=False,
            locked=False,
            color=0,
            faces={},
        )
        for k, sign in (("from", -1), ("to", 1)):
            cube[k] = [round(a + sign * b / 2, 4) for a, b in zip(pos, size)]
        self.model["elements"].append(cube)
        self.cubes[key] = cube
        self.nodes[bone]["children"].append(key)
        self.colors.setdefault(color, []).append(cube)

    def surface(self, image, emissive):
        # Find non-overlapping strips in the original atlas. UVs must match in both layers.
        used = Image.new("L", image.size)
        for e in self.model["elements"]:
            if any(e in cubes for cubes in self.colors.values()):
                continue
            for f in e.get("faces", {}).values():
                if f.get("texture") is None:
                    continue
                a, b, c, d = f["uv"]
                used.paste(255, (floor(min(a, c)), floor(min(b, d)), ceil(max(a, c)), ceil(max(b, d))))
        for name, cubes in self.colors.items():
            x, y = next(
                (x, y)
                for y in range(248, -1, -1)
                for x in range(240, -1, -2)
                if not used.crop((x, y, x + 16, y + 8)).getbbox()
            )
            used.paste(255, (x, y, x + 16, y + 8))
            shades = [tuple(bytes.fromhex(s)) + (255,) for s in PAINT[name].split()]
            for i in range(16):
                for j in range(8):
                    edge = min(i, j, 15 - i, 7 - j)
                    tone = 0 if edge == 0 else 2 if edge == 1 else 1
                    if j == 1 or (i + j in (6, 7, 13) and edge >= 2):
                        tone += 1
                    if name in ("coal", "soul") and edge >= 2:
                        tone = 3 if j == 3 else 2
                    image.putpixel(
                        (x + i, y + j),
                        shades[tone] if not emissive or name in ("coal", "soul") else (0, 0, 0, 0),
                    )
            for cube in cubes:
                cube["faces"] = {
                    k: dict(texture=0, uv=[x, y, x + 16, y + 8])
                    for k in ("up", "down", "north", "south", "east", "west")
                }


def marrow(r):
    # Separate the hindquarters from the forelimbs and bridge the gap with a ribbed lumbar arch.
    r.move("pelvic_hind", [0, 0, 19])
    r.move("tail_2", [0, 0, 10])
    r.move("tail_blade", [0, 0, 13])
    b = r.box
    b("torso_colossus", "vertebral_column", [0, 52, 24], [15, 14, 26], "bone", -22.5, "x")
    for i in range(3):
        b(
            "torso_colossus",
            f"lumbar_ridge{i}",
            [0, 61 - i * 2, 16 + i * 7],
            [20 - i * 2, 9, 7],
            "bone",
            -22.5,
            "x",
        )
    b("tail_1", "tail_joint_a", [0, 42, 55], [9, 9, 14], "bone", 22.5, "x")
    b("tail_2", "tail_joint_b", [0, 37, 74], [7, 7, 16], "bone", 0)
    b("tail_blade", "blade_spur", [0, 22, 90], [5, 12, 5], "bone", 22.5, "x")
    b("tail_blade", "scorpion_hook", [0, 14, 84], [3, 4, 13], "soul", 22.5, "x")
    for e in r.model["elements"]:
        if e["name"] == "vfx_tail_tip":
            e["position"] = [0, 15, 78]
    for side, d in [("L", 1), ("R", -1)]:
        for i in range(3):
            b(
                "torso_colossus",
                f"side_rib{i}" + side,
                [d * (10 - i), 52 - i * 2, 14 + i * 8],
                [5, 17 - i, 6],
                "bone",
                d * 22.5,
            )
        b("forearm_front_" + side, "claw_hook" + side, [32 * d, 3, -45], [4, 4, 9], "soul", -22.5, "x")
        b("tail_2", "barb" + side, [5 * d, 40, 69], [3, 11, 4], "bone", -45 * d)
        b("h_head_skull", "mandible" + side, [9 * d, 68, -49], [3, 12, 4], "bone", 22.5, "x")
        b("h_head_skull", "venom" + side, [9 * d, 63, -52], [2, 5, 3], "soul", 45, "x")


def forsaken(r):
    b = r.box
    r.drop("crown_", "horn_crest", "wing_spar", "wing_carpal", "wing_thumb", "wing_finger")
    r.move("h_head", [0, -5, -12])
    r.move("void_core", [0, 2, -3])
    b("torso", "throat", [0, 70, -5], [7, 8, 15], "bone", -22.5, "x")
    b("h_head", "hood", [0, 80, -10], [16, 8, 15], "void", 22.5, "x")
    b("h_head", "mask", [0, 74, -19], [9, 8, 5], "void")
    b("h_head", "brow_gem", [0, 79, -21], [3, 3, 2], "soul", 45)
    b("jaw", "chin", [0, 67, -18], [8, 4, 7], "bone", 22.5, "x")
    b("torso", "mantle", [0, 62, 10], [17, 19, 8], "void", 22.5, "x")
    for side, d in [("left", 1), ("right", -1)]:
        s = side[0]
        # The wing roots and wrists are shared by solid leading edges and tattered membranes.
        inside = "wing_" + side + "_in"
        outside = "wing_" + side + "_out"
        r.groups[r.nodes[outside]["uuid"]]["origin"] = [d * 32, 85, 16]
        for e in r.model["elements"]:
            if not e["name"].startswith("wing_mem_") or not e["name"].endswith("_" + s):
                continue
            x, y, z, w, h, angle = {
                "in": (21, 63, 11, 25, 30, 22.5),
                "mid": (42, 66, 22, 28, 34, 22.5),
                "tip": (59, 56, 36, 25, 29, 45),
            }[e["name"].split("_")[2]]
            e.update(origin=[d * x, y, z], rotation=[0, -d * angle, 0])
            e["from"] = [d * x - w / 2, y - h / 2, z]
            e["to"] = [d * x + w / 2, y + h / 2, z]
        for i, (x, y, z, w, h, depth, a) in enumerate(
            [
                (16, 71, 10, 17, 5, 7, 45),
                (26, 81, 14, 18, 5, 7, 45),
                (32, 86, 16, 7, 6, 7, 0),
                (31, 92, 17, 3, 13, 4, 22.5),
            ]
        ):
            b(inside, f"arch{i}" + s, [d * x, y, z], [w, h, depth], "bone", d * a)
        for i, (x, y, z, w, h, depth, a) in enumerate(
            [
                (42, 82, 21, 25, 4, 5, -45),
                (54, 76, 30, 17, 4, 9, -45),
                (64, 65, 39, 19, 3, 10, -45),
                (46, 65, 23, 3, 32, 4, 22.5),
                (57, 58, 34, 3, 30, 4, 22.5),
                (68, 54, 44, 2, 13, 4, 22.5),
            ]
        ):
            b(outside, f"strut{i}" + s, [d * x, y, z], [w, h, depth], "bone", d * a, "y" if i == 0 else "z")
        r.move("arm_" + side, [d * 1.5, -2, -4 if d > 0 else 3])
        # One long claw reaches forward, the other trails at the hip.
        reach = 15 if d > 0 else 7
        r.move("forearm_" + side, [d * 3, 3, -reach])
        for e in r.model["elements"]:
            if e["name"] == "forearm_" + s:
                e.update(origin=[d * 23, 46, -12 if d > 0 else -1], rotation=[45 if d > 0 else 22.5, 0, 0])
                e["from"] = [d * 23 - 3, 34, e["origin"][2] - 3]
                e["to"] = [d * 23 + 3, 58, e["origin"][2] + 3]
            if e["name"] == "vfx_wing_tip_" + s:
                e["position"] = [d * 69, 50, 44]
        # Pivot at the elbow rather than the offset hand during the inherited walk cycle.
        r.groups[r.nodes["forearm_" + side]["uuid"]]["origin"] = [23 * d, 53, -4 if d > 0 else 3]
        r.move("leg_" + side, [d * 2, 0, -6 * d])
        r.move("shin_" + side, [d * 3, 0, 0])
        b("leg_" + side, "thigh_shroud" + s, [d * 12, 28, -d * 6], [5, 17, 8], "void", d * 22.5)
        b("arm_" + side, "scapular_spur" + s, [d * 24, 71, -4 if d > 0 else 3], [5, 16, 5], "bone", -45 * d)
        b("arm_" + side, "sleeve" + s, [d * 21, 60, -4 if d > 0 else 3], [8, 11, 8], "void", -22.5 * d)
        b("arm_" + side, "elbow" + s, [d * 22, 53, -4 if d > 0 else 3], [7, 7, 7], "bone", 45)
        b(
            "forearm_" + side,
            "talon" + s,
            [d * 26, 27, -reach + (-5 if d > 0 else 2)],
            [2.5, 10, 2.5],
            "bone",
            22.5,
            "x",
        )
        b("shin_" + side, "spur" + s, [d * 14, 8, -d * 6 + 2], [4, 10, 4], "void", -22.5, "x")
        b("leg_" + side, "hip" + s, [d * 10, 35, -d * 3], [8, 9, 12], "void", 22.5 * d, "x")
        b("shin_" + side, "knee" + s, [d * 13, 19, -d * 6 - 3], [6, 8, 7], "bone", -22.5, "x")
        b("torso", "shroud" + s, [d * 6, 44, 16], [8, 30, 5], "void", -22.5, "x")
        b("torso", "lappet" + s, [d * 8, 27, 23], [5, 14, 4], "void", -22.5, "x")
        b("h_head", "temple" + s, [d * 7, 75, -13], [4, 14, 11], "void", 22.5, "x")
        b("h_head", "antler" + s, [d * 8, 85, -4], [4, 18, 5], "bone", 45, "x")
        b("h_head", "horn_base" + s, [d * 10, 86, -5], [3.5, 14, 4], "void", -d * 45)
        b("h_head", "prong" + s, [d * 14, 93, -4], [2, 10, 3], "soul", 22.5, "x")
        b("h_head", "eye" + s, [d * 3, 76, -21.5], [4, 1.6, 1.5], "soul", d * 22.5)
        b("h_head", "fang" + s, [d * 4, 70, -21], [2, 7, 3], "bone", 22.5, "x")
        b(
            "forearm_" + side,
            "hook" + s,
            [d * 24, 27, -reach + (-6 if d > 0 else 1)],
            [3, 9, 3],
            "void",
            45,
            "x",
        )


def mega(r):
    b = r.box
    r.drop("sword_", "shield_", "pauldron_spike_", "crown_")
    for side, d in [("r", 1), ("l", -1)]:
        arm = "arm_" + side.upper()
        b(arm, "bastion" + side, [d * 27, 69, 0], [24, 15, 26], "iron", -d * 22.5)
        b(arm, "band" + side, [d * 28, 72, 0], [25, 4, 27], "brass", -d * 22.5)
        b(arm, "tusk" + side, [d * 35, 80, 0], [6, 17, 8], "iron", -d * 22.5)
        b(arm, "stud" + side, [d * 26, 68, -13], [7, 7, 3], "coal", 45)
        b("torso", "cuirass" + side, [d * 9, 64, -10], [19, 9, 6], "iron", 22.5 * d)
        b("h_head", "grille" + side, [d * 3.4, 80, -9], [3, 9, 4], "brass")
    b("h_head", "visor", [0, 88, -8], [19, 4, 6], "iron")
    b("h_head", "ridge", [0, 92, 0], [6, 6, 17], "brass")
    b("h_head", "visor_slit", [0, 85, -9], [12, 2, 2], "coal")
    fist = "li_royal_shield"
    b(fist, "crusher", [-27, 36, 0], [19, 21, 21], "iron")
    b(fist, "cuff", [-27, 46, 0], [21, 6, 23], "brass")
    for j in range(3):
        b(fist, f"knuckle{j}", [-33 + j * 6, 30, -11], [5, 11, 6], "iron")
        b(fist, f"vent{j}", [-33 + j * 6, 33, -14], [3, 6, 2], "coal")
    hand = "ri_greatsword"
    b(hand, "shaft", [24, 29, -13], [4, 4, 54], "brass")
    b(hand, "pommel", [24, 29, 12], [8, 8, 6], "iron")
    b(hand, "hammer", [24, 29, -38], [17, 29, 18], "iron")
    for d in (-1, 1):
        b(hand, "collar" + str(d), [24, 29 + d * 12, -38], [19, 5, 20], "brass")
        b(hand, "impact" + str(d), [24, 29 + d * 16, -38], [22, 5, 22], "iron")
    for d in (-1, 1):
        b(hand, "flank" + str(d), [24 + 8.5 * d, 29, -38], [2, 12, 12], "brass", 45, "x")
        b(hand, "ember" + str(d), [24 + 9.5 * d, 29, -38], [2, 7, 7], "coal", 45, "x")
    b(hand, "furnace", [24, 29, -47], [10, 10, 3], "coal", 45)
    b(hand, "anvil", [24, 29, -49], [5, 5, 2], "iron", 45)
    for e in r.model["elements"]:
        if e["name"] == "vfx_sword_tip":
            e["position"] = [24, 11, -38]
        if e["name"] == "vfx_shield_front":
            e["position"] = [-27, 33, -15]


def guard(r):
    b = r.box
    r.drop("sword_", "pauldron_spike_", "horn_", "forearm_gauntlet_r")
    hand = "ri_executioner_sword"
    b(hand, "pike", [21, 37, -5], [2.6, 72, 2.6], "silver")
    b(hand, "haft", [21, 24, -5], [3.5, 15, 3.5], "sea")
    b(hand, "shoe", [21, 3, -5], [4, 6, 4], "brass")
    b(hand, "spear_collar", [21, 68, -5], [6, 6, 5], "brass", 45)
    b(hand, "lance", [21, 78, -5], [5, 16, 3], "silver")
    b(hand, "lance_point", [21, 88, -5], [2, 9, 2], "silver")
    b(hand, "pennon", [29, 65, -5], [13, 7, 2], "sea", -22.5)
    b(hand, "streamer", [37, 60, -5], [9, 4, 1.5], "sea", -45)
    r.move("li_royal_shield", [1, 0, -7])
    b("forearm_L", "shield_strap", [-23, 31, -5], [7, 6, 12], "silver")
    b("h_helmet", "crest", [0, 80, 2], [3, 11, 9], "sea", 22.5, "x")
    b("h_helmet", "plume", [0, 84, 9], [3, 6, 15], "sea", -22.5, "x")
    b("h_helmet", "plume_end", [0, 79, 17], [2, 4, 10], "silver", 45, "x")
    for s, d in [("r", 1), ("l", -1)]:
        b("h_helmet", "ear" + s, [d * 8, 72, 1], [3, 12, 4], "silver", -d * 22.5)
        b("body_torso", "sash" + s, [d * 7, 52, -8], [15, 3, 3], "silver", d * 22.5)
        b("arm_" + s.upper(), "guard" + s, [d * 20, 57, -1], [15, 4, 16], "silver", d * 22.5)
    for e in r.model["elements"]:
        if e["name"] == "vfx_sword_tip":
            e["position"] = [21, 92, -5]
        if e["name"] == "armored_fist_r":
            for k in ("from", "to", "origin"):
                e[k] = [e[k][0] + 3, e[k][1] + 2, e[k][2] - 12]
    r.move(hand, [2, 2, -7])
    r.groups[r.nodes[hand]["uuid"]]["origin"] = [23, 26, -12]
    b("forearm_R", "vambrace", [21.5, 32, -6], [8, 17, 8], "silver", 45, "x")
    b("forearm_R", "bracer_rim", [22, 28, -9], [9, 4, 9], "brass", 45, "x")


SHAPES = {"royal_guard": guard, "mega_knight": mega, "blighted_marrow": marrow, "forsaken": forsaken}
