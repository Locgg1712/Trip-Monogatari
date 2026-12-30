"""The grimoire, airborne elixir, three votives and shearing mirrors of Kaidaia."""

from math import cos, sin, radians, sqrt
from pathlib import Path
import sys
from cast_shape import Shape, TINY

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from v5_coven import SISTERS, CANDLES, FOCUS, SPLASH, REFUGE, FIRE, REFLECTIONS, GLASS, cork
from v5_cast_rigs import cast_rig, ALL_V5_MOVES

BOSS = "witch_kaidaia"


def opening():
    p = Shape(BOSS, "witchsummonsisters")
    for s, b in ((-1, "verso"), (1, "recto")):
        # Two covers unfold around the spine. The writing faces the camera.
        p.box(b, (s * 4.6, 0, 0.56), (9.1, 12.4, 1.18), 1)
        p.box(b, (s * 4.35, 0, -0.45), (8.33, 11.63, 1.17), 9)
        p.box(b, (s * 4.33, 0, -1.14), (7.7, 11.3, 0.45), 11)
        p.box(b, (s * 0.52, 0, -1.31), (0.93, 11.82, 0.53), 8)
        for k in (-1, 1):
            p.box(b, (s * 8.64, k * 5.32, 0.13), (1.51, 2.03, 1.63), 10)
        for j in range(3):
            p.box(b, (s * (4.2 + j * 0.41), -1 - j * 1.36, -1.48), (4.58 - j * 0.85, 0.47, 0.34), 2)
        p.slant(b, (s * 4.41, 2.54, -1.46), (2.89, 2.89, 0.34), 3 if s > 0 else 5, (0, 0, 45))
        p.slant(b, (s * 4.41, 2.54, -1.72), (1.46, 1.46, 0.34), 7 if s < 0 else 4, (0, 0, 45))
        p.path(
            b,
            (0, (0, 1.36, 1)),
            (6, (0, 1.94, 1.24)),
            (12, (0, 1.72, 1.52)),
            (18, (0, 1.86, 1.46)),
            (24, (0, 1.53, 1.35)),
            (30, (0, 1.8, 1.41)),
            (34, (0, 1.73, 1)),
            (36, (0, 1.56, 0.85)),
        )
        p.size(b, (0, TINY), (6, 1.25), (12, 1.57), (20, 1.34), (30, 1.52), (34, 1.12), (36, TINY))
        p.turn(
            b,
            (0, (-22, -s * 84, 0)),
            (6, (-22, -s * 65, 0)),
            (10, (-19, -s * 10, 0)),
            (16, (-26, -s * 14 - 12, 0)),
            (24, (-14, -s * 24 + 8, 0)),
            (30, (-21, -s * 13 + 11, 0)),
            (34, (-18, -s * 81, 0)),
        )
    for i, (t, x, z, _) in enumerate(SISTERS):
        b = f"gate{i}"
        g = f"sigil{i}"
        tone = 6 if i == 0 else 4
        # An arched doorway with a split keystone. The occupant stands
        # at its center. The doors collapse edge-on after materialization.
        for s in (-1, 1):
            p.box(b, (s * 5.45, -0.9, 0), (0.77, 13.32, 1.01), 2)
            p.box(b, (s * 5.32, -0.92, -0.41), (0.36, 12.42, 0.49), tone)
            p.slant(b, (s * 3.9, 6.69, 0), (0.83, 5.23, 1), tone, (0, 0, s * 45))
            p.box(b, (s * 5.45, -6.83, 0), (1.64, 1.4, 1.62), 9)
            p.slant(b, (s * 5.45, 3.13, 0), (1.62, 1.62, 1.66), 10, (0, 0, 45))
        p.box(b, (0, 8.32, 0), (4.55, 0.54, 0.83), 9)
        p.slant(b, (0, 8.45, 0), (1.87, 1.87, 1.49), 11, (0, 0, 45))
        p.box(g, (0, 0, 0.25), (9.82, 11.73, 0.25), 1 if i == 0 else 3)
        if i == 0:
            for s in (-1, 1):
                p.slant(g, (-1.35, s * 2.07, -0.3), (1.48, 3.26, 0.66), tone, (0, 0, -45 * s))
                p.box(g, (0.83, s * 3.1, -0.3), (2.37, 1.08, 0.69), 7)
            p.box(g, (-2.46, 0, -0.3), (1.42, 2.4, 0.72), tone)
            p.slant(g, (1.73, 0.35, -0.4), (1.84, 1.84, 0.8), 11, (0, 0, 45))
        else:
            for s in (-1, 1):
                p.slant(g, (s * 1.79, 0.85, -0.44), (1.42, 3.12, 0.7), 4, (0, 0, -45 * s))
                p.slant(g, (s * 1.36, -1.26, -0.44), (1.24, 2.58, 0.7), 10, (0, 0, 45 * s))
            p.slant(g, (0, 0.05, -0.71), (1.78, 1.78, 0.76), 11, (0, 0, 45))
        for name in (b, g):
            p.path(name, (0, (x, 1.95, z)))
        start = t - 16
        p.size(
            b,
            (0, TINY),
            (start, TINY),
            (t - 10, (0.33, 3.8, 3)),
            (t - 6, (3.9, 3.86, 3.2)),
            (t, (3.97, 4, 3.4)),
            (t + 4, (4.36, 0.02, 2)),
        )
        p.turn(b, (0, (0, 0, 0)), (t - 10, (0, 78, 0)), (t - 4, (0, 0, 0)))
        p.size(
            g,
            (0, TINY),
            (t - 10, TINY),
            (t - 6, (3.69, 3.91, 3)),
            (t - 4, (3.74, 4, 3)),
            (t, (0.002, 4, 0.002)),
            (t + 2, TINY),
        )
        p.turn(g, (0, (0, 0, 0)), (t - 4, (0, 0, 0)), (t, (0, 90, 0)))
    p.save(
        36,
        palette="140e29 32143c 582578 0a535e 53ebd8 9b1867 fd478c ffaccf 955123 d79037 ffc452 fff3cd".split(),
    )


