"""Hand-set Royal Guard heraldry, animated in the locked cast frame."""

from math import atan2, degrees, hypot, sin, cos, radians
from pathlib import Path
import sys

from cast_shape import Shape, TINY

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from v5_guard import THRUST, STEPS, FRONT, ROWS, STANDARD, point, weapon
from v5_cast_rigs import cast_rig, ALL_V5_MOVES

BOSS = "royal_guard"


def thrust():
    rig = cast_rig(BOSS)
    m = ALL_V5_MOVES[BOSS][0]
    p = Shape(BOSS, m.key)
    # A split blue runway with a long, pointed arrow at the last sample.
    p.path("lane", (0, (0, 0, 3.25)))
    for s in (-1, 1):
        for j in range(5):
            p.box("lane", (s * 3.36, 0.59, 10 - j * 5), (0.45, 0.7, 4.22), 5 + j % 2)
        for z in (7, 2, -3, -8):
            p.box("lane", (s * 1.1, 0.64, z), (0.61, 0.8, 2.91), 10, 45 * s)
        p.box("lane", (s * 1.52, 0.82, -11.65), (0.62, 0.83, 4.18), 7, 45 * s)
    p.size(
        "lane", (0, (3, 0.05, 3)), (6, (3, 0.83, 3)), (12, (3, 1.37, 3)), (16, (3, 2.6, 3)), (18, (3, 0.01, 3))
    )
    # Blue steel socket slides over the actual lance point. The paired
    # vanes snap outward as the blade clears the end of its scabbard.
    for z, w, h, d, tone in (
        (4, 3, 3, 8, 1),
        (7.5, 4.2, 4.2, 1.3, 8),
        (6.9, 4, 4, 1, 10),
        (1, 3.3, 3.3, 2, 9),
        (-1, 2.3, 2.3, 3, 6),
        (-3, 1, 1, 2.4, 7),
    ):
        p.box("collar", (0, 0, z), (w, h, d), tone)
    for s, b in ((1, "plume_l"), (-1, "plume_r")):
        p.box("collar", (s * 1.55, 0, 4), (1, 1.5, 4.4), 5)
        for i in range(3):
            p.box(
                b, (s * (2.6 + i * 1.67), 0, 3.6 + i * 2), (1.68, 0.94, 8.7 - i * 1.52), [3, 4, 6][i], s * 22.5
            )
            p.box(
                b,
                (s * (2.6 + i * 1.67), 0.59, 3.6 + i * 2),
                (0.54, 0.35, 8.3 - i * 1.52),
                [9, 6, 7][i],
                s * 22.5,
            )
        p.box(b, (s * 4.5, 0, 4.7), (1.17, 2.1, 9.4), 8, s * 45)
        p.box(b, (s * 4.5, 1.09, 4.7), (0.65, 0.45, 9.1), 10, s * 45)
        p.size(
            b, (0, TINY), (10, TINY), (14, (0.43, 0.75, 0.9)), (16, 1.48), (20, (1.02, 0.94, 1.3)), (24, TINY)
        )
    p.size("collar", (0, TINY), (6, TINY), (12, 1.12), (16, 1.45), (20, 1.35), (26, TINY))
    centers = []
    axes = []
    for t in range(0, 27, 2):
        centers.append((t, point(rig, m, t)))
        x, y, z = weapon(rig, m, t)[:3, 1]
        axes.append((t, (degrees(atan2(y, hypot(x, z))), degrees(atan2(x, z)), 0)))
    for b in ("collar", "plume_l", "plume_r"):
        p.path(b, *centers)
        p.turn(b, *axes)
    end = point(rig, m, 16)
    p.path("flash", (0, end))
    for i in range(8):
        angle = i * 45
        p.slant(
            "flash",
            (sin(radians(angle)) * 5, cos(radians(angle)) * 5, -2),
            (0.62, 4.1 if i % 2 else 2.6, 0.9) if i % 4 != 2 else (2.6, 0.62, 0.9),
            11 if i % 2 else 6,
            (0, 0, -angle + round(angle / 90) * 90),
        )
    p.size("flash", (0, TINY), (14, TINY), (16, 1.38), (18, 1.96), (22, TINY))
    for i in range(9):
        a = radians(i * 40)
        p.box("trails", (sin(a) * 4, cos(a) * 4, 2.3 + i % 3), (0.35, 0.44, 4.1 + i % 4), [5, 7, 10][i % 3])
    p.path("trails", (0, (0, 1.32, 2)), (12, (0, 1.32, 2)), (16, end), (24, (0, 1.18, 5.7)))
    p.size("trails", (0, TINY), (12, TINY), (16, (1.88, 1.9, 3.36)), (20, (2.64, 2.7, 1.53)), (28, TINY))
    p.save(
        28,
        palette="0d1533 192953 2c4888 1c429f 1a7cea 45b9ff 88edff eeffff 995032 d98b24 ffd855 fff6cc".split(),
    )


