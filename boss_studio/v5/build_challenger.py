"""Independent prop studies for the masked challenger."""

from pathlib import Path
import sys
from math import radians, cos, sin, atan, degrees, hypot
from cast_shape import Shape, TINY

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from v5_challenger import FAN, REACH, LANE, LENGTH, PAN, HALF, WAVES, GATE, palm
from v5_cast_rigs import cast_rig, ALL_V5_MOVES

BOSS = "fair_challenger"


def band(p, b, angle, r, w, h, d, y, tone):
    j = round(angle / 90)
    a = radians(angle)
    p.box(b, (-r * sin(a), y, -r * cos(a)), (w, h, d) if j % 2 == 0 else (d, h, w), tone, angle - j * 90)


def cleave():
    p = Shape(BOSS, "challengerroyalcleave")
    rig = cast_rig(BOSS)
    move = ALL_V5_MOVES[BOSS][0]
    # Open-work octagonal crown, fleurons and enamel studs, thrown and caught.
    b = "circlet"
    for i in range(8):
        a = radians(i * 45)
        x, z = -4.51 * sin(a), -4.51 * cos(a)
        band(p, b, i * 45, 4.51, 3.86, 1.76, 0.8, 0, 8)
        p.box(b, (x, 1.55, z), (1.61, 2.88 if i % 2 else 4.01, 1.61), 9, 45)
        p.slant(b, (x, 3.26 if i % 2 else 4.24, z), (1.59, 1.59, 1.59), 10 if i % 2 else 5, (0, 0, 45))
        if i % 2 == 0:
            band(p, b, i * 45, 4.97, 1.21, 1.34, 0.39, 0, 6)
    p.path(
        b,
        *[(t, palm(rig, move, t)) for t in range(0, 9, 2)],
        (10, (0.62, 5.27, 1.52)),
        (12, (0.49, 4.95, 1.75)),
        *[(t, palm(rig, move, t)) for t in range(14, 23, 2)]
    )
    p.turn(
        b, (0, (11, 0, -9)), (6, (18, 17, -12)), (10, (-16, 133, 18)), (14, (8, 265, 5)), (20, (21, 307, -9))
    )
    p.size(b, (0, TINY), (4, 1.21), (8, 1.6), (10, 2.38), (14, 1.66), (18, 1.12), (22, TINY))
    # Fan is fixed from the first glint. The second, tapered ribbon follows
    # the leading edge of the sceptre on the opposite side of the sweep.
    for i in range(-3, 4):
        ang = i * 22.5
        if abs(i) < 3:
            band(p, "border", ang, 8, 3.18, 0.44, 0.24, 0.46, 8 + i % 2)
        else:
            s = 1 if i > 0 else -1
            p.box("border", (-7.08 * s, 0.46, -3.88), (0.24, 0.44, 1.29), 9, s * 67.5 - s * 90)
        band(
            p,
            "edge",
            ang,
            8,
            3.23 if abs(i) < 3 else 0.97,
            0.35 + 0.08 * (i + 3),
            0.22 + 0.12 * (i + 3),
            0,
            10 if i < 2 else 11,
        )
        band(p, "edge", ang, 7.35, 2.91 if abs(i) < 3 else 0.83, 0.21, 0.21, 0, 4 + i % 2)
        if abs(i) < 3:
            band(p, "flare", ang, 6.43, 2.44, 0.15, 0.57, -0.32, 6 if i % 2 else 5)
    for s in (-1, 1):
        for j in (1.5, 4, 6.5):
            p.box(
                "border",
                (-s * j * sin(radians(FAN)), 0.51, -j * cos(radians(FAN))),
                (2.54, 0.52, 0.18),
                7,
                -22.5 * s,
            )
        for j in range(3):
            p.slant(
                "sparks",
                (s * (3.78 + j * 1.6), j * 1.72 - 1, -7 + j * 1.39),
                (0.62, 0.62, 0.61),
                10,
                (0, 0, 45),
            )
            p.slant(
                "sparks",
                (s * (3.78 + j * 1.6), j * 1.72 - 1, -7 + j * 1.39),
                (0.16, 2.14, 0.21),
                11,
                (0, 0, s * 22.5),
            )
    p.path("border", (0, (0, 0, 0)))
    d = 2 * REACH
    p.size("border", (0, (d, 0.01, d)), (4, (d, 1.38, d)), (16, (d, 1.88, d)), (20, (d, 0.01, d)))
    for b, lag in (("edge", 0), ("flare", 2)):
        p.path(
            b, (0, (0, 2.86, 0)), (16 + lag, (0, 2.83, 0)), (18 + lag, (0, 2.24, 0)), (22 + lag, (0, 1.76, 0))
        )
        p.size(
            b,
            (0, TINY),
            (14 + lag, TINY),
            (16 + lag, (5.4, 1.45, 5.4)),
            (18 + lag, (d, 3.89, d)),
            (20 + lag, (d, 2.77, d)),
            (24 + lag, (d, 0.004, d)),
        )
        p.turn(b, (0, (0, -38, 0)), (14 + lag, (0, -38, 0)), (18 + lag, (-4, 0, 6)), (24 + lag, (8, 39, 13)))
    p.path("sparks", (0, (0, 1.6, 0)), (18, (0, 1.6, 0)), (22, (0, 2.32, 0)), (30, (0, 1.56, 0)))
    p.size("sparks", (0, TINY), (16, TINY), (18, 7.74), (22, 9.32), (30, (11, 0.002, 11)))
    p.save(
        30,
        palette="171026 231332 391246 6d194b b91e46 ed254e ff6549 b76727 e09724 ffcb36 fff28a ffffea".split(),
    )


