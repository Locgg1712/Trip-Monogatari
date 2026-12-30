"""Warped Mosco V5. Local attack coordinates in left, up, forward blocks."""

import json
import numpy as np

LANDING = 5
PRESSURE = ((24, 2.0, 5.0), (30, 3.0, 5.5))


def slam(c):
    # Crouch on spread tarsi, fold all six tips on ascent, hard plant at t24.
    a, p = c.add, c.pair
    c.shift(
        "root",
        6,
        -2,
        8,
        -3,
        12,
        (0, 29, -9),
        16,
        (0, 66, -46),
        18,
        (0, 72, -67),
        20,
        (0, 63, -77),
        22,
        (0, 37, -80),
        24,
        (0, -3, -80),
        26,
        (0, -4, -80),
        28,
        (0, 2, -80),
        30,
        (0, -2, -80),
        36,
        (0, 0, -80),
        40,
        (0, 18, -72),
        44,
        (0, 29, -51),
        50,
        (0, 19, -15),
        54,
        (0, 0, 0),
        56,
        -1,
    )
    a("warped_mosco_base", 8, 0, 12, 14, 16, 2, 20, -16, 22, -12, 24, 0, 36, 0, 42, 11, 48, 7, 54, 0)
    for row, k in (("front", 1), ("middle", 0), ("back", -1)):
        p(
            row + "_left_ankle",
            row + "_right_ankle",
            6,
            18,
            8,
            24,
            12,
            -33,
            16,
            -72 + k * 6,
            20,
            -57,
            22,
            -9,
            24,
            24,
            26,
            32,
            28,
            1,
            30,
            17,
            36,
            0,
            42,
            -33 + 6 * k,
            48,
            -14,
            54,
            0,
            56,
            10,
        )
    p(
        "front_left",
        "front_right",
        4,
        16,
        8,
        58,
        12,
        -29,
        16,
        51,
        18,
        6,
        22,
        67,
        24,
        -21,
        28,
        42,
        30,
        -9,
        34,
        6,
        38,
        43,
        42,
        -18,
        46,
        26,
        50,
        -14,
        54,
        12,
        58,
        -3,
    )
    p(
        "front_left_outer",
        "front_right_outer",
        8,
        14,
        12,
        -25,
        16,
        24,
        20,
        36,
        24,
        -8,
        26,
        -18,
        30,
        12,
        36,
        -3,
        42,
        -17,
        48,
        6,
        54,
        -5,
    )
    a("wings", 6, -12, 12, 18, 16, -26, 22, -38, 24, 14, 28, -19, 30, 8, 38, -10, 44, 21, 50, -8)
    a("abdomen", 8, 8, 12, 21, 18, -32, 22, -16, 24, 7, 26, 16, 30, -9, 34, 9, 42, 18, 50, -14, 56, 6)
    a("proboscis", 6, 24, 14, -18, 18, -32, 24, 25, 28, -8, 32, 11, 38, 4, 48, 21, 56, -5)
    a("thorax", 8, 7, 16, -8, 24, -11, 28, 4, 32, -6, 44, 7)


def head_center(rig, move, t):
    # Keep the vanilla 2.4 x 2.2 interaction attached to the consolidated
    # cranium. Derive its offset from the same matrix as the rendered pose.
    matrix = dict(rig.pose(move.id, t / move.total_t))["v4_0"]
    m = np.array(json.loads(matrix.replace("f", ""))).reshape(4, 4)
    axes = m[:3, :3] / np.linalg.norm(m[:3, :3], axis=0)
    return m[:3, 3] + axes @ np.array([0.0, 1.9 - 28 / 16, 2.4])


def head_command(rig, move, t, uid):
    x, y, z = head_center(rig, move, t)
    return (
        f"execute positioned ^{x:.5f} ^{y-1.1:.5f} ^{z:.5f} as @e[type=interaction,"
        f"tag=tm.hitbox_head,tag=tm.bid.warped_mosco,distance=..28] {uid} run tp @s ~ ~ ~"
    )


SPRAY = ((18, -3.86, 4.60), (24, -1.45, 5.82), (30, 1.45, 5.82), (36, 3.86, 4.60))
SPRAY_RADIUS = 2.6


