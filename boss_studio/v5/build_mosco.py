"""Attack-specific geometry and keyframes for the Warped Mosco."""

from math import cos, sin, radians
from pathlib import Path
import sys
from cast_shape import Shape, TINY

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from v5_mosco import LANDING, PRESSURE


def radial(p, b, i, r, w, h, d, y, tone):
    angle = i * 22.5
    j = round(angle / 90)
    size = (w, h, d) if j % 2 == 0 else (d, h, w)
    p.box(b, (r * sin(radians(angle)), y, r * cos(radians(angle))), size, tone, angle - j * 90)


def slam():
    p = Shape("warped_mosco", "moscopounceslam")
    palette = "141330 302145 493359 756488 144565 0cabab 5dfff2 effff8 8f1733 ff5042 ffb12f fff18b".split()
    for bone in ("haven", "perimeter", "mantle", "crest"):
        p.path(bone, (0, (0, 0, LANDING)))
    # Inward teeth point into the quiet center. The two boundaries move
    # independently, opening the inner radius wider on the second shock.
    for i in range(16):
        radial(p, "haven", i, 8, 2.96, 0.7, 0.47, 0.55, 6 if i % 2 else 5)
        radial(p, "perimeter", i, 8, 2.73, 0.74, 0.29, 0.52, 9 if i % 2 else 10)
        if i % 2 == 0:
            radial(p, "haven", i, 6.9, 0.81, 0.9, 1.35, 0.52, 7)
            radial(p, "mantle", i, 6, 1.55, 2.5, 0.76, 1.3, 2)
            radial(p, "mantle", i, 6, 1.24, 0.5, 0.66, 2.8, 3)
            radial(p, "crest", i + 1, 8, 2.54, 2.37, 0.34, 1.2, 10)
            radial(p, "crest", i + 1, 8, 1.72, 0.44, 0.42, 2.55, 11)
    for i in (1, 5, 9, 13):
        radial(p, "ballast", i, 8, 0.94, 1.2, 0.91, 1, 1)
        radial(p, "dust", i + 2, 8, 0.75, 0.83, 0.48, 0.54, 3)
    for j, b in enumerate(("haven", "perimeter"), 1):
        d, e = (2 * w[j] for w in PRESSURE)
        p.size(
            b,
            (0, (d, 0.05, d)),
            (6, (d, 1, d)),
            (18, (d, 1.8, d)),
            (24, (d, 3.25, d)),
            (26, (d, 1, d)),
            (30, (e, 2.7, e)),
            (34, (e, 0.02, e)),
        )
    p.size(
        "mantle",
        (0, TINY),
        (22, TINY),
        (24, (8, 4, 8)),
        (26, (9, 5, 9)),
        (32, (11, 0.5, 11)),
        (36, (11, 0.01, 11)),
    )
    p.size(
        "crest",
        (0, TINY),
        (24, TINY),
        (26, (5, 1.2, 5)),
        (30, (11, 6, 11)),
        (32, (11, 4, 11)),
        (36, (11, 0.02, 11)),
    )
    for bone, offset in (("ballast", 0), ("dust", 4)):
        p.size(
            bone,
            (0, TINY),
            (22 + offset, TINY),
            (24 + offset, 5),
            (28 + offset, 6.3),
            (36 + offset, (9, 2, 9)),
            (38 + offset, (9.25, 0.02, 9.25)),
        )
        p.path(
            bone,
            (0, (0, 0, LANDING)),
            (24 + offset, (0, 0, LANDING)),
            (28 + offset, (0, 1.3 - 0.11 * offset, LANDING)),
            (36 + offset, (0, 0, LANDING)),
        )
        p.turn(bone, (0, (0, 0, 0)), (24 + offset, (0, 0, 0)), (38 + offset, (0, 20 - 8 * offset, 0)))
    p.save(42, palette=palette)


