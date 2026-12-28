"""Large-body choreography with phase offsets down articulated chains."""

from math import sin, cos, radians, pi

WORM_LINKS = [f"segment_{i:02}" for i in range(1, 13)] + ["tail_segment_01", "tail_segment_02", "tail_tip"]
WORM_PARTS = set(WORM_LINKS) | {"head", "mandible_left", "mandible_right"}


def attach_crystals(model):
    # Crystals share the skull transform. Keep the display budget for all
    # twelve spine joints rather than splitting off individual decorations.
    ids = {b["name"]: b["uuid"] for b in model["groups"]}
    base = model["outliner"][0]["children"][0]["children"]
    head = next(n for n in base if n["uuid"] == ids["head"])
    if any(isinstance(n, dict) and n["uuid"] == ids["void_effects"] for n in head["children"]):
        return
    fx = next(n for n in base if n["uuid"] == ids["void_effects"])
    base.remove(fx)
    head["children"].append(fx)


# Rest pivots in Blockbench pixels, shared with the contact sampler.
SPINE = (-108, -87, -66, -45, -24, -4, 16, 36, 56, 75, 94, 113, 132, 148, 162)


def coil(t):
    # The middle link stays over the carrier. Bend around the marked space
    # in front, tightening over three pulses without stretching a single link.
    u = max(0, min(1, t / 16, (42 - t) / 14))
    strength = sin(pi / 2 * u) ** 2
    bend = 15 + 9 * max(0, min(1, (t - 16) / 12))
    yaw = [(90 + (i - 5.5) * bend) * strength for i in range(len(SPINE))]
    x, z = 0, 0
    path = [(x, z)]
    for i, (a, b) in enumerate(zip(SPINE, SPINE[1:])):
        x -= (b - a) * sin(radians(yaw[i])) / 16
        z -= (b - a) * cos(radians(yaw[i])) / 16
        path.append((x, z))
    dx, dz = path[6]
    return [(x - dx, z - dz, y) for (x, z), y in zip(path, yaw)]


def worm(c, model):
    # The source segments are siblings. Integrate each yaw along the spine,
    # preserving rest lengths, then translate the midpoint back onto the core.
    origins = {b["name"]: b["origin"] for b in model["groups"]}
    joints = [origins[n][2] for n in WORM_LINKS]
    poses = {k: [] for k in ["head", *WORM_LINKS]}
    for t in range(2, c.length, 2):
        if c.name == "VoidWormCoilCrush":
            assert tuple(joints) == SPINE and c.length == 42
            for i, (x, z, yaw) in enumerate(coil(t)):
                offset = (-16 * x, 0, -16 * z - joints[i])
                poses[WORM_LINKS[i]].append((t, offset, yaw))
                if i == 0:
                    poses["head"].append((t, offset, yaw))
            continue
        elif c.name == "VoidWormBeam":
            strength = sin(pi * t / c.length) ** 2
            yaw = [strength * (3 + i * 0.54) * sin(i * 0.72 - t * 0.34) for i in range(len(joints))]
            yaw[0] = 0
        else:
            strength = sin(pi * t / c.length)
            yaw = [
                strength * (21 + 24 * sin(pi * t / c.length)) * sin(i * 0.42 - t * 0.15)
                for i in range(len(joints))
            ]
        x, z = 0, joints[0]
        path = [(x, z)]
        for i, (start, end) in enumerate(zip(joints, joints[1:])):
            x += (end - start) * sin(radians(yaw[i]))
            z += (end - start) * cos(radians(yaw[i]))
            path.append((x, z))
        dx, dz = path[6]
        for i, (x, z) in enumerate(path):
            offset = (x - dx, 0, z - dz + joints[6] - joints[i])
            poses[WORM_LINKS[i]].append((t, offset, yaw[i]))
            if i == 0:
                poses["head"].append((t, offset, yaw[i]))
    for bone, frames in poses.items():
        c.shift(bone, *[v for t, p, y in frames for v in (t, p)])
        c.add(bone, *[v for t, p, y in frames for v in (t, y)], axis="y")
    if c.name == "VoidWormBeam":
        c.pair("mandible_left", "mandible_right", 10, 21, 14, 36, 16, 7, 22, 15, axis="y")
    elif c.name == "VoidWormCoilCrush":
        c.pair("mandible_left", "mandible_right", 12, -17, 20, 25, 28, -8, axis="y")
    else:
        c.pair("mandible_left", "mandible_right", 20, 13, 28, 36, 46, 21, 50, -11, axis="y")