def spray(c):
    # Brace, roll the thorax to follow the sweep, pull the empty needle back.
    a, p = c.add, c.pair
    c.shift("root", 4, 3.25, 10, 10, 14, 11, 18, 9, 24, 6, 30, 7, 36, 10, 40, 11, 48, 4, 54, 0)
    a(
        "warped_mosco_base",
        6,
        (1, -11, -3),
        14,
        (4, -33, -7),
        18,
        (1, -36, -5),
        24,
        (-1, -13, -1),
        30,
        (0, 11, 3),
        36,
        (1, 34, 6),
        40,
        (3, 39, 7),
        46,
        (1, 25, 2),
        52,
        (0, -5, 0),
    )
    a(
        "proboscis",
        6,
        33,
        12,
        (19, -16, -8),
        18,
        (9, -5, -3),
        22,
        (5, 6, 0),
        26,
        (6, 2, 3),
        30,
        (7, 4, 7),
        34,
        (4, 12, 13),
        36,
        (6, 7, 11),
        40,
        (23, 1, 2),
        44,
        37,
        50,
        -5,
        54,
        6,
    )
    a(
        "abdomen",
        8,
        (-21, 6, 0),
        14,
        (-27, 14, 6),
        18,
        (6, 17, 8),
        26,
        (11, 8, 6),
        34,
        (19, -11, -8),
        40,
        (7, -18, -8),
        48,
        -12,
        52,
        8,
    )
    a(
        "blood_reservoir",
        10,
        (12, -13, -16),
        16,
        (0, 4, -32),
        26,
        (2, -6, 4),
        36,
        (-9, 5, 38),
        46,
        (11, 5, -19),
        52,
        -4,
    )
    c.shift("blood_reservoir", 8, -2, 14, -5, 18, -1, 24, 0, 36, 2, 44, 0)
    a("wings", 6, -19, 12, 6, 18, -14, 22, 11, 30, -12, 36, 12, 44, -18, 52, 3)
    a(
        "front_left",
        8,
        (6, -19, 36),
        14,
        (12, -23, 17),
        20,
        (2, -19, 29),
        26,
        (-5, -7, 6),
        32,
        (7, 12, -7),
        38,
        (13, 11, 4),
        46,
        (3, -11, 31),
        54,
        4,
    )
    a(
        "front_right",
        6,
        (-8, 17, 6),
        12,
        (5, 7, -11),
        18,
        (-9, 3, 8),
        24,
        (7, 18, -24),
        32,
        (-3, 4, -36),
        40,
        (-6, 14, -27),
        50,
        (8, -9, 2),
    )
    p("front_left_outer", "front_right_outer", 8, -17, 16, 16, 24, 3, 30, 13, 36, -7, 42, 18, 52, -9)
    p("front_left_ankle", "front_right_ankle", 8, 18, 14, 36, 22, 13, 32, 16, 42, 33, 52, 2)
    p("middle_left_ankle", "middle_right_ankle", 10, -12, 16, -21, 26, -16, 32, -9, 40, -24, 50, 6)
    p("back_left_ankle", "back_right_ankle", 10, 8, 16, 21, 24, 5, 32, 7, 42, 18, 52, 1)


def needle_tip(rig, move, t):
    # Use the Java item's snapped tip, not the original editor angle.
    from shogun_motion import rotation

    needle = min(rig.models["v4_1"]["elements"], key=lambda e: e["from"][2])
    end = (np.array(needle["from"]) + needle["to"]) / 2
    end[2] = needle["from"][2]
    rot = needle["rotation"]
    pivot = np.array(rot["origin"])
    local = rotation([rot["angle"], 0, 0]) @ (end - pivot) + pivot
    raw = dict(rig.pose(move.id, t / move.total_t))["v4_1"]
    matrix = np.array(json.loads(raw.replace("f", ""))).reshape(4, 4)
    return matrix[:3, 3] + matrix[:3, :3] @ ((local - 8) * [-1, 1, -1] / 16)


DASH = ((32, -3, 6), (46, 3, 6))
DASH_RADIUS = 2.5