def spray():
    from math import atan2, degrees, hypot
    import numpy as np
    from v5_cast_rigs import cast_rig, ALL_V5_MOVES
    from v5_mosco import SPRAY, SPRAY_RADIUS, needle_tip

    p = Shape("warped_mosco", "moscohemolymphspray")
    palette = "300d29 64102f 981435 ca1438 f22145 ff575b ff9881 fff9dd 3089ac 50fff2 ffb23e ffdb82".split()
    rig = cast_rig("warped_mosco")
    move = ALL_V5_MOVES["warped_mosco"][1]
    # Four cuts in the fan light in order. No lingering pools after the spray.
    for j, (t, x, z) in enumerate(SPRAY):
        bone = f"fan{j}"
        p.path(bone, (0, (x, 0, z)))
        d = SPRAY_RADIUS * 2
        p.size(
            bone,
            (0, TINY),
            (t - 12, TINY),
            (t - 10, (d, 0.62, d)),
            (t - 2, (d, 1.35, d)),
            (t, (d, 4, d)),
            (t + 4, (d, 0.03, d)),
        )
        for i in range(8):
            radial(p, bone, i * 2, 8, 1.9, 0.64, 0.34, 0.5, 5 if i % 2 else 10)
        p.box(bone, (0, 0.52, 0), (1.52, 0.87, 1.52), 4, 45)
        p.box(bone, (0, 2, 0), (0.6, 2.72, 0.6), 6, 45)
        for s in (-1, 1):
            p.slant(bone, (1.32 * s, 2.27, 0.4 * s), (0.55, 2.3, 0.64), 5, (0, 0, -s * 45))
            p.box(bone, (s * 2.5, 3.6 - 0.2 * s, j * 0.4 - 1), (0.56, 0.95, 0.64), 6, 45)
    # A single pressure front sweeps along the floor without rewinding to the needle.
    p.box("jet", (0, 0, 0), (1.62, 1.62, 16), 4)
    p.box("jet", (0.25, 0.52, -0.22), (0.82, 0.86, 15.5), 6)
    p.box("jet", (-0.35, -0.36, -4.32), (1.5, 1.55, 6), 3)
    p.box("jet", (0.8, 0.29, -3.9), (0.67, 0.55, 7), 5)
    p.box("jet", (-0.24, 0.2, -7.53), (2.25, 2.15, 0.93), 5)
    for i in range(5):
        a = radians(72 * i)
        p.box("jet", (2 * cos(a), 1.72 * sin(a), -5.5 + i), (0.52, 0.61, 1.5 + i * 0.39), 3 + i % 3)
        p.box("bolus", (2.14 * sin(a), 2.14 * cos(a), i - 2), (1.9, 1.94, 2.0 + i * 0.5), 4 + i % 3)
    p.box("bolus", (0, 0, 0), (4.2, 4.1, 5.45), 4)
    p.box("bolus", (0, 2.15, -1.12), (2.2, 0.44, 2.22), 7)
    p.box("bolus", (0, -1.8, 1.27), (2.56, 1.38, 1.75), 3)
    paths, turns, scales, beads, volume = [], [], [], [], []
    for t in range(0, 43, 2):
        start = needle_tip(rig, move, t)
        tx, tz = [np.interp(t, [v[0] for v in SPRAY], [v[k] for v in SPRAY]) for k in [1, 2]]
        delta = np.array([tx, 1, tz]) - start
        x, y, z = delta
        extent = np.interp(t, [14, 16, 18, 36, 38, 40], [0.001, 0.48, 1, 1, 0.45, 0.001])
        thickness = np.interp(
            t, [14, 18, 20, 24, 28, 30, 32, 36, 40], [0.002, 2.4, 1.18, 2, 1.42, 2.6, 1.07, 3, 0.002]
        )
        u = min(1, max(0, (t - 14) / 2))
        paths.append((t, start + extent * delta / 2))
        turns.append((t, (degrees(atan2(y, hypot(x, z))), degrees(atan2(x, z)), 0)))
        scales.append((t, (thickness, thickness, extent * np.linalg.norm(delta))))
        beads.append((t, start + (extent if t <= 36 else 1) * delta * u))
        volume.append(
            (
                t,
                np.interp(
                    t,
                    [4, 12, 14, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38],
                    [0.002, 1.5, 1.98, 1.82, 0.002, 1, 1.5, 0.002, 1.3, 1.82, 0.002, 1.1, 2, 0.002],
                ),
            )
        )
    p.path("jet", *paths)
    p.turn("jet", *turns)
    p.size("jet", *scales)
    p.path("bolus", *beads)
    p.size("bolus", *volume)
    p.turn("bolus", (0, (0, 0, 0)), (40, (0, 0, 340)))
    p.save(42, palette=palette)


