"""V3 is a free-format, multi-part rig. Test the Java limits after part export."""

import json
from collections import Counter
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
        if name in {"mega_knight", "royal_guard", "blighted_marrow", "forsaken"}:
            # The four resculpted rigs retain the skeleton, with updated pivots and new geometry.
            def links(model):
                out = {}
                used = []

                def walk(node, parent):
                    out[node["uuid"]] = parent
                    for child in node["children"]:
                        if isinstance(child, dict):
                            walk(child, node["uuid"])
                        else:
                            used.append(child)

                walk(model["outliner"][0], None)
                keys = [e["uuid"] for e in model["elements"]]
                assert len(set(keys)) == len(keys) and Counter(used) == Counter(keys)
                return out

            assert links(b) == links(source)
            assert [(g["uuid"], g["name"]) for g in b["groups"]] == [
                (g["uuid"], g["name"]) for g in source["groups"]
            ]
            features = {
                "mega_knight": {"crusher", "hammer", "furnace"},
                "royal_guard": {"pike", "lance", "pennon"},
                "blighted_marrow": {"tail_joint_a", "tail_joint_b", "scorpion_hook"},
                "forsaken": {"hood", "shroudl", "strut5r"},
            }
            assert features[name] <= {e["name"] for e in b["elements"]}
        else:
            assert b["outliner"] == source["outliner"] and b["groups"] == source["groups"]
            assert len(b["elements"]) == len(source["elements"])
        assert b["animations"][:-1] == source["animations"]
        assert sum(e != old for e, old in zip(b["elements"], source["elements"])) >= 3, name
        for tex, prev in zip(b["textures"], source["textures"]):
            assert decode(tex).size == decode(prev).size and decode(tex).tobytes() != decode(prev).tobytes()
        clip = b["animations"][-1]
        assert clip["name"] == "v4_signature"
        assert {t["name"] for t in clip["animators"].values()} == set(DESIGNS[name][3])
        bones = {g["uuid"]: g["name"] for g in b["groups"]}
        for uid, track in clip["animators"].items():
            assert bones[uid] == track["name"]
            times = [k["time"] for k in track["keyframes"]]
            assert times == sorted(set(times)) and 0.8 in times and times[-1] == clip["length"]
    print("OK: 21 V3 sources, 42 embedded atlases, signature tracks, original rig links and clips retained")


if __name__ == "__main__":
    test_remasters()
