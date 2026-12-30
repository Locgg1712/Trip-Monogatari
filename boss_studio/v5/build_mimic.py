"""The tongue, sprung lock and false currency of the Mimic."""

from math import sin, cos, radians, degrees, atan2, hypot
from pathlib import Path
import sys
import numpy as np
from cast_shape import Shape, TINY

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from v5_mimic import LASH, LASH_RADIUS, LAND, JAW_RADIUS, COINS, ROW, BITE, tongue_tip


def lash():
    from v5_cast_rigs import cast_rig, ALL_V5_MOVES

    rig = cast_rig("mimic")
    m = ALL_V5_MOVES["mimic"][0]
    p = Shape("mimic", m.key)
    # Two separate pools of saliva with a hot line around the wet edge.
    for i, z in enumerate(LASH):
        b = f"pool{i}"
        for j in range(8):
            a = j * 45
            p.box(
                b,
                (7.72 * sin(radians(a)), 0.56, 7.72 * cos(radians(a))),
                (6, 0.8, 0.57) if j % 4 != 2 else (0.57, 0.8, 6),
                5 if j % 2 else 6,
                a - round(a / 90) * 90,
            )
        for a in (-45, 0, 45):
            p.box(b, (0, 0.19, 0), (10, 0.27 + abs(a) * 0.001 + a * 0.0004, 10), 2 if a else 3, a)
        for s in (-1, 1):
            p.box(b, (s * 2, 1, 0), (1, 1.1, 5), 7, -45 * s)
        p.path(b, (0, (0, 0, z)))
        d = 2 * LASH_RADIUS
        p.size(
            b,
            (0, (d, 0.04, d)),
            (4 + i * 4, (d, 1, d)),
            (10 + i * 2, (d, 1.7, d)),
            (14, (d, 1, d)),
            (16, (d, 3, d)),
            (18, (d, 0.02, d)),
        )
    # Rose muscle, recessed median groove, bands that stretch with the tongue.
    p.box("muscle", (0, 0, 0), (4.6, 2.2, 16), 3)
    for s in (-1, 1):
        p.box("muscle", (s * 1.5, 1, 0), (2, 1, 16), 4)
        p.box("muscle", (s * 2.33, 0.55, 1), (0.54, 0.6, 14), 5)
        for i in range(4):
            p.box("muscle", (s * 1.56, 1.57, 6 - i * 3.6), (1.4, 0.3, 0.42), 6 if i % 2 else 5)
    paths = []
    turns = []
    tips = []
    widths = []
    for t in range(0, 29, 2):
        root = tongue_tip(rig, m, t)
        f = np.interp(
            t, [0, 10, 12, 14, 16, 18, 22, 26, 28], [0.001, 0.001, 0.081, 0.42, 1, 0.95, 0.52, 0.1, 0.001]
        )
        delta = (np.array([0, 1, LASH[1]]) - root) * f
        x, y, z = delta
        paths.append((t, root + delta / 2))
        tips.append((t, root + delta))
        turns.append((t, (degrees(atan2(y, hypot(x, z))), degrees(atan2(x, z)), 0)))
        width = np.interp(t, [0, 10, 12, 16, 20, 24, 28], [0.002, 0.002, 1.3, 1.05, 1.31, 1.1, 0.002])
        widths.append((t, (width, width, np.linalg.norm(delta))))
    p.path("muscle", *paths)
    p.size("muscle", *widths)
    p.turn("muscle", *turns)
    for s, b in ((1, "hook_l"), (-1, "hook_r")):
        p.box(b, (s * 2, 0, 0), (4.6, 4, 5), 3)
        p.box(b, (s * 4, 0.3, -2), (3.8, 4.1, 6), 4, -s * 45)
        p.box(b, (s * 5.4, 0.4, -4.7), (3, 4.75, 2.1), 8)
        p.box(b, (s * 5.4, 0.4, -5.8), (3.48, 5, 1.15), 9)
        p.box(b, (s * 4, 0.75, -7.3), (4.6, 2.85, 2.5), 10, -s * 45)
        p.box(b, (s * 2.2, 1, -8.1), (2, 1.4, 1.62), 11)
        p.box(b, (s * 4, 2.46, -1.95), (1, 0.6, 3), 6, -s * 45)
        p.path(b, *tips)
        p.size(b, (0, TINY), (10, TINY), (14, 1.25), (16, 1.65), (20, 1.18), (24, 0.76), (28, TINY))
        p.turn(
            b,
            (0, (0, 0, 0)),
            (14, (0, -s * 30, s * 22)),
            (16, (0, -s * 16, s * 4)),
            (18, (0, s * 9, 0)),
            (22, (12, s * 8, 0)),
            (28, (10, 0, 0)),
        )
    for i in range(10):
        a = radians(i * 36)
        p.box("spit", (sin(a) * 5, 0.5 + (i * 7) % 4, cos(a) * 7), (1.1, 1.6 + i % 3, 0.9), 5 + i % 3, 45)
    p.path(
        "spit",
        (0, (0, 0.65, 4.9)),
        (16, (0, 0.65, 4.9)),
        (20, (0, 1.37, 4.8)),
        (28, (0, 0.29, 4.1)),
        (30, (0, 0.14, 4)),
    )
    p.size(
        "spit",
        (0, TINY),
        (14, TINY),
        (16, (2, 1, 3)),
        (20, (3, 2, 4)),
        (28, (4, 0.47, 4.6)),
        (30, (4, 0.002, 4.6)),
    )
    p.save(
        30,
        palette="220f26 44142b 781535 a1193c dd2152 ff5480 ffa2b2 fff0ee 7e3526 ef8028 ffcc45 fff2ac".split(),
    )