def frenzy():
    import json
    import numpy as np
    from v5_cast_rigs import cast_rig, ALL_V5_MOVES
    from v5_mosco import DASH, DASH_RADIUS

    p = Shape("warped_mosco", "moscobloodfrenzy")
    palette = "180e2c 30244c 66276c 890933 d1073a f82a4e ff8977 fff6de 3656b4 28bdef 64f9fc ffad41".split()
    rig = cast_rig("warped_mosco")
    move = ALL_V5_MOVES["warped_mosco"][2]
    for j, (t, x, z) in enumerate(DASH):
        s = 2 * j - 1
        # Hooked fangs cross the two impact marks, leaving the V's middle empty.
        b = f"fang{j}"
        d = 2 * DASH_RADIUS
        p.path(b, (0, (x, 0, z)))
        p.size(
            b,
            (0, TINY),
            (6 + 6 * j, TINY),
            (12 + 6 * j, (d, 0.65, d)),
            (t - 4, (d, 1, d)),
            (t, (d, 3.5, d)),
            (t + 6, (d, 0.02, d)),
        )
        for i in range(8):
            radial(p, b, 2 * i, 8, 3.2, 0.62, 0.45, 0.42, 5 if i % 2 else 6)
        for i in (-1, 1):
            p.box(b, (1.7 * i, 0.42, 0), (0.8, 0.69, 5.65), 11, 45 * i)
            p.box(b, (2.94 * i, 0.44, 1.79), (0.9, 0.7, 1.3), 7)
        for i in range(j + 1):
            p.box(b, (2 * i - j, 0.41, -4.1), (1, 0.67, 1.0), 10, 45)

        pod = f"pulse{j}"
        for y, w, tone in [(-4, 3, 3), (-2.5, 5, 4), (0, 7, 5), (2.5, 5, 4), (4, 3, 2)]:
            p.box(pod, (0, y, 0), (w, 3 if y == 0 else 1.8, w), tone)
        for h in (-1, 1):
            p.box(pod, (3.45 * h, 0, 0), (0.52, 2, 3.8), 6)
            p.box(pod, (2.51 * h, 0.1, -2.51), (0.77, 2.8, 1.55), 6, 45 * h)
        p.box(pod, (0, 0.62, -3.57), (2.75, 0.97, 0.57), 7)
        p.box(pod, (0, 4.9, 0), (2, 1.25, 2), 10)
        p.box(pod, (0, 5.55, 0), (1.65, 1.4, 1.65), 1)
        # Follow the two ventral sockets while banking in either direction.
        samples = []
        for tick in range(0, 59, 2):
            raw = dict(rig.pose(move.id, tick / move.total_t))["v4_0"]
            m = np.array(json.loads(raw.replace("f", ""))).reshape(4, 4)
            axes = m[:3, :3] / np.linalg.norm(m[:3, :3], axis=0)
            samples.append((tick, m[:3, 3] + axes @ np.array([s * 0.81, -0.54, 0.34])))
        p.path(pod, *samples)
        h = 4 * j
        p.size(
            pod,
            (0, TINY),
            (4 + h, 1.06),
            (8 + h, 2.14),
            (12 + h, 1.28),
            (18 + h, 2.34),
            (22 + h, 1.58),
            (28, 2.08),
            (t, 0.93),
            (t + 4, 1.34),
            (t + 12, TINY),
        )
        p.turn(
            pod,
            (0, (0, 0, 0)),
            (22, (-16, 0, 15 * s)),
            (32, (39, 0, 6)),
            (38, (-12, 0, 0)),
            (46, (41, 0, -6)),
            (54, (0, 0, 0)),
        )

        b = f"razor{j}"
        # Two chitin blades describe the return strokes, broad at contact,
        # then trailing away from the exposed side of each wing.
        for k in range(-3, 4):
            p.box(
                b,
                (0.51 * k * k - 3, 0, k * 2.24),
                (2.3 - 0.32 * abs(k), 1.25, 3.1),
                7 if not k else 6 if abs(k) < 3 else 9,
                22.5 * max(-2, min(k, 2)),
            )
            p.box(
                b,
                (0.51 * k * k - 4.1, 0.12, k * 2.24),
                (0.81, 0.69, 2.64),
                4 if k % 2 else 5,
                22.5 * max(-2, min(k, 2)),
            )
        p.path(
            b,
            (0, (0, 2, 1)),
            (t - 6, (0, 2, 1)),
            (t - 2, (x * 0.7, 1.85, 4)),
            (t, (x, 1.2, z)),
            (t + 4, (x + 0.4 * s, 1.44, z + 0.62)),
            (t + 8, (x + s, 2.2, z + 0.68)),
        )
        p.size(
            b,
            (0, TINY),
            (t - 6, TINY),
            (t - 2, 2.3),
            (t, 4.78),
            (t + 4, (3.6, 1.1, 5.3)),
            (t + 8, (3.6, 0.02, 5.5)),
        )
        p.turn(
            b,
            (0, (0, 0, 0)),
            (t - 6, (0, -44 * s, 0)),
            (t, (8, 90 - 82 * s, 8 * s)),
            (t + 4, (14, 90 - 146 * s, 14 * s)),
            (t + 8, (0, 90 - 185 * s, 0)),
        )
    p.save(60, palette=palette)


