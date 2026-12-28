"""Map user-supplied material sheets to actual UV rectangles, leaving the master untouched."""
import argparse
import io
import json
from pathlib import Path
import sys
from PIL import Image
from bbgen import Atlas
from img2atlas import paste_ai_region, project_emissive_guide
from model_checks import atlas_png, inspect_model, require
from pack_checks import read


def map_sheet(m, sheet, regions, mask=None):
    inspect_model(m)
    raw,alpha=atlas_png(m)
    w,h=alpha.size
    require(w==m["resolution"]["width"] and h==m["resolution"]["height"],"Use a 1:1 atlas pixel grid")
    atlas=Atlas(w,h)
    atlas.img=Image.open(io.BytesIO(raw)).convert("RGBA")
    rects={}
    for e in m["elements"]:
        for side,fd in e.get("faces",{}).items():
            if fd.get("texture") is None:
                continue
            u,v,s,t=fd["uv"]
            rects[(e["uuid"],side)]=(min(u,s),min(v,t),max(u,s),max(v,t))
    require(isinstance(regions,list) and regions,"Provide a nonempty list of material patches")
    changes=[]
    for region in regions:
        key="uuid" if "uuid" in region else "name"
        matches=[e for e in m["elements"] if e.get(key)==region[key]]
        require(len(matches)==1,"Ambiguous or missing cube. Use UUID.")
        el=matches[0]
        face=region["face"]
        uid=el["uuid"]
        require((uid,face) in rects,"Missing or hidden face")
        x,y,r,b=rects[uid,face]
        require(all(int(v)==v for v in (x,y,r,b)) and x<r and y<b,"Use pixel-aligned nonempty UV")
        shared=[list(k) for k,(a,c,d,f) in rects.items() if k!=(uid,face)
                and max(a,x)<min(d,r) and max(c,y)<min(f,b)]
        require(not shared or region.get("allow_shared") is True,
                f"Shared UV {uid}.{face}: affects {shared}. Split UVs or explicitly allow_shared.")
        require(all(max(a,x)>=min(d,r) or max(c,y)>=min(f,b)
                    for a,c,d,f in [i["rect"] for i in changes]),"Two patches write the same pixels")
        fd=el["faces"][face]
        require(not fd.get("rotation"),"Normalize rotated UV on a working copy or map manually")
        ordered=fd["uv"]
        params=dict(crop=region.get("crop"),uv_rect=ordered,ramps=region["ramps"],
                    resample=region.get("resample","nearest"),despeckle=region.get("despeckle",False),
                    emissive_ramps=region.get("emissive",[]),clear_target=True)
        stats=paste_ai_region(atlas,sheet,**params)
        require(stats["unique_colors"]>0,"No visible material pixels")
        if mask and region.get("mask_crop") is not None:
            n=project_emissive_guide(atlas,mask,region["mask_crop"],ordered,
                    color_hex=region.get("glow_color","#aaffee"),paint_albedo=False)
            stats["guide_pixels"]=n
        changes.append({"uuid":uid,"face":face,"rect":[x,y,r,b],"also_affects":shared,"stats":stats})
    return atlas,changes


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model",type=Path)
    parser.add_argument("sheet",type=Path)
    parser.add_argument("map",type=Path)
    parser.add_argument("--mask",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    try:
        atlas,changes=map_sheet(read(args.model),args.sheet,read(args.map),args.mask)
        args.out.mkdir(parents=True,exist_ok=False)
        atlas.save(args.out/"atlas.png")
        (args.out/"patches.json").write_text(json.dumps(changes,indent=2),encoding="utf-8")
        print(f"Created {args.out}. Review atlas and attach it to an export copy, then validate.")
    except (ValueError,OSError,TypeError,KeyError) as exc:
        sys.exit(f"ERROR: {exc}")

if __name__=="__main__":
    main()