def chomp():
    p = Shape("mimic", "mimicleapingchomp")
    # The two broken lock plates meet just as the lid drops. An ivory tooth
    # set in a black iron socket at each rivet, narrow center keyway.
    for s, b in ((1, "rack_l"), (-1, "rack_r")):
        for j in range(-2, 3):
            a = j * 22.5
            x = -s * 7.7 * cos(radians(a))
            z = 7.7 * sin(radians(a))
            p.box(b, (x, 0.5, z), (0.87, 0.8, 3.12), 1, s * a)
            p.box(b, (x, 1, z), (0.65, 0.31, 2.96), 7, s * a)
            p.box(b, (x * 0.935, 1.53, z * 0.935), (0.86, 1.42, 1.15), 9, s * a)
            p.box(b, (x * 0.884, 2.42, z * 0.884), (0.57, 0.77, 0.75), 11, s * a)
            p.box(b, (x * 1.05, 0.88, z * 1.05), (0.5, 0.91, 0.55), 5, s * a)
        p.path(b, (0, (0, 0, LAND)), (22, (0, 0, LAND)), (24, (-s * 0.06, 0, LAND)), (26, (-s * 0.38, 0, LAND)))
        d = 2 * JAW_RADIUS
        p.size(
            b,
            (0, (d, 0.02, d)),
            (4, (d, 0.48, d)),
            (12, (d, 1.4, d)),
            (20, (d, 2.3, d)),
            (22, (d, 4.7, d)),
            (24, (d, 6.4, d)),
            (26, (d, 2, d)),
            (28, (d, 0.02, d)),
        )
        for k in (-1, 1):
            p.box("latch", (s * 1, 0.49, k * 7.73), (2.7, 0.64, 0.52), 6)
            p.box("latch", (s * 3.96, 0.51, k * 6.6), (2.71, 0.73, 0.58), 8, 22.5 * s * k)
    p.box("latch", (0, 0.56, -0.65), (2, 0.94, 2), 7, 45)
    p.box("latch", (0, 0.58, 1.02), (0.74, 0.96, 1.91), 7)
    p.path("latch", (0, (0, 0, LAND)))
    d = 2 * JAW_RADIUS
    p.size("latch", (0, (d, 0.3, d)), (10, (d, 1, d)), (20, (d, 2.4, d)), (22, (d, 1, d)), (26, (d, 0.01, d)))
    for i in range(10):
        a = radians(36 * i + 18)
        p.slant(
            "chips",
            (6.8 * sin(a), 1.9 + i % 3, 6.8 * cos(a)),
            (0.68, 2.32 - i % 3 * 0.52, 0.53),
            2 + i % 4,
            (0, 0, 45 * (-1) ** i),
        )
        if i % 2:
            p.box("rivets", (8 * cos(a), 2.1, 8 * sin(a)), (0.64, 0.91, 0.85), 8, 45)
    p.path("chips", (0, (0, 0, LAND)))
    p.size(
        "chips",
        (0, TINY),
        (22, TINY),
        (24, (3, 2.1, 3)),
        (28, (5.6, 5.4, 5.6)),
        (34, (6.5, 1.3, 6.5)),
        (36, (6.7, 0.02, 6.7)),
    )
    p.path("rivets", (0, (0, 0, LAND)))
    p.size(
        "rivets",
        (0, TINY),
        (22, TINY),
        (26, (4, 7, 4)),
        (32, (6, 1, 6)),
        (34, (6.3, 2, 6.3)),
        (38, (6.8, 0.02, 6.8)),
    )
    p.save(
        38,
        palette="151021 33263c 431c24 713327 914533 c37d48 f34b27 ff9029 ffd04a f6cb96 ffb34f fff8df".split(),
    )