def larva():
    import json
    import numpy as np
    from v5_cast_rigs import cast_rig, ALL_V5_MOVES
    from v5_mosco import PODS, POD_RADIUS

    p = Shape("warped_mosco", "moscolarva")
    rig = cast_rig("warped_mosco")
    move = ALL_V5_MOVES["warped_mosco"][3]
    palette = "1b1734 193c55 127c85 41caa9 b6f479 f1ffbe f9fbde c29050 fb8733 ffcb59 8b3651 f3515b".split()
    for j, (t, x, z) in enumerate(PODS):
        egg = f"egg{j}"
        silk = f"silk{j}"
        start = t - 10
        # Bind the launch point to the abdominal tip, then let gravity take over.
        matrix = np.array(
            json.loads(dict(rig.pose(move.id, start / move.total_t))["v4_3"].replace("f", ""))
        ).reshape(4, 4)
        origin = matrix[:3, 3] + matrix[:3, :3] @ np.array([0, -0.36, -1.76])
        arc = [(0, origin), (start - 4, origin)]
        for i in range(6):
            u = i / 5
            loc = origin * (1 - u) + np.array([x, 0.65, z]) * u
            loc[1] += 4 * u * (1 - u) * (2.12 + 0.17 * j)
            arc.append((start + 2 * i, loc))
        p.path(egg, *arc, (t + 2, (x, 0.19, z)), (t + 8, (x, 0.06, z)))
        p.turn(
            egg,
            (0, (0, 0, 0)),
            (start, (-36 + 9 * j, 0, 10)),
            (t - 4, (12, 120 + 40 * j, -7)),
            (t, (0, 180, 0)),
        )
        p.size(
            egg,
            (0, TINY),
            (start - 4, TINY),
            (start, 1.15),
            (t - 4, 1.44),
            (t, (1.55, 1.34, 1.55)),
            (t + 2, (2.45, 0.32, 2.45)),
            (t + 8, (2.68, 0.05, 2.68)),
        )
        for y, w, h, tone in [
            (-6, 4, 2, 1),
            (-4, 7, 2.25, 3),
            (-1, 9, 4, 4),
            (2.25, 8, 2.6, 3),
            (4.5, 6, 2, 2),
            (6, 3, 1.25, 1),
        ]:
            p.box(egg, (0, y, 0), (w, h, w), tone)
        for side in (-1, 1):
            p.slant(egg, (side * 3.71, 0.4, 0), (1.3, 8, 2.4), 5, (0, 0, side * 22.5))
            p.box(egg, (0, 0.55, side * 4.58), (6, 0.84, 0.58), 6)
            p.box(egg, (0, 2.3, side * 4.12), (1.6, 1.55, 0.69), 9 - j, 45)
        p.box(egg, (0, 8, 0), (1, 3.5, 1), 6)
        d = POD_RADIUS * 2
        p.path(silk, (0, (x, 0, z)))
        p.size(
            silk,
            (0, TINY),
            (t - 20, TINY),
            (t - 14, (d, 0.55, d)),
            (t - 2, (d, 1, d)),
            (t, (d, 1.7, d)),
            (t + 2, (d, 3.7, d)),
            (t + 8, (d, 1.1, d)),
            (t + 12, (d, 0.03, d)),
        )
        for k in range(4):
            radial(p, silk, k * 4 + 2, 8, 4, 0.85, 0.85, 0.48, 8 if k % 2 else 9)
            radial(p, silk, k * 4, 4.9, 0.54, 0.66, 6.25, 0.47, 5)
            radial(p, silk, k * 4, 6.73, 1, 3.74, 1, 1.92, 6)
        p.box(silk, (0, 0.6, 0), (3.64, 0.72, 3.64), 2, 45)
    p.save(56, palette=palette)