def radial(p, b, i, r, w, h, d, y, color):
    a = i * 22.5
    j = round(a / 90)
    p.box(
        b,
        (r * sin(radians(a)), y, r * cos(radians(a))),
        (w, h, d) if j % 2 == 0 else (d, h, w),
        color,
        a - j * 90,
    )


def potion():
    p = Shape(BOSS, "witchhexpotion")
    rig = cast_rig(BOSS)
    m = ALL_V5_MOVES[BOSS][1]
    # The marked radius is the cross-section of the server sphere on level ground.
    d = 2 * sqrt(SPLASH**2 - 1)
    for i in range(16):
        radial(p, "rune", i, 8, 2.78, 0.73, 0.38, 0.53, 5 if i % 2 else 6)
        if i % 4 == 0:
            radial(p, "rune", i, 6.56, 0.8, 0.93, 1.94, 0.6, 7)
    for s in (-1, 1):
        p.box("rune", (s * 1.01, 0.72, 0), (1, 0.77, 1.23), 10, 45)
        p.box("rune", (0, 0.59, s * 2.88), (6, 0.61, 0.47), 9, s * 45)
    p.path("rune", (0, (0, 0, FOCUS)))
    p.size(
        "rune", (0, (d, 0.01, d)), (8, (d, 0.72, d)), (22, (d, 1.34, d)), (26, (d, 2, d)), (28, (d, 0.01, d))
    )
    # Blown glass, green reagent, a skull seal and a separately tumbling cork.
    for y, w, h, tone in (
        (-4, 5, 1, 2),
        (-3, 7, 1.43, 3),
        (-0.92, 8, 3.33, 4),
        (1.42, 7, 1.52, 5),
        (2.77, 5.31, 1.41, 6),
        (4.19, 3.41, 1.9, 1),
        (5.34, 4.8, 1, 9),
    ):
        p.box("vial", (0, y, 0), (w, h, w), tone)
    for s in (-1, 1):
        p.box("vial", (s * 3.45, -0.26, -3.92), (0.72, 4.18, 0.72), 7)
        p.box("vial", (s * 1.09, -0.34, -4.51), (0.92, 1.03, 0.48), 0)
    p.box("vial", (0, 0, -4), (4.45, 2.93, 0.73), 11)
    p.box("vial", (0, -1.74, -4.11), (2.79, 1.27, 0.78), 11)
    p.box("stopper", (0, 0, 0), (3.32, 2.56, 3.32), 8)
    p.box("stopper", (0, 0.97, 0), (3.76, 0.81, 3.76), 10)
    hand = [(t, cork(rig, m, t)) for t in range(0, 15, 2)]
    flight = hand + [
        (16, (0.77, 3.75, 1.93)),
        (18, (0.52, 4.02, 2.82)),
        (20, (0.3, 3.87, 3.69)),
        (22, (0.14, 3.34, 4.5)),
        (24, (0.03, 2.35, 5.3)),
        (26, (0, 1, FOCUS)),
        (28, (0, 0.35, FOCUS)),
    ]
    p.path("vial", *flight)
    p.turn("vial", (0, (0, 0, 0)), (14, (0, 28, -22)), (18, (0, 41, 21)), (22, (0, 49, -14)), (26, (0, 52, 12)))
    for b in ("stopper", "vial"):
        p.size(
            b,
            (0, TINY),
            (10, TINY),
            (14, 0.41),
            (18, 1.63),
            (22, 2.25),
            (26, 1.88),
            (28, TINY) if b == "vial" else (30, 1.1),
            *(([(34, TINY)]) if b == "stopper" else []),
        )
    p.path(
        "stopper",
        *[
            (t, (x, y + (0 if t <= 10 else {12: 0.08, 14: 0.16, 16: 0.44, 18: 0.65, 20: 0.79, 22: 0.94}[t]), z))
            for t, (x, y, z) in flight
            if t <= 22
        ],
        (24, (0.47, 4.41, 5.38)),
        (26, (1, 3.84, 5.85)),
        (30, (1.52, 1.16, 6.44)),
        (32, (1.62, 0.21, 6.74)),
        (34, (1.76, 0.12, 6.87)),
    )
    p.turn("stopper", (0, (0, 0, 0)), (22, (0, 0, -12)), (26, (100, 0, 85)), (32, (260, 0, 170)))
    for i in range(10):
        a = radians(i * 36)
        p.slant(
            "glass",
            (5.27 * sin(a), 1.57 + i % 3, 5.42 * cos(a)),
            (0.84, 2.31, 0.35),
            6 + i % 2,
            (0, 0, 45 * (-1) ** i),
        )
        p.box(
            "spray",
            (6.34 * cos(a), 1.61 + i % 4, 6.11 * sin(a)),
            (0.87, 1.18 + i % 3, 0.97),
            [4, 5, 10][i % 3],
            45,
        )
    for b in ("glass", "spray", "spill"):
        p.path(b, (0, (0, 0, FOCUS)))
    p.size(
        "spray",
        (0, TINY),
        (24, TINY),
        (26, (2.65, 4.3, 2.65)),
        (30, (4.21, 7.35, 4.21)),
        (36, (5.1, 1, 5.1)),
        (40, (5.2, 0.002, 5.2)),
    )
    p.size(
        "glass",
        (0, TINY),
        (24, TINY),
        (26, (2.31, 5, 2.31)),
        (30, (4.78, 5.46, 4.78)),
        (36, (6, 0.72, 6)),
        (38, (6, 0.002, 6)),
    )
    for i in range(8):
        radial(p, "spill", 2 * i, 4.7, 3.88, 0.61, 3.8, 0.46 + i * 0.013, 3 + i % 2)
        radial(p, "spill", 2 * i, 7.31, 1.3, 0.73, 1.43, 0.51, 5)
    p.box("spill", (0, 0.47, 0), (7, 0.94, 7), 2, 45)
    p.size(
        "spill",
        (0, TINY),
        (24, TINY),
        (26, (2.87, 1.61, 2.87)),
        (28, (d, 1.13, d)),
        (34, (d, 0.39, d)),
        (42, (d, 0.003, d)),
    )
    p.save(
        42,
        palette="1c0b36 271740 194435 347935 7fca20 bafa41 9effc4 ecffeb 8e3f23 d97a30 ffa64d fff3cd".split(),
    )


