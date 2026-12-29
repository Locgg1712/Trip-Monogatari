"""Forsaken 066–068. Hand-authored props using the combat coordinates."""

from pathlib import Path
import sys
from math import sin, cos, radians, degrees, atan2, hypot
from cast_shape import Shape, TINY

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from v5_forsaken import ECHO, ECHO_RADIUS, BELL, BELL_RADIUS, BURIAL, BURIAL_RADIUS


def echo():
    p = Shape("forsaken", "forsakenecho")
    palette = [
        "13152c",
        "29375a",
        "405e8a",
        "437aea",
        "4ebcfe",
        "75f3ff",
        "eaffff",
        "983729",
        "e56c1e",
        "ffbf4d",
        "fff3ba",
        "aa84fd",
    ]
    # A split crystal with an angled reflecting facet, hinged in a blue steel frame.
    p.path("prism", (0, (0, 0, 9)))
    p.turn("prism", (0, (0, 65, 0)), (12, (0, 22, 0)), (20, (0, -28, 0)), (24, (0, 12, 0)), (34, (0, 30, 0)))
    p.size(
        "prism",
        (0, TINY),
        (6, (1, 0.38, 1)),
        (14, 1.8),
        (18, 1.55),
        (20, 2.05),
        (24, 1.6),
        (32, 1.55),
        (38, TINY),
    )
    p.box("prism", (0, 1, 0), (12, 2, 6), 1)
    p.box("prism", (0, 9, 0), (7, 14, 2), 3)
    p.box("prism", (0, 10, -1.25), (4, 12, 1), 4)
    p.slant("prism", (0, 10, -2), (1, 9, 1), 6, (0, 0, 22.5))
    for s in (-1, 1):
        p.box("prism", (s * 4.6, 10, 0), (2, 16, 4), 2)
        p.slant("prism", (s * 3.4, 18, 0), (1.8, 5, 2), 5, (0, 0, s * 45))
        p.box("prism", (s * 5, 5, -1.5), (3, 2, 2), 9)
        p.slant("prism", (s * 5.7, 11, 0), (0.6, 6, 2.2), 6, (22.5, 0, 0))
        p.slant("prism", (s * 5.7, 15, 0), (0.6, 2, 2), 9, (45, 0, 0))
    # Four separate impact zones. Draw corner chevrons instead of marking a
    # continuous line as damaging. A resonating shaft lights both end points.
    for j, ((t, points), marks, shaft) in enumerate(zip(ECHO, ("blue", "gold"), ("outward", "ricochet"))):
        (x, z), (x2, z2) = points
        mx, mz = (x + x2) / 2, (z + z2) / 2
        p.path(marks, (0, (mx, 0, mz)))
        p.size(marks, (0, (4, 0.06, 4)), (6 + j * 10, (4, 1, 4)), (t, (4, 2.2, 4)), (t + 4, (4, 0.02, 4)))
        for cx, cz in points:
            for deg in (45, 135, 225, 315):
                a = radians(deg)
                xx, zz = -4 * (cx - mx) + 4 * ECHO_RADIUS * sin(a), -4 * (cz - mz) + 4 * ECHO_RADIUS * cos(a)
                p.box(marks, (xx, 0.45, zz), (2.7, 0.7, 0.6), 9 if j else 5, deg % 180 - 90)
            p.box(marks, (-4 * (cx - mx), 0.4, -4 * (cz - mz)), (1.3, 0.6, 1.3), 10 if j else 6, 45)
        yaw = degrees(atan2(x2 - x, z2 - z))
        p.path(shaft, (0, (mx, 1, mz)))
        p.turn(shaft, (0, (0, yaw, 0)))
        length = hypot(x2 - x, z2 - z)
        p.size(
            shaft,
            (0, TINY),
            (t - 6, TINY),
            (t - 2, (0.32, 0.32, length)),
            (t, (3.1, 3.1, length)),
            (t + 4, (0.02, 0.02, length)),
        )
        p.box(shaft, (0, 0, 0), (1.3, 1.3, 16), 10 if j else 6)
        for i in (-1, 1):
            p.box(shaft, (i * 1.25, 0, 0), (0.6, 0.6, 15), 8 if j else 3)
            for side in (-1, 1):
                p.box(shaft, (0, side * 2, i * 8), (0.84, 4.4, 0.65), 9 if j else 5)
                p.slant(shaft, (side * 2, 0, i * 8), (0.78, 4, 0.6), 10 if j else 4, (0, 0, 45 * side))
    # The projectile travels once, then redirects through the second pair.
    for i in range(4):
        a = radians(i * 90)
        p.box("shuttle", (4 * sin(a), 4 * cos(a), 2), (1.6, 1.6, 7 + i), 5 if i % 2 else 9)
        p.box("shuttle", (4 * sin(a), 4 * cos(a), 7 + i / 2), (0.7, 0.7, 2), 11)
    p.box("shuttle", (0, 0, 0), (4, 4, 11), 6)
    p.box("shuttle", (0, 0, -6), (2, 2, 3), 10)
    p.path(
        "shuttle",
        (0, (0, 3.5, 0.5)),
        (14, (0, 3.5, 0.5)),
        (16, (0, 2.35, 2.7)),
        (18, (0, 1, 5)),
        (20, (0, 1, 9)),
        (22, (0, 1.12, 9)),
        (26, (3, 1, 7)),
        (30, (6, 1, 5)),
        (34, (6, 1.4, 5)),
    )
    p.size(
        "shuttle",
        (0, TINY),
        (10, 0.43),
        (14, 1.05),
        (18, 1.25),
        (20, 0.52),
        (22, 1.45),
        (26, 1.05),
        (30, 1.58),
        (34, TINY),
    )
    p.turn(
        "shuttle",
        (0, (-27, 0, -45)),
        (14, (-27, 0, 0)),
        (20, (0, 0, 15)),
        (22, (0, 123.69, 0)),
        (30, (0, 123.69, 90)),
    )
    p.save(38, palette=palette)