def rotor():
    from v5_mosco import ROTOR_INNER, ROTOR_OUTER, SPIN

    p = Shape("warped_mosco", "moscorotor")
    palette = "111132 282950 205386 318ede 24cedd 72ffff e3ffff fdfbce ffd864 ff8535 c64043 774cca".split()
    # Static combs bound the damaging annulus even between blade passes.
    for i, (bone, r) in enumerate((("calm", ROTOR_INNER), ("shear", ROTOR_OUTER))):
        p.path(bone, (0, (0, 0, 0)))
        diameter = 2 * r
        p.size(
            bone,
            (0, (diameter, 0.025, diameter)),
            (10, (diameter, 0.75, diameter)),
            (22, (diameter, 1.55, diameter)),
            (28, (diameter, 0.76, diameter)),
            (42, (diameter, 1, diameter)),
            (46, (diameter, 0.02, diameter)),
        )
        for k in range(8):
            # Arrows on both rims point toward the nearest exit.
            a = k * 45
            for side in (-1, 1):
                yaw = a + side * 22.5
                j = round(yaw / 90)
                sign = 1 if i else -1
                x = 8 * sin(radians(a)) - sign * 1.15 * sin(radians(yaw))
                z = 8 * cos(radians(a)) - sign * 1.15 * cos(radians(yaw))
                size = (0.36, 0.68, 2.38) if j % 2 == 0 else (2.38, 0.68, 0.36)
                p.box(bone, (x, 0.48, z), size, (8 if i else 5) + (side > 0), yaw - j * 90)
            if k % 2 == 0:
                radial(p, bone, 2 * k + 1, 8, 1.52, 0.64, 0.32, 0.5, 9 if i else 4)
    # Opposed scimitars. Each turns with the thorax while the outer tip dips.
    for side, b in ((-1, "port"), (1, "starboard")):
        p.path(
            b,
            (0, (0, 3, 0)),
            (16, (0, 3.74, 0)),
            (24, (0, 2.28, 0)),
            (32, (0, 2.19, 0)),
            (44, (0, 2.24, 0)),
            (50, (0, 3.58, 0)),
        )
        p.size(b, (0, TINY), (12, TINY), (16, 1.2), (22, 4.28), (24, 5.2), (44, 5.2), (48, 2.6), (52, TINY))
        p.turn(
            b,
            (0, (0, 0, 0)),
            *[(t, (0, y, 0)) for t, y in SPIN if t <= 52],
        )
        for j in range(4):
            x = side * (9.9 + j * 1.61)
            z = side * (0.64 * j * j - 0.62 * j - 1.25)
            p.box(
                b,
                (x, -0.5 * j, z),
                (2.69 - j * 0.18, 0.71, 4.92 - 0.9 * j),
                2 + j,
                (-22.5 if j == 1 else -45 if j >= 2 else 0),
            )
            p.box(
                b,
                (x, 0.25 - 0.5 * j, z - side * (1.92 - 0.34 * j)),
                (2.55 - j * 0.17, 0.62, 0.61),
                6 if j < 3 else 8,
                -45 if j >= 2 else -22.5 if j else 0,
            )
        p.box(b, (side * 10, 0.42, -side * 0.4), (1.56, 0.84, 1.56), 8, 45)
        p.box(b, (side * 10, 0.72, -side * 0.4), (0.91, 0.6, 0.91), 7, 45)
    # Unequal wakes roll up behind the cutting edges and leave the ground at brake.
    for j, b in enumerate(("draft", "wake")):
        p.path(
            b,
            (0, (0, 0.5, 0)),
            (20, (0, 0.52 + 0.5 * j, 0)),
            (42, (0, 1.06 + 0.5 * j, 0)),
            (50 + 2 * j, (0, 3 + j, 0)),
        )
        p.size(
            b,
            (0, TINY),
            (16 + 2 * j, TINY),
            (24, (9.85 - j, 1.8, 9.85 - j)),
            (36, (10 - j, 2.8, 10 - j)),
            (44, (9.9 - j, 2, 9.9 - j)),
            (50 + j * 2, (11, 0.01, 11)),
        )
        p.turn(b, (0, (0, 0, 0)), *[(t, (0, y - j * 21, 0)) for t, y in SPIN if t <= 52])
        for k in range(5):
            radial(
                p,
                b,
                4 + 8 * j - k,
                8,
                3.14 - 0.21 * k,
                1.25 - k * 0.14,
                0.26,
                1.9 - 0.33 * k,
                5 - j if k < 3 else 3,
            )
            radial(p, b, 4 + 8 * j - k, 7.6, 1.79 - 0.21 * k, 0.41, 0.17, 3.7 - 0.5 * k, 6 if k % 2 else 4)
    p.save(54, palette=palette)


