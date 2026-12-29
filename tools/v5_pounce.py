"""Forsaken V5. One low hunting leap and a wing-assisted disengage."""

from v4_clips import Clip
from v4_rig import compile_tracks
from v5_ai import ALL_V5_MOVES
from v5_screech import rig_for_screech

MOVE = next(m for m in ALL_V5_MOVES["forsaken"] if m.id == "ForsakenShadowPounce")
DISTANCE, RADIUS = 6, 2.2
# Every two ticks in Blockbench units. The hips stop short of the target
# so that the extended claws, not the feet, land on the mark.
TRAVEL = (
    0,
    0,
    0,
    -1,
    -3,
    -5,
    -6,
    -6,
    1,
    12,
    24,
    36,
    48,
    58,
    61,
    61,
    61,
    61,
    60,
    53,
    42,
    30,
    18,
    8,
    1,
    0,
    0,
    0,
    0,
)
LIFT = (
    0,
    0.3,
    0.5,
    0.4,
    0.2,
    0,
    -2,
    -4,
    3,
    14,
    21,
    21,
    14,
    -4.9,
    -7,
    -6,
    -3,
    -2,
    -1,
    8,
    16,
    19,
    17,
    11,
    3,
    -1,
    0,
    0.5,
    0,
)


def rig_for_pounce():
    rig = rig_for_screech()
    assert MOVE.contact_t == 26 and MOVE.total_t == 56
    c = Clip(rig.model, MOVE.id, MOVE.total_t)
    a = c.add
    a(
        "torso",
        4,
        (-6, -14, 3),
        10,
        (-26, -13, 7),
        14,
        (-36, -8, 4),
        18,
        -49,
        22,
        (-58, 5, -6),
        26,
        (-52, 6, -4),
        28,
        -51,
        34,
        (-40, 9, -3),
        38,
        -8,
        42,
        9,
        48,
        -6,
        50,
        -18,
    )
    a(
        "h_head",
        4,
        (6, 19, -6),
        10,
        (17, 13, -4),
        14,
        29,
        20,
        37,
        24,
        24,
        28,
        11,
        32,
        22,
        38,
        -3,
        44,
        -18,
        50,
        8,
    )
    a("jaw", 12, -2, 20, -24, 24, -41, 28, -4, 34, -12, 42, -2)
    a(
        "arm_left",
        8,
        (-12, 5, 27),
        14,
        (-22, 14, 23),
        18,
        (68, 8, 30),
        22,
        (114, -6, 10),
        26,
        (60, 5, -6),
        30,
        (64, 9, -8),
        36,
        (39, 3, 6),
        42,
        (44, 0, 14),
        50,
        -9,
    )
    a(
        "arm_right",
        8,
        (49, -10, -12),
        14,
        (51, -12, -18),
        18,
        (114, 8, -16),
        22,
        (126, 13, -8),
        26,
        (63, -7, 4),
        30,
        (58, -7, 5),
        36,
        (48, 0, -10),
        44,
        22,
        50,
        -6,
    )
    a("forearm_left", 8, 19, 14, 28, 20, 49, 24, 24, 26, -11, 32, -6, 42, 13, 50, 7)
    a("forearm_right", 12, 7, 18, 27, 22, 18, 26, -11, 32, -7, 40, 29, 48, 9)
    c.pair(
        "wing_left_in",
        "wing_right_in",
        8,
        (17, -26, 15),
        14,
        (28, -48, 9),
        18,
        (-7, 14, -24),
        22,
        (-14, -12, -8),
        26,
        (5, -36, 25),
        32,
        (8, -21, 14),
        36,
        (-9, 7, 32),
        40,
        (6, 28, -23),
        46,
        (13, -14, -9),
        52,
        (2, -5, 8),
    )
    c.pair(
        "wing_left_out",
        "wing_right_out",
        12,
        (3, -38, -15),
        16,
        (7, -52, -7),
        20,
        (6, 14, -21),
        26,
        (-17, -12, 18),
        30,
        (-8, -21, 13),
        38,
        (2, 18, 26),
        42,
        (-12, 15, -21),
        48,
        (7, -15, -8),
        54,
        (0, -3, 2),
    )
    a("void_core", 14, -58, 24, 42, 30, 89, 44, 18, axis="y")
    a("void_effects", 14, -35, 22, -6, 30, 28, 40, 11, axis="y")
    a("leg_left", 8, 21, 14, 44, 18, -8, 22, 16, 26, 48, 28, 56, 34, 32, 40, 38, 46, 16, 50, 28)
    a("leg_right", 8, 15, 14, 38, 18, -24, 22, -39, 26, 42, 28, 51, 34, 30, 40, 7, 46, -6, 50, 24)
    a("shin_left", 8, -42, 14, -84, 18, -24, 22, -64, 26, -87, 28, -101, 34, -63, 40, -45, 46, -25, 50, -56)
    a("shin_right", 8, -32, 14, -77, 18, -16, 22, -17, 26, -81, 28, -94, 34, -58, 40, -31, 46, -24, 50, -50)
    c.shift("root", *[v for i in range(1, 28) for v in (i * 2, (0, LIFT[i], -TRAVEL[i]))])
    clip = c.export()
    rig.clips[MOVE.id] = (clip["length"], compile_tracks(clip))
    rig.model["animations"] = [m for m in rig.model["animations"] if m["name"] != MOVE.id] + [clip]
    return rig


def emit_hitbox(fn, uid):
    # Use the locked attack anchor and the CURRENT pose. Keep the carrier
    # on solid ground and let only the interaction follow the airborne rig.
    body = f"as @e[type=interaction,tag=tm.hitbox_body,distance=..24] {uid} run tp @s"
    fn("pounce_reset", "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid", f"execute {body} ~ ~ ~")
    assert len(TRAVEL) == len(LIFT) == MOVE.total_t // 2 + 1
    fn(
        "pounce_hitbox",
        *[
            f"execute if score @s v5.time matches {2*i} {body} ^ ^{max(0,y)/16} ^{z/16}"
            for i, (y, z) in enumerate(zip(LIFT, TRAVEL))
        ],
    )
