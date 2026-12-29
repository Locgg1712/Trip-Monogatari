"""064. A slit pupil tracks the landing, torn open by the swinging talons."""

from math import sin, cos, radians
from pathlib import Path
import sys

from build_world_props import Prop

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from v5_pounce import DISTANCE, RADIUS, MOVE

PALETTE = [
    "120e22",
    "302044",
    "56277c",
    "942fd6",
    "e766ff",
    "ffe8ff",
    "0f253b",
    "156689",
    "2cd1cf",
    "a2fff8",
    "615175",
    "9a8fbc",
]
TINY = (0.002, 0.002, 0.002)
BASE = (0, 0, -16 * DISTANCE)


def mark(p):
    # Sixteen broken teeth delimit the largest section of the damage sphere.
    for i in range(16):
        a = i * 22.5
        x, z = 8 * sin(radians(a)), 8 * cos(radians(a))
        p.box(
            "teeth",
            (x, 0.4, z),
            (2.05, 0.7, 0.62) if round(a / 90) % 2 == 0 else (0.62, 0.7, 2.05),
            9 if i % 4 == 0 else 8,
            a - 90 * round(a / 90),
        )
    size = RADIUS * 2
    p.track("teeth", "position", [(0, BASE)])
    p.track(
        "teeth",
        "scale",
        [(0, (size, 0.2, size)), (6, (size, 1, size)), (24, (size, 2, size)), (28, (size, 0.01, size))],
    )
    # A cat's eye opens across the floor. Its vertical pupil snaps shut at takeoff.
    for x, width, length in [(0, 7, 10), (5, 3, 7), (8, 3, 4), (10.5, 2, 2)]:
        for s in [-1, 1] if x else [1]:
            p.box("eye", (s * x, 0.35, 0), (width, 0.6, length), 6)
            p.box("eye", (s * x, 0.77, 0), (width, 0.3, length * 0.68), 8)
    p.box("eye", (0, 1, 0), (4, 0.3, 8), 9)
    p.box("eye", (0, 1.26, 0), (1.5, 0.25, 9), 0)
    p.track("eye", "position", [(0, BASE)])
    p.track(
        "eye",
        "scale",
        [
            (0, TINY),
            (6, (1.95, 1, 0.35)),
            (12, (2, 1, 2.8)),
            (18, (2, 1, 2.1)),
            (22, (2, 0.5, 0.22)),
            (24, TINY),
        ],
    )


def rake(p):
    # Accelerate down across the forearms, tapering to the point of contact.
    for i in (-1, 0, 1):
        for y, z, w, h, d, pitch, tone in [
            (7, 4, 0.55, 6, 1.1, -45, 3),
            (2, 1, 0.8, 6, 1.8, -22.5, 4),
            (-3, 0.5, 0.9, 5, 1.5, 0, 5),
            (-7, 1, 0.51, 3, 1, 22.5, 9),
        ]:
            p.box("rake", (i * 4, y - abs(i), z + abs(i)), (w, h, d), tone)
            p.parts[-1]["rotation"] = [pitch, 0, 0]
    p.track(
        "rake",
        "position",
        [
            (0, (3, 76, -72)),
            (20, (3, 76, -72)),
            (22, (5, 69, -91)),
            (24, (8, 46, -112)),
            (26, (11, 20, -109)),
            (28, (14, 6, -98)),
            (30, (15, 3, -92)),
        ],
    )
    p.track(
        "rake",
        "scale",
        [
            (0, TINY),
            (20, TINY),
            (22, (2, 0.4, 1)),
            (24, (2.8, 2.75, 2.5)),
            (26, (3, 2, 2)),
            (28, (3, 0.45, 1)),
            (30, TINY),
        ],
    )
    for i in (-1, 0, 1):
        for y, w, d, tone in [
            (0.45, 2.1, 16 - abs(i) * 3, 0),
            (0.92, 1.4, 15 - abs(i) * 3, 3),
            (1.19, 0.6, 13 - abs(i) * 3, 5),
        ]:
            p.box("scar", (i * 4, y, i), (w, 0.4, d), tone)
    p.track("scar", "position", [(0, BASE)])
    p.track("scar", "rotation", [(0, (0, -13, 0))])
    p.track(
        "scar",
        "scale",
        [
            (0, TINY),
            (24, TINY),
            (26, (3, 1.2, 3)),
            (30, (3, 0.8, 3.6)),
            (40, (3, 0.45, 3.6)),
            (46, (3, 0.01, 0.01)),
            (48, TINY),
        ],
    )


def shatter(p):
    for s, name, lag in [(1, "slate_left", 0), (-1, "slate_right", 2)]:
        for i, (x, z, h) in enumerate([(1, -5, 7), (3, 0, 10), (0, 4, 5), (-3, 2, 4), (3, -7, 3), (-1, -1, 6)]):
            p.box(name, (s * x, h * 0.5 + 1, z), (2, h, 2.6), 1 if i % 2 else 10)
            p.parts[-1]["rotation"] = [0, 0, -s * 22.5]
            p.box(name, (s * (x + 1), h + 1, z), (1.65, 1, 2.2), 8 if i % 3 else 4)
            p.parts[-1]["rotation"] = [0, 0, -s * 22.5]
        p.track(
            name,
            "position",
            [
                (0, BASE),
                (24, BASE),
                (26, (s * 15, 0, -96)),
                (30 + lag, (s * 31, 10, -102)),
                (36 + lag, (s * 45, 0, -111)),
                (40 + lag, (s * 46, 0, -112)),
            ],
        )
        p.track(
            name,
            "scale",
            [
                (0, TINY),
                (24, TINY),
                (26, (1.4, 1.25, 2)),
                (30 + lag, (2, 2.1, 2.8)),
                (36 + lag, (1.8, 0.5, 2.7)),
                (40 + lag, TINY),
            ],
        )


def build():
    p = Prop("forsaken", MOVE.key)
    mark(p)
    rake(p)
    shatter(p)
    p.save(48, palette=PALETTE)


if __name__ == "__main__":
    build()
