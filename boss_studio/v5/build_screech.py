"""063. Tuning forks at the temples, an inhaled star, one broken pressure arch."""

from math import cos, sin, radians, sqrt
from pathlib import Path
import sys

from build_world_props import Prop

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from v5_screech import MOVE, VOLUMES, head_point
from v5_cast_rigs import cast_rig

# A dedicated atlas keeps the bone, amethyst, warm brass and white-hot edge
# separate from the generic Forsaken attack palette.
COLORS = [
    "170e2d",
    "342052",
    "7336c3",
    "bd66fa",
    "eda7ff",
    "fff7ff",
    "988696",
    "e6dcd6",
    "975324",
    "ffbe6a",
    "69205b",
    "f349a4",
]
SMALL = (0.002, 0.002, 0.002)


def forks(p, rig):
    for s, bone in ((1, "left_fork"), (-1, "right_fork")):
        # Serrated ears, two unequal tines pivot out from the skull.
        p.box(bone, (0, 0, 0), (4, 5, 5), 8)
        for x, y, h, z, color in [
            (1, 7, 13, 0, 6),
            (1, 15, 5, 0, 7),
            (4, 5, 10, 1, 2),
            (5, 11, 4, 1, 4),
        ]:
            p.box(bone, (s * x, y, z), (1.5 if color in (3, 4, 5) else 2.5, h, 2), color)
        p.track(bone, "position", [(t, head_point(rig, t, (s * 8, 74, -15))) for t in range(0, 37, 2)])
        p.track(
            bone,
            "rotation",
            [
                (t, (pitch, 0, -s * a))
                for t, pitch, a in [
                    (0, 5, 8),
                    (6, 18, 22),
                    (14, 24, 65),
                    (18, 12, 38),
                    (20, 8, 32),
                    (24, 18, 48),
                    (32, 5, 8),
                ]
            ],
        )
        p.track(
            bone,
            "scale",
            [
                (0, SMALL),
                (6, (1, 0.42, 1)),
                (14, (1.1, 1.2, 1)),
                (20, (1, 1, 1)),
                (30, (0.8, 0.55, 0.8)),
                (36, SMALL),
            ],
        )


def breath(p, rig):
    # The light is pulled into the mouth. It dies out as the wave detaches.
    for size, color in [((6, 6, 6), 5), ((2, 17, 2), 4), ((14, 2, 2), 5), ((2, 2, 11), 3)]:
        p.box("breath", (0, 0, 0), size, color)
    p.track("breath", "position", [(t, head_point(rig, t, (0, 69, -25))) for t in range(0, 23, 2)])
    p.track("breath", "rotation", [(0, (0, 0, 0)), (12, (0, 80, 80)), (18, (0, 198, 180))])
    p.track(
        "breath",
        "scale",
        [
            (0, SMALL),
            (6, (0.3, 0.3, 0.3)),
            (12, (1.1, 1.1, 1.1)),
            (14, (0.5, 0.5, 0.5)),
            (16, (1.45, 1.45, 1.45)),
            (18, (0.7, 0.9, 0.7)),
            (22, SMALL),
        ],
    )


def warning(p):
    # At torso height, sample the outer edge of the actual overlapping hit spheres.
    # 1u = 0.5 block here. Scale the footprint only once, keeping every mark fixed.
    for z in (2.2, 4.8, 7.8, 10, 12, 14, 16):
        w = sqrt(max(r * r - (z - d) ** 2 for d, r in VOLUMES))
        for s in (-1, 1):
            p.box(
                "edge",
                (round(2 * s * w, 4), 0.5, round((9 - z) * 2, 4)),
                (0.25, 0.66, 1.65),
                9 if z in (2.2, 7.8, 12, 16) else 3,
            )
    p.track("edge", "position", [(0, (0, 0, -144)), (24, (0, 0, -144))])
    p.track(
        "edge",
        "scale",
        [(0, (8, 0.01, 8)), (4, (8, 0.85, 8)), (14, (8, 1, 8)), (18, (8, 3, 8)), (22, (8, 0.01, 8))],
    )


