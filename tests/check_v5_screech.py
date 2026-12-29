"""Check the one-shot cast and its repeat guard after building boss_v5_dev."""

import json
import random
from zipfile import ZipFile

import numpy as np

from check_art_models import ROOT, check_motion
from v5_ai import V5Env, V5State, V5Target, choose_v5_move
from v5_cast_art import compile_cast
from v5_screech import MOVE, VOLUMES, head_point
from v5_cast_rigs import cast_rig

OUT = ROOT / "out/boss_v5_dev"


def check_body_and_wave():
    rig = cast_rig("forsaken")
    model = json.loads((OUT / "models/forsaken_v5.bbmodel").read_bytes())
    assert list(check_motion(model, {MOVE.id})) == [MOVE.id]
    (clip,) = (c for c in model["animations"] if c["name"] == MOVE.id)
    assert clip["loop"] == "once" and clip["length"] * 20 == MOVE.total_t

    def body(t):
        return np.array([json.loads(m.replace("f", "")) for _, m in rig.pose(MOVE.id, t / MOVE.total_t)])

    assert not np.allclose(body(0), body(20))
    np.testing.assert_allclose(body(0), body(50), atol=0.00001)
    prop = compile_cast("forsaken", MOVE)
    poses = [{bone: m[:3, 3] for bone, _, m in prop.pose(t)} for t in range(37)]
    for t in range(0, 21, 2):
        jaw = np.array(head_point(rig, t, (0, 69, -25))) * [-1, 1, -1] / 16
        np.testing.assert_allclose(poses[t]["breath"], jaw)
    np.testing.assert_allclose(poses[16]["crest"], poses[16]["breath"])
    np.testing.assert_allclose(poses[20]["crest"], [0, 2, 12])
    assert all(poses[t]["crest"][2] < poses[t + 1]["crest"][2] for t in range(16, 26))
    for e in prop.model["elements"]:
        if e["name"].startswith("edge_"):
            x, _, z = e["origin"]
            width2 = max(r * r - (9 - z / 2 - d) ** 2 for d, r in VOLUMES)
            assert abs(abs(x) / 2 - np.sqrt(width2)) < 0.00003


def check_packed():
    with ZipFile(OUT / "zzzz_trip_monogatari_26_3.zip") as dp:

        def read(name):
            return dp.read(f"data/trip_monogatari/function/dp_boss/v5/forsaken/{name}.mcfunction").decode()

        cast = read(MOVE.key + "/cast")
        assert cast.count("entity.warden.sonic_boom") == 1 and "particle minecraft:sonic_boom" not in cast
        hits = [line for line in cast.splitlines() if "hit_apply" in line]
        assert len(hits) == 4 and all("matches 20 " in line for line in hits)
        assert "tm.v4.rig" in read(f"pose/{MOVE.key}/18")
        for bone, tick in (("crest", 26), ("wake", 26), ("edge", 22), ("breath", 22)):
            assert any(
                f"{MOVE.key}.{bone}," in line and "kill @s" in line
                for line in read(f"hook/{MOVE.key}/{tick}").splitlines()
            )


def check_repeat():
    state = V5State(uid=1, hp_pct=100, prev1=MOVE.slot)
    state.cooldowns = {i: 99 for i in state.cooldowns}
    target = V5Target(uid=9, distance=6)

    def step():
        return choose_v5_move("forsaken", state, [target], V5Env(), random.Random(63))

    assert step().action == "reposition" and state.wait_count == 0
    state.cooldowns[MOVE.slot] = 0
    assert step().action == "wait_reposition"
    assert step().action == "wait_reposition"
    assert step().chosen == MOVE and state.wait_count == 0


if __name__ == "__main__":
    check_body_and_wave()
    check_packed()
    check_repeat()
    print("OK: one Forsaken screech, grounded recovery, edge positions, one contact tick, two repeat waits")
