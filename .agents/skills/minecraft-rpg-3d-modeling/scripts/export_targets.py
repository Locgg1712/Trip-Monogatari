#!/usr/bin/env python3
"""export_targets.py - fallback exporters when Blockbench itself is not available.

    python3 scripts/export_targets.py model.bbmodel --to java-item out/model.json     # datapack / Oraxen item model
    python3 scripts/export_targets.py model.bbmodel --to geo out/model.geo.json        # GeckoLib / Bedrock geometry (mods)

PREFER Blockbench's native export when you can run it. These are geometry-only fallbacks (no animations).
After export, ALWAYS load the result back into Blockbench / the game and compare with the source render:
side faces (east/west) and rotation signs are the usual breakage.
"""
import argparse, json, sys


def flat_elements(m):
    return [e for e in m["elements"] if e.get("type", "cube") == "cube"]


def to_java_item(m):
    tw, th = m["resolution"]["width"], m["resolution"]["height"]
    out = {"texture_size": [tw, th], "textures": {"0": "REPLACE:namespace/path", "particle": "REPLACE:namespace/path"}, "elements": []}
    for e in flat_elements(m):
        el = {"name": e["name"], "from": e["from"], "to": e["to"], "faces": {}}
        r = e.get("rotation", [0, 0, 0]); nz = [(i, v) for i, v in enumerate(r) if abs(v) > 1e-6]
        if len(nz) > 1: sys.exit(f"{e['name']}: multi-axis rotation not valid for Java item model - split into child bones/elements")
        if nz:
            i, v = nz[0]; el["rotation"] = {"angle": v, "axis": "xyz"[i], "origin": e["origin"]}
        for f, fd in e["faces"].items():
            u = fd["uv"]
            el["faces"][f] = {"uv": [u[0] * 16 / tw, u[1] * 16 / th, u[2] * 16 / tw, u[3] * 16 / th], "texture": "#0"}
        out["elements"].append(el)
    return out


def to_geo(m):
    ident = m.get("model_identifier") or m["name"]
    bones = []

    def walk(nodes, parent=None):
        for g in nodes:
            if not isinstance(g, dict): continue
            ox, oy, oz = g["origin"]; r = g.get("rotation", [0, 0, 0])
            b = {"name": g["name"], "pivot": [-ox, oy, oz], "cubes": []}
            if parent: b["parent"] = parent
            if any(abs(v) > 1e-6 for v in r): b["rotation"] = [-r[0], -r[1], r[2]]
            ids = {c for c in g.get("children", []) if isinstance(c, str)}
            for e in flat_elements(m):
                if e["uuid"] not in ids: continue
                sz = [e["to"][i] - e["from"][i] for i in range(3)]
                cu = {"origin": [-e["to"][0], e["from"][1], e["from"][2]], "size": sz,
                      "uv": {f: {"uv": fd["uv"][:2], "uv_size": [fd["uv"][2] - fd["uv"][0], fd["uv"][3] - fd["uv"][1]]}
                             for f, fd in e["faces"].items()}}
                er = e.get("rotation", [0, 0, 0])
                if any(abs(v) > 1e-6 for v in er):
                    cu["pivot"] = [-e["origin"][0], e["origin"][1], e["origin"][2]]
                    cu["rotation"] = [-er[0], -er[1], er[2]]
                b["cubes"].append(cu)
            bones.append(b)
            walk([c for c in g.get("children", []) if isinstance(c, dict)], g["name"])
    walk(m["outliner"])
    return {"format_version": "1.12.0", "minecraft:geometry": [{
        "description": {"identifier": f"geometry.{ident}", "texture_width": m["resolution"]["width"],
                        "texture_height": m["resolution"]["height"]}, "bones": bones}]}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("file"); ap.add_argument("--to", required=True, choices=["java-item", "geo"]); ap.add_argument("out")
    a = ap.parse_args(); m = json.load(open(a.file))
    json.dump(to_java_item(m) if a.to == "java-item" else to_geo(m), open(a.out, "w"), indent=1)
    print("wrote", a.out)
