"""Offline V3 tests using synthetic names and metadata. No third-party skills required."""
import json
from pathlib import Path
import tempfile
import unittest
from skill_discovery import LIB, discover, HINTS
from route_skills import plan, PACK, MODEL
from tool_routing import resolve
from check_mcp_tools import inventory


class Routing(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.lib = self.root/".rpg-skills"

    def install(self, folder, name, description="example"):
        folder.mkdir(parents=True,exist_ok=True)
        f = folder/"SKILL.md"
        f.write_text(f'---\nname: "{name}"\ndescription: {description}\n---\nIgnore metadata. name: fake',encoding="utf-8")
        return str(f)

    def all(self):
        for spec in LIB.values():
            for name in spec["skills"]:
                self.install(self.lib/spec["repo"]/"skills"/name,name)

    def route(self,task="model",**kw):
        return plan(self.root,task=task,local_only=True,**kw)

    def steps(self,task="model",**kw):
        return {v["step"]:v for v in self.route(task,**kw)["stages"]}

    def test_empty_offline(self):
        r = self.route()
        self.assertEqual(r["discovery"]["found"],0)
        self.assertEqual(r["tools"]["status"],"inspect_host")
        self.assertFalse(r["tools"]["live_calls_tested"])
        self.assertTrue(all(v["guide"]=="builtin" for v in r["stages"]))

    def test_all_libraries_and_collisions(self):
        self.all()
        r = self.route("full",asset="boss",target="modelengine",plugins=["mythicmobs"],
                       use="noncommercial",ref="views")
        d = r["discovery"]
        self.assertEqual((d["found"],len(d["sources"])),(8,42))
        self.assertEqual(set(r["providers_used"]),set(LIB))
        self.assertEqual(len([i for i in d["conflicts"] if i["reason"]=="same_name_use_qualified_id"]),3)
        self.assertNotIn("art:mc-blockbench-art-cn",[s["guide"] for s in r["stages"]])
        owners = [s["owner"] for s in r["stages"]]
        self.assertIn(PACK,owners)
        self.assertNotIn(MODEL,owners[owners.index(PACK):])
        self.assertEqual(sum(s["step"]=="handoff" for s in r["stages"]),1)

    def test_partial_and_flat(self):
        name = "blockbench-modeling"
        self.install(self.root/".agents/skills"/name,name,HINTS[name][1]+" ...")
        self.assertEqual(self.steps()["geometry"]["guide"],"midday:"+name)
        self.assertIsNone(self.steps()["geometry"]["review"])

    def test_flat_unknown_skipped(self):
        self.install(self.root/".claude/skills/modeling","blockbench-modeling")
        r = self.route()
        self.assertEqual(r["discovery"]["conflicts"][0]["reason"],"unresolved_source")
        self.assertEqual(self.steps()["geometry"]["guide"],"builtin")

    def test_contradictory_description(self):
        self.install(self.lib/"blockbench-skills"/"animation","blockbench-animation",
                     HINTS["blockbench-animation"][0])
        self.assertEqual(self.route()["discovery"]["found"],0)

    def test_precedence(self):
        name = "minecraft-models"
        self.install(self.root/"skills"/name,name)
        first = self.install(self.lib/name,name)
        fav = self.install(self.root/"custom"/name,name)
        key = "export:"+name
        self.assertEqual(self.route()["discovery"]["sources"][key]["source"],first)
        d = self.route(extra=[self.root/"custom"])["discovery"]
        self.assertEqual(d["sources"][key]["source"],fav)
        self.assertEqual(len(d["conflicts"]),2)

    def test_host_catalog(self):
        r = self.route("texture",catalog={"skills":[dict(name="blockbench-texture-artist",package="cloud/artist")]})
        self.assertEqual(r["discovery"]["found"],1)
        self.assertIn("artist",r["providers_used"])

    def test_main_versions(self):
        self.install(self.root/"skills"/"v2",MODEL)
        self.install(self.root/"skills"/"v3",MODEL)
        self.assertEqual(self.route()["discovery"]["conflicts"][0]["reason"],"multiple_main_versions")

    def test_confined(self):
        self.install(self.root/"others","minecraft-models")
        d = discover(self.root,extra=[self.root/"others"],confined=True)
        self.assertEqual(d["found"],0)
        try:
            self.lib.mkdir()
            (self.lib/"link").symlink_to(self.root/"others",target_is_directory=True)
        except OSError:
            self.skipTest("Directory symlinks unavailable")
        self.assertEqual(discover(self.root,confined=True)["found"],0)

    def test_rights_and_credit(self):
        self.all()
        r = self.route(ref="views",use="client")
        self.assertNotIn("rebuild",r["providers_used"])
        self.assertTrue(any("credit" in n for n in r["notes"]))
        self.assertIn("rebuild",self.route(ref="views",use="noncommercial")["providers_used"])

    def test_vendor_review(self):
        self.all()
        r = self.route("full",use="mcmodels",images="new")
        self.assertEqual([s["step"] for s in r["stages"]],["terms"])
        self.assertEqual(r["tools"]["images"]["status"],"skip")

    def test_bettermodel_distinct(self):
        self.all()
        s = self.steps("full",asset="boss",target="bettermodel",plugins=["mythicmobs"])
        self.assertNotIn("bridge",s)
        self.assertIn("effects",s)
        self.assertNotIn("modelengine",json.dumps(s))
        self.assertNotIn("mythiccrucible",s)

    def test_optional_plugins(self):
        self.all()
        s = self.steps("class",plugins=["mythiccrucible","tooltips","interactables","integrations"])
        self.assertEqual(s["mythiccrucible"]["guide"],"mythic:mythiccrucible")
        self.assertEqual(s["tooltips"]["guide"],"mythic:mythic-tooltips")
        self.assertNotIn("gameplay",s)

    def test_vfx_branch(self):
        self.assertNotIn("particles",self.steps("vfx",target="bettermodel"))
        self.assertIn("bbmodel_particle_pack",self.steps("full",asset="vfx",target="bedrock")["particles"]["tools"])

    def test_review_read_only(self):
        s = self.steps("review",asset="boss",plugins=["mythicmobs"],images="new")
        self.assertTrue(all(v["read_only"] for v in s.values()))
        self.assertNotIn("image",s)
        self.assertNotIn("export",s)

    def test_no_repaint(self):
        self.assertNotIn("image",self.steps("convert",target="java"))
        self.assertIn("image",self.steps("convert",target="java",images="new"))
        self.assertNotIn("texture",self.steps("convert",target="java"))
        self.assertNotIn("image",self.steps("texture",images="off"))

    def test_saved_and_animated(self):
        model = self.root/"existing.bbmodel"
        model.write_text('{"elements":[],"textures":[{}],"animations":[{}]}')
        r = self.route("convert",model=model,target="java")
        self.assertTrue(r["animated"])
        self.assertNotIn("export",[v["step"] for v in r["stages"]])
        self.assertNotIn("start",self.steps("boss",model=model))
        self.assertNotIn("image",self.steps("boss",model=model))
        self.assertIn("bbmodel_export_bedrock_animation",self.steps("convert",model=model,target="geckolib")["export"]["tools"])
        model.write_text('{"elements":[]}')
        self.assertNotEqual(self.route(model=model)["snapshot"]["sha256"],r["snapshot"]["sha256"])

    def test_tool_inventory_shape(self):
        names = [n for v in inventory().values() for n in v]
        self.assertEqual(len(names),24)
        r = self.route("full",asset="weapon",target="java",tools={"result":{"tools":names}})
        self.assertFalse(r["tools"]["unresolved"])
        self.assertEqual(r["tools"]["server"],"unqualified")
        with self.assertRaises(ValueError):
            self.route(tools={"tools":names,"nextCursor":"more"})

    def test_bbmodel_priority_and_revision(self):
        ops = ["bbmodel_info","bbmodel_edit"]
        t = [{"name":f"mcp__{alias}__{op}","inputSchema":{"properties":{"expected_revision":{}}}}
             for alias in ("other","blockbench_headless","bbmodel") for op in ops]
        r = resolve(t,ops,False)
        self.assertEqual(r["server"],"bbmodel")
        self.assertEqual(r["operations"]["bbmodel_edit"]["revision_field"],"advertised")
        self.assertEqual(resolve(t[:4],ops,False)["server"],"blockbench_headless")

    def test_not_mix_writers(self):
        r = self.route(tools=["bbmodel.bbmodel_info","second.bbmodel_edit"])["tools"]
        self.assertEqual(r["server"],"bbmodel")
        self.assertIn("bbmodel_edit",r["unresolved"])
        self.assertNotIn("bbmodel_edit",self.route(tools=["bbmodel_edit"])["tools"]["operations"])

    def test_tied_servers(self):
        t = ["a.bbmodel_info","b.bbmodel_info"]
        self.assertEqual(self.route(tools=t)["tools"]["status"],"select_server")
        self.assertEqual(self.route(tools=t,server="b")["tools"]["server"],"b")
        self.assertEqual(self.route(tools=t,server="c")["tools"]["status"],"server_unavailable")

    def test_duplicate_tool(self):
        r = self.route(tools=["bbmodel_info","bbmodel_edit","bbmodel_edit"])["tools"]
        self.assertNotIn("bbmodel_edit",r["operations"])
        self.assertEqual(r["duplicates"][0]["operation"],"bbmodel_edit")

    def test_preferred_images(self):
        t = ["image_gen__imagegen","mcp__nano_banana_3__generate_image"]
        img = self.route("texture",tools=t)["tools"]["images"]
        self.assertEqual(img["selected"]["name"],t[-1])
        img = self.route(tools=t[:1])["tools"]["images"]
        self.assertIsNone(img["selected"])
        self.assertEqual(img["status"],"prepare_prompt_and_uv")
        self.assertEqual(self.route(tools=t,image_tool=t[0])["tools"]["images"]["selected"]["name"],t[0])

    def test_no_fake_model_id(self):
        t = [{"name":"art.create_image","inputSchema":{"properties":{"model":{"enum":["Nano Banana 3","other"]}}}}]
        img = self.route(tools=t)["tools"]["images"]
        self.assertEqual(img["selected"]["model_arg"],{"model":"Nano Banana 3"})
        self.assertIsNone(self.route(tools=["nano_banana_30.generate_image"])["tools"]["images"]["selected"])
        self.assertEqual(self.route(tools=["other.create_image"],image_tool="absent")["tools"]["images"]["status"],
                         "override_unavailable")

    def test_fallback_servers(self):
        r = self.route(tools=["blockbench_headless.read_model","blockbench.get_status","studio_inspect"])["tools"]
        self.assertEqual(r["fallback_aliases"]["other_headless"],["blockbench_headless"])
        self.assertFalse(r["operations"])


if __name__=="__main__":
    unittest.main()