def thrust():
    p = Shape(BOSS, "challengerjudgmentthrust")
    # A chequered piste. Point and counterweight converge, then shoot
    # straight through the two halves of a wax seal.
    for i in range(12):
        for s in (-1, 1):
            p.box("lane", (s * 3.91, 0.58, i * 2 - 11), (7.66, 0.48, 1.92), 1 if (i + s // 2) % 2 else 4)
    for s in (-1, 1):
        p.box("lane", (8 * s, 0.62, 0), (0.43, 0.71, 24.36), 10)
    p.path("lane", (0, (0, 0, LENGTH / 2)))
    p.size(
        "lane",
        (0, (2 * LANE, 0.002, 4)),
        (6, (2 * LANE, 1.05, 4)),
        (18, (2 * LANE, 1.75, 4)),
        (22, (2 * LANE, 0.002, 4)),
    )
    for b in ("blade", "hilt"):
        p.path(
            b,
            (0, (0, 2.4, 0.62)),
            (10, (0, 1.32, 1.66)),
            (16, (0, 1.63, 0.68)),
            (20, (0, 2.46, 4.45)),
            (24, (0, 2.47, 4.54)),
            (26, (0, 2.32, 4.71)),
        )
    for j in range(4):
        p.box("blade", (0, 0, -j * 3.51 - 1.79), (2.21 - j * 0.5, 1.43 - j * 0.26, 3.58), 5 + j % 2)
    p.box("blade", (0, 0.49, -5.23), (0.42, 0.56, 10.58), 11)
    p.size("blade", (0, TINY), (8, TINY), (12, 1.34), (16, 1.03), (20, 1.76), (24, 1.69), (26, TINY))
    p.turn("blade", (0, (0, 0, 0)), (16, (0, 0, 0)), (20, (0, 0, 87)), (26, (0, 0, 165)))
    b = "hilt"
    p.box(b, (0, 0, 3.59), (1.62, 1.73, 7.08), 2)
    for j in range(3):
        p.box(b, (0, 0, 1.32 + j * 1.85), (1.93, 1.97, 0.64), 9)
    p.box(b, (0, 0, 7.84), (3.61, 3.61, 3.21), 8)
    p.slant(b, (0, 0, 9.33), (2.58, 2.58, 1.38), 7, (0, 0, 45))
    p.box(b, (0, 0, 0), (10.18, 1.17, 1.82), 9)
    for s in (-1, 1):
        p.slant(b, (s * 5.31, 0, -1.46), (1.14, 1.27, 4.35), 10, (0, -45 * s, 0))
        p.slant(b, (s * 6.84, 0, -2.99), (1.58, 1.58, 1.91), 7, (0, 0, 45))
    p.size(b, (0, TINY), (6, TINY), (12, 2.01), (16, 1.41), (20, 1.92), (24, 1.7), (26, TINY))
    p.turn(b, (0, (0, 0, 20)), (14, (0, 0, 62)), (20, (0, 0, 3)), (26, (0, 0, -21)))
    for side, b in ((-1, "chip_l"), (1, "chip_r")):
        for j in range(-2, 3):
            w = 4.91 - abs(j) ** 2 * 0.6
            p.box(b, (-side * w / 2, 2 * j, 0), (w, 2, 1.62), 7 if abs(j) == 2 else 3)
            p.box(b, (-side * (w - 0.43), 2 * j, -0.76), (0.81, 1.85, 0.57), 8)
        p.box(b, (-side * 1.18, 0, -0.95), (0.72, 5.32, 0.54), 10)
        p.path(
            b,
            (0, (side * 0.73, 2.37, LENGTH)),
            (10, (side * 0.73, 2.37, LENGTH)),
            (18, (0, 2.45, LENGTH)),
            (20, (side * 0.46, 2.44, LENGTH)),
            (24, (side * 1.17, 2.76, 6.16)),
            (30, (side * 1.56, 0.35, 6.32)),
            (32, (side * 1.64, 0.12, 6.36)),
        )
        p.size(b, (0, TINY), (4, TINY), (10, 1.95), (18, 2.42), (20, 2.31), (24, 1.86), (30, 0.72), (32, TINY))
        p.turn(
            b,
            (0, (0, 0, 0)),
            (18, (0, 0, 0)),
            (24, (13, 62 * side, 64 * side)),
            (32, (61, 110 * side, 129 * side)),
        )
    for i in range(8):
        a = radians(45 * i)
        p.box("splinters", (6 * sin(a), 1.19 + 0.84 * (i % 4), 4 * cos(a)), (0.72, 0.87, 1.67), 7 + i % 3, 45)
    p.path("splinters", (0, (0, 2.39, LENGTH)), (20, (0, 2.39, LENGTH)), (32, (0, 0.05, LENGTH)))
    p.size("splinters", (0, TINY), (18, TINY), (20, 1.66), (24, 4.84), (34, (6, 0.002, 6)))
    p.save(
        34,
        palette="1a1025 27203b 36205b a31a48 7c70b4 85d5e8 d6fbff eb3a50 a96020 f99c29 ffdd73 fff9e3".split(),
    )


def scales():
    p = Shape(BOSS, "challengerscale")
    x, z = PAN
    # Seven-block yoke. Suspension points travel with the rotating beam.
    b = "yoke"
    p.box(b, (0, 0, 0), (28, 0.87, 1.27), 8)
    p.box(b, (0, 0.29, -0.64), (27, 0.28, 0.26), 10)
    for s in (-1, 1):
        p.slant(b, (s * 12, 0, 0), (2.26, 2.26, 2.16), 9, (0, 0, 45))
        p.slant(b, (s * 12, 0, -1.17), (1.14, 1.14, 0.73), 5 if s > 0 else 3, (0, 0, 45))
        p.slant(b, (s * 1.11, 2.59, 0), (0.51, 4.92, 0.64), 9, (0, 0, s * 22.5))
    p.slant(b, (0, 0, -0.4), (3.45, 3.45, 2.18), 1, (0, 0, 45))
    p.slant(b, (0, 0, -1.66), (2.47, 2.47, 0.63), 10, (0, 0, 45))
    p.slant(b, (0, 0, -2.02), (1.49, 1.49, 0.53), 7, (0, 0, 45))
    poses = [
        (0, 0, 3.91),
        (4, 0, 3.91),
        (10, -9, 4.61),
        (14, 4, 4.77),
        (18, 21, 4.73),
        (22, -30, 4.11),
        (24, -28, 4.15),
        (28, -24, 4.34),
        (34, 7, 4.46),
        (38, -3, 4.63),
        (42, 0, 4.7),
        (46, 0, 5.32),
    ]
    p.path(b, *[(t, (0, y, z)) for t, a, y in poses])
    # Telescope the beam as it tilts, so both chains stay vertical above the marks.
    p.turn(b, *[(t, (0, 0, degrees(atan(sin(radians(a)))))) for t, a, y in poses])
    p.size(
        b,
        (0, TINY),
        (4, (4, 0.18, 4)),
        *[(t, (4 * hypot(1, sin(radians(a))), 4, 4)) for t, a, y in poses[2:-1]],
        (46, (4, 0.002, 4))
    )
    for s, b, mark, tone in ((-1, "loaded", "red", 5), (1, "empty", "safe", 3)):
        for j in (-1, 1):
            p.box(mark, (j * 8, 0.5, 0), (0.56, 0.82, 16.48), tone)
            p.box(mark, (0, 0.5, j * 8), (15.88, 0.82, 0.56), tone)
            if s < 0:
                p.box(mark, (0, 0.46 + 0.13 * j, 0), (1.1, 0.48, 12), 6, j * 45)
            else:
                p.box(mark, (2 * j, 0.48, 0), (0.76, 0.6, 5.46), 4, j * 45)
        p.path(mark, (0, (-s * x, 0, z)))
        d = 2 * HALF
        p.size(
            mark,
            (0, (d, 0.01, d)),
            (6, (d, 1, d)),
            (18, (d, 1.66, d)),
            (22, (d, 2.9, d)),
            (24 if s < 0 else 28, (d, 0.01, d)),
        )
        # The chain branches over a square tray. One carries an iron weight.
        p.box(b, (0, 0.61, 0), (11.98, 1.21, 11.98), 1)
        p.box(b, (0, 1.31, 0), (11.82, 0.33, 11.82), tone)
        for j in (-1, 1):
            p.box(b, (j * 5.71, 1.49, 0), (0.52, 0.92, 11.87), 9)
            p.box(b, (0, 1.49, j * 5.71), (10.97, 0.92, 0.56), 10)
            p.slant(b, (j * 3.06, 4.1, 0), (0.46, 7.97, 0.52), 8, (0, 0, j * 45))
            p.slant(b, (0, 4.1, j * 3.06), (0.52, 7.97, 0.46), 9, (-j * 45, 0, 0))
        for j in range(4):
            p.box(
                b, (0, 7.2 + j * 0.91, 0), (1.17 if j % 2 else 0.42, 1.29, 0.52 if j % 2 else 1.16), 8 + j % 2
            )
        if s < 0:
            p.box(b, (0, 2.8, 0), (7.16, 2.75, 7.15), 0)
            p.box(b, (0, 4.34, 0), (5.87, 1.22, 5.87), 1)
            p.box(b, (0, 5.71, 0), (2.14, 1.88, 2.19), 7)
            p.slant(b, (0, 2.87, -3.71), (1.73, 1.73, 0.59), 6, (0, 0, 45))
        p.path(b, *[(t, (-s * x, y - 2.59 + s * x * sin(radians(a)), z)) for t, a, y in poses])
        p.size(b, (0, TINY), (4, TINY), (10, 4), (40, 4), (46, TINY))
    for j in range(8):
        band(p, "cracks", 45 * j, 5.89, 0.54, 1.27, 3.42, 1, 5 + j % 2)
    p.path("cracks", (0, (x, 0, z)))
    p.size(
        "cracks",
        (0, TINY),
        (20, TINY),
        (22, (3.41, 2.17, 3.41)),
        (26, (4.15, 5.7, 4.15)),
        (32, (4.74, 0.002, 4.74)),
    )
    p.save(
        46,
        palette="160e26 342036 245451 26d89a acffcd e32042 ff8052 923441 b46a24 f2a134 ffdb7c ffffe8".split(),
    )


def duel():
    p = Shape(BOSS, "challengerduel")
    # Three concentric open bands. The outer two delineate damage. The
    # raised cord, stakes and pennants pass between them, through each stop.
    timeline = [(0, 0), (12, 0), (24, 0), (28, 0), (34, 1), (36, 1), (42, 2), (44, 2), (46, 2), (50, 2)]

    def radii(index):
        _, lo, hi = WAVES[index]
        return lo, (lo + hi) / 2, hi

    for b, k, tone in (("outer", 2, 5), ("inner", 0, 7), ("ropes", 1, 8)):
        for i in range(2, 15):
            band(p, b, i * 22.5, 8, 3.18, 0.68, 0.21, 0.41 if k != 1 else 5.61, tone + i % 2)
            if k == 1 and i % 3 == 2:
                band(p, b, i * 22.5, 8, 0.44, 8.74, 0.45, 4.4, 1)
                band(p, b, i * 22.5, 8, 0.91, 1.29, 0.94, 8.49, 9)
                band(p, b, i * 22.5, 8, 2.57, 2.69, 0.21, 7.12, 4)
        p.path(b, (0, (0, 0, 0)))
        levels = [
            0.002,
            0.17 if k == 1 else 1.54,
            2.34 if k == 1 else 1.68,
            3.45,
            1.96,
            3.52,
            1.47,
            3.77,
            1.69,
            0.002,
        ]
        p.size(
            b,
            *[
                (t, (2 * radii(i)[k], levels[j], 2 * radii(i)[k]))
                for j, (t, i) in enumerate(timeline)
                if t <= (50 if k == 1 else 46)
            ]
        )
    for s, b in ((-1, "ivory_l"), (1, "ivory_r")):
        p.box(b, (0, 6.51, 0), (0.68, 12.88, 0.66), 8)
        p.box(b, (0, 0.75, 0), (2.78, 1.45, 2.74), 1)
        p.box(b, (0, 12.93, 0), (1.42, 1.61, 1.42), 10, 45)
        p.box(b, (-s * 2.56, 10.5, 0), (4.87, 3.82, 0.39), 11)
        p.box(b, (-s * 5.31, 11.01, 0.42), (1.43, 3.32, 0.4), 10)
        p.slant(b, (-s * 2.72, 10.59, -0.28), (1.53, 1.53, 0.32), 3, (0, 0, 45))
        p.box(b, (-s * 2.84, 8.54, 0), (5.27, 0.43, 0.47), 9)
        p.path(b, *[(t, (s * GATE, 0, (radii(i)[1] ** 2 - GATE**2) ** 0.5)) for t, i in timeline])
        p.turn(
            b,
            (0, (0, 0, 0)),
            (18, (0, s * 24, 0)),
            (28, (0, 0, 0)),
            (36, (0, s * 12, 0)),
            (44, (0, s * 16, 0)),
            (54, (0, s * 36, 0)),
        )
        p.size(
            b,
            (0, TINY),
            (4, TINY),
            (10, (2.9, 4.29, 2.9)),
            (16, 3.51),
            (28, 3.72),
            (36, 3.48),
            (44, 3.21),
            (52, 2.96),
            (56, TINY),
        )
        # Bridge the cut ends to the flagstaff while preserving the lane.
        p.box(b, (-s * 3.22, 4.78, 1.16), (6.51, 0.58, 0.49), 9, 22.5 * s)
        p.box(b, (-s * 3.22, 1.42, 1.16), (6.51, 0.39, 0.42), 5, 22.5 * s)
        p.box("aisle", (s * 8, 0.71, 0), (0.29, 1.18, 16.1), 3)
        for j in (-3.8, 1.36):
            p.box("aisle", (s * 1.47, 0.54, j), (0.66, 0.77, 4.16), 11, -s * 45)
    p.path("aisle", (0, (0, 0, 3.83)))
    p.size(
        "aisle",
        (0, (2 * GATE, 0.002, 4.3)),
        (6, (2 * GATE, 0.94, 4.3)),
        (44, (2 * GATE, 1.46, 4.3)),
        (52, (2 * GATE, 0.002, 4.3)),
    )
    p.save(
        56,
        palette="0b0c24 251c39 106073 4affd2 94173b d01b4e fd4762 ff9946 c1722c ffd467 d4fff9 fffef5".split(),
    )