def siphon():
    from math import atan2, degrees, hypot
    import numpy as np
    from v5_cast_rigs import cast_rig, ALL_V5_MOVES
    from v5_mosco import STING, STING_RADIUS, needle_tip, SIPS

    p = Shape("warped_mosco", "moscosiphon")
    palette = "190d28 392045 5c3273 8651b6 b64092 ff2876 ff9ab6 fffbe3 875330 ebb16c d7ffff 6bffff".split()
    rig = cast_rig("warped_mosco")
    m = ALL_V5_MOVES["warped_mosco"][5]
    center = sum(STING) / 2
    # Two sets of pincers mark the two tip positions, leaving a sideways exit.
    p.path("sights", (0, (0, 0, center)))
    p.size("sights", (0, TINY), (6, (4, 0.66, 4)), (22, (4, 1.38, 4)), (28, (4, 2.4, 4)), (32, (4, 0.03, 4)))
    for z in STING:
        for s in (-1, 1):
            for k in (-1, 1):
                p.box(
                    "sights",
                    (s * STING_RADIUS * 3.1, 0.46, (center - z) * 4 + k * 2.8),
                    (1, 0.67, 3.8),
                    5,
                    s * k * 22.5,
                )
                p.box("sights", (s * 2, 0.54, (center - z) * 4 + k * 5.57), (2.9, 0.76, 0.55), 6, 0)
            p.box("sights", (s * STING_RADIUS * 4, 0.58, (center - z) * 4), (0.9, 0.97, 1.58), 7, 45)
        p.box("sights", (0, 0.5, (center - z) * 4), (1.1, 0.72, 1.1), 9, 45)
    # The gold cartridge stays at the base, the silver lancet telescopes
    # out once and retracts immediately after impact.
    for z, w, h, length, tone in [
        (4.8, 1.8, 1.66, 6.4, 2),
        (1.25, 1.86, 2, 1.2, 9),
        (-1.64, 1.1, 1, 4.6, 10),
        (-5.3, 0.73, 0.67, 2.8, 7),
        (-7.35, 0.38, 0.33, 1.3, 9),
    ]:
        p.box("lance", (0, 0, z), (w, h, length), tone)
    p.box("lance", (0, 0.93, 4.9), (0.55, 0.54, 5.6), 5)
    p.box("lance", (0, -0.56, -1.76), (0.56, 0.6, 4.7), 5)
    for s in (-1, 1):
        p.box("lance", (s, 0, 6.74), (0.61, 1.5, 1.5), 8)
        p.box("lance", (s, 0, 3.28), (0.61, 1.5, 0.82), 9)
    paths = []
    turns = []
    sizes = []
    tips = []
    for t in range(0, 37, 2):
        start = needle_tip(rig, m, t)
        delta = np.array([0, 1, STING[-1]]) - start
        f = np.interp(
            t, [0, 12, 20, 24, 26, 28, 30, 34, 36], [0.001, 0.08, 0.16, 0.24, 0.6, 1, 0.76, 0.16, 0.001]
        )
        x, y, z = delta
        paths.append((t, start + delta * f * 0.5))
        tips.append((t, start + delta * f))
        turns.append((t, (degrees(atan2(y, hypot(x, z))), degrees(atan2(x, z)), 0)))
        w = np.interp(t, [0, 6, 14, 26, 28, 34, 36], [0.002, 0.002, 2.7, 2.12, 2.8, 1.42, 0.002])
        sizes.append((t, (w, w, f * np.linalg.norm(delta))))
    p.path("lance", *paths)
    p.turn("lance", *turns)
    p.size("lance", *sizes)
    for s, b in ((-1, "barb_l"), (1, "barb_r")):
        p.box(b, (s * 1.45, 0, 3.76), (1.43, 1.5, 7.5), 8)
        p.box(b, (s * 1.45, 0, 7.2), (1.84, 2, 1.51), 9)
        p.box(b, (s * 1.45, 0, 1), (1.61, 2, 1.64), 5)
        p.box(b, (s * 2.54, 0, 2.64), (1.17, 1.37, 4.24), 9, 45 * s)
        p.box(b, (s * 3.88, 0, 4.61), (0.85, 1.22, 2.28), 7)
        p.box(b, (s * 4, 0, 6.37), (0.45, 0.69, 1.34), 10)
        p.path(b, *tips)
        p.turn(
            b,
            (0, (0, 0, 0)),
            (14, (0, s * 7, 0)),
            (20, (0, s * 30, 0)),
            (26, (0, 0, 0)),
            (28, (0, s * 27, 0)),
            (32, (0, s * 8, 0)),
            (36, (0, 0, 0)),
        )
        p.size(b, (0, TINY), (10, TINY), (16, 1.32), (22, 1.85), (26, 0.8), (28, 2.15), (30, 1.82), (36, TINY))
    # Blood returns along the underside into an expanding valve only on a live link.
    p.box("valve", (0, 0, 0), (6, 5, 6), 5)
    p.box("valve", (0, 5.78, 0), (2.3, 2.4, 2.3), 2)
    for s in (-1, 1):
        p.box("valve", (0, s * 3, 0), (5, 1.21, 5), 4)
        p.box("valve", (0, s * 4.2, 0), (4, 1.15, 4), 8)
        p.box("valve", (s * 3.26, 0, 0), (0.91, 7, 2.22), 9)
        p.box("valve", (0, 0, s * 3.06), (1.95, 4.17, 0.58), 6)
        p.box("valve", (s * 1.55, 1.1, -3.13), (0.91, 1.96, 0.47), 7)
    p.path("valve", (0, (0, 1.4, 0.27)), (28, (0, 1.4, 0.27)), (36, (0, 1.24, 0.27)), (54, (0, 1.07, 0.27)))
    p.size(
        "valve",
        (0, TINY),
        (28, TINY),
        (32, 0.98),
        (36, 1.49),
        (40, 1.21),
        (44, 1.99),
        (48, 1.68),
        (52, 2.28),
        (54, 1.84),
        (58, TINY),
    )
    p.turn("valve", (0, (0, 0, 0)), (32, (0, 0, 0)), (52, (0, 153, 0)))
    p.box("return", (0, 0, 0), (3.7, 3.7, 4.5), 5)
    for k in range(5):
        p.box(
            "return",
            (1.4 * cos(k * 1.42), 1.4 * sin(k * 1.42), -3.2 - k * 1.39),
            (0.9, 0.91, 2.6 - 0.24 * k),
            6 if k < 2 else 5,
        )
    p.box("return", (0.4, 1.77, 0), (1.8, 0.6, 2.22), 7)
    p.path(
        "return",
        (0, (0, 1, 3.2)),
        *[
            (k, pt)
            for t in SIPS
            for k, pt in [
                (t - 6, (0, 1.22, 3.25)),
                (t - 4, (0, 1.14, 2.1)),
                (t - 2, (0, 1.1, 0.4)),
                (t, (0, 1.1, 0.38)),
            ]
        ],
    )
    p.size(
        "return",
        (0, TINY),
        *[(k, v) for t in SIPS for k, v in [(t - 6, TINY), (t - 4, 1.29), (t - 2, 1.52), (t, TINY)]],
    )
    p.turn("return", (0, (0, 0, 0)), (52, (0, 0, 320)))
    p.save(60, palette=palette)