def wall():
    p = Shape(BOSS, "guardphalanxwall")
    # Three advance orders incised across the floor. Their parallel
    # chevrons remain fixed even as the shields lock into each new line.
    for _, z in STEPS:
        for s in (-1, 1):
            p.box("orders", (s * 6.8, 0.46, (3.5 - z) * 5), (11.5, 0.55, 0.52), 6)
            p.box("orders", (s * 11.5, 0.56, (3.5 - z) * 5 + 1.23), (0.83, 0.65, 3.62), 10, s * 22.5)
            p.box("orders", (s * 1.22, 0.66, (3.5 - z) * 5), (0.67, 0.73, 3.46), 11, s * 45)
    p.path("orders", (0, (0, 0, 3.5)))
    p.size(
        "orders",
        (0, (3.2, 0.03, 3.2)),
        (8, (3.2, 0.8, 3.2)),
        (18, (3.2, 1.42, 3.2)),
        (32, (3.2, 1.6, 3.2)),
        (34, (3.2, 0.01, 3.2)),
    )
    # Center escutcheon and a three-pointed crown with a sapphire.
    p.box("crown", (0, 0, 0), (13, 17, 2.8), 1)
    p.box("crown", (0, 0.4, -1.45), (11.7, 14.8, 1), 2)
    p.box("crown", (0, -8, 0), (8.2, 3, 2), 8)
    p.box("crown", (0, 8.4, 0), (14.45, 1.36, 3.5), 9)
    p.box("crown", (0, 0, -2.28), (8, 1.5, 0.8), 9)
    for i in (-1, 0, 1):
        p.box("crown", (3.4 * i, 2, -2.35), (1.45, 4.2 - i * i, 1.24), 10)
        p.slant("crown", (3.4 * i, 4.5 - i * i, -2.36), (1.75, 1.75, 1.21), 11, (0, 0, 45))
    p.slant("crown", (0, -3.8, -2.11), (4, 4, 1), 9, (0, 0, 45))
    p.slant("crown", (0, -3.8, -2.76), (2.72, 2.72, 1), 6, (0, 0, 45))
    for s, b in ((1, "rampart_l"), (-1, "rampart_r")):
        # Hinge on the inner edge. Each blade of the wing points outward.
        p.box(b, (s * 6.25, 0, 0), (12.3, 15.3, 2.44), 1)
        p.box(b, (s * 6.25, 0.1, -1.22), (10.75, 13.1, 0.97), 3)
        p.box(b, (s * 6.25, 7.47, 0), (12.6, 1.44, 2.93), 9)
        p.box(b, (s * 11.89, 0, 0), (1.31, 15.3, 3.14), 8)
        p.box(b, (s * 0.52, -0.34, 0), (1.51, 16.7, 3.6), 0)
        for j in range(3):
            p.slant(
                b,
                (s * (6.3 - j * 0.6), 3 - j * 3, -2.1),
                (9.3 - j * 1.5, 1.7, 1.06),
                [11, 10, 9][j],
                (0, 0, s * 22.5),
            )
            p.box(b, (s * 11.81, 5.84 - j * 5.84, -1.66), (1, 1, 1), 11)
        for y in (-5, 5):
            p.box("locks", (s * 6.91, y, -1.82), (3.1, 1.63, 1.46), 9)
            p.box("locks", (s * 6.91, y, -2.74), (1.36, 1.36, 0.88), 6)
        p.turn(
            b,
            (0, (0, -s * 84, 0)),
            (10, (0, -s * 84, 0)),
            (16, (0, -s * 41, 0)),
            (20, (0, 0, 0)),
            (32, (0, 0, 0)),
            (36, (0, s * 24, 0)),
            (42, (0, s * 85, 0)),
        )
    advance = [
        (0, 1.24),
        (10, 1.24),
        (16, 1.67),
        (18, 1.74),
        (20, 2),
        (24, 2.38),
        (26, 3.5),
        (30, 3.87),
        (32, 5),
        (36, 5),
        (44, 5),
    ]
    for b, offset in (("crown", 0), ("locks", 0), ("rampart_l", -0.84), ("rampart_r", 0.84)):
        p.path(b, *[(t, (offset, 1.34, z)) for t, z in advance])
        if b == "locks":
            p.size(b, (0, TINY), (16, TINY), (20, 2), (32, 2), (38, TINY))
        elif b == "crown":
            p.size(b, (0, TINY), (4, TINY), (10, 1.65), (16, 2), (34, 2), (40, (2, 0.42, 2)), (44, TINY))
        else:
            p.size(b, (0, TINY), (8, TINY), (14, 1.95), (20, 2.06), (34, 2.06), (42, TINY))
    for i in range(9):
        p.slant(
            "grit",
            ((i - 4) * 2.4, 1.06 + (i % 3), -1.83 + i % 2),
            (0.77, 1.7, 0.78),
            [7, 9, 10][i % 3],
            (0, 0, 45),
        )
    p.path("grit", *[(t, (0, 0.05, z)) for t, z in advance])
    p.size(
        "grit",
        (0, TINY),
        *[(t + dt, val) for t, _ in STEPS for dt, val in [(-2, TINY), (0, (3.75, 3, 2)), (2, (4, 0.78, 2))]],
        (38, TINY)
    )
    p.save(
        46,
        palette="0b1223 11264b 142f6d 164e91 126fa6 368de8 63e7ff 6c584d 9e5325 d38c28 ffcd53 fff2af".split(),
    )


