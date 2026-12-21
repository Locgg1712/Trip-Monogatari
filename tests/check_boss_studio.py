"""Offline checks for the boss previews. Never edit the live pack or user models."""
import base64
import io
import json
import math
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.boss_gaze import GAZE, write_gaze

MODELS = ROOT / "models/bosses"
DP = ROOT / "datapack/trip_monogatari/data/trip_monogatari/function/dp_boss"


def read(path):
    model = json.loads(path.read_bytes())
    for texture in model["textures"]:
        data = base64.b64decode(texture["source"].split(",", 1)[1], validate=True)
        with Image.open(io.BytesIO(data)) as img:
            img.verify()
    return model


def check_models():
    sys.path.insert(0, str(ROOT / "tools"))
    from v4_rig import BossRig
    from shogun_motion import Rig

    assert len(GAZE) == 22
    assert {p.stem for p in MODELS.glob("*.bbmodel")} == set(GAZE)
    assert not list((ROOT / "boss_studio").rglob("*.bbmodel"))
    for name in GAZE:
        model = read(MODELS / f"{name}.bbmodel")
        assert model["name"] == name + "_v4"
        clips = [a["name"] for a in model["animations"]]
        assert clips.count("idle") == 1
        rig = Rig() if name == "master_samurai" else BossRig(name)
        assert model == rig.model, (name, "refresh generated clips with the V4 builder")


def check_shogun():
    model = read(MODELS / "master_samurai.bbmodel")
    after = {a["name"]: a for a in model["animations"]}
    assert {"ShogunIaidoDash", "ShogunParryCounter", "ShogunCrimsonStorm"} <= after.keys()
    for key in ("blade_storm", "skill_2"):
        clip = after[key]
        assert clip["length"] == 2.4
        tracks = {v["name"]: v["keyframes"] for v in clip["animators"].values()}
        assert not {"halo_group", "halo_ring"}.intersection(tracks)
        for i in range(1, 7):
            frames = tracks[f"sword_{i:02}"]
            positions = [k for k in frames if k["channel"] == "position"]
            z = [float(k["data_points"][0]["z"]) for k in positions]
            assert z[0] == z[-1] == 0 and min(z) < -40
            assert all(0 <= k["time"] <= clip["length"] for k in frames)


def check_gaze():
    def compare(key, lines):
        assert (DP / (key + ".mcfunction")).read_text(encoding="utf8").splitlines() == lines, key
        for line in lines:
            if "left_rotation set value" in line:
                q = [float(x.rstrip("f")) for x in line.split("[")[-1].rstrip("]").split(",")]
                assert len(q) == 4 and math.isclose(sum(x*x for x in q), 1, abs_tol=0.00001)
    write_gaze(compare)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the assertions are active")
    check_models()
    check_shogun()
    check_gaze()
    print("OK: 22 canonical V4 models, embedded textures, Shogun, gaze functions")