def ritual():
    p = Shape(BOSS, "witchcovenritual")
    for b, r, tone in (("refuge", REFUGE, 3), ("pyre", FIRE, 6)):
        d = 2 * sqrt(r * r - 1)
        for i in range(16):
            radial(p, b, i, 8, 3.13 if b == "refuge" else 2.79, 0.82, 0.35, 0.51, tone + i % 2)
        p.path(b, (0, (0, 0, FOCUS)))
        p.size(
            b,
            (0, (d, 0.01, d)),
            (4, (d, 0.84, d)),
            (20, (d, 1.17, d)),
            (24, (d, 1.47 if b == "refuge" else 4, d)),
            (26 if b == "refuge" else 28, (d, 0.01, d)),
        )
    for i, (t, x, z) in enumerate(CANDLES):
        b = f"wick{i}"
        # Stepped brass foot, wax running down two sides and a white-hot wick.
        for y, w, h, tone in (
            (0.55, 6.9, 1, 1),
            (1.21, 5.48, 0.77, 9),
            (2.04, 3.33, 1.71, 8),
            (3, 6.01, 0.89, 10),
            (5.79, 4.16, 4.99, 11),
            (8.63, 0.58, 1.14, 0),
        ):
            p.box(b, (0, y, 0), (w, h, w), tone, 45 if y < 2 else 0)
        p.box(b, (1.12, 7, -2.07), (0.78, 2.88, 0.61), 10)
        p.box(b, (2, 7.64, 1.01), (0.49, 1.54, 0.83), 10)
        p.slant(b, (0.09, 10.84, 0), (2.24, 3.58, 2.41), 6, (0, 0, (-1) ** i * 22.5))
        p.slant(b, (0.52 * (-1) ** (i + 1), 12.72, 0), (1.1, 2.24, 1.12), 7, (0, 0, (-1) ** (i + 1) * 22.5))
        p.slant(b, (0, 10.34, -0.93), (1.47, 1.78, 1.45), 11, (0, 0, 45))
        p.path(b, (0, (x, 0, FOCUS + z)))
        p.turn(b, (0, (0, i * 120, 0)), (t, (0, 90 * i + 55, 0)), (24, (0, 90 * i, 0)))
        end = 36 + 4 * i
        p.size(
            b,
            (0, TINY),
            (t - 4, TINY),
            (t, (2.5, 3.11, 2.5)),
            (t + 2, 2.17),
            (22, 2.38),
            (24, (2.89, 3.85, 2.89)),
            (30, (2.72, 2.83, 2.72)),
            (end - 4, (1.85, 1.14, 1.85)),
            (end, TINY),
        )
    # Twelve tongues grouped into three fans. No spoke crosses the refuge.
    for i in range(12):
        a = radians(i * 30 + 15)
        p.slant(
            "trine",
            (6.11 * sin(a), 3.43, 6.11 * cos(a)),
            (0.73, 5.74 if i % 4 in (1, 2) else 4.14, 0.86),
            [5, 6, 7, 5][i % 4],
            (0, 0, 22.5 * (-1) ** i),
        )
    p.path("trine", (0, (0, 0, FOCUS)))
    p.size(
        "trine",
        (0, TINY),
        (20, TINY),
        (22, (8.68, 0.61, 8.68)),
        (24, (8.68, 6.46, 8.68)),
        (28, (8.68, 3.73, 8.68)),
        (32, (8.68, 0.003, 8.68)),
    )
    p.save(
        44,
        palette="150c28 37132a 0a6564 38dca8 aaffdf b51149 ff373b ff9626 8d432f d67f29 ffd677 fff6dc".split(),
    )


