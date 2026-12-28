#!/usr/bin/env python3
"""export_targets.py - fallback exporters when Blockbench itself is not available.

    python3 export_targets.py model.bbmodel --to java-item --texture demo:item/model out/model.json     # datapack / Oraxen item model
    python3 export_targets.py model.bbmodel --to geo out/model.geo.json        # GeckoLib / Bedrock geometry (mods)

Supports both Blockbench 5.0 (top-level groups[] + UUID outliner) and 4.x nested outliner.
PREFER Blockbench's native export when you can run it. These are geometry-only fallbacks (no animations).
After export, ALWAYS load the result back into Blockbench / the game and compare with the source render:
side faces (east/west) and rotation signs are the usual breakage.
"""
from pathlib import Path
import argparse, json, sys
from model_checks import inspect_model, resource_id, require

EMISSIVE_KEYWORDS = ("glow", "core", "emissive", "eye")


def flat_elements(m):
    return [e for e in m.get("elements", []) if e.get("type", "cube") == "cube"]


def _is_emissive(name):
    low = (name or "").lower()
    return any(kw in low for kw in EMISSIVE_KEYWORDS)


def to_java_item(m, emissive_light=15, texture_ref=None):
    chain = inspect_model(m, java=True, static=True)
    resource_id(texture_ref)
    require(type(emissive_light) is int and 0 <= emissive_light <= 15, "Invalid light level")
    tw, th = m["resolution"]["width"], m["resolution"]["height"]
    out = {
        "texture_size": [tw, th],
        "textures": {"0": texture_ref, "particle": texture_ref},
        "elements": [],
    }
    for e in flat_elements(m):
        el = {"name": e["name"], "from": e["from"], "to": e["to"], "faces": {}}
        group_glow = any(g["name"].lower().startswith("glow_") for g in chain[e["uuid"]])
        default = emissive_light if group_glow or _is_emissive(e.get("name", "")) else 0
        if emissive_light and e.get("light_emission", default):
            el["light_emission"] = e.get("light_emission", default)
        if e.get("shade") is False:
            el["shade"] = False
        r = e.get("rotation", [0, 0, 0])
        nz = [(i, v) for i, v in enumerate(r) if abs(v) > 1e-6]
        if len(nz) > 1:
            sys.exit(f"{e['name']}: multi-axis rotation not valid for Java item model - split into child bones/elements")
        if nz:
            i, v = nz[0]
            el["rotation"] = {"angle": v, "axis": "xyz"[i], "origin": e["origin"]}
        for f, fd in e.get("faces", {}).items():
            if fd is None or fd.get("texture") is None:
                continue
            u = fd["uv"]
            el["faces"][f] = {
                "uv": [
                    u[0] * 16 / tw,
                    u[1] * 16 / th,
                    u[2] * 16 / tw,
                    u[3] * 16 / th,
                ],
                "texture": "#0",
            }
            if fd.get("rotation"):
                el["faces"][f]["rotation"] = fd["rotation"]
            if fd.get("tint", -1) >= 0:
                el["faces"][f]["tintindex"] = fd["tint"]
            if fd.get("cullface"):
                el["faces"][f]["cullface"] = fd["cullface"]
        if el["faces"]:
            out["elements"].append(el)
    if m.get("display"):
        out["display"] = m["display"]
    return out


def to_geo(m):
    import copy
    m = copy.deepcopy(m)
    inspect_model(m)
    require(all(e.get("type", "cube") == "cube" for e in m["elements"]), "Native export required for locators")
    require(not any(fd.get("rotation") for e in m["elements"] for fd in e["faces"].values()),
            "Native export required for rotated UV in geo")
    # Direct outliner strings used to disappear because they were treated as assigned to a group.
    direct = [uid for uid in m["outliner"] if isinstance(uid, str)]
    if direct:
        m["outliner"] = [n for n in m["outliner"] if isinstance(n, dict)]
        m["outliner"].append({"name":"root_loose", "children":direct})
    ident = m.get("model_identifier") or m.get("name") or "model"
    elem_by_uuid = {e["uuid"]: e for e in flat_elements(m) if "uuid" in e}

    # Blockbench 5.0 stores bone definitions in top-level groups[] and outliner nodes may only hold uuid + children
    group_defs = {}
    for g in m.get("groups", []):
        if isinstance(g, dict) and "uuid" in g:
            group_defs[g["uuid"]] = g

    bones = []
    used_names = set()

    def walk(nodes, parent=None):
        for node in nodes:
            if not isinstance(node, dict):
                continue
            uid = node.get("uuid")
            gdef = group_defs.get(uid, {})
            name = node.get("name") or gdef.get("name") or f"bone_{len(bones)}"
            if name in used_names:
                name = f"{name}_{len(bones)}"
            used_names.add(name)

            origin = gdef.get("origin", node.get("origin", [0, 0, 0]))
            ox, oy, oz = (float(origin[0]), float(origin[1]), float(origin[2]))
            rot = gdef.get("rotation", node.get("rotation", [0, 0, 0]))
            r = (float(rot[0]), float(rot[1]), float(rot[2]))

            b = {"name": name, "pivot": [-ox, oy, oz], "cubes": []}
            if parent:
                b["parent"] = parent
            if any(abs(v) > 1e-6 for v in r):
                b["rotation"] = [-r[0], -r[1], r[2]]

            child_ids = [c for c in node.get("children", []) if isinstance(c, str)]
            for cid in child_ids:
                e = elem_by_uuid.get(cid)
                if not e:
                    continue
                sz = [e["to"][i] - e["from"][i] for i in range(3)]
                uv_map = {}
                for f, fd in e.get("faces", {}).items():
                    if fd is None or fd.get("texture") is None:
                        continue
                    uv = fd["uv"]
                    uv_map[f] = {"uv": uv[:2], "uv_size": [uv[2] - uv[0], uv[3] - uv[1]]}
                if not uv_map:
                    continue
                cu = {
                    "origin": [-e["to"][0], e["from"][1], e["from"][2]],
                    "size": sz,
                    "uv": uv_map,
                }
                if e.get("inflate"):
                    cu["inflate"] = e["inflate"]
                er = e.get("rotation", [0, 0, 0])
                if any(abs(v) > 1e-6 for v in er):
                    eo = e.get("origin", [0, 0, 0])
                    cu["pivot"] = [-eo[0], eo[1], eo[2]]
                    cu["rotation"] = [-er[0], -er[1], er[2]]
                b["cubes"].append(cu)
            bones.append(b)
            walk([c for c in node.get("children", []) if isinstance(c, dict)], name)

    walk(m.get("outliner", []))

    return {
        "format_version": "1.12.0",
        "minecraft:geometry": [{
            "description": {
                "identifier": f"geometry.{ident}",
                "texture_width": m["resolution"]["width"],
                "texture_height": m["resolution"]["height"],
            },
            "bones": bones,
        }],
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--to", required=True, choices=["java-item", "geo"])
    ap.add_argument("--texture", help="Required for java-item, e.g. demo:item/model")
    ap.add_argument("--no-emissive", action="store_true")
    ap.add_argument("out")
    a = ap.parse_args()
    m = json.loads(Path(a.file).read_text(encoding="utf-8-sig"))
    if a.to == "java-item" and not a.texture:
        ap.error("--texture namespace:item/name required for java-item")
    res = to_java_item(m, texture_ref=a.texture, emissive_light=0 if a.no_emissive else 15) if a.to == "java-item" else to_geo(m)
    import os
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    Path(a.out).write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("wrote", a.out)
