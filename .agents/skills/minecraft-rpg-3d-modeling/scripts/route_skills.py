"""V3. Plan one Minecraft asset. Read-only, offline, no external scripts or agent calls."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from skill_discovery import discover, HERE
from tool_routing import resolve

MODEL, PACK = "minecraft-rpg-3d-modeling", "mc-classpack-recreation"
TASKS = ("model","weapon","boss","vfx","texture","convert","class","full","review")
ASSETS = ("model","weapon","boss","vfx")
TARGETS = ("source","java","itemsadder","nexo","oraxen","bettermodel","modelengine",
           "bedrock","geckolib","geyser","modded")
PLUGINS = ("mythicmobs","mythiccrucible","interactables","integrations","tooltips")
USES = ("unknown","noncommercial","client","commercial","mcmodels")
REFS = ("none","image","views","gltf","java")
IMAGES = ("auto","new","off")
STATIC = ("java","itemsadder","nexo","oraxen")
DEFAULT_TASK = "convert" if HERE.name == PACK else "model"


def plan(project, *, task=DEFAULT_TASK, asset=None, target="source", ref="none", use="unknown",
         images="auto", plugins=(), tools=None, server=None, image_tool=None, extra=(),
         local_only=False, catalog=(), confined=False, animated=False, model=None):
    for value, options in [(task,TASKS),(target,TARGETS),(ref,REFS),(use,USES),(images,IMAGES)]:
        if value not in options:
            raise ValueError("Unsupported choice: "+str(value))
    if asset is not None and (asset not in ASSETS or (task in ASSETS and asset!=task)):
        raise ValueError("Use --asset with full, convert, class, review or texture")
    if set(plugins)-set(PLUGINS):
        raise ValueError("Unknown plugin")
    asset = asset or (task if task in ASSETS else "model")
    library = discover(project,extra,local_only,catalog,confined)
    sources = library["sources"]
    stages, notes, blocked, ops = [], [], [], []
    snapshot = None
    if model is not None:
        base = Path(project).resolve()
        path = (base / model).resolve(strict=True)
        if not path.is_relative_to(base) or path.suffix.lower()!=".bbmodel" or not path.is_file():
            raise ValueError("Choose a .bbmodel inside the project")
        raw = path.read_bytes()
        source = json.loads(raw.decode("utf-8-sig"))
        if not isinstance(source, dict) or not isinstance(source.get("elements"),list):
            raise ValueError("Invalid model structure")
        if ref=="java":
            raise ValueError("Choose either a Java import or an existing .bbmodel")
        animated = animated or bool(source.get("animations"))
        snapshot = dict(file=path.relative_to(base).as_posix(),sha256=hashlib.sha256(raw).hexdigest(),
                        clips=len(source.get("animations") or []),textures=len(source.get("textures") or []))
    draw = task in ASSETS or task=="full"
    pack = task in ("full","convert","class")
    audit = task=="review" or use=="mcmodels"
    paint = not audit and (task=="texture" or (draw and not (snapshot and snapshot["textures"])) or images=="new")
    image = paint and images!="off"
    rig = animated or asset in ("boss","vfx")
    wants_game = bool(plugins) and task in ("class","full","review")
    art = "art:mc-blockbench-art-en art:mc-blockbench-art-cn"
    artist = "artist:blockbench-texture-artist"
    export = "export:minecraft-models"
    external = use=="noncommercial"
    if not external:
        blocked.append("rebuild")
    if use=="mcmodels":
        notes.append("MCModels vendor request: terms and rights review only. No AI asset or promotional production.")
    if ref in ("views","image") and not external and "rebuild:reference-model-rebuild" in sources:
        notes.append("Reference rebuild reserved for confirmed noncommercial use. Use the in-house workflow otherwise.")
    if plugins and not wants_game:
        notes.append("No gameplay changes in this task. Choose class or full to configure plugins.")
    if task=="class" and not plugins:
        notes.append("Document events and dependencies. No plugin stack inferred.")
    if pack and target=="source":
        notes.append("Target unspecified. Preserve source and prepare a handoff. No target-specific export.")
    allow_export = pack and not audit and target!="source"
    if rig and target in STATIC and pack:
        allow_export = False
        notes.append("Animated source cannot be flattened into a static item. Use a separate confirmed static variant or rig target.")
    if ref=="java" and not draw:
        notes.append("Verify the source format. For a raw Java import, plan a separate modeling pass first.")

    def stage(step, owner, candidates, deliverable, operations="", review="", ref_only=False):
        def pick(keys):
            for key in keys.split():
                if key in sources and key.split(":")[0] not in blocked:
                    return key
        guide, second = pick(candidates), pick(review)
        names = operations.split()
        ops.extend(x for x in names if x not in ops)
        stages.append(dict(step=step, owner=owner, guide=guide or "builtin",
                           review=second if second!=guide else None, output=deliverable,
                           tools=names, read_only=bool(ref_only or audit)))

    first = PACK if pack and not (draw or paint) else MODEL
    if use=="mcmodels":
        stage("terms",first,"","Review references/mcmodels.md and current vendor terms.",ref_only=True)
    else:
        if draw:
            stage("direction",MODEL,art,"Silhouette, scale, palette and negative space.",ref_only=True)
            if ref!="none":
                stage("reference",MODEL,("rebuild:reference-model-rebuild import:minecraft-modeling-skill"
                      if ref in ("views","image") else "import:minecraft-modeling-skill"),
                      "Record source rights, dimensions, alignment and uncertain areas.",
                      review="import:minecraft-modeling-skill" if ref in ("views","image") else "",ref_only=True)
            if not snapshot:
                stage("start",MODEL,"","Keep original intact. Open a new working copy only when needed.",
                      "bbmodel_import_java_block" if ref=="java" else "bbmodel_create")
        stage("inventory",first,"","Path, format, revision, UUIDs, atlas and clip names.",
              "bbmodel_info bbmodel_outline bbmodel_list_textures bbmodel_list_animations",ref_only=True)
        if draw:
            if asset=="boss":
                stage("anatomy",MODEL,"midday:modelengine-boss-design" if target=="modelengine" else artist,
                      "Proportions, joint limits, hit regions and focal point.",ref_only=True)
            stage("geometry",MODEL,"jason:blockbench-modeling midday:blockbench-modeling",
                  "Editable geometry, pivots and clay render at matched angles.",
                  "bbmodel_get_node bbmodel_edit bbmodel_render","midday:blockbench-modeling")
            if ref in ("image","views"):
                stage("seams",MODEL,"rebuild:blockbench-shared-edge-modeling "+artist,
                      "Compare overlays and inspect gaps from front, side and back.",ref_only=True)
        if paint:
            stage("uv",MODEL,"midday:blockbench-uv "+artist,
                  "UV map, texel density, island boundaries and protected pixels.",
                  "bbmodel_get_node",artist,True)
            if image:
                stage("image",MODEL,"","Use approved image provider. Save swatches, prompts and source attribution separately.")
            stage("texture",MODEL,artist+" midday:blockbench-texturing jason:blockbench-texturing",
                  "Fit the atlas to the actual face UVs. Check alpha, orientation and seams.",
                  "bbmodel_add_texture bbmodel_edit","midday:blockbench-texturing jason:blockbench-texturing")
        if draw and rig:
            stage("motion",MODEL,("midday:modelengine-animation " if target=="modelengine" else "")+
                  "midday:blockbench-animation jason:blockbench-animation",
                  "Clip, timing, pivots, contact frame and recovery.","bbmodel_edit bbmodel_sample_pose",
                  "jason:blockbench-animation")
        if asset=="vfx" and target=="bedrock" and draw:
            stage("particles",MODEL,"jason:blockbench-particles","Bedrock emitter, namespace and runtime textures.",
                  "bbmodel_particle_effect"+(" bbmodel_particle_pack" if allow_export else ""))
        if asset=="weapon":
            stage("grip",first,"midday:blockbench-item-model "+artist,"Hand placement, blade profile and display slots.",
                  "bbmodel_render",artist,True)
        stage("qa",first,"midday:blockbench-validation","Errors, UV and visual checks on the final revision.",
              "bbmodel_validate bbmodel_contact_sheet"+(" bbmodel_validate_animations bbmodel_sample_pose" if rig else ""),
              art,True)
        if pack:
            stage("handoff",PACK,"","Freeze the accepted revision. Carry source, PNGs, pivot/clip/event map and QA.",ref_only=True)
        if allow_export:
            native = "bbmodel_export_java_block" if target in STATIC else (
                "bbmodel_export_bedrock_geometry"+(" bbmodel_export_bedrock_animation" if rig else "")
                if target in ("bedrock","geckolib") else "bbmodel_export_modded_entity" if target=="modded" else "")
            stage("export",PACK,export,"Prepare "+target+" artifacts from the same snapshot. Check runtime compatibility.",native)
        if wants_game:
            if "mythicmobs" in plugins:
                stage("gameplay",PACK,"mythic:mythicmobs mythic:mythic","Events, targets, cooldowns and mechanics.")
                if target=="modelengine":
                    stage("bridge",PACK,"mythic:mythic-modelengine","ModelEngine bone, clip and mechanic IDs.")
                if rig:
                    stage("effects",PACK,"mythic:mythic-effects","Match hit ticks, sound, particles and cleanup.")
            for plugin in PLUGINS[1:]:
                if plugin in plugins:
                    key = "mythiccrucible" if plugin=="mythiccrucible" else "mythic-"+plugin
                    stage(plugin,PACK,"mythic:"+key,"Validate selected "+plugin+" configuration and dependencies.")
        if (pack and (allow_export or task=="class" or wants_game)) or (audit and wants_game):
            stage("pack_qa",PACK,"mythic:mythic-validation" if wants_game else export,
                  "Check IDs, paths, dependencies, version, trigger timing and separate runtime status.",ref_only=True)

    used = sorted({v for s in stages for v in (s["guide"],s["review"]) if v and v!="builtin"})
    if "import:minecraft-modeling-skill" in used:
        notes.append("If used for client creation or revision, include the NPJigaK credit in delivery.")
    routing = resolve(tools,ops,image,server,image_tool)
    if routing["status"]=="select_server":
        notes.append("Tie between servers. Identify the correct project root and alias before writes.")
    return dict(version=3,mode="read_only_plan",snapshot=snapshot,task=task,asset=asset,target=target,use=use,
                animated=rig,providers_used=sorted({k.split(":")[0] for k in used}),
                blocked_providers=blocked,notes=notes,tools=routing,stages=stages,discovery=library)


def summary(result):
    discovery = result["discovery"]
    line = [f"V3 | {result['task']} / {result['asset']} -> {result['target']} | {discovery['found']}/8 libraries"]
    if result["snapshot"]:
        line.append("Snapshot: "+json.dumps(result["snapshot"],ensure_ascii=False))
    for key, spec in discovery["providers"].items():
        line.append(f"  {key}  {spec['found']}/{spec['known']}  {spec['repo']}")
    for issue in discovery["conflicts"]:
        line.append("! "+json.dumps(issue,ensure_ascii=False))
    t = result["tools"]
    line.append(f"MCP: {t['server'] or '-'} ({t['status']}) | AI: {t['images']['status']}")
    if t["images"].get("selected"):
        line.append("  "+json.dumps(t["images"]["selected"],ensure_ascii=False))
    if t["unresolved"]:
        line.append("Check host: "+", ".join(t["unresolved"]))
    for s in result["stages"]:
        line.append(f"{s['step']:12} {s['owner']}  {s['guide']}" + (" + "+s["review"] if s["review"] else ""))
        for k in (s["guide"],s["review"]):
            if k in discovery["sources"]:
                line.append("  "+discovery["sources"][k]["source"])
    line.extend("! "+n for n in result["notes"])
    return "\n".join(line)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project",type=Path,default=Path.cwd(),help="Project root, not the skill directory")
    p.add_argument("--root",type=Path,action="append",default=[],dest="extra",help="Extra skill library, first wins")
    p.add_argument("--local-only",action="store_true",help="Skip home and sibling installs")
    p.add_argument("--tools",type=Path,help="Sanitized tools/list JSON, or - for stdin")
    p.add_argument("--catalog",type=Path,help="Optional skills/list JSON")
    p.add_argument("--server",help="Exact server alias when the inventory contains duplicates")
    p.add_argument("--image-tool",help="Exact user-approved image tool, optionally server::name")
    p.add_argument("--model",type=Path,help="Saved .bbmodel relative to project")
    p.add_argument("--animated",action="store_true")
    p.add_argument("--task",choices=TASKS,default=DEFAULT_TASK)
    p.add_argument("--asset",choices=ASSETS)
    p.add_argument("--target",choices=TARGETS,default="source")
    p.add_argument("--plugin",action="append",choices=PLUGINS,dest="plugins",default=[])
    p.add_argument("--ref",choices=REFS,default="none")
    p.add_argument("--use",choices=USES,default="unknown")
    p.add_argument("--images",choices=IMAGES,default="auto")
    p.add_argument("--json",action="store_true",dest="machine")
    args = vars(p.parse_args())
    machine = args.pop("machine")
    try:
        if not args["catalog"]:
            args["catalog"] = []
        for key in ("catalog","tools"):
            file = args[key]
            if file:
                args[key] = json.loads(sys.stdin.read() if str(file)=="-" else file.read_text(encoding="utf-8-sig"))
        result = plan(**args)
        text = json.dumps(result,ensure_ascii=False,indent=2) if machine else summary(result)
        sys.stdout.buffer.write((text+"\n").encode("utf-8"))
    except (OSError,ValueError,TypeError,AttributeError,RuntimeError) as e:
        p.error(str(e))


if __name__=="__main__":
    main()
