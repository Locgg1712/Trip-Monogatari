"""Forsaken's single intake, pressure release and recovery. V5 only."""

import json
import numpy as np

from v4_clips import Clip
from v4_rig import BossRig, compile_tracks
from v5_ai import ALL_V5_MOVES

MOVE = next(m for m in ALL_V5_MOVES["forsaken"] if m.id == "ForsakenSonicScreech")
# The live strike is the union of these volumes, not an ideal cone.
VOLUMES = ((3, 1.8), (6, 2.8), (9, 3.6), (12, 4.4))


def rig_for_screech():
    r = BossRig("forsaken")
    assert MOVE.contact_t == 20 and MOVE.total_t == 50
    c = Clip(r.model, MOVE.id, MOVE.total_t)
    # A forward lean is negative X. Load the right shoulder before the left.
    c.add("torso", 6, (-8, 7, -3), 12, (11, 3, 0), 14, 14, 18, -28, 20, -32, 24, -17, 30, -23, 42, -3)
    c.shift("torso", 6, (0, -2, -1), 14, (0, 1, 2), 20, (0, -3, -3), 24, (0, 0, 0), 30, (0, -3, -1), 42, 0)
    c.add("h_head", 4, (-7, -17, 8), 8, (4, -5, 3), 14, 16, 18, 4, 20, 9, 24, 11, 32, -9, 40, -4)
    c.add("jaw", 8, -6, 14, -24, 16, -50, 20, -62, 24, -41, 30, -14, 34, -3)
    c.add("arm_left", 8, (32, 0, 18), 14, (28, 0, 60), 20, (-18, 6, 38), 28, (5, 0, 13), 38, -4)
    c.add("arm_right", 6, (17, 0, -28), 12, (39, 0, -55), 18, (-24, -8, -45), 24, (-12, 0, -22), 36, 8)
    c.pair("forearm_left", "forearm_right", 10, 36, 16, 16, 20, -9, 28, 10, 40, 4, axis="x")
    c.pair(
        "wing_left_in",
        "wing_right_in",
        8,
        (4, -26, -8),
        14,
        (10, -39, 4),
        20,
        (-5, 15, 19),
        24,
        (0, 7, 9),
        34,
        (2, -14, -6),
        44,
        (0, -3, -2),
    )
    c.pair(
        "wing_left_out",
        "wing_right_out",
        10,
        (0, -18, -14),
        16,
        (0, -28, -24),
        22,
        (6, 23, 16),
        26,
        (2, 14, 7),
        38,
        (0, -6, -8),
    )
    c.add("void_core", 12, 72, 20, 190, 28, 258, 40, 80, axis="y")
    c.add("void_effects", 8, -10, 16, -80, 24, -140, 38, -32, axis="y")
    clip = c.export()
    r.clips[MOVE.id] = (clip["length"], compile_tracks(clip))
    r.model["animations"] = [a for a in r.model["animations"] if a["name"] != MOVE.id] + [clip]
    return r


def head_point(rig, tick, point):
    """Anchor detail to the same packed head transform seen by the client."""
    uid = next(g["uuid"] for g in rig.model["groups"] if g["name"] == "h_head")
    part = rig.parts[uid]
    raw = dict(rig.pose(MOVE.id, tick / MOVE.total_t))[part.part_name]
    mat = np.array(json.loads(raw.replace("f", ""))).reshape(4, 4)
    flip = np.diag([-1, 1, -1])
    local = np.array(point) - rig.nodes[uid][1]
    bb = flip @ (mat[:3, :3] @ flip @ local / part.part_scale + mat[:3, 3] * 16)
    return tuple(round(float(v), 4) for v in bb)


def emit_pose(fn, call, out, uid):
    rig = rig_for_screech()
    (out / "models/forsaken_v5.bbmodel").write_text(
        json.dumps(rig.model, separators=(",", ":")), encoding="utf-8"
    )
    prefix = "pose/" + MOVE.key
    dispatch = []
    previous = {}
    for t in range(0, MOVE.total_t, 2):
        updates = []
        for name, mat in rig.pose(MOVE.id, (t + 2) / MOVE.total_t):
            if previous.get(name) == mat:
                continue
            previous[name] = mat
            updates.append(
                f"execute as @e[type=item_display,tag=tm.v4.rig,tag=tm.p.{name},distance=..48] {uid} "
                "run data merge entity @s {start_interpolation:0,interpolation_duration:2,transformation:"
                + mat
                + "}"
            )
        if updates:
            fn(f"{prefix}/{t}", *updates)
            dispatch.append(f"execute if score @s v5.time matches {t} run {call}{prefix}/{t}")
    fn(prefix, *dispatch)
