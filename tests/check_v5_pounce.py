"""Verify the editor rig, the compiled damage cue and the moving body hitbox."""

import json
from zipfile import ZipFile

import numpy as np

from check_art_models import ROOT, check_motion
from v5_pounce import MOVE, DISTANCE, RADIUS, TRAVEL, LIFT
from v5_cast_rigs import cast_rig
from v5_cast_art import compile_cast

OUT = ROOT / "out/boss_v5_dev"


def check_pounce():
    rig = cast_rig("forsaken")
    model = json.loads((OUT / "models/forsaken_v5.bbmodel").read_bytes())
    assert list(check_motion(model, {MOVE.id})) == [MOVE.id]
    assert next(c["loop"] for c in model["animations"] if c["name"] == MOVE.id) == "once"
    assert max(LIFT) >= 16 and TRAVEL[-1] == LIFT[-1] == 0
    for i, (z, y) in enumerate(zip(TRAVEL, LIFT)):
        pose = dict(rig.pose(MOVE.id, 2 * i / MOVE.total_t))
        torso = np.array(json.loads(pose["v4_0"].replace("f", ""))).reshape(4, 4)
        np.testing.assert_allclose(torso[:3, 3], [0, (38 + y) / 16, z / 16], atol=1e-5)
    prop = compile_cast("forsaken", MOVE)
    at_hit = {bone: mat for bone, _, mat in prop.pose(MOVE.contact_t)}
    for name in ("teeth", "scar"):
        np.testing.assert_allclose(at_hit[name][:3, 3], [0, 0, DISTANCE])
    teeth = [e["origin"] for e in prop.model["elements"] if e["name"].startswith("teeth_")]
    assert len(teeth) == 16
    np.testing.assert_allclose(
        np.linalg.norm(np.array(teeth)[:, [0, 2]], axis=1) * RADIUS / 8, RADIUS, atol=1e-4
    )
    with ZipFile(OUT / "zzzz_trip_monogatari_26_3.zip") as dp:

        def read(name):
            return dp.read(f"data/trip_monogatari/function/dp_boss/v5/forsaken/{name}.mcfunction").decode()

        cast = read(MOVE.key + "/cast")
        hits = [line for line in cast.splitlines() if "hit_apply" in line]
        assert len(hits) == 1 and f"matches 26 positioned ^ ^0.8 ^{DISTANCE}" in hits[0]
        assert f"distance=..{RADIUS}" in hits[0] and "dmg set value 9" in cast
        assert "pounce_hitbox" in cast
        assert "pounce_reset" in read("release") and "pounce_reset" in read("begin_common")
        assert read("begin_common").index("#v5 tm.boss_uid") < read("begin_common").index("tm.dp_anchor")
        for i, line in enumerate(read("pounce_hitbox").splitlines()):
            assert "tm.boss_uid = #v5" in line and line.endswith(f"^ ^{max(0,LIFT[i])/16} ^{TRAVEL[i]/16}")


if __name__ == "__main__":
    check_pounce()
    print("OK: 064 body, ground, takeoff, landing, impact, UID and hitbox reset")
