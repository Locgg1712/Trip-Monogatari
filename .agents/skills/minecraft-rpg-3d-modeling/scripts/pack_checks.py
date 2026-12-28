"""Static checks for Java item packs and optional RPG integration files."""
import json
import re
from pathlib import Path
from PIL import Image
from model_checks import require, resource_id, vector, FACES, ANGLES
from sfx_synth import validate_sounds_json

FORMATS = {"1.21.4":46, "1.21.9":69, "1.21.11":75}


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def check_meta(p, mc):
    require(isinstance(p,dict) and p.get("description"), "Missing pack description")
    if "min_format" not in p and "max_format" not in p:
        fmt = p.get("pack_format")
        require(type(fmt) is int and 0 < fmt < 65, "Missing or invalid pack_format or min/max_format")
        if mc:
            require(fmt==FORMATS[mc], f"Expected pack_format {FORMATS[mc]} for {mc}")
        return

    def parse(v, default):
        if type(v) is int:
            v = [v]
        require(isinstance(v,list) and len(v) in (1,2) and all(type(x) is int and x>=0 for x in v),
                "Invalid or incomplete min_format/max_format")
        return (v[0], v[1] if len(v)==2 else default)
    lo, hi = parse(p.get("min_format"),0), parse(p.get("max_format"),2**31-1)
    require(lo <= hi, "Reversed pack format bounds")
    if lo[0] < 65:
        require("pack_format" in p and "supported_formats" in p, "Missing legacy metadata")
    else:
        require("supported_formats" not in p, "Remove supported_formats for modern-only pack")
    if mc:
        require(lo <= (FORMATS[mc],0) <= hi, f"Pack metadata incompatible with {mc}")


def model_refs(node):
    require(isinstance(node,dict), "Expected item model object")
    kind = node.get("type","").removeprefix("minecraft:")
    if kind=="model":
        yield node["model"]
    elif kind=="composite":
        require(node.get("models"), "Empty composite")
        for child in node["models"]:
            yield from model_refs(child)
    elif kind in ("condition","select","range_dispatch"):
        require(node.get("property"), f"Missing {kind} property")
        if kind=="condition":
            yield from model_refs(node["on_true"])
            yield from model_refs(node["on_false"])
        else:
            for case in node["entries" if kind=="range_dispatch" else "cases"]:
                require(("threshold" if kind=="range_dispatch" else "when") in case, "Incomplete case")
                yield from model_refs(case["model"])
            if "fallback" in node:
                yield from model_refs(node["fallback"])
    elif kind=="special":
        yield node["base"]
    elif kind!="empty":
        raise ValueError(f"Unsupported item model type {kind}")