def frenzy(c):
    # Outward strike, wing brake, reverse through the V, opposite strike.
    # The initial uneven pump is deliberately much slower than the crossing.
    a, p = c.add, c.pair
    c.shift(
        "root",
        6,
        4,
        12,
        14,
        16,
        11,
        22,
        (0, 24, 6),
        26,
        (7, 34, 9),
        28,
        (18, 32, -15),
        30,
        (40, 22, -64),
        32,
        (48, 11, -96),
        34,
        (44, 20, -82),
        38,
        (8, 34, -34),
        40,
        (-7, 32, -34),
        44,
        (-37, 23, -71),
        46,
        (-48, 12, -96),
        50,
        (-55, 31, -101),
        56,
        (-48, 42, -73),
        64,
        (-19, 28, -28),
        70,
        (0, 19, -4),
        76,
        2,
        80,
        0,
    )
    a(
        "warped_mosco_base",
        8,
        (1, 6, 1),
        16,
        (-2, -8, -2),
        24,
        (12, -33, 16),
        28,
        (-12, -34, 19),
        32,
        (-3, -22, 7),
        36,
        (13, 9, -16),
        40,
        (7, 25, -20),
        44,
        (-11, 39, -16),
        46,
        (-4, 29, -7),
        52,
        (17, 12, -19),
        58,
        (4, -18, 14),
        66,
        (-5, -12, 9),
        74,
        (1, 6, 1),
        78,
        0,
    )
    a(
        "proboscis",
        8,
        26,
        14,
        6,
        22,
        43,
        26,
        34,
        30,
        16,
        32,
        3,
        36,
        22,
        40,
        39,
        46,
        6,
        52,
        23,
        64,
        28,
        72,
        -3,
        78,
        4,
    )
    a(
        "blood_reservoir",
        6,
        -13,
        10,
        28,
        16,
        -38,
        20,
        31,
        26,
        -24,
        30,
        0,
        36,
        51,
        44,
        -27,
        48,
        -47,
        56,
        8,
        68,
        -21,
        74,
        6,
        axis="z",
    )
    c.shift("blood_reservoir", 8, -4, 12, 0, 16, -5, 20, 1, 24, -4, 28, 1, 36, 0, 40, -3, 46, 2, 60, -2, 72, 0)
    a(
        "abdomen",
        8,
        14,
        14,
        -12,
        22,
        18,
        28,
        (-21, -12, 0),
        32,
        (2, 14, 4),
        38,
        (26, 28, -11),
        44,
        (-14, 5, -6),
        48,
        (-5, -26, -4),
        54,
        21,
        64,
        -12,
        76,
        6,
    )
    p(
        "front_left",
        "front_right",
        6,
        23,
        10,
        -4,
        16,
        31,
        20,
        3,
        24,
        56,
        28,
        14,
        32,
        -14,
        36,
        46,
        40,
        59,
        44,
        8,
        46,
        -18,
        52,
        37,
        58,
        -11,
        62,
        22,
        70,
        -6,
        76,
        6,
    )
    a("front_left_outer", 12, -11, 22, 22, 28, -24, 32, -18, 38, 36, 42, 16, 46, 9, 50, 21, 58, -27, 72, 14)
    a(
        "front_right_outer",
        12,
        10,
        22,
        -22,
        28,
        -5,
        32,
        13,
        36,
        -8,
        40,
        -33,
        44,
        28,
        48,
        17,
        56,
        -21,
        66,
        14,
        76,
        -8,
    )
    a(
        "wings",
        10,
        -8,
        16,
        9,
        24,
        -26,
        28,
        -51,
        32,
        21,
        36,
        -4,
        40,
        -27,
        44,
        -47,
        46,
        24,
        52,
        -12,
        60,
        21,
        68,
        -6,
        76,
        8,
    )
    for i, row in enumerate(("front", "middle", "back")):
        p(
            row + "_left_ankle",
            row + "_right_ankle",
            10,
            8,
            16,
            24,
            22,
            -21,
            26,
            -48 + 5 * i,
            30,
            -31,
            32,
            22,
            36,
            -24,
            40,
            -58 + i * 8,
            44,
            -19,
            46,
            19,
            50,
            -32,
            56,
            -47,
            64,
            -16,
            74,
            9,
            78,
            0,
        )


AUTHORS = {"MoscoPounceSlam": slam, "MoscoHemolymphSpray": spray, "MoscoBloodFrenzy": frenzy}

PODS = ((22, -3, 6), (32, 0, 8), (42, 3, 10))
POD_RADIUS = 1.8


