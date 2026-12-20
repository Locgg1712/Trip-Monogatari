"""Inspect authored keys, exported Blockbench files and actual datapack poses."""

import json
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from v4_ai import ROSTER, ROTATIONS, SUMMON
from v4_rig import BossRig
from v4_clips import last_wave

OUT = ROOT / "out/boss_v4"
EXPECTED = {m.id for group in list(ROSTER.values())[:6] for m in group}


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


def test_clips():
    seen = set()
    unique = set()
    with ZipFile(OUT / "zzzz_trip_monogatari_26_3.zip") as z:

        def read(key):
            return z.read("data/trip_monogatari/function/dp_boss/v4/" + key + ".mcfunction").decode()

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
                if move == SUMMON:
                    assert pose in read(base + "intro")
                else:
                    assert pose + "/settle" in read(base + "recover") and read(pose + "/settle")
                    assert round(clip["length"] * 20) == last_wave(move) + 14
                # A key on a discarded part would be invisible. Check the
                # exported geometry at several points, including contact.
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