def check_model(path, roots, warnings, visited=()):
    require(path.is_file(), f"Missing model {path}")
    require(path not in visited, f"Circular parent chain {path}")
    m = read(path)
    tex = m.get("textures", {})
    if "parent" in m:
        parent = m["parent"]
        ns, key = resource_id(parent if ":" in parent else "minecraft:"+parent)
        if ns!="minecraft":
            check_model(roots(ns)/"models"/(key+".json"),roots,warnings,visited+(path,))
        warnings.append(f"{path.name}: verify parent inheritance in client ({parent})")
    require(m.get("elements") or m.get("parent"), f"{path.name}: no elements or parent")
    for name in tex:
        ref = tex[name]
        seen = set()
        while ref.startswith("#"):
            require(ref not in seen, f"Cyclic texture alias {ref}")
            seen.add(ref)
            require(ref[1:] in tex, f"Unknown texture {ref}")
            ref = tex[ref[1:]]
        ns, key = resource_id(ref if ":" in ref else "minecraft:"+ref)
        png = roots(ns)/"textures"/(key+".png")
        if ns=="minecraft" and not png.exists():
            warnings.append(f"Verify vanilla texture {ref} against client assets")
            continue
        require(png.is_file(), f"Missing texture {png}")
        with Image.open(png) as im:
            require(im.format=="PNG", f"Not a PNG: {png}")
            im.verify()
        with Image.open(png) as im:
            require(im.convert("RGBA").getchannel("A").getbbox(), f"Invisible texture {png}")
    for el in m.get("elements",[]):
        require(vector(el["from"]) and vector(el["to"]) and
                all(-16<=v<=32 for v in el["from"]+el["to"]), "Invalid Java element coordinates")
        require(all(a<=b for a,b in zip(el["from"],el["to"])), "Inverted Java bounds")
        light = el.get("light_emission",0)
        require(type(light) is int and 0<=light<=15, "Invalid light_emission")
        if "rotation" in el:
            r = el["rotation"]
            require(r.get("axis") in ("x","y","z") and r.get("angle") in ANGLES and vector(r.get("origin")),
                    "Rotation outside portable Java profile")
        require(el.get("faces"), "Element missing faces")
        for face, data in el["faces"].items():
            key = data.get("texture","")
            require(face in FACES and key.startswith("#") and (key[1:] in tex or "parent" in m),
                    f"Invalid face or texture alias {face} {key}")
            require(data.get("rotation",0) in (0,90,180,270), f"Invalid face rotation {face}")
            uv = data.get("uv",[0,0,16,16])
            require(vector(uv,4) and all(0<=x<=16 for x in uv), f"UV outside portable profile {face}")
    for slot,cfg in m.get("display",{}).items():
        for key in ("rotation","translation","scale"):
            require(key not in cfg or vector(cfg[key]), f"Invalid {slot}.{key}")
    return m


def strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, (dict,list)):
        for v in (obj.values() if isinstance(obj,dict) else obj):
            yield from strings(v)