def wave(p, rig):
    # Broken vaulted shell. Its edge faces the player, with a staggered spectral
    # fringe behind. Fold bank angles to the Java model rotation subset.
    for j in range(-5, 6):
        a = 22.5 * j
        theta = radians(a)
        normal = (sin(theta), cos(theta))
        turn = round(a / 90)
        for rad, w, h, z, d, color in [
            (10, 3.8, 0.88, 0, 1.25, 5 if j % 3 else 4),
            (11.2, 2.9, 1.25, 1.4, 2.2, 3 if j % 2 else 2),
        ]:
            x, y = (round(rad * v, 5) for v in normal)
            p.box("crest", (x, y, z), (h, w, d) if turn % 2 else (w, h, d), color)
            p.parts[-1]["rotation"] = [0, 0, 90 * turn - a]
    # A pair of hooked canines and shorter incisors read as the open jaw,
    # even from the side. Keep the middle of the arch above player eye level.
    for s in (-1, 1):
        for x, y, w, h, z, d, color in [
            (6.8, 6.6, 2.35, 2.1, -0.45, 2.4, 8),
            (6.8, 6.7, 1.65, 1.55, -1.72, 1, 9),
            (6.6, 4.95, 1.6, 2.1, -0.65, 1.7, 7),
            (6.17, 3.27, 1, 1.8, -0.75, 1.4, 5),
            (5.74, 2, 0.52, 1.26, -0.8, 1, 4),
            (2.1, 8.85, 1.7, 1.8, -0.6, 1.7, 7),
            (10.8, 0.5, 2.4, 2.5, 1, 3, 1),
            (10.8, 0.5, 1.8, 1.8, -0.75, 1, 9),
        ]:
            p.box("crest", (s * x, y, z), (w, h, d), color)
        for x, y, z, w, h in [(11.53, 4.4, 2, 0.65, 2.7), (8.9, 9.2, 4, 0.38, 2.1)]:
            p.box("crest", (s * x, y, z), (w, h, 1.3), 3)
            p.parts[-1]["rotation"] = [0, 0, s * 22.5]
    # The wake is drawn out by the front. The centre remains clear.
    for j in (-4, -1, 0, 1, 4):
        theta = radians(j * 22.5)
        p.box(
            "wake",
            (round(9 * sin(theta), 5), round(9 * cos(theta), 5), 0),
            (0.26, 0.28, 3 + (j * 7) % 8),
            2 if j % 2 else 3,
        )
        p.box(
            "wake",
            (round(10.4 * sin(theta), 5), round(10.4 * cos(theta), 5), 3 + (j * 11) % 5),
            (0.32, 0.5, 1.42),
            4 if j % 3 else 9,
        )
    mouth = head_point(rig, 16, (0, 69, -25))
    p.track(
        "crest",
        "position",
        [
            (0, mouth),
            (16, mouth),
            (18, (0, 40, -96)),
            (20, (0, 32, -192)),
            (22, (0, 32, -229)),
            (26, (0, 40, -252)),
            (28, (0, 42, -254)),
        ],
    )
    p.track(
        "crest",
        "scale",
        [
            (0, SMALL),
            (14, SMALL),
            (16, (0.72, 0.75, 0.6)),
            (18, (4.48, 2.9, 2.6)),
            (20, (7.04, 4.6, 3.2)),
            (22, (7.4, 4.9, 1.7)),
            (26, (7.9, 5.1, 0.22)),
            (28, SMALL),
        ],
    )
    p.track(
        "wake",
        "position",
        [
            (0, mouth),
            (16, mouth),
            (18, (0, 45, -68)),
            (20, (0, 39, -146)),
            (22, (0, 37, -178)),
            (26, (0, 37, -225)),
            (28, (0, 37, -232)),
        ],
    )
    p.track(
        "wake",
        "scale",
        [
            (0, SMALL),
            (16, SMALL),
            (18, (2.8, 2, 3.8)),
            (20, (5.6, 3.5, 7.2)),
            (22, (6.7, 4.6, 5)),
            (26, (7, 4.9, 0.2)),
            (28, SMALL),
        ],
    )


def build():
    rig = cast_rig("forsaken")
    p = Prop("forsaken", MOVE.key)
    forks(p, rig)
    breath(p, rig)
    warning(p)
    wave(p, rig)
    p.save(36, palette=COLORS)


if __name__ == "__main__":
    build()