def larva(c):
    # Bank sideways to expose the clutch, swing the abdomen under the body
    # and kick each pod clear with a different pair of feet.
    a, p = c.add, c.pair
    c.shift("root", 4, 3, 10, 15, 16, (7, 20, 4), 22, (4, 12, 6), 28, 20, 34, 13, 40, 18, 48, 9, 56, 3, 62, 0)
    a(
        "warped_mosco_base",
        6,
        (0, 18, 2),
        12,
        (-4, 102, 6),
        16,
        (-6, 146, 8),
        22,
        (0, 164, 2),
        26,
        (-3, 182, -7),
        32,
        (1, 195, -3),
        36,
        (-6, 211, -7),
        40,
        (1, 228, -3),
        48,
        (3, 292, 2),
        56,
        (0, 359, 1),
        60,
        (0, 360, 0),
    )
    # Move to a congruent angle for the ease-out rather than unwinding on reset.
    c.channels["warped_mosco_base", "rotation"][-1] = (c.length, (0, 360, 0))
    a("abdomen", 6, -12, 10, 17, 14, -33, 20, 21, 24, -31, 30, 23, 34, -36, 38, 9, 46, 24, 56, -9, 62, 2)
    a("blood_reservoir", 6, 12, 12, -22, 16, 14, 22, -16, 26, 23, 32, -21, 38, 22, 54, -12, axis="z")
    a("thorax", 10, 6, 14, -8, 20, 5, 24, -9, 30, 6, 34, -11, 40, 4, 52, 7)
    a("proboscis", 10, 36, 16, 19, 26, 33, 38, 17, 48, 29, 58, -8)
    a(
        "front_left",
        6,
        (-11, -4, 24),
        10,
        (7, 14, -3),
        16,
        (5, -6, 19),
        24,
        (11, 17, -13),
        30,
        12,
        34,
        (3, -8, -12),
        40,
        (-5, 8, 24),
        46,
        (8, -25, 7),
        54,
        (2, -14, -8),
        60,
        (4, -3, 12),
    )
    a(
        "front_right",
        4,
        (-5, 4, -16),
        10,
        (0, 16, -3),
        14,
        (-4, 3, -24),
        22,
        (11, -6, -9),
        26,
        (1, -14, 6),
        34,
        (-8, 18, -17),
        38,
        (7, -8, 9),
        44,
        (-2, -6, -21),
        52,
        (3, 19, 2),
        60,
        (2, -3, -6),
    )
    p("front_left_outer", "front_right_outer", 10, -11, 16, 15, 22, -14, 28, 8, 34, 12, 40, -6, 52, 9, 58, -4)
    a("wings", 6, -9, 12, 6, 16, -12, 22, 16, 26, -14, 32, 9, 38, -15, 46, 12, 52, -5, 60, 2)
    p("back_left_ankle", "back_right_ankle", 8, 29, 12, -33, 16, 24, 24, 14, 32, -28, 38, 28, 48, 3, 58, 12)
    p("middle_left_ankle", "middle_right_ankle", 10, 18, 18, 4, 22, -19, 26, 13, 34, 8, 40, 21, 52, -4, 60, 4)
    p("front_left_ankle", "front_right_ankle", 8, -19, 18, 17, 26, 25, 34, -17, 38, 12, 48, 18, 58, 6)


AUTHORS["MoscoLarva"] = larva

ROTOR_TIMES = tuple(range(24, 45, 4))
ROTOR_INNER, ROTOR_OUTER = 3.0, 5.2
# A quarter-speed windup followed by two full rotations and a single brake.
SPIN = (
    (6, -14),
    (12, -38),
    (16, -21),
    (20, 26),
    (24, 110),
    (28, 224),
    (32, 350),
    (36, 482),
    (40, 610),
    (44, 728),
    (48, 812),
    (52, 850),
    (56, 838),
    (60, 764),
    (64, 720),
)