def validate_pack(pack_dir, validate_bbmodel, profile="auto", mc=None):
    root=Path(pack_dir)
    rp=root/"resourcepack"
    assets=rp/"assets"
    errors, warns=[], []
    def attempt(path, func):
        try:
            return func()
        except Exception as exc:
            errors.append(f"{path.relative_to(root)}: {exc}")
    meta=rp/"pack.mcmeta"
    attempt(meta, lambda:check_meta(read(meta).get("pack"),mc))
    items=sorted(assets.glob("*/items/**/*.json"))
    if not items:
        errors.append("No resourcepack/assets/<ns>/items/*.json definitions for this item/class profile")
    for p in assets.rglob("*"):
        if p.is_file() and not re.fullmatch("[a-z0-9_./-]+",p.relative_to(assets).as_posix()):
            errors.append(f"Invalid asset path {p}")
    for item in items:
        def check_item():
            refs=list(model_refs(read(item)["model"]))
            require(refs, "No model reference")
            for ref in refs:
                ns,key=resource_id(ref if ":" in ref else "minecraft:"+ref)
                model=assets/ns/"models"/(key+".json")
                if ns=="minecraft" and not model.exists():
                    warns.append(f"Verify vanilla model {ref} in client")
                else:
                    require(model.is_file(), f"Missing model file {model}")
        attempt(item,check_item)
    for path in sorted(assets.glob("*/models/**/*.json")):
        model=attempt(path,lambda:check_model(path,lambda ns:assets/ns,warns))
        if model and (root/"models"/(path.stem+"_e.png")).exists() and not any(
                e.get("light_emission",0) for e in model.get("elements",[])):
            warns.append(f"{path.name}: check emissive map, no light_emission")
    sounds=attempt(assets,lambda:validate_sounds_json(rp))
    if sounds:
        errors.extend(sounds[0])
        warns.extend(sounds[1])
    bm={}
    for file in sorted((root/"BetterModel"/"models").rglob("*.bbmodel")):
        data=attempt(file,lambda:read(file))
        if not isinstance(data,dict):
            errors.append(f"Invalid model {file}")
            continue
        if file.stem in bm:
            errors.append(f"Duplicate BetterModel ID {file.stem}")
        result=validate_bbmodel(file,tier="vfx",target="bettermodel",vfx=True,strict_rig=True)
        errors.extend(f"{file.name}: {s}" for s in result["errors"])
        warns.extend(f"{file.name}: {s}" for s in result["warnings"])
        if not result["errors"]:
            bm[file.stem]={a.get("name") for a in data.get("animations",[])}
    defined, used, effects=set(),set(),set()
    yaml_paths = []
    for folder in ("ItemsAdder/contents","MythicMobs/Skills","MythicMobs/Items","MythicMobs/Mobs","MythicExpansion/weapons"):
        for path in sorted((root/folder).rglob("*")):
            if path.suffix.lower() in (".yml",".yaml"):
                yaml_paths.append((folder,path))
    if (root/"ItemsAdder").exists() and not any(k.startswith("ItemsAdder") for k,_ in yaml_paths):
        errors.append("No ItemsAdder YAML configuration")
    for folder,path in yaml_paths:
        def check_yaml():
            import yaml
            data=yaml.safe_load(path.read_text(encoding="utf-8-sig"))
            require(isinstance(data,dict) and data,"Empty or invalid YAML")
            if folder.startswith("ItemsAdder"):
                nsroot=root/folder/path.relative_to(root/folder).parts[0]
                ns=data.get("info",{}).get("namespace",nsroot.name)
                if "items" not in data:
                    warns.append(f"{path}: no items section, check non-item config separately")
                for name, entry in data.get("items",{}).items():
                    key=entry.get("graphics",{}).get("model") or entry.get("resource",{}).get("model_path")
                    if not key:
                        warns.append(f"{name}: outside explicit model path check")
                        continue
                    tns,rel=resource_id(key if ":" in key else ns+":"+key)
                    for roots in (lambda n:nsroot/"resourcepack"/"assets"/n,lambda n:root/folder/n):
                        model=roots(tns)/"models"/(rel+".json")
                        if model.is_file():
                            check_model(model,roots,warns)
                            break
                    else:
                        raise ValueError(f"Missing ItemsAdder model {key}")
            elif folder.startswith("MythicExpansion"):
                require(data.get("weapons"),"Missing weapons section")
                for cfg in data["weapons"].values():
                    for tc in cfg.get("triggers",{}).values():
                        for action in [tc,*tc.get("forms",{}).values()]:
                            skill=action if isinstance(action,str) else action.get("skill")
                            if skill:
                                used.add(skill)
            else:
                if folder=="MythicMobs/Skills":
                    require(not defined.intersection(data),"Duplicate skill ID across files")
                    defined.update(data)
                for raw in strings(data):
                    used.update(re.findall(r"(?:^|[;{,\s])(?:skill|onHitSkill|onBounceSkill|onHitBlockSkill|onEndSkill)\s*=\s*([\w.-]+)",raw,re.I))
                    used.update(re.findall(r"\bskill\{s=([\w.-]+)",raw,re.I))
                    for body in re.findall(r"\bmxVfx\{([^}]*)\}",raw,re.I):
                        args={k.lower():v for k,v in re.findall(r"(?:^|[;,\s])([a-zA-Z]+)\s*=\s*([\w.-]+)",body)}
                        mid=args.get("model") or args.get("m")
                        require(mid,"mxVfx missing model parameter")
                        effects.add((mid,args.get("animation") or args.get("anim")))
        attempt(path,check_yaml)
    if profile=="class" and not defined:
        errors.append("Class profile requires MythicMobs/Skills YAML with skill definitions")
    for skill in sorted(used-defined,key=str):
        errors.append(f"Undefined skill {skill}")
    for mid,clip in sorted(effects,key=str):
        if mid not in bm:
            errors.append(f"Missing or invalid BetterModel VFX {mid}")
        elif clip and clip not in bm[mid]:
            errors.append(f"{mid}: missing exact animation name {clip}")
    return {"pack":str(root),"profile":profile,"minecraft_target":mc,"items":len(items),
            "bettermodel_vfx":sorted(bm),"skills_defined":len(defined),"skills_referenced":len(used),
            "errors":errors,"warnings":list(dict.fromkeys(warns)),"runtime_tested":False}
