"""Optional local MCP over stdio. No GUI, external connections, shell parameter, or generic write tool."""
import argparse
from argparse import Namespace
import base64
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
from typing import Literal
import sys
import tempfile

from mcp.server.fastmcp import FastMCP
from mcp.types import ImageContent, ToolAnnotations

import bbmodel_studio as studio
from delivery import build
from route_skills import plan
from motion_qa import scan
from model_checks import require
from pack_checks import read, FORMATS

Tier=Literal["weapon_hd","weapon","vfx","humanoid","dungeon","world"]
Target=Literal["display","bettermodel","geckolib"]
Read=ToolAnnotations(readOnlyHint=True,openWorldHint=False)
Create=ToolAnnotations(readOnlyHint=False,destructiveHint=False,openWorldHint=False)


def server(workspace):
    root=Path(workspace).resolve(strict=True)
    require(root.is_dir() and root!=Path(root.anchor),"Choose a dedicated project directory")
    mcp=FastMCP("RPG Studio • local QA",log_level="WARNING")

    def path(name,mode="model"):
        rel=Path(name)
        require(not rel.is_absolute() and ".." not in rel.parts,"Use a project-relative path")
        dest=root/rel
        cur=root
        for part in rel.parts:
            cur=cur/part
            require(not cur.is_symlink(),"Symlinks not supported")
        dest=dest.resolve()
        require(dest.is_relative_to(root),"Outside project")
        if mode=="model":
            require(dest.is_file() and dest.suffix==".bbmodel","Expected a .bbmodel")
        elif mode=="json":
            require(dest.is_file() and dest.suffix==".json","Expected Java model JSON")
        elif mode=="pack":
            require(dest.is_dir(),"Expected a pack directory")
            require(not any(f.is_symlink() for f in dest.rglob("*")),"No symlinks inside packs")
        else:
            require(not dest.exists(),"Output exists. Choose a fresh subfolder.")
        return dest

    @mcp.tool(annotations=Read)
    def studio_plan(task:str,target:str="source",asset:str|None=None,file:str|None=None,
                    ref:str="none",use:str="unknown",images:str="auto",plugins:list[str]|None=None,
                    tool_names:list[str]|None=None,server:str|None=None,image_tool:str|None=None,
                    animated:bool=False)->dict[str,object]:
        """Plan model/weapon/boss/vfx/texture/convert/class/full/review within this project only.
        Supply saved .bbmodel and host tool names if available. No tools are invoked or files modified."""
        return plan(root,task=task,target=target,asset=asset,model=path(file) if file else None,
                    ref=ref,use=use,images=images,plugins=plugins or [],tools=tool_names,
                    server=server,image_tool=image_tool,animated=animated,confined=True)

    @mcp.tool(annotations=Read)
    def studio_inspect(file:str)->dict[str, object]:
        """Inventory of a saved .bbmodel relative to project root. Does not read live editor state."""
        m=read(path(file))
        groups=studio.parse_bbmodel_groups(m)[0]
        return {"model":m.get("name"),"meta":m.get("meta"),"resolution":m.get("resolution"),
                "elements":len(m.get("elements",[])),"groups":[g.get("name") for g in groups.values()],
                "textures":[t.get("name") for t in m.get("textures",[])],
                "clips":[a.get("name") for a in m.get("animations",[])],
                "display":list(m.get("display",{}))}

    @mcp.tool(annotations=Read)
    def studio_validate(file:str,tier:Tier,target:Target,strict_rig:bool=True,flying:bool=False)->dict[str, object]:
        """Validate a single-atlas per-face BB project. Check errors and warnings explicitly."""
        report=studio.validate_bbmodel(path(file),tier,target,tier=="vfx",flying,strict_rig)
        report["file"]=file
        return report

    @mcp.tool(annotations=Read)
    def studio_motion(file:str,clip:str,ground:bool=False)->dict[str, object]:
        """Flag suspicious ticks on numeric non-VFX rigs. Approximate AABB test."""
        return scan(read(path(file)),clip,ground)

    @mcp.tool(annotations=Read,structured_output=False)
    def studio_preview(file:str,view:Literal["front","right","back","iso","hero45","top"]="iso",
                       clip:str|None=None,seconds:float=0,clay:bool=False)->ImageContent:
        """Render one approximate PNG frame in memory, never a native screenshot."""
        from model_checks import inspect_model, number
        m=read(path(file))
        inspect_model(m)
        require(number(seconds) and seconds>=0,"Invalid time")
        if clip:
            require(any(a["name"]==clip and seconds<=float(a["length"]) for a in m.get("animations",[])),
                    "Unknown exact clip or time outside clip")
        im=studio.render_model_image(m,view,clip,seconds,size=512,clay=clay,bloom=False)
        b=io.BytesIO()
        im.save(b,"PNG")
        return ImageContent(type="image",mimeType="image/png",data=base64.b64encode(b.getvalue()).decode("ascii"))

    @mcp.tool(annotations=Read)
    def studio_check_pack(folder:str,mc:str,profile:Literal["item","class"]="item")->dict[str, object]:
        """Check an unpacked delivery folder containing resourcepack/. Static checks only."""
        require(mc in FORMATS,"Supported Java targets: "+", ".join(FORMATS))
        report=studio.validate_pack(path(folder,"pack"),profile,mc)
        report["pack"]=folder
        return report

    @mcp.tool(annotations=Create)
    def studio_build_item(file:str,output:str,item_id:str,mc:str,preset:str,
                          tier:Literal["weapon_hd","weapon"]="weapon_hd",
                          material:str="netherite_sword",itemsadder:Literal["modern","legacy"]|None=None,
                          java_model:str|None=None,revision:str|None=None,expect_sha256:str|None=None)->dict[str, object]:
        """Create a new item delivery folder. No edits to the master. Presets: sword, greatsword, katana, scythe, staff, axe, spear_melee, spear_ranged. Java targets: 1.21.4, 1.21.9, 1.21.11."""
        require(mc in FORMATS and preset in studio.DISPLAY_PRESETS,"Unsupported version or display preset")
        args=Namespace(file=path(file),mc=mc,id=item_id,preset=preset,tier=tier,
                       material=material,itemsadder=itemsadder,name=None,revision=revision,expect_sha256=expect_sha256,
                       java_model=path(java_model,"json") if java_model else None)
        dest=path(output,"new")
        dest.parent.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=dest.parent) as tmp, redirect_stdout(sys.stderr):
            stage=Path(tmp)/"pack"
            stage.mkdir()
            warnings=build(args,stage)
            require(not dest.exists(),"Output collision")
            stage.rename(dest)
        return {"folder":output,"warnings":warnings,"review":read(dest/"qa.json")["review"],
                "handoff":read(dest/"handoff.json")}

    return mcp


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",required=True,type=Path,help="Dedicated project directory, not your home directory")
    server(p.parse_args().root).run(transport="stdio")
