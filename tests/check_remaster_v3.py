"""Verify inherited skeleton links and signatures on the canonical V4 models."""

import json
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from remaster_v3 import DESIGNS

MODELS = Path(__file__).resolve().parents[1] / "models/bosses"


def test_remasters():
    assert {p.stem for p in MODELS.glob("*.bbmodel")} == set(DESIGNS) | {"master_samurai"}
    for name in DESIGNS:
        b = json.loads((MODELS / f"{name}.bbmodel").read_bytes())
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

            assert set(links(b)) == {g["uuid"] for g in b["groups"]}
            features = {
                "mega_knight": {"crusher", "hammer", "furnace"},
                "royal_guard": {"pike", "lance", "pennon"},
                "blighted_marrow": {"tail_joint_a", "tail_joint_b", "scorpion_hook"},
                "forsaken": {"hood", "shroudl", "strut5r"},
            }
            assert features[name] <= {e["name"] for e in b["elements"]}
        clip, = [a for a in b["animations"] if a["name"] == "v4_signature"]
        assert {t["name"] for t in clip["animators"].values()} == set(DESIGNS[name][3])
        bones = {g["uuid"]: g["name"] for g in b["groups"]}
        for uid, track in clip["animators"].items():
            assert bones[uid] == track["name"]
            times = [k["time"] for k in track["keyframes"]]
            assert times == sorted(set(times)) and 0.8 in times and times[-1] == clip["length"]
    print("OK: 21 V4 signatures, resculpted rig links and keyframes")


if __name__ == "__main__":
    test_remasters()