def banner():
    p = Shape(BOSS, "guardbannerpin")
    rig = cast_rig(BOSS)
    m = ALL_V5_MOVES[BOSS][2]
    # A folded red standard leaves the spear in a high arc. The shaft is
    # telescopic. Cloth and swallowtails continue to billow after it lands.
    for axis in ((10, 0.56, 1.47), (1.46, 0.6, 10)):
        p.box("cross", (0, 0.62, 0), axis, 10)
    for s in (-1, 1):
        for k in (-1, 1):
            p.box("cross", (s * 3.76, 0.52, k * 3.76), (2.5, 0.76, 0.87), 11, 45 * s * k)
    p.path("cross", (0, (0, 0, STANDARD)))
    p.size("cross", (0, 0.1), (6, 2.27), (16, 1.71), (20, 2.44), (22, TINY))
    p.turn("cross", (0, (0, -90, 0)), (10, (0, 0, 0)))
    for y, w, h, tone in (
        (4.4, 1.18, 8.8, 1),
        (10.6, 0.83, 6.6, 8),
        (0.83, 2.18, 1.36, 9),
        (2.12, 1.65, 0.95, 8),
        (8.4, 1.63, 0.95, 10),
        (13.62, 1.77, 0.9, 9),
        (14.34, 1.21, 0.73, 11),
    ):
        p.box("pole", (0, y, 0), (w, h, w), tone)
    p.slant("pole", (0, 15.32, 0), (1.17, 1.17, 1), 10, (0, 0, 45))
    p.box("pole", (0, 13.1, 0), (3.6, 0.49, 0.53), 10)
    p.box("silk", (3.23, 9.91, 0), (5.94, 5.41, 0.41), 3)
    p.box("silk", (3.24, 10, 0), (5.96, 4.22, 0.53), 5)
    p.box("silk", (3.21, 12.51, 0), (5.97, 0.43, 0.58), 9)
    p.box("silk", (3.21, 7.34, 0), (5.97, 0.46, 0.56), 8)
    p.slant("silk", (3.25, 10, 0.02), (2.85, 2.85, 0.65), 9, (0, 0, 45))
    p.slant("silk", (3.25, 10, 0.02), (2.04, 2.04, 0.73), 2, (0, 0, 45))
    p.box("silk", (3.25, 10, 0), (0.61, 2.36, 0.93), 11)
    p.box("silk", (3.25, 10, 0), (1.62, 0.53, 0.97), 11)
    for s in (-1, 1):
        for i in range(3):
            p.box(
                "swallow",
                (0.7 + i * 1.35, 10 + s * (1.07 + i * 0.39), 0),
                (1.41, 2.41 - i * 0.71, 0.48),
                4 + i,
            )
        p.box("swallow", (2.05, 10 + s * 2.43, 0), (4.1, 0.42, 0.57), 10)
    p.box("swallow", (0.58, 10, 0), (1.35, 1, 0.46), 4)
    # The silk panels share their seam, so a late gust cannot open a gap.
    dock = point(rig, m, 12)
    # Tick, foot, height, cloth angle, spread, trailing fold.
    flight = [
        (0, dock, 0.002, 0, 0.002, 0),
        (10, point(rig, m, 10), 0.002, 0, 0.002, 0),
        (12, dock, 0.53, 0, 0.003, 0),
        (14, (0, 5.96, 5.52), 1.15, 0, 0.12, 0),
        (16, (0, 4.36, STANDARD), 2.61, 0, 0.28, 0),
        (18, (0, 2.17, STANDARD), 3.59, 4, 1.24, 23),
        (20, (0, 0, STANDARD), 3.97, 13, 2.78, 14),
        (22, (0, 0, STANDARD), 4.18, 25, 3.82, -24),
        (24, (0, 0, STANDARD), 4, -12, 4.1, 31),
        (26, (0, 0, STANDARD), 4, 3, 4.12, 6),
        (28, (0, 0, STANDARD), 4, 18, 4.14, -18),
        (30, (0, 0, STANDARD), 4, 12, 4.03, 2),
        (32, (0, 0, STANDARD), 4, 6, 3.92, 21),
        (34, (0, 0, STANDARD), 3.99, 15, 3.77, 0),
        (36, (0, 0, STANDARD), 3.97, 24, 3.61, -22),
        (38, (0, 0, STANDARD), 3.91, 10, 2.44, 1),
        (40, (0, 0, STANDARD), 3.8, -4, 1.24, 24),
        (42, (0, 0, STANDARD), 3.7, 5, 0.002, 0),
        (44, (0, 0, STANDARD), 2.64, 11, 0.002, 0),
        (48, (0, 0, STANDARD), 0.002, 0, 0.002, 0),
    ]
    for b in ("pole", "silk", "swallow"):
        paths = []
        sizes = []
        angles = []
        for t, pos, h, yaw, spread, fold in flight:
            x, y, z = pos
            if b != "pole":
                yaw -= 37
            if b == "swallow":
                x -= 6.12 * spread * cos(radians(yaw)) / 16
                z += 6.12 * spread * sin(radians(yaw)) / 16
                yaw += fold
            sizes.append((t, h if b == "pole" else (spread, h, min(h, spread * 3))))
            paths.append((t, (x, y, z)))
            angles.append((t, (0, yaw, 0)))
        p.path(b, *paths)
        p.size(b, *sizes)
        p.turn(b, *angles)
    # The wedge broadens back toward its owner. The long tip at the
    # flag remains clear behind the standard, including at ground level.
    mid = 3.25
    p.path("border", (0, (0, 0, mid)))
    for s in (-1, 1):
        for i, (z, w) in enumerate(ROWS):
            p.box(
                "border",
                (s * (w + 0.56) * 4, 0.51, (mid - z) * 4),
                (0.46, 0.72, 3.21),
                7 if i % 2 else 9,
                -s * 22.5,
            )
        p.box("border", (s * 5.13, 0.5, 9.33), (9.9, 0.68, 0.49), 7)
    for z in (-6, 0, 6):
        for s in (-1, 1):
            p.box("border", (s * 1.28, 0.64, z), (0.75, 0.92, 3.28), 11, -s * 45)
    p.size(
        "border",
        (0, (4, 0.01, 4)),
        (8, (4, 0.69, 4)),
        (16, (4, 1.5, 4)),
        (22, (4, 2.48, 4)),
        (26, (4, 0.02, 4)),
    )
    # A fan of gilded red pikes erupts in reverse, with long blades on
    # the leading edge and a short rear rank at the pole.
    for i, (z, w) in enumerate(ROWS):
        for x in (0,) if not w else (-w, w):
            y = 2.62 + i * 0.24
            p.slant("salvo", (-x * 4, y * 0.5 + 0.11, (mid - z) * 4), (1.04, y, 1.03), 3 + i % 3, (22.5, 0, 0))
            p.slant(
                "salvo", (-x * 4, y, (mid - z) * 4 + 0.65), (0.69, 1.41, 0.69), 10 if i % 2 else 9, (22.5, 0, 0)
            )
    p.path("salvo", (0, (0, 0, 5)), (20, (0, 0, 5)), (22, (0, 0, 4.25)), (24, (0, 0, mid)))
    p.size(
        "salvo",
        (0, TINY),
        (20, TINY),
        (22, (1.9, 2.1, 1.9)),
        (24, (4, 5.7, 4)),
        (26, (4, 4.8, 4)),
        (30, (4, 1.52, 4)),
        (34, (4, 0.002, 4)),
    )
    p.save(
        48,
        palette="1b1434 393048 312567 6f1730 a71232 d9223e f74b43 ff6933 b6692a f9a12e ffda65 fff8d1".split(),
    )