def world(c, model):
    a, p, s = c.add, c.pair, c.shift
    match c.name:
        case "MoscoPounceSlam":
            a("thorax", 12, 14, 16, -17, 22, 12, 24, 26, 30, 7)
            a("abdomen", 12, -11, 18, 24, 26, -17, 32, 6)
            a("proboscis", 14, 19, 22, -26, 28, -9)
            p("front_left", "front_right", 10, 26, 16, -28, 20, 21, 24, -12, 30, 6)
            p("front_left_outer", "front_right_outer", 12, 15, 18, -23, 22, 13, 26, -18)
            p("front_left_ankle", "front_right_ankle", 12, 14, 20, -12, 24, 18)
            for ankle in ("front_left_ankle", "front_right_ankle"):
                s(ankle, 16, 0, 20, 2, 24, 0)
        case "MoscoHemolymphSpray":
            a("proboscis", 12, 17, 16, -21, 18, -9, 20, -24, 24, -15, 30, -7)
            a("warped_mosco_base", 14, 0, 18, -9, 20, 10, 22, -17, 24, 16, 30, 0, axis="y")
            a("abdomen", 12, 14, 18, -11, 22, 9, 26, -7)
            a("blood_reservoir", 14, 26, 24, -39, axis="y")
            a("wings", 12, 14, 20, -9, 28, 7)
        case "MoscoBloodFrenzy":
            a("wings", 20, 29, 26, 36, 28, -27, 34, -13)
            a("thorax", 24, 14, 28, -18, 38, 5)
            a("blood_reservoir", 18, -42, 28, 83, 38, 12, axis="z")
            p("front_left", "front_right", 20, -33, 26, -34, 28, 36, 32, -18, 36, 22, 40, -9)
            p("front_left_outer", "front_right_outer", 22, -24, 28, -31, 30, 25, 34, -16, 38, 17, 42, -7)
        case "HullbreakerAbyssalLunge" | "HullbreakerMaelstrom" | "HullbreakerDepthCrush":
            lunge = c.name == "HullbreakerAbyssalLunge"
            crush = c.name == "HullbreakerDepthCrush"
            bite = (
                (10, 13, 16, 37, 24, 42, 26, 1, 30, 8)
                if lunge
                else (16, 12, 26, 41, 28, 5, 38, 21) if crush else (12, 21, 20, 8, 28, 31, 32, 2)
            )
            for b in ("lower_jaw", "teeth_lower"):
                a(b, *bite)
            if lunge:
                a("hullbreaker_base", 8, (0, -11, 3), 14, (0, 8, -3), 16, (-4, 0, 0), 26, (7, 0, 0))
            elif crush:
                s("hullbreaker_base", 16, 6, 24, 11, 28, -6, 34, 3, 44, -1)
                a("hullbreaker_base", 24, 11, 28, -9, 34, 6, 42, -3)
            else:
                a("hullbreaker_base", 8, (0, -19, 6), 16, (0, 42, -8), 24, (0, 91, -13), 32, (0, 144, -4))
            for i, b in enumerate(("tail_base", "caudal_upper", "caudal_lower")):
                if crush:
                    a(b, 18, -11, 26, 17, 30, -16, 40, 8, delay=i * 2)
                else:
                    a(b, 6, 14, 12, -18, 18, 18, 24, -17, 30, 8, axis="y", delay=i * 2)
            a("dorsal_rear_crest", 14, -15, 24, 13, 32, -7)
        case "TremorAtomicBreath":
            # Split beam steering between neck and skull. The three headings
            # meet the authored beam samples at ticks 16, 20 and 24.
            a("neck", 10, (-10, -6, 0), 16, (3, -10, 0), 20, 4, 24, (3, 10, 0))
            a("head", 12, -8, 16, (2, -4, 0), 20, 1, 24, (2, 4, 0))
            a("lower_jaw", 10, 8, 16, 39, 24, 35, 30, 8)
            p("arm_left", "arm_right", 12, 14, 18, -17, 26, -8)
            for i in range(8):
                a(f"tail_segment_{i+1:02}", 6, -3, 14, 4, 20, -2, axis="y", delay=2 * i)
        case "TremorTailQuake":
            a("torso", 10, -19, 16, 24, 24, 9, axis="y")
            a("neck", 12, 14, 20, -18, axis="y")
            a("tail", 10, 38, 16, -56, 22, -63, 32, 11, axis="y")
            for i in range(8):
                a(f"tail_segment_{i+1:02}", 8, 7, 16, -11, 22, -6, 28, 4, axis="y", delay=i * 2)
        case "TremorNuclearMeltdown":
            a("torso", 18, 11, 26, 16, 28, -12, 38, 4)
            a("neck", 18, 12, 26, 7, 30, -17, 38, -8)
            a("head", 24, 9, 28, -16, 34, -7)
            a("lower_jaw", 22, 11, 28, 44, 36, 33)
            for i in range(8):
                a(f"tail_segment_{i+1:02}", 6, -3, 12, 2, 22, -2, delay=2 * (7 - i))
        case "VoidWormBeam" | "VoidWormCoilCrush" | "VoidWormRiftCollapse":
            worm(c, model)
        case "LuxVolcanicEruption":
            s("front_right_leg", 16, 2.2, 20, 0, 22, 0.8, 24, 0)
            s("front_left_leg", 10, 0, 12, 1.3, 14, 1.6, 16, 0.7, 20, 0.7, 26, 0)
            a("body", 12, -6, 16, 7, 24, 2, 32, 5)
            a("front_left_leg", 10, 27, 16, -3, 26, 6)
            a("front_left_lower", 12, -34, 16, 7, 26, -3)
            a("front_right_leg", 16, 7, 20, 21, 24, -4)
            a("front_right_lower", 18, -22, 24, 6)
            for i, b in enumerate(("neck_base", "neck_lower", "neck_middle", "neck_upper")):
                a(b, 10, 5, 16, -7, 24, 6, 32, -4, delay=i * 2)
            a("lower_jaw", 16, 12, 24, 32, 36, 13)
        case "LuxMeteorStomp":
            s("front_right_leg", 16, 0, 20, 0.8, 24, 0)
            s("body", 12, 3, 16, -3, 26, 0, 28, -2)
            a("front_right_leg", 8, 21, 14, 43, 16, -6, 22, 7)
            a("front_right_lower", 10, -31, 14, -46, 16, 9, 24, -4)
            a("neck_base", 12, -11, 16, 9, 22, -6, 28, 13)
            a("neck_middle", 14, -8, 18, 7, 26, -4, 30, 9)
            a("head", 16, -11, 24, -18, 28, 15, 34, 6)
            a("tail_middle", 14, 16, 22, -15, 30, 7, axis="y")
        case "LuxExtinctionCataclysm":
            a("body", 20, -8, 28, 8, 40, -3, 54, -8, 58, 10)
            a("lower_jaw", 18, 12, 28, 39, 42, 23, 52, 37, 58, 10)
            for i, b in enumerate(("neck_base", "neck_lower", "neck_middle", "neck_upper")):
                a(b, 16, -6, 26, 7, 38, -4, 48, -6, 56, 7, delay=i * 2)
            for i, b in enumerate(("tail_base", "tail_upper", "tail_middle", "tail_lower", "tail_tip")):
                a(b, 14, 8, 26, -11, 40, 9, 54, -8, axis="y", delay=i * 2)
        case _:
            raise KeyError(c.name)
