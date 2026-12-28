"""Build a portable static item from a single master. Never overwrite a working pack."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
import zipfile
import numpy as np
from PIL import Image
import bbmodel_studio as studio
from model_checks import atlas_png, require, resource_id
from pack_checks import FORMATS, read


def dump(path, value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")


def write_zip(folder, dest):
    require(folder.is_dir() and any(p.is_file() for p in folder.rglob("*")), "No source files for ZIP")
    require(not dest.resolve().is_relative_to(folder.resolve()), "ZIP must be outside the input folder")
    require(not any(p.is_symlink() for p in folder.rglob("*")), "Do not include symlinks in ZIP")
    with zipfile.ZipFile(dest,"x",zipfile.ZIP_DEFLATED) as z:
        for path in sorted(folder.rglob("*")):
            if path.is_file():
                z.write(path,path.relative_to(folder).as_posix())
    with zipfile.ZipFile(dest) as z:
        require(z.testzip() is None, "Damaged ZIP")
        for path in folder.rglob("*"):
            if path.is_file():
                require(z.read(path.relative_to(folder).as_posix())==path.read_bytes(),"ZIP content mismatch")


def auto_gui(model, cfg):
    """Fit the rotated, projected geometry inside the 16u inventory square with 6% margins."""
    cfg.update(translation=[0,0,0], scale=[1,1,1])
    _,pts = studio._collect_tris(model,studio._display_transform_matrix(cfg))
    xy = np.array(pts)[:,:2]
    scale = min(4,14.08/max(.01,np.ptp(xy,axis=0).max()))
    center = (xy.max(axis=0)+xy.min(axis=0))/2
    cfg.update(scale=[round(scale,6)]*3,translation=[*list((-center*scale).round(5)),0])


def compare(source, model_file, png):
    """Read back what the player receives, with UV orientation and pivot, and compare to master."""
    restored, display=studio._load_model_for_display(model_file,texture_png=png)
    require(len(source["elements"])==len(restored["elements"]), "Cube count changed")
    for src, dst in zip(source["elements"],restored["elements"]):
        for prop in ("from","to","rotation"):
            require(np.allclose(src.get(prop,[0]*3),dst[prop]),f"{src['name']}: changed {prop}")
        if any(dst["rotation"]):
            require(np.allclose(src["origin"],dst["origin"]),f"{src['name']}: changed pivot")
        for face,a in src["faces"].items():
            b=dst["faces"][face]
            require((a.get("texture") is None)==(b["texture"] is None),"Face visibility changed")
            if b["texture"] is not None:
                require(a.get("rotation",0)==b.get("rotation",0) and np.allclose(a["uv"],b["uv"],atol=.001),
                        f"UV mismatch {src['name']}.{face}")
    require(atlas_png(source)[0]==png.read_bytes(),"Texture mismatch")
    require(set(studio.DISPLAY_PRESETS["sword"])<=set(display),"Incomplete display slots")


def native_java(src, native, ref, preset):
    """Package a single-atlas export without recreating its geometry or artist-authored display."""
    item=read(native)
    require(item.get("elements") and not item.get("parent"),"Need standalone Java model with elements")
    require(not item.get("overrides"),"Convert legacy item overrides to item definitions first")
    tex=item.get("textures",{})
    require(isinstance(tex,dict) and tex, "Native export has no texture map")
    direct={value for value in tex.values() if isinstance(value,str) and not value.startswith("#")}
    require(len(direct)==1,"Native export needs one texture. Review texture mapping manually.")
    for k,v in tex.items():
        if v in direct:
            tex[k]=ref
    for el in item["elements"]:
        rot=el.get("rotation") or {}
        require(not rot.get("rescale") and not set(rot).intersection("xyz"),
                "Review native rotation/rescale in target engine")
        for fd in el.get("faces",{}).values():
            require(fd.get("texture","").startswith("#"),"Expected a texture alias")
    item["texture_size"]=[src["resolution"]["width"],src["resolution"]["height"]]
    display=studio.compute_grip_display(src,preset)
    display.update(src.get("display",{}))
    display.update(item.get("display",{}))
    if "gui" not in src.get("display",{}) and "gui" not in item.get("display",{}):
        auto_gui(src,display["gui"])
    item["display"]=display
    return item


def build(args, root):
    ns,key=resource_id(args.id)
    require(all(re.fullmatch(r"[a-z][a-z0-9_]*",k) for k in (ns,key)),
            "Use lowercase snake_case for namespace and item name")
    require(re.fullmatch(r"[a-z][a-z0-9_]*",args.material),"Expected a lowercase material")
    masters=root/"models"
    masters.mkdir()
    snapshot=masters/f"{key}.bbmodel"
    shutil.copyfile(args.file,snapshot)
    digest=hashlib.sha256(snapshot.read_bytes()).hexdigest()
    expected=getattr(args,"expect_sha256",None)
    require(expected is None or expected.lower()==digest,"Stale model. Reinspect the saved file and repeat QA before export.")
    qa=studio.validate_bbmodel(snapshot,args.tier,"display",strict_rig=True)
    require(not qa["errors"]," / ".join(qa["errors"]))
    src=read(snapshot)
    raw, _=atlas_png(src)
    title=args.name or key.replace("_"," ").title()
    rp=root/"resourcepack"
    base=rp/"assets"/ns

    ref=f"{ns}:item/{key}"
    png=base/"textures"/"item"/f"{key}.png"
    png.parent.mkdir(parents=True)
    png.write_bytes(raw)
    model=base/"models"/"item"/f"{key}.json"
    native=getattr(args,"java_model",None)
    if native:
        shutil.copyfile(native,masters/"native.json")
        out=native_java(src,masters/"native.json",ref,args.preset)
        dump(model,out)
    else:
        studio.export_java_item(snapshot,model,ref,preset=args.preset,auto_grip=True)
        out=read(model)
        if "gui" not in src.get("display",{}):
            auto_gui(src,out["display"]["gui"])
            dump(model,out)
    compare(src,model,png)
    for e,el in zip(src["elements"],out["elements"]):
        if "light_emission" in e:
            require(e["light_emission"]==el.get("light_emission",0),f"{e['name']}: light_emission mismatch")
    dump(base/"items"/f"{key}.json",{"model":{"type":"minecraft:model","model":ref}})
    fmt=FORMATS[args.mc]
    meta={"pack_format":fmt} if fmt < 65 else {"min_format":[fmt,0],"max_format":[fmt,0]}
    dump(rp/"pack.mcmeta",{"pack":{"description":title,**meta}})
    if args.itemsadder:
        import yaml
        content=root/"ItemsAdder"/"contents"/ns
        for path in (png,model):
            dst=content/path.relative_to(base)
            dst.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(path,dst)
        entry={"name":title,"material":args.material.upper()}
        if args.itemsadder=="modern":
            entry["graphics"]={"model":f"item/{key}"}
        else:
            entry={"display_name":title,"resource":{"material":args.material.upper(),"generate":False,"model_path":f"item/{key}"}}
        config=content/"configs"/f"{key}.yml"
        config.parent.mkdir()
        config.write_text(yaml.safe_dump({"info":{"namespace":ns},"items":{key:entry}},
                                        sort_keys=False,allow_unicode=True),encoding="utf-8")
    scan=studio.validate_pack(root,"item",args.mc)
    require(not scan["errors"]," / ".join(scan["errors"]))
    scan["pack"]="."
    qa["file"]=f"models/{key}.bbmodel"
    views=root/"renders"
    views.mkdir()
    studio.make_contact_sheet(snapshot,views/"contact.png",panel_size=320)
    studio.make_display_sheet(model,views/"display.png",args.preset,png,panel_size=384)
    studio.render_model_image(src,view="hero45",size=640,no_grid=True,bloom=False).save(views/"hero.png")
    for f in views.glob("*.png"):
        with Image.open(f) as im:
            im.verify()
    dump(root/"qa.json",{"source":qa,"pack":scan,"geometry_uv_png_roundtrip":True,
                         "review":{"visual":"pending","in_game":"pending","vendor_approval":"not_assessed"}})
    write_zip(rp,root/"resourcepack.zip")
    optional=""
    if args.itemsadder:
        write_zip(root/"ItemsAdder",root/"ItemsAdder.zip")
        optional=f"\nNhánh ItemsAdder {args.itemsadder} riêng. Giải nén ItemsAdder.zip vào plugins/ItemsAdder trên máy thử, kiểm tra xung đột, tạo lại pack và thử /iaget {args.id}. Đừng cài đồng thời hai nhánh.\n"
    give=f'/give @s minecraft:{args.material}[minecraft:item_model="{args.id}"]'
    (root/"README.md").write_text(f"""# {title}