def shower():
    p = Shape("mimic", "mimiccointrap")
    # The rim and inset are two crossed squares each. Counterfeits
    # bear a slit eye and ivory points, the others a square hole motif.
    for i, x in enumerate((-4, COINS[0], 0, COINS[1], 4)):
        b = f"mint{i}"
        real = i % 2 == 1
        for a in (0, 45):
            p.slant(b, (0, 0, 0), (10, 10, 2 + a * 0.012), 6, (0, 0, a))
            p.slant(b, (0, 0, 0), (8.2, 8.2, 2.78 + a * 0.008), 8, (0, 0, a))
        p.box(b, (0, 0, 0), (6, 6, 3.4), 5)
        if real:
            p.box(b, (0, 0, 0), (5.1, 4, 3.7), 3)
            p.box(b, (0, 0, 0), (1.48, 3.46, 4.1), 1)
            for s in (-1, 1):
                p.box(b, (s * 2.65, -3.64, -1.9), (1.75, 2.75, 2), 10)
                p.box(b, (s * 2.65, -5, -1.9), (0.94, 1.85, 1.25), 11)
                p.slant(b, (s * 2.45, 2.7, -2), (4, 1.22, 1.13), 9, (0, 0, s * 22.5))
        else:
            p.box(b, (0, 0, 0), (3.4, 3.4, 3.67), 9)
            p.box(b, (0, 0, 0), (2.3, 2.3, 4), 4)
        end = ROW if real else (3.8 if i else 3.25)
        t0 = 6 + i % 3 * 2
        turn = (i - 2) * -12
        p.path(
            b,
            (0, (0, 1.82, 0.46)),
            (t0, (0, 1.82, 0.46)),
            (t0 + 2, (x * 0.32, 2.85, 1.85)),
            (14, (x * 0.7, 3.55 - i * 0.13, end * 0.68)),
            (18, (x, 1.26 if real else 0.63, end)),
            (20, (x, 1.4 if real else 0.38, end)),
            (22, (x, 0.97 if real else 0.17, end)),
            (26, (x, 1.44 if real else 0.125, end)),
            (32, (x, 2.32 if real else 0.125, end)),
        )
        p.turn(
            b,
            (0, (0, 0, 0)),
            (t0, (0, 0, 0)),
            (14, (0, turn + 144, 25 - i * 8)),
            (18, (0, turn + 335, 0)),
            (20, (0 if real else 82, turn + 360, 0)),
            (22, (0 if real else 90, turn + 360, 0)),
            (28, (-28 if real else 90, turn + 360, 0)),
        )
        p.size(
            b,
            (0, TINY),
            (t0, TINY),
            (14, 1.45 if real else 1.04),
            (18, 2 if real else 0.96),
            (22, 2.1 if real else 0.92),
            (26, 1.42 if real else 0.9),
            (32, TINY if real else 0.85),
            (36 + i, TINY),
        )
    # One shared track, centers exactly five blocks apart. Only the
    # vertical dimension grows when the trap breaks the surface.
    for x in COINS:
        for i in range(8):
            a = i * 45
            cx = -3.5 * x + (3.5 * BITE - 0.25) * sin(radians(a))
            z = (3.5 * BITE - 0.25) * cos(radians(a))
            p.box(
                "snares",
                (cx, 0.44, z),
                (3.96, 0.8, 0.52) if i % 4 != 2 else (0.52, 0.8, 3.96),
                2 if i % 2 else 3,
                a - round(a / 90) * 90,
            )
            if i % 2:
                p.box("snares", (cx, 1.51, z), (0.91, 2.7, 0.91), 10, 45)
                p.box("snares", (cx, 3.07, z), (0.51, 1.29, 0.51), 11, 45)
    p.path("snares", (0, (0, 0, ROW)))
    d = 16 / 3.5
    p.size(
        "snares",
        (0, (d, 0.03, d)),
        (6, (d, 0.55, d)),
        (16, (d, 1, d)),
        (20, (d, 2.1, d)),
        (22, (d, 6.54, d)),
        (24, (d, 2, d)),
        (26, (d, 0.01, d)),
    )
    p.save(
        42,
        palette="141027 280e24 098795 47ebec 7b391e aa5623 d98224 f9a532 ffc836 fff4a2 f9c897 fffcf4".split(),
    )