def debt():
    p = Shape(BOSS, "witchmirrordebt")
    d = 2 * sqrt(GLASS**2 - 1)
    for i, (t, x) in enumerate(REFLECTIONS):
        b = f"glass{i}"
        mark = f"mark{i}"
        tone = 6 if i else 3
        # Two looking glasses. The second reverses the first one's fracture.
        p.box(b, (0, 0, 0.37), (9.57, 15.62, 0.96), 0)
        p.box(b, (0, 0, -0.24), (8.32, 14.88, 0.53), tone - 1)
        for s in (-1, 1):
            p.box(b, (s * 4.56, 0, -0.31), (0.83, 15.41, 0.94), 9)
            p.box(b, (s * 4.09, 0, -0.69), (0.32, 14.43, 0.43), tone)
            p.box(b, (0, s * 7.35, -0.39), (10.32, 0.89, 1.13), 8)
            p.slant(b, (0, s * 7.44, -1), (2.39, 2.39, 0.75), 10, (0, 0, 45))
            p.slant(b, (0, s * 7.44, -1.47), (1.41, 1.41, 0.44), tone, (0, 0, 45))
            p.slant(b, (s * 2.43, s * 4.39, -0.63), (0.52, 3.13, 0.28), tone + 1, (0, 0, (-1) ** i * -45))
        for j, (u, v, angle, l) in enumerate(
            ((1.21, 4, 22.5, 7.6), (1.02, -0.74, -45, 3.34), (0.91, -4.72, 22.5, 5.94), (-1.3, -0.57, 45, 3.19))
        ):
            p.slant(b, (u * (-1) ** i, v, -0.73 - j * 0.01), (0.27, l, 0.22), 11, (0, 0, angle * (-1) ** i))
        p.path(
            b,
            (0, (x, 2.07, FOCUS - 1.22)),
            (t, (x, 2.07, FOCUS - 1.22)),
            (t + 4, (x, 2.32, FOCUS - 1.79)),
            (t + 6, (x, 2.5, FOCUS - 2)),
        )
        p.turn(
            b,
            (0, (0, (-1) ** i * 88, 0)),
            (t - 10, (0, (-1) ** i * 9, 0)),
            (t - 2, (0, 0, 0)),
            (t + 4, (-45, (-1) ** i * 47, (-1) ** i * 38)),
        )
        p.size(
            b,
            (0, TINY),
            (t - 22, TINY),
            (t - 14, (2.77, 3.48, 2.8)),
            (t - 2, (2.86, 3.41, 3)),
            (t, (3.21, 3.52, 3)),
            (t + 4, (0.52, 2.5, 1)),
            (t + 6, TINY),
        )
        for k in range(8):
            radial(p, mark, k * 2, 8, 6.16, 0.77, 0.63, 0.67, tone if k % 2 else tone + 1)
        p.path(mark, (0, (x, 0.015 * i, FOCUS)))
        p.size(
            mark,
            (0, (d, 0.001, d)),
            (t - 24, (d, 0.001, d)),
            (t - 20, (d, 0.86, d)),
            (t - 6, (d, 1.26, d)),
            (t, (d, 3.18, d)),
            (t + 2, (d, 0.003, d)),
        )
    p.box("thread", (0, 0, 0), (16, 0.27, 0.26), 7)
    for s in (-1, 1):
        p.box("thread", (-6.39, 0, s * 0.89), (2.57, 0.35, 0.25), 11, s * 45)
        p.box("thread", (s * 7.81, 0, 0), (0.93, 0.43, 0.93), 10, 45)
    p.path("thread", (0, (1, 0.17, FOCUS)), (24, (1, 0.17, FOCUS)), (32, (2, 0.17, FOCUS)))
    p.size("thread", (0, TINY), (10, TINY), (14, 2), (24, 2), (32, (0.02, 2, 2)), (36, TINY))
    for s in (-1, 1):
        b = "shears"
        p.slant(b, (s * 1.41, 3.41, 0.41 * s), (1.16, 10.4, 0.59), 11 if s == 1 else 4, (0, 0, -22.5 * s))
        p.slant(b, (s * 1.08, -2.58, 0.38 * s), (0.81, 5.85, 0.62), 9, (0, 0, 22.5 * s))
        for k in (-1, 1):
            p.box(b, (s * 2.63 + k * 1.47, -6.44, 0), (0.67, 3.47, 0.82), 10)
            p.box(b, (s * 2.63, -6.44 + k * 1.54, 0), (2.65, 0.67, 0.82), 9)
    p.box("shears", (0, 0, -0.82), (1.83, 1.83, 1.38), 8)
    p.slant("shears", (0, 0, -1.62), (1.16, 1.16, 0.52), 7, (0, 0, 45))
    p.path(
        "shears",
        (0, (-1.28, 2.83, FOCUS)),
        (20, (-1.28, 2.83, FOCUS)),
        (26, (0, 0.97, FOCUS)),
        (28, (0.63, 1.56, FOCUS)),
        (30, (1.34, 1.72, FOCUS)),
        (32, (2, 0.96, FOCUS)),
        (36, (2.77, 2.11, FOCUS)),
        (42, (2.16, 2.4, FOCUS - 1.31)),
    )
    p.size(
        "shears", (0, TINY), (14, TINY), (22, 1.93), (26, 1.68), (30, 2.07), (32, 1.62), (38, 1.37), (42, TINY)
    )
    p.turn(
        "shears",
        (0, (0, 0, -34)),
        (22, (0, 0, 54)),
        (26, (0, 0, 132)),
        (30, (0, 0, 45)),
        (32, (0, 0, 147)),
        (42, (0, 0, 310)),
    )
    p.save(
        42,
        palette="110e29 372c58 143b76 36bfff 99f5ff 771450 f02860 ff91ba 703224 b67225 ffc352 fffff2".split(),
    )
