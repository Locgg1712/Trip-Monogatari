"""Mimic V5. Distances in the cast frame, poses in Blockbench pixels."""

import json
import numpy as np

LASH = (3, 6)
LASH_RADIUS = 1.4
LAND = 4
JAW_RADIUS = 2.2
COINS = (-2.5, 2.5)
ROW = 5
BITE = 1.5


def lash(c):
    # Draw the tongue across the lip, unroll from the root, tug twice on the way back.
    c.shift("root", 8, 0.8, 14, 0.35, 22, 0.35, 28, 0.85, 34, 0)
    a, p = c.add, c.pair
    c.shift(
        "mimic_base", 8, (0, 2, 3), 12, (0, 3, 2), 16, (0, 0, -3), 20, (0, 0, -3), 26, (0, 3, 3), 32, (0, 1, 0)
    )
    a("mimic_base", 8, (4, -9, 2), 14, (0, 0, 0), 20, 0, 26, (6, 4, -2), 34, -1)
    a("lid_upper", 6, -12, 12, 26, 16, 10, 22, 6, 26, 16, 32, -12, 36, 4)
    a("h_eye_central", 8, (4, 16, 0), 16, -12, 24, -5, 32, 10)
    a("tongue_1", 6, (16, 20, 0), 12, (8, -9, 0), 16, -10, 20, -10, 26, (14, 9, 0), 34, 0)
    a("tongue_2", 8, (12, 24, -9), 12, (4, 9, -4), 16, -6, 20, -6, 26, 15, 32, -12, 36, 5)
    a(
        "tongue_3",
        6,
        (-18, 8, 0),
        10,
        (34, 38, -10),
        14,
        72,
        16,
        84,
        20,
        84,
        24,
        54,
        28,
        (22, -28, 0),
        32,
        -20,
        38,
        7,
    )
    p("tentacle_side_l", "tentacle_side_r", 8, 16, 16, -32, 24, 15, 32, -6)
    p("claw_front_l", "claw_front_r", 8, 11, 14, -5, 22, -5, 28, 12, 34, 0, axis="x")


def chomp(c):
    a, p = c.add, c.pair
    # Hold on hind feet, vault, close on the ground. The smaller second arc
    # is the recoil. The shell stays jammed shut through the punish window.
    c.shift(
        "root",
        6,
        (0, 0.35, 2),
        10,
        (0, 0.45, 4),
        12,
        (0, 6, 0),
        14,
        (0, 21, -11),
        16,
        (0, 31, -24),
        18,
        (0, 34, -38),
        20,
        (0, 29, -51),
        22,
        (0, 17, -60),
        24,
        (0, 0, -64),
        28,
        (0, 0, -64),
        32,
        (0, 0.2, -62),
        36,
        (0, 0.45, -60),
        40,
        (0, 16, -44),
        42,
        (0, 18, -31),
        46,
        (0, 4, -4),
        48,
        0,
    )
    a("mimic_base", 10, 4, 16, 26, 20, -6, 22, -19, 24, 0, 30, 0, 34, (1, 0, 4), 36, 2, 42, 12, 46, -6, 48, 0)
    a("lid_upper", 8, -22, 12, -18, 18, 38, 22, 31, 24, -43, 26, -32, 28, -41, 36, -39, 40, -11, 46, 10, 48, -6)
    a("tongue_1", 10, -14, 18, 18, 22, -15, 24, -24, 36, -22, 44, 9)
    a("tongue_2", 10, -17, 18, 3, 22, -12, 24, -23, 36, -21, 44, -8)
    a("tongue_3", 10, 24, 18, 47, 22, 78, 24, 29, 36, 37, 42, -23, 46, 12)
    p("leg_front_l", "leg_front_r", 10, 6, 16, 44, 22, -27, 24, 0, 34, 0, 40, -27, 46, 6, 48, 0, axis="x")
    p("leg_back_l", "leg_back_r", 10, -7, 14, -33, 20, 24, 24, 0, 36, 0, 42, 23, 46, -5, 48, 0, axis="x")
    p("tentacle_front_l", "tentacle_front_r", 10, 14, 18, -50, 24, 0, 28, 0, 34, 9, 42, 27, 48, 0)
    p("tentacle_side_l", "tentacle_side_r", 8, -11, 18, 39, 24, -28, 30, -12, 38, 14, 44, -26, 48, 7)


def shower(c):
    # A single sneeze. Left and right tendrils count the two dangerous coins.
    a = c.add
    c.shift("mimic_base", 4, 2, 8, 5, 12, (0, 3, 2), 16, 1, 20, 0, 26, 4, 32, 2, 40, 1)
    a(
        "mimic_base",
        4,
        (1, 8, -3),
        8,
        (12, 0, 0),
        12,
        (-7, 0, 0),
        16,
        0,
        20,
        0,
        26,
        (3, -12, 4),
        32,
        (1, 7, -2),
        40,
        0,
    )
    a("lid_upper", 4, -15, 8, 31, 12, 22, 16, -18, 20, -4, 22, -23, 28, 5, 34, -12, 44, 2)
    a("h_eye_central", 6, 18, 12, 27, 18, -12, 24, (-6, 21, 0), 32, (-8, -17, 0), 42, 0)
    a("tongue_1", 6, -9, 10, -20, 16, 5, 22, -8, 32, 6, 42, -4)
    a("tongue_3", 6, -12, 10, 44, 16, -14, 24, 12, 34, -9, 40, 3)
    a(
        "tentacle_side_l",
        4,
        (0, -16, 21),
        10,
        (15, 28, -48),
        18,
        (0, 23, -34),
        22,
        (0, -12, 23),
        34,
        (0, 14, -17),
        44,
        (0, -8, 11),
    )
    a(
        "tentacle_side_r",
        6,
        (0, 14, -17),
        12,
        (18, -26, 43),
        20,
        (0, -18, 31),
        22,
        (0, 8, -15),
        30,
        (0, -12, 28),
        40,
        (0, 8, -12),
    )
    c.pair("tentacle_front_l", "tentacle_front_r", 8, 15, 16, 0, 22, 7, 26, 16, 34, 0)


AUTHORS = {"MimicTongueLash": lash, "MimicLeapingChomp": chomp, "MimicCoinTrap": shower}


def matrix(rig, move, t, name):
    raw = dict(rig.pose(move.id, t / move.total_t))[name]
    return np.array(json.loads(raw.replace("f", ""))).reshape(4, 4)


def tongue_tip(rig, move, t):
    m = matrix(rig, move, t, "v4_2")
    return m[:3, 3] + m[:3, :3] @ np.array([0, -11.5, 1.3]) / 16


def body_command(rig, move, t, uid):
    x, y, z = matrix(rig, move, t, "v4_9")[:3, 3]
    return (
        f"execute positioned ^{x:.5f} ^{max(0,y-.75):.5f} ^{z:.5f} as @e[type=interaction,"
        f"tag=tm.hitbox_body,tag=tm.bid.mimic,distance=..24] {uid} run tp @s ~ ~ ~"
    )
