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
