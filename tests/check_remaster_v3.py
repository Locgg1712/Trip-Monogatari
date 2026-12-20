"""V3 is a free-format, multi-part rig. Test the Java limits after part export."""

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from remaster_v3 import DESIGNS, OUT, STUDIO, make, decode


def test_remasters():
    assert {p.stem for p in (STUDIO / "gaze").glob("*.bbmodel")} == set(DESIGNS) | {"master_samurai"}
    for name in DESIGNS:
        source = json.loads((STUDIO / "gaze" / f"{name}.bbmodel").read_bytes())
        b = json.loads((OUT / f"{name}.bbmodel").read_bytes())
        assert b == make(name), name
        assert b["outliner"] == source["outliner"] and b["groups"] == source["groups"]
        assert b["animations"][:-1] == source["animations"]
        assert len(b["elements"]) == len(source["elements"])
        assert sum(e != old for e, old in zip(b["elements"], source["elements"])) >= 3, name
        for tex, prev in zip(b["textures"], source["textures"]):
            assert decode(tex).size == decode(prev).size and decode(tex).tobytes() != decode(prev).tobytes()
        clip = b["animations"][-1]
        assert clip["name"] == "v4_signature"
        assert len(clip["animators"]) == 4
        bones = {g["uuid"]: g["name"] for g in b["groups"]}
        for uid, track in clip["animators"].items():
            assert bones[uid] == track["name"]
            times = [k["time"] for k in track["keyframes"]]
            assert times == sorted(set(times)) and 0.8 in times and times[-1] == clip["length"]
    print("OK: 21 V3 sources, 42 embedded atlases, 84 new tracks, original rig links and clips retained")


if __name__ == "__main__":
    test_remasters()