def rotor(c):
    a, p = c.add, c.pair
    c.shift("root", 4, 2, 8, 6, 14, 12, 18, 9, 24, 6, 30, 8, 36, 5, 44, 7, 48, 15, 52, 12, 56, 6, 62, 0)
    a("warped_mosco_base", *[v for pair in SPIN for v in pair], axis="y")
    c.channels["warped_mosco_base", "rotation"][-1] = (c.length, (0, 720, 0))
    a(
        "abdomen",
        8,
        (1, -18, 4),
        14,
        (-14, -27, 2),
        20,
        (-7, 13, 6),
        26,
        (2, 17, 2),
        38,
        (8, 10, -5),
        46,
        (-9, 19, -9),
        52,
        (10, -19, 4),
        58,
        (4, 11, 0),
        62,
        -3,
    )
    a("proboscis", 6, 9, 14, 33, 22, 24, 32, 17, 44, 27, 50, -11, 56, 21, 62, 1)
    a("wings", 6, 7, 12, 18, 22, -7, 32, -4, 40, 2, 46, -4, 52, 23, 60, -9)
    p(
        "front_left",
        "front_right",
        8,
        (4, -16, 27),
        14,
        (9, -28, 49),
        20,
        (-4, -6, 7),
        24,
        (-7, 0, -11),
        32,
        (1, 6, -15),
        42,
        (-3, -4, -13),
        46,
        (2, -3, -9),
        50,
        (3, -26, 24),
        54,
        (11, -9, 48),
        58,
        (1, -8, 17),
        62,
        -6,
    )
    p(
        "front_left_outer",
        "front_right_outer",
        10,
        -29,
        14,
        -12,
        20,
        16,
        26,
        -7,
        42,
        -4,
        48,
        21,
        54,
        -37,
        60,
        11,
    )
    for i, row in enumerate(("middle", "front", "back")):
        p(
            row + "_left_ankle",
            row + "_right_ankle",
            8,
            14,
            16,
            32,
            24,
            58 - 9 * i,
            36,
            66 - 8 * i,
            44,
            43 - 5 * i,
            52,
            -24 + i * 6,
            58,
            16,
            62,
            0,
        )


AUTHORS["MoscoRotor"] = rotor

STING = (4, 7)
STING_RADIUS = 1.6
TETHER_LIMIT = 8
SIPS = (36, 44, 52)


def siphon(c):
    a, p = c.add, c.pair
    # Hunch backwards on four feet, thrust the needle without extending the
    # body beyond the first contact. The reservoir swells on each transfer.
    c.shift(
        "root",
        8,
        (0, 2, 2),
        18,
        (0, 5, 7),
        24,
        (0, 3, 6),
        28,
        (0, 5, -8),
        32,
        (0, 4, -3),
        36,
        (0, 4, 0),
        52,
        (0, 4, 0),
        56,
        (0, 6, 5),
        62,
        2,
        68,
        0,
    )
    a("warped_mosco_base", 6, (0, -6, 1), 16, (3, 2, 0), 22, 2, 28, -6, 32, -3, 36, 0, 52, 0, 56, 6, 62, 1)
    a(
        "proboscis",
        6,
        24,
        14,
        46,
        20,
        16,
        24,
        4,
        28,
        5,
        32,
        2,
        36,
        -1,
        40,
        2,
        44,
        -1,
        48,
        2,
        52,
        -1,
        56,
        28,
        60,
        39,
        66,
        -4,
    )
    a("thorax", 8, 4, 18, -7, 24, 3, 28, -12, 34, -2, 42, 1, 48, -1, 54, 3, 60, -4)
    a(
        "abdomen",
        10,
        13,
        18,
        17,
        28,
        -12,
        32,
        11,
        36,
        -12,
        40,
        2,
        44,
        -15,
        48,
        -2,
        52,
        -18,
        58,
        11,
        64,
        7,
        68,
        -3,
    )
    a("blood_reservoir", 16, -15, 26, 28, 36, -21, 40, 2, 44, -16, 48, -2, 52, -12, 60, 24, 66, -4, axis="z")
    c.shift("blood_reservoir", 14, 1, 28, 3, 36, -1, 40, 1, 44, -3, 48, 0, 52, -5, 56, -2, 64, 0)
    p(
        "front_left",
        "front_right",
        6,
        (8, -10, -5),
        12,
        (12, -24, 11),
        20,
        (16, -31, 23),
        26,
        (3, -6, 38),
        28,
        (-6, 9, -14),
        34,
        (2, -3, 7),
        40,
        (0, -9, 12),
        52,
        (5, -23, 16),
        56,
        (13, -8, 35),
        62,
        (4, 5, -6),
        68,
        (3, -6, 4),
    )
    p("front_left_outer", "front_right_outer", 12, -13, 24, -22, 28, 9, 36, -11, 52, -13, 58, 8, 66, -6)
    a("wings", 12, 12, 16, 23, 24, 17, 28, -10, 32, 7, 48, 11, 54, -5, 60, 9, 66, 1)
    p("front_left_ankle", "front_right_ankle", 8, 19, 16, 42, 24, 54, 28, 8, 32, 16, 52, 19, 56, 46, 64, 6)
    p("middle_left_ankle", "middle_right_ankle", 12, -7, 18, -12, 24, 3, 28, 22, 36, 9, 52, 9, 60, -6, 68, 0)


AUTHORS["MoscoSiphon"] = siphon
