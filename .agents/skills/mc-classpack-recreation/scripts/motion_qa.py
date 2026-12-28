"""Sample a numeric bone clip at 20 TPS. AABB diagnostics are for review, not engine certification."""
import argparse
import json
import math
from pathlib import Path
import sys
import numpy as np
from bbmodel_studio import build_group_world_matrices, element_quads, mat_around_pivot, mat_identity
from model_checks import inspect_model, require
from mc_lint import _connected_components, _is_exempt_name


def scan(m, clip, ground=False):
    chain=inspect_model(m)
    match=[a for a in m.get("animations",[]) if a["name"]==clip]
    require(len(match)==1,"Use the exact, unique clip name")
    seconds=float(match[0]["length"])
    require(math.isfinite(seconds) and seconds>0, "Invalid clip length")
    steps=round(seconds*20)
    require(abs(steps/20-seconds)<1e-5, "Length outside 20 TPS grid")
    geometry=[]
    for e in m["elements"]:
        if e.get("type","cube")!="cube":
            continue
        local=mat_around_pivot(e.get("origin",[0]*3),e.get("rotation",[0]*3))
        pts=np.array([[*p,1] for _,quad,_ in element_quads(e) for p in quad])
        exempt=any(_is_exempt_name(o.get("name","")) for o in [e,*chain[e["uuid"]]])
        geometry.append((e["uuid"],e["name"],local @ pts.T,exempt))
    frames=[]
    for t in range(steps+1):
        world,_,owner=build_group_world_matrices(m,clip,t/20)
        boxes=[]
        labels=[]
        for uid,name,pts,exempt in geometry:
            if exempt:
                continue
            v=(world.get(owner[uid],mat_identity()) @ pts)[:3]
            require(np.isfinite(v).all(),"Invalid pose")
            boxes.append((v.min(axis=1),v.max(axis=1)))
            labels.append(name)
        require(boxes,"All parts exempt. Inspect VFX with contact-sheet instead.")
        comps=_connected_components(boxes)
        ymin=min(lo[1] for lo,_ in boxes)
        frames.append({"tick":t,"seconds":t/20,"min_y":round(float(ymin),4),
                       "below_ground":bool(ground and ymin<-.5),
                       "separate_groups":[[labels[i] for i in c] for c in comps[1:]]})
    alerts=[f for f in frames if f["below_ground"] or f["separate_groups"]]
    return {"clip":clip,"samples":len(frames),"ground_check":ground,
            "lowest_y":min(f["min_y"] for f in frames),"review":alerts,
            "limitations":"AABB, no alpha test. Uniform Catmull-Rom approximation. Check reported ticks in engine."}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path)
    p.add_argument("--clip",required=True)
    p.add_argument("--ground",action="store_true")
    args=p.parse_args()
    try:
        result=scan(json.loads(args.file.read_text(encoding="utf-8-sig")),args.clip,args.ground)
        print(json.dumps(result,indent=2))
        sys.exit(2 if result["review"] else 0)
    except (OSError,ValueError,TypeError,KeyError,IndexError) as exc:
        sys.exit(f"ERROR: {exc}")
