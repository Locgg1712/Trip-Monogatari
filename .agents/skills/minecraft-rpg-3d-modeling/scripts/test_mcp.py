"""Offline MCP handshake and round-trip tests against the bundled server only."""
import asyncio
import base64
import io
from pathlib import Path
import sys
import tempfile
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from PIL import Image
from bbgen import Model, Atlas

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"examples"))
from tideglass import build


async def test():
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        build(root)
        m=Model("hinge")
        m.group("root")
        a=Atlas()
        m.cube("root","joint",(0,0,0),(2,2,2),a.paint_box(0,0,(2,2,2),"ice"))
        m.animation("sway",.1,loop="once",tracks={"root":{"rotation":[(0,(0,0,0)),(.1,(0,0,10))]}})
        m.save(root/"hinge.bbmodel",a)
        process=StdioServerParameters(command=sys.executable,args=[str(HERE/"studio_mcp.py"),"--root",tmp])
        async with stdio_client(process) as (reader,writer):
            async with ClientSession(reader,writer) as s:
                info=await s.initialize()
                print(info.serverInfo.name,info.protocolVersion)
                names={t.name for t in (await s.list_tools()).tools}
                assert len(names)==7
                async def call(tool,err=False,**params):
                    assert tool in names
                    result=await s.call_tool(tool,params)
                    assert result.isError==err,str(result.content)[:200]
                    print(tool,"rejected as expected" if err else "OK")
                    return result
                file="tideglass.bbmodel"
                ext=root/".rpg-skills"/"artist"
                ext.mkdir(parents=True)
                (ext/"SKILL.md").write_text("---\nname: blockbench-texture-artist\n---\n",encoding="utf-8")
                route=(await call("studio_plan",task="convert",asset="weapon",target="java",file=file,
                                  tool_names=["bbmodel_info","bbmodel_export_java_block"])).structuredContent
                assert route["discovery"]["found"]==1 and route["tools"]["images"]["status"]=="skip"
                digest=route["snapshot"]["sha256"]
                await call("studio_plan",task="model",file="../outside.bbmodel",err=True)
                r=await call("studio_inspect",file=file)
                assert r.structuredContent["elements"]==41
                r=await call("studio_validate",file=file,tier="weapon_hd",target="display")
                assert r.structuredContent["errors"]==[]
                r=await call("studio_preview",file=file,view="hero45")
                with Image.open(io.BytesIO(base64.b64decode(r.content[0].data))) as im:
                    assert im.size==(512,512)
                    im.verify()
                r=await call("studio_motion",file="hinge.bbmodel",clip="sway")
                assert r.structuredContent["samples"]==3
                build_args=dict(file=file,item_id="reef:tideglass",mc="1.21.11",preset="sword",
                                itemsadder="modern",output="dist")
                await call("studio_build_item",**build_args,expect_sha256="0"*64,err=True)
                assert not (root/"dist").exists()
                built=await call("studio_build_item",**build_args,expect_sha256=digest)
                assert built.structuredContent["handoff"]["source_sha256"]==digest
                r=await call("studio_check_pack",folder="dist",mc="1.21.11")
                assert r.structuredContent["errors"]==[]
                await call("studio_build_item",err=True,**build_args)
                await call("studio_inspect",err=True,file="../outside.bbmodel")
                await call("studio_preview",err=True,file=file,clip="missing")
                print("7 tools OK, 5 expected refusals")

if __name__=="__main__":
    asyncio.run(test())