def bell():
    p = Shape("forsaken", "forsakenbell")
    palette = [
        "1a1426",
        "423646",
        "77676a",
        "a49b95",
        "41302c",
        "87421c",
        "c57327",
        "ffd468",
        "fff2b6",
        "e64922",
        "fffce9",
        "b93335",
    ]
    x, z = BELL
    # Pivot at the crown of each cast bell. Both descend at first.
    for name, s in (("bronze", 1), ("husk", -1)):
        live = s == 1
        brass, edge, band = (6, 7, 5) if live else (2, 3, 1)
        p.path(
            name,
            (0, (s * x, 6, z)),
            (6, (s * x, 4.7, z)),
            (12, (s * x, 3.85, z)),
            (32, (s * x, 3.85, z)),
            (42, (s * x, 4.25, z)),
            (50, (s * x, 5.35, z)),
        )
        p.size(name, (0, TINY), (6, 1.32), (12, 2.08), (40, 2.08), (50, TINY))
        p.box(name, (0, 2, 0), (1.65, 5, 1.65), edge)
        p.box(name, (0, 0, 0), (7, 2, 6), band)
        p.box(name, (0, -1.5, 0), (10, 2, 9), edge)
        p.box(name, (0, -5.7, 0), (11, 7, 10), brass)
        p.box(name, (0, -8.6, 0), (12.6, 3, 11.6), band)
        p.box(name, (0, -10.7, 0), (14, 2, 13), brass)
        p.box(name, (0, -11.8, 0), (15, 1.45, 14), edge)
        p.box(name, (0, -12.5, 0), (12, 0.65, 11), 0)
        for side in (-1, 1):
            p.box(name, (side * 4, -5.3, -5.1), (0.9, 5, 0.7), edge)
            p.box(name, (side * 6, -10.6, -6.5), (1, 1, 0.7), band)
            p.box(name, (5.62 * side, -5.7, 0), (0.6, 3, 2), edge)
        if live:
            p.slant(name, (0, -5.5, -5.3), (3.6, 3.6, 1), 5, (0, 0, 45))
            p.slant(name, (0, -5.5, -5.9), (2, 2, 0.5), 8, (0, 0, 45))
            p.box(name, (0, -10.5, -6.5), (6, 0.65, 0.5), 8)
        else:
            for y, xx, ang in [(-3.6, 1, 45), (-6, 1, -45), (-8.6, 0.5, 45), (-11.2, 0.4, -45)]:
                p.slant(name, (xx, y, y / 5 - 4.95), (1.3, 4, 1.35), 0, (0, 0, ang))
    p.turn("husk", (0, (0, -7, 5)), (12, (0, -7, 0)))
    p.turn(
        "bronze",
        (0, (0, 11, 0)),
        (10, (0, 11, 5)),
        (16, (0, 11, -13)),
        (24, (0, 11, 23)),
        (28, (0, 11, -17)),
        (36, (0, 11, 8)),
        (44, (0, 11, -3)),
        (48, (0, 11, 0)),
    )
    # Gold counterweight drops clear of the lip, then swings across it once.
    p.path("pendulum", (0, (x, 3.85, z)), (12, (x, 3.85, z)), (32, (x, 3.85, z)), (42, (x, 4.25, z)))
    p.size("pendulum", (0, TINY), (10, TINY), (14, (2, 1.4, 2)), (18, 2), (26, 2.22), (32, 2), (40, TINY))
    p.turn(
        "pendulum",
        (0, (0, 11, 0)),
        (16, (0, 11, 4)),
        (24, (0, 11, 13)),
        (26, (0, 11, 15)),
        (32, (0, 11, -17)),
        (40, (0, 11, 4)),
    )
    p.box("pendulum", (0, -8, 0), (1.25, 16, 1.25), 4)
    p.box("pendulum", (0, -15, 0), (4, 2, 4), 6)
    p.box("pendulum", (0, -17, 0), (5, 3, 5), 7)
    p.box("pendulum", (0, -17, -2.6), (2, 2, 0.5), 10)
    p.box("pendulum", (0, -19.5, 0), (1.8, 2, 1.8), 9)
    # Keep all local cube coordinates within the Java item model limits.
    # Compensate on the bone so its world swing and pivot stay unchanged.
    for cube in p.parts:
        if cube["name"].startswith("pendulum_"):
            for key in ("from", "to", "origin"):
                cube[key][1] *= 0.75
    for key in p.keys["pendulum"]:
        if key["channel"] == "scale":
            dp = key["data_points"][0]
            dp["y"] = str(float(dp["y"]) / 0.75)
    # Split brackets leave a sightline to the shoulders between both bells.
    p.path(
        "yoke",
        (0, (0, 6.35, z)),
        (6, (0, 5.05, z)),
        (12, (0, 4.27, z)),
        (32, (0, 4.27, z)),
        (42, (0, 4.67, z)),
        (50, (0, 5.77, z)),
    )
    p.size("yoke", (0, (8, 0.01, 0.01)), (8, (8, 2, 2)), (42, (8, 2, 2)), (50, (8, 0.01, 0.01)))
    for side in (-1, 1):
        p.box("yoke", (7.6 * side, 0, 0), (4.7, 2, 2.6), 4)
        p.box("yoke", (7.6 * side, 1.2, 0), (5.1, 0.65, 3.4), 5)
        p.box("yoke", (5.5 * side, 1.9, 0), (0.8, 2.1, 3), 7)
        p.box("yoke", (8 * side, 4.6, 0), (0.21, 6.4, 0.85), 5)
        p.box("yoke", (8 * side, 8, 0), (0.49, 1.25, 1.55), 7)
        p.box("yoke", (8 * side, 0, 0), (0.85, 3.3, 3.65), 6)
        p.box("yoke", (9.7 * side, 1.85, 0), (0.7, 2, 3.65), 7)
    p.path("rim", (0, (x, 0, z)))
    diameter = 2 * BELL_RADIUS
    p.size(
        "rim",
        (0, TINY),
        (10, TINY),
        (12, (diameter, 0.45, diameter)),
        (24, (diameter, 1.4, diameter)),
        (26, (diameter, 4, diameter)),
        (30, (diameter, 0.02, diameter)),
    )
    for i in range(16):
        a = i * 22.5
        p.box(
            "rim",
            (8 * sin(radians(a)), 0.5, 8 * cos(radians(a))),
            (2.6, 0.72, 0.32) if round(a / 90) % 2 == 0 else (0.32, 0.72, 2.6),
            9 if i % 2 else 7,
            a - round(a / 90) * 90,
        )
    p.path("chime", (0, (x, 1.7, z)), (26, (x, 1.7, z)), (36, (x, 2.7, z)))
    p.size("chime", (0, TINY), (24, TINY), (26, (3, 1.75, 2)), (30, (6, 2.7, 3)), (36, (7, 0.01, 0.01)))
    for side in (-1, 1):
        for i in [-2, -1, 0, 1, 2]:
            p.slant(
                "chime",
                (side * (7 - 0.5 * i * i), 2.7 * i, 0),
                (0.55, 2.85, 0.6),
                8 if i % 2 else 7,
                (0, 0, i * side * 22.5),
            )
    p.save(50, palette=palette)


