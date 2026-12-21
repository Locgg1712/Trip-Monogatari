"""Inspect authored keys, exported Blockbench files and actual datapack poses."""

import json
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from v4_ai import ROSTER, ROTATIONS, SUMMON, SHOGUN
from v4_rig import BossRig
from v4_clips import last_wave
from v4_world_clips import WORM_LINKS
from v4_patterns import pattern

OUT = ROOT / ("out/boss_v4_local" if "--local" in sys.argv else "out/boss_v4")
EXPECTED = {m.id for group in ROSTER.values() for m in group}


def validate_clip(clip, model):
    groups = {b["uuid"]: b["name"] for b in model["groups"]}
    assert len(clip["animators"]) >= 4 and clip["loop"] == "once"
    fingerprint = []
    for uid, track in clip["animators"].items():
        assert groups[uid] == track["name"]
        for channel in {k["channel"] for k in track["keyframes"]}:
            keys = [k for k in track["keyframes"] if k["channel"] == channel]
            times = [k["time"] for k in keys]
            assert times == sorted(set(times)) and times[0] == 0 and times[-1] == clip["length"]
            values = np.array([[float(k["data_points"][0][axis]) for axis in "xyz"] for k in keys])
            assert np.isfinite(values).all() and np.allclose(values[0], values[-1])
            fingerprint.append((track["name"], channel, values.tobytes()))
    return tuple(sorted(fingerprint))


def check_spine(rig, clip):
    ids = {g["name"]: g["uuid"] for g in rig.model["groups"]}
    chain = [rig.parts[ids[name]].part_name for name in WORM_LINKS]
    rest = None
    for t in range(0, round(20 * clip["length"]) + 1, 2):
        frame = dict(rig.pose(clip["name"], t / (20 * clip["length"])))
        positions = np.array(
            [np.fromstring(frame[b][1:-1].replace("f", ""), sep=",").reshape(4, 4)[:3, 3] for b in chain]
        )
        if clip["name"] == "VoidWormCoilCrush" and t in (16, 22, 28):
            move = next(m for m in ROTATIONS["void_worm"] if m.id == clip["name"])
            points = [(p.x, p.z) for p in pattern(move, move.reach) if p.delay == t - move.warning]
            assert np.allclose(positions[:, [0, 2]], points, atol=0.00051)
        lengths = np.linalg.norm(np.diff(positions, axis=0), axis=1)
        if rest is None:
            rest = lengths
        assert np.allclose(lengths, rest, atol=0.0001), (clip["name"], t)


def test_clips():
    seen = set()
    unique = set()
    with ZipFile(OUT / "zzzz_trip_monogatari_26_3.zip") as z:

        def read(key):
            return z.read("data/trip_monogatari/function/dp_boss/v4/" + key + ".mcfunction").decode()

        model = json.loads((OUT / "models/master_samurai.bbmodel").read_bytes())
        for action, m in SHOGUN.items():
            clip = next(c for c in model["animations"] if c["name"] == m.id)
            unique.add(validate_clip(clip, model))
            seen.add(m.id)
            assert read("pose/" + action)
        for name, moves in ROTATIONS.items():
            base = "arena/" + name + "/"
            rig = BossRig(name)
            model = json.loads((OUT / "models" / (name + ".bbmodel")).read_bytes())
            assert model == rig.model
            clips = {a["name"]: a for a in model["animations"]}
            for move in (*moves, *([SUMMON] if name == "witch_kaidaia" else [])):
                if move.id not in EXPECTED:
                    continue
                clip = clips[move.id]
                unique.add(validate_clip(clip, model))
                seen.add(move.id)
                pose = base + "pose/" + move.key
                assert read(pose)
                if name == "void_worm":
                    check_spine(rig, clip)
                # First interpolated target must be the editor pose two ticks
                # ahead for every display, even if it was static last cast.
                first = read(pose + "/0")
                for part, matrix in rig.pose(move.id, 0.1 / clip["length"]):
                    assert any(
                        f"tag=tm.p.{part}," in line and "transformation:" + matrix in line
                        for line in first.splitlines()
                    ), (move.id, part)
                if move == SUMMON:
                    assert pose in read(base + "intro")
                else:
                    assert pose + "/settle" in read(base + "recover") and read(pose + "/settle")
                    assert round(clip["length"] * 20) == last_wave(move) + 14
                # A key on a discarded part would be invisible. Check the
                # exported geometry at several points, including contact.
                if move.id in ("GuardSpearThrust", "ChallengerJudgmentThrust"):
                    bone = "ri_executioner_sword" if name == "royal_guard" else "ri_dueling_scepter"
                    uid = next(g["uuid"] for g in model["groups"] if g["name"] == bone)
                    pose = dict(rig.pose(move.id, 0.8 / clip["length"]))[rig.parts[uid].part_name]
                    matrix = np.fromstring(pose[1:-1].replace("f", ""), sep=",").reshape(4, 4)
                    direction = matrix[:3, 1] / np.linalg.norm(matrix[:3, 1])
                    assert direction[2] > 0.85 and abs(matrix[0, 3] + direction[0] * 3) < 0.45
                samples = []
                for fraction in (0, 0.32, 0.55, 0.72, 1):
                    sample = dict(rig.pose(move.id, fraction))
                    samples.append(sample)
                assert samples[0] == samples[-1]
                assert sum(len({frame[p] for frame in samples}) > 1 for p in samples[0]) >= 3, move.id
    assert seen == EXPECTED and len(unique) == len(seen)
    print(f"OK: {len(seen)} distinct named clips, exported bones, recovery and pose routing")


if __name__ == "__main__":
    test_clips()
