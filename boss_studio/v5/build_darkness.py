"""065. Eclipsed sun, rotating broken crown and three fronts across the arena."""

from math import radians, cos, sin
from pathlib import Path
import sys

from build_world_props import Prop

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from v5_darkness import MOVE, SHELTERS, SAFE_RADIUS, WAVES

PALETTE = [
    "0b0716",
    "200e39",
    "4e174f",
    "ac1c56",
    "ff395a",
    "ff9352",
    "ffd789",
    "ffefd4",
    "08607c",
    "45efec",
    "cffcfc",
    "876fd5",
]
TINY = (0.002,) * 3


def refuge(p):
    # Inscribed octagons. Both use one fixed transform, also while fading out.
    mid = sum(SHELTERS) / 2
    for d in SHELTERS:
        for i in range(8):
            a = 22.5 + 45 * i
            offset = 2 * SAFE_RADIUS * cos(radians(22.5))
            size = (3.13, 0.45, 0.42) if round(a / 90) % 2 == 0 else (0.42, 0.45, 3.13)
            p.box(
                "refuge",
                (offset * sin(radians(a)), 0.35, (mid - d) * 2 + offset * cos(radians(a))),
                size,
                9,
                a - round(a / 90) * 90,
            )
        p.box("refuge", (0, 0.66, (mid - d) * 2), (1.35, 0.4, 1.35), 10, 45)
    p.track("refuge", "position", [(0, (0, 0, -mid * 16))])
    p.track("refuge", "scale", [(0, (8, 0.1, 8)), (8, (8, 2, 8)), (56, (8, 2, 8)), (62, (8, 0.05, 8))])


def eclipse(p):
    # Stacked basalt core on a bright rim. A diagonal fissure splits the silhouette.
    for y, h, w in [(0, 7, 19), (5, 3, 16), (-5, 3, 16), (7.5, 2, 11), (-7.5, 2, 11)]:
        p.box("sun", (0, y, 0), (w, h, 2), 0)
        p.box("sun", (0, y * 1.15, 1.6), (w + 2, h + 1.1, 1.1), 6 if y < 0 else 4)
    for x, y, h, col in [(2.25, -4.1, 8.7, 4), (0, 0, 4.6, 7), (-1.1, 3.5, 8.1, 5), (2.8, 2.8, 7.4, 3)]:
        p.box("sun", (x, y, -1.4 if col != 7 else -2), (1.1 if col != 7 else 1.65, h, 0.55), col)
        p.parts[-1]["rotation"] = [0, 0, {4: 45, 7: -45, 5: 45, 3: -22.5}[col]]
    for i in range(6):
        a = radians(60 * i)
        p.box("crown", (12 * sin(a), 12 * cos(a), 0), (1.1, 3.7, 1.6), 5 if i % 2 else 4)
        p.parts[-1]["rotation"] = [0, 0, 45 if i % 2 else -45]
    for name in ["sun", "crown"]:
        p.track(
            name,
            "position",
            [
                (0, (0, 57, -10)),
                (10, (0, 68, -22)),
                (24, (0, 122, -8)),
                (34, (0, 133, 0)),
                (46, (0, 136, 0)),
                (56, (0, 144, 0)),
                (60, (0, 125, 0)),
                (70, (0, 109, 0)),
            ],
        )
    p.track(
        "sun",
        "scale",
        [
            (0, TINY),
            (10, (0.45, 0.45, 0.5)),
            (24, (2.4, 2.4, 1.5)),
            (46, (3.1, 3.1, 2)),
            (56, (3.6, 3.6, 2)),
            (60, (0.4, 3, 0.6)),
            (64, TINY),
        ],
    )
    p.track(
        "crown",
        "scale",
        [
            (0, TINY),
            (14, TINY),
            (26, (2.9, 2.9, 2)),
            (54, (4.25, 4.25, 2)),
            (60, (5.75, 5.75, 1)),
            (68, (6.75, 6.75, 0.1)),
            (70, TINY),
        ],
    )
    p.track("crown", "rotation", [(0, (0, 0, -38)), (32, (0, 0, 0)), (54, (0, 0, 98)), (66, (0, 0, 196))])


def fronts(p):
    # Keep the sanctuary unobscured on the forward axis. The last pulse
    # reaches beyond both shelters. Alternate hot seams with radial cracks.
    for (t, r), name in zip(WAVES, ("veil", "spires", "rift")):
        for i in range(16):
            if name != "rift" and i in (7, 8, 9):
                continue
            a = i * 22.5
            if name == "veil":
                w, h, d, col = 2.94, 1.3, 0.23, 5 if i % 2 else 6
            elif name == "spires":
                w, h, d, col = 0.50, 2.2 + (i * 5) % 4, 0.54, 2 if i % 3 else 4
            else:
                w, h, d, col = (0.27, 0.75, 4.6, 5) if i % 2 else (3.05, 3.25, 0.52, 3)
            radius = 5.7 if name == "rift" and i % 2 else 8
            pos = (radius * sin(radians(a)), 0.1 + h / 2, radius * cos(radians(a)))
            p.box(name, pos, (w, h, d) if round(a / 90) % 2 == 0 else (d, h, w), col, a - 90 * round(a / 90))
            if name == "spires":
                p.parts[-1]["rotation"] = [0, 0, 22.5 if i % 2 else -22.5]
        peak = {"veil": 4, "spires": 12, "rift": 6}[name]
        p.track(
            name,
            "scale",
            [
                (0, TINY),
                (t - 10, TINY),
                (t - 8, (4, 0.8, 4)),
                (t - 2, (r * 1.6, peak * 0.7, r * 1.6)),
                (t, (2 * r, peak, 2 * r)),
                (t + 4, (2 * r, 0.01, 2 * r)),
                (t + 6, TINY),
            ],
        )


def build():
    p = Prop("forsaken", MOVE.key)
    refuge(p)
    eclipse(p)
    fronts(p)
    p.save(70, palette=PALETTE)


if __name__ == "__main__":
    build()
