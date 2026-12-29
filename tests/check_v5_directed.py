"""Validate each V5-only body clip against the packaged commands and props."""

import json
from zipfile import ZipFile

import numpy as np

from check_art_models import ROOT, check_motion
from v5_ai import ALL_V5_MOVES
from v5_cast_art import RETIRE, compile_cast
from v5_cast_rigs import AUTHORS, cast_rig
from v5_darkness import MOVE, SHELTERS, SAFE_RADIUS, WAVES

OUT = ROOT / "out/boss_v5_dev"


def check_darkness(prop, read):
    cast = read(MOVE.key + "/cast")
    assert cast.count("/hit_apply ") == len(WAVES)
    gap = read(MOVE.key + "/mark_gap")
    dots = [e["origin"] for e in prop.model["elements"] if e["name"].startswith("refuge_") and e["to"][1] > 0.8]
    assert len(dots) == len(SHELTERS)
    for (tick, radius), name in zip(WAVES, ("veil", "spires", "rift")):
        assert (
            f"matches {tick} as @a[gamemode=survival,tag=!tm.v5.in_gap.forsaken,distance=..{radius:.1f}]"
            in cast
        )
        assert (
            cast.count(f"matches {tick} run function trip_monogatari:dp_boss/v5/forsaken/{MOVE.key}/mark_gap")
            == 1
        )
        pose = {b: m for b, _, m in prop.pose(tick)}
        edges = [e["origin"] for e in prop.model["elements"] if e["name"].startswith(name + "_")]
        outer = max(np.linalg.norm(np.array(p)[[0, 2]]) for p in edges)
        np.testing.assert_allclose(outer * pose[name][0, 0] / 16, radius)
        for point, d in zip(dots, SHELTERS):
            z = pose["refuge"][2, 3] - point[2] * pose["refuge"][2, 2] / 16
            assert (
                z == d and f"positioned ^ ^ ^{d} run tag @a[gamemode=survival,distance=..{SAFE_RADIUS}]" in gap
            )
            outlines = [
                e
                for e in prop.model["elements"]
                if e["name"].startswith("refuge_")
                and e["to"][1] < 0.8
                and (e["origin"][2] - point[2]) ** 2 + e["origin"][0] ** 2 < 4 * SAFE_RADIUS**2
            ]
            assert len(outlines) == 8
            for edge in outlines:
                apothem = np.linalg.norm((np.array(edge["origin"]) - point)[[0, 2]]) * pose["refuge"][0, 0] / 16
                np.testing.assert_allclose(apothem, SAFE_RADIUS * np.cos(np.pi / 8))


def check_all():
    checked = set()
    with ZipFile(OUT / "zzzz_trip_monogatari_26_3.zip") as dp:
        for boss, moves in ALL_V5_MOVES.items():
            names = AUTHORS.keys() & {m.id for m in moves}
            if not names:
                continue

            def read(key):
                return dp.read(f"data/trip_monogatari/function/dp_boss/v5/{boss}/{key}.mcfunction").decode()

            rig = cast_rig(boss)
            model = json.loads((OUT / f"models/{boss}_v5.bbmodel").read_bytes())
            assert sorted(check_motion(model, names)) == sorted(names)
            for move in moves:
                if move.id not in names:
                    continue
                (clip,) = [c for c in model["animations"] if c["name"] == move.id]
                assert clip["loop"] == "once" and clip["length"] * 20 == move.total_t

                def pose(f):
                    return np.array([json.loads(raw.replace("f", "")) for _, raw in rig.pose(move.id, f)])

                np.testing.assert_allclose(pose(0), pose(1), atol=1e-5)
                assert not np.allclose(pose(0), pose(move.contact_t / move.total_t))
                assert "v5.time matches" in read("pose/" + move.key)
                prop = compile_cast(boss, move)
                for bone, tick in RETIRE.get(move.id, {}).items():
                    assert bone in prop.models
                    lines = read(f"hook/{move.key}/{tick}").splitlines()
                    assert any(f"{move.key}.{bone}," in line and "kill @s" in line for line in lines)
                if move.id == MOVE.id:
                    check_darkness(prop, read)
                checked.add(move.id)
    assert checked == AUTHORS.keys()
    print(f"OK: {len(checked)} directed clips, poses, contacts, retirements and Darkness shelters")


if __name__ == "__main__":
    check_all()
