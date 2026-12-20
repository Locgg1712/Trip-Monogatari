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

STUDIO = ROOT / "boss_studio"
DP = ROOT / "datapack/trip_monogatari/data/trip_monogatari/function/dp_boss"


def read(path):
    model = json.loads(path.read_bytes())
    for texture in model["textures"]:
        data = base64.b64decode(texture["source"].split(",", 1)[1], validate=True)
        with Image.open(io.BytesIO(data)) as img:
            img.verify()
    return model


def check_variants():
    names = {name + ".bbmodel" for name in GAZE}
    assert len(names) == 22
    for folder in ("models", "gaze"):
        assert {p.name for p in (STUDIO / folder).glob("*.bbmodel")} == names
    for name in names:
        src = read(ROOT / "models/bosses" / name)
        paint = read(STUDIO / "models" / name)
        idle = read(STUDIO / "gaze" / name)
        src["textures"][0]["source"] = paint["textures"][0]["source"]
        assert src == paint, name
        for variant in (paint, idle):
            assert sum(a["name"] == "idle" for a in variant["animations"]) == 1
            variant["animations"] = [a for a in variant["animations"] if a["name"] != "idle"]
        assert paint == idle, name


def check_shogun():
    def version(suffix):
        return read(STUDIO / "shogun_v3" / f"shogun_muramasa_v3{suffix}.bbmodel")
    old, new = version(""), version("_1")
    assert old["elements"] == new["elements"] and old["textures"] == new["textures"]
    before, after = [{a["name"]: a for a in m["animations"]} for m in (old, new)]
    assert before.keys() == after.keys() and len(after) == 15
    assert {k for k in after if before[k] != after[k]} == {"blade_storm", "skill_2"}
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
    check_variants()
    check_shogun()
    check_gaze()
    print("OK: 22 texture variants, 22 idle variants, Shogun V3/V3.1, gaze functions")