Đích Java {args.mc} · item tĩnh · chưa thử trong game. Bản dựng có AI hỗ trợ dùng để kiểm tra nội bộ.

Đặt resourcepack.zip trong resourcepacks của client, bật pack, kiểm tra latest.log và thử lệnh trong thế giới có quyền dùng lệnh.

    {give}
{optional}
Kiểm tra cả hai tay, ô đồ, góc nhìn thứ nhất/thứ ba và ánh sáng. renders/ là mô phỏng. Mở qa.json xem cảnh báo. Không có kỹ năng server trong gói item này.
""",encoding="utf-8")
    dump(root/"handoff.json",{"schema":3,"source_sha256":digest,"id":args.id,"source":qa["file"],"mc":args.mc,
         "tier":args.tier,"preset":args.preset,"material":args.material,"itemsadder":args.itemsadder,
         "revision":getattr(args,"revision",None),"export":"native" if native else "python",
         "name":title,"model":model.relative_to(root).as_posix(),"test_command":give,"ai_assisted":True})
    require(args.file.read_bytes()==snapshot.read_bytes(),"Source changed during build. Read revision and retry.")
    if native:
        require(native.read_bytes()==(masters/"native.json").read_bytes(),"Native JSON changed during build")
    return qa["warnings"] + scan["warnings"]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path)
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--id",required=True)
    p.add_argument("--mc",required=True,choices=FORMATS)
    p.add_argument("--preset",required=True,choices=studio.DISPLAY_PRESETS)
    p.add_argument("--tier",default="weapon_hd",choices=["weapon","weapon_hd"])
    p.add_argument("--material",default="netherite_sword")
    p.add_argument("--itemsadder",choices=["modern","legacy"])
    p.add_argument("--name")
    p.add_argument("--java-model",type=Path,help="Standalone single-atlas JSON exported by bbmodel or Blockbench")
    p.add_argument("--revision",help="Exact source revision as reported by bbmodel")
    p.add_argument("--expect-sha256",help="SHA-256 of the reviewed .bbmodel from route_skills.py")
    args=p.parse_args()
    if args.out.exists():
        p.error("Use a NEW output folder to avoid replacing any files")
    args.out.parent.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=args.out.parent) as tmp:
            stage=Path(tmp)/"delivery"
            stage.mkdir()
            warns=build(args,stage)
            require(not args.out.exists(),"Output collision")
            stage.rename(args.out)
        for msg in warns:
            print("WARN",msg)
        print(f"Built {args.out} | visual and in-game review pending")
    except Exception as exc:
        sys.exit(f"ERROR: {exc}")


if __name__=="__main__":
    main()