def burial():
    p = Shape("forsaken", "forsakenburial")
    palette = [
        "0f111c",
        "252237",
        "41354c",
        "776376",
        "ac98a1",
        "ded3be",
        "70253f",
        "c34432",
        "ff793a",
        "ffdb6f",
        "fff3cd",
        "bc82ff",
    ]
    # Four fixed sets of fracture tips at the actual damage radii.
    mx, mz = 2.25, 6.25
    p.path("seams", (0, (mx, 0, mz)))
    p.size("seams", (0, (8, 0.15, 8)), (10, (8, 1.45, 8)), (42, (8, 2, 8)), (46, (8, 0.02, 8)))
    for i, (tick, x, z) in enumerate(BURIAL):
        for angle in (45, 135, 225, 315):
            a = radians(angle)
            p.box(
                "seams",
                (-2 * (x - mx) + 2 * BURIAL_RADIUS * sin(a), 0.4, -2 * (z - mz) + 2 * BURIAL_RADIUS * cos(a)),
                (0.48, 0.62, 1.28),
                8 if i < 3 else 9,
                angle % 180 - 90,
            )
        p.box("seams", (-2 * (x - mx), 0.35, -2 * (z - mz)), (0.82, 0.6, 1.55), 7 + i, 45 if i % 2 else -45)
    for i, (name, (t, x, z)) in enumerate(zip(("fault", "ribs", "knuckles"), BURIAL)):
        p.path(name, (0, (x, 0, z)))
        p.size(
            name,
            (0, TINY),
            (t - 8, TINY),
            (t - 6, (1.6, 0.24, 1.8)),
            (t - 2, (2.1, 0.62, 2)),
            (t, (2.25, 1.9 + i * 0.62, 2)),
            (t + 4, (2.45, 1.5 + i * 0.53, 2.25)),
            (t + 10, (2.7, 0.14, 2.35)),
            (t + 12, TINY),
        )
    # First the ground splits, then ribs and knuckles break through.
    for s in (-1, 1):
        p.slant("fault", (s * 4, 3.9, 0), (6, 5, 11), 2, (0, 0, s * 22.5))
        p.slant("fault", (s * 4.9, 6.45, 0), (6, 0.8, 11), 3, (0, 0, s * 22.5))
        p.slant("fault", (s * 7, 8, s * 1.8), (2, 2, 2), 4, (0, 0, s * 45))
        p.box("fault", (s * 0.74, 3, 0), (1, 5, 12), 8)
        for j in (-1, 1):
            p.slant("ribs", (s * 4.5, 5, j * 3.4), (2.8, 8, 2.8), 2, (0, 0, s * 22.5))
            p.slant("ribs", (s * 2.65, 9.5, j * 3.4), (1.65, 2.5, 1.65), 8, (0, 0, s * 22.5))
    p.box("ribs", (0, 1.25, 0), (13, 2.5, 12), 1)
    p.box("knuckles", (0, 2, 0), (14, 4, 11), 1)
    for i, h in enumerate((7, 10, 12, 9)):
        x = -5.25 + 3.5 * i
        p.box("knuckles", (x, h / 2, 0), (3, h, 5), 2)
        p.box("knuckles", (x, h, 0), (3.25, 1.4, 5.25), 3)
        p.box("knuckles", (x, h - 1.6, -2.56), (1.5, 0.7, 0.5), 9)
    # Last impact unfolds into a palm. Fingers hinge forward at the wrist,
    # and settle into the earth rather than floating back through the air.
    t, x, z = BURIAL[-1]
    p.path("wrist", (0, (x, 0, z)))
    p.size(
        "wrist",
        (0, TINY),
        (32, TINY),
        (36, (2.45, 0.2, 2.45)),
        (40, (2.6, 0.65, 2.6)),
        (42, (2.6, 2.6, 2.6)),
        (46, (2.6, 3, 2.6)),
        (52, (2.6, 1.7, 2.6)),
        (58, (2.8, 0.1, 2.8)),
        (60, TINY),
    )
    p.box("wrist", (0, 4, 0), (8, 8, 7), 2)
    p.box("wrist", (0, 6, 0), (11, 3, 9), 6)
    p.box("wrist", (0, 7.7, 0), (12, 0.85, 10), 9)
    p.box("wrist", (0, 2, 0), (16, 3, 12), 1)
    p.box("hand", (0, 3, 0), (14, 6, 5), 2)
    p.box("hand", (0, 4, -2.6), (9, 2.5, 0.75), 6)
    p.slant("hand", (0, 4, -3.1), (2.8, 2.8, 0.7), 9, (0, 0, 45))
    for i, h in enumerate((5, 7.3, 8, 6.2)):
        x0 = i * 3.5 - 5.25
        p.box("hand", (x0, 6 + h / 2, 0), (2.85, h, 3.6), 3)
        p.box("hand", (x0, 5.8, -0.2), (3, 1, 4), 8)
        p.slant("hand", (x0, 6 + h + 0.8, -0.88), (2.55, 2.7, 2.75), 4, (-45, 0, 0))
        p.slant("hand", (x0, 6 + h + 0.55, -2.95), (1.85, 1.65, 3.65), 5, (-22.5, 0, 0))
    p.slant("hand", (8.3, 3, -1.25), (3.6, 6.5, 3.5), 3, (0, 0, -45))
    p.slant("hand", (10, 5.5, -2.4), (2.8, 4, 3), 5, (-45, 0, 0))
    p.path(
        "hand",
        (0, (x, 0, z)),
        (38, (x, 0.2, z)),
        (40, (x, 0.325, z)),
        (42, (x, 1.3, z)),
        (46, (x, 1.5, z)),
        (52, (x, 0.85, z)),
        (58, (x, 0.05, z)),
    )
    p.size("hand", (0, TINY), (38, TINY), (40, 0.54), (42, 2.4), (46, 2.72), (52, 2.52), (56, 0.61), (58, TINY))
    p.turn(
        "hand",
        (0, (0, -24, 0)),
        (42, (12, -24, 0)),
        (46, (4, -24, 0)),
        (52, (-76, -24, 0)),
        (58, (-72, -24, 0)),
    )
    p.save(60, palette=palette)
