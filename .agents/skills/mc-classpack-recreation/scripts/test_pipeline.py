"""Offline regression tests. Run with python scripts/test_pipeline.py."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from bbgen import Atlas, Model
import bbmodel_studio as studio
from export_targets import to_geo, to_java_item
from model_checks import inspect_model, resource_id
from pack_checks import check_meta, model_refs, FORMATS
from delivery import dump, read
from sfx_synth import validate_sounds_json

HERE=Path(__file__).resolve().parent

def asset():
    tex=Atlas(16,16)
    m=Model("sample",16,16)
    m.group("root")
    m.cube("root","grip",(7,6,7),(9,10,9),tex.paint_box(0,0,(2,4,2),"gold"))
    return m.to_dict(tex)


class Source(unittest.TestCase):
    def setUp(self):
        self.m=asset()
        self.e=self.m["elements"][0]

    def test_empty_model(self):
        with self.assertRaises(ValueError):
            inspect_model({})

    def test_bad_texture(self):
        self.m["textures"][0]["source"]="data:image/png;base64,@@"
        with self.assertRaises(ValueError):
            inspect_model(self.m)

    def test_uv_bounds(self):
        self.e["faces"]["south"]["uv"]=[0,1,20,0]
        with self.assertRaisesRegex(ValueError,"bounds"):
            inspect_model(self.m)

    def test_duplicate_reference(self):
        self.m["outliner"].append(self.e["uuid"])
        with self.assertRaisesRegex(ValueError,"repeated"):
            inspect_model(self.m)

    def test_multiple_atlases(self):
        self.m["textures"]*=2
        with self.assertRaisesRegex(ValueError,"one embedded"):
            inspect_model(self.m)

    def test_nonportable(self):
        for key,value in (("inflate",1),("rotation",[22.5,45,0]),("rotation",[0,0,11]),("to",[33,9,9])):
            with self.subTest(prop=key),self.assertRaises(ValueError):
                bad=copy.deepcopy(self.m)
                bad["elements"][0][key]=value
                to_java_item(bad,texture_ref="demo:item/test")

    def test_group_rotation(self):
        self.m["groups"][0]["rotation"]=[1,0,0]
        with self.assertRaisesRegex(ValueError,"group rotation"):
            to_java_item(self.m,texture_ref="demo:item/test")

    def test_java_uv_and_emission(self):
        self.e["faces"]["north"]["rotation"]=90
        self.e["light_emission"]=7
        out=to_java_item(self.m,texture_ref="demo:item/test")["elements"][0]
        self.assertEqual(out["faces"]["north"]["rotation"],90)
        self.assertEqual(out["light_emission"],7)

    def test_geo_top_level(self):
        self.m["outliner"]=[self.e["uuid"]]
        self.m["groups"]=[]
        self.e["inflate"]=.25
        self.e["rotation"]=[22.5,0,0]
        c=to_geo(self.m)["minecraft:geometry"][0]["bones"][0]["cubes"][0]
        self.assertEqual(c["inflate"],.25)
        self.assertEqual(c["rotation"],[-22.5,0,0])

    def test_v4(self):
        group=self.m.pop("groups")[0]
        self.m["outliner"][0].update(group)
        inspect_model(self.m)
        self.assertEqual(to_geo(self.m)["minecraft:geometry"][0]["bones"][0]["name"],"root")

    def test_strict_grip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"model.bbmodel"
            self.e["to"][1]=7
            dump(path,self.m)
            self.assertIn("Grip span",str(studio.validate_bbmodel(path,strict_rig=True)["errors"]))

    def test_animation(self):
        m=Model("ribbon")
        m.group("vfx_root")
        keys=[(0,(0,0,0)),(.1,(1,1,1)),(.2,(1,1,1))]
        m.animation("hit",.2,tracks={"vfx_root":{"scale":keys}})
        a=m.anims[0]
        self.assertEqual(a["snapping"],20)
        k=next(iter(a["animators"].values()))["keyframes"]
        self.assertEqual(studio.sample_track(k,"scale",0,[1,1,1])[0],0)
        self.assertAlmostEqual(studio.sample_track(k,"scale",.05,[1,1,1])[0],.5)
        self.assertNotAlmostEqual(studio.sample_track(k,"scale",.025,[1,1,1])[0],.25)
        with self.assertRaises(ValueError):
            m.animation("hit2",.2,tracks={"vfx_root":{"scale":[(.082,(1,1,1))]}})

    def test_motion_mid_clip(self):
        from motion_qa import scan
        m=Model("hinge")
        a=Atlas()
        uv=a.paint_box(0,0,(2,2,2),"ice")
        m.group("root")
        m.group("child",parent="root",pivot=(0,2,0))
        m.cube("root","base",(0,0,0),(2,2,2),uv=uv)
        m.cube("child","top",(0,2,0),(2,4,2),uv=uv)
        m.animation("detach",.1,loop="once",tracks={"child":{"position":[(0,(0,0,0)),(.05,(6,0,0)),(.1,(0,0,0))]}})
        r=scan(m.to_dict(a),"detach",True)
        self.assertEqual([f["tick"] for f in r["review"]],[1])

    def test_inventory(self):
        from check_mcp_tools import match,inventory
        names=[t for group in inventory().values() for t in group]
        self.assertEqual(len(set(names)),24)
        self.assertEqual(match(names)["matched"],24)
        result=match({"result":{"tools":[{"name":"mcp__bbmodel__bbmodel_edit",
                         "inputSchema":{"properties":{"expected_revision":{"type":"string"}}}}]}})
        self.assertEqual(result["expected_revision"],"advertised")
        self.assertIn("bbmodel_render",result["missing_by_stage"]["visual"])

    def test_uv_patch(self):
        from texture_sheet import map_sheet
        from model_checks import atlas_png
        from PIL import Image
        import io
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/"tile.png"
            Image.new("RGBA",(16,32),"#39ab77").save(f)
            orig=Image.open(io.BytesIO(atlas_png(self.m)[0])).convert("RGBA")
            region={"name":"grip","face":"north","ramps":["ice"]}
            a,log=map_sheet(self.m,f,[region])
            self.assertEqual(log[0]["rect"],[2,2,4,6])
            self.assertEqual(a.img.getpixel((0,2)),orig.getpixel((0,2)))
            self.assertNotEqual(a.img.getpixel((2,2)),orig.getpixel((2,2)))
            self.e["faces"]["south"]=self.e["faces"]["north"]
            with self.assertRaisesRegex(ValueError,"Shared UV"):
                map_sheet(self.m,f,[region])
            region["allow_shared"]=True
            self.assertTrue(map_sheet(self.m,f,[region])[1][0]["also_affects"])

    def test_bad_paths(self):
        for v in ("reef:../x","Reef:a","reef:","reef:/item","a:x//y"):
            with self.subTest(ref=v),self.assertRaises(ValueError):
                resource_id(v)

    def test_item_branches(self):
        leaf={"type":"minecraft:model","model":"reef:item/demo"}
        select={"type":"minecraft:select","property":"minecraft:display_context",
                "cases":[{"when":"gui","model":leaf}],"fallback":leaf}
        branch={"type":"minecraft:range_dispatch","property":"minecraft:damage",
                "entries":[{"threshold":0,"model":select}],"fallback":leaf}
        node={"type":"minecraft:condition","property":"minecraft:using_item",
              "on_true":branch,"on_false":{"type":"minecraft:composite","models":[leaf,leaf]}}
        self.assertEqual(list(model_refs(node)),["reef:item/demo"]*5)

    def test_format(self):
        for mc,fmt in FORMATS.items():
            meta={"pack_format":fmt} if fmt<65 else {"min_format":[fmt,0],"max_format":[fmt,0]}
            check_meta({"description":"test",**meta},mc)
        with self.assertRaises(ValueError):
            check_meta({"description":"bad","pack_format":46},"1.21.11")
        with self.assertRaises(ValueError):
            check_meta({"description":"bad","min_format":75,"max_format":69},None)


class Pack(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        a=self.root/"resourcepack/assets/reef"
        self.a=a
        dump(a.parents[1]/"pack.mcmeta",{"pack":{"description":"test","pack_format":46}})
        dump(a/"items/sub/test.json",{"model":{"type":"minecraft:model","model":"reef:item/sub/test"}})
        self.path=a/"models/item/sub/test.json"
        dump(self.path,to_java_item(asset(),texture_ref="reef:item/test"))
        png=a/"textures/item/test.png"
        png.parent.mkdir(parents=True)
        from model_checks import atlas_png
        png.write_bytes(atlas_png(asset())[0])

    def test_zip_no_overwrite(self):
        from delivery import write_zip
        path=self.root/"result.zip"
        write_zip(self.root/"resourcepack",path)
        with self.assertRaises(FileExistsError):
            write_zip(self.root/"resourcepack",path)

    def test_item_no_plugins(self):
        self.assertFalse(studio.validate_pack(self.root)["errors"])
        self.assertTrue(studio.validate_pack(self.root,"class")["errors"])

    def test_nested_ref(self):
        d=read(self.path)
        d["textures"]["0"]="reef:item/missing"
        dump(self.path,d)
        self.assertIn("Missing texture",str(studio.validate_pack(self.root)["errors"]))

    def test_alias_cycle(self):
        d=read(self.path)
        d["textures"]["0"]="#0"
        dump(self.path,d)
        self.assertIn("Cyclic",str(studio.validate_pack(self.root)["errors"]))

    def test_invalid_ogg(self):
        dump(self.a/"sounds.json",{"hit":{"sounds":["reef:hit"]}})
        (self.a/"sounds").mkdir()
        (self.a/"sounds/hit.ogg").write_bytes(b"wrong")
        self.assertTrue(validate_sounds_json(self.root/"resourcepack")[0])

    def test_class_vfx(self):
        y=self.root/"MythicMobs/Skills/demo.yml"
        y.parent.mkdir(parents=True)
        y.write_text("Hit:\n  Skills:\n  - mxVfx{model=wave;anim=pulse} @self\n",encoding="utf-8")
        self.assertIn("Missing or invalid",str(studio.validate_pack(self.root,"class")["errors"]))
        tex=Atlas(64,64)
        m=Model("wave")
        m.group("vfx_wave")
        m.cube("vfx_wave","flash",(0,0,0),(2,4,2),tex.paint_box(0,0,(2,4,2),"ice"))
        m.animation("pulse",.1,loop="once",tracks={"vfx_wave":{"scale":[(0,(0,0,0)),(.1,(1,1,1))]}})
        bb=self.root/"BetterModel/models/wave.bbmodel"
        m.save(bb,tex)
        self.assertFalse(studio.validate_pack(self.root,"class")["errors"])
        d=read(bb)
        d["animations"][0]["name"]="other"
        dump(bb,d)
        self.assertIn("missing exact animation",str(studio.validate_pack(self.root,"class")["errors"]))

    def test_native_delivery(self):
        from delivery import native_java
        src=asset()
        item=to_java_item(src,texture_ref="old:item/test")
        item["display"]={"gui":{"rotation":[20,30,40]}}
        p=self.root/"export.json"
        dump(p,item)
        out=native_java(src,p,"new:item/test","sword")
        self.assertEqual(out["elements"],item["elements"])
        self.assertEqual(out["textures"]["0"],"new:item/test")
        self.assertEqual(out["display"]["gui"],item["display"]["gui"])
        self.assertEqual(read(p),item)

    def test_real_delivery(self):
        target=self.root/"out"
        subprocess.run([sys.executable,HERE.parent/"examples/tideglass.py",self.root],check=True)
        cmd=[sys.executable,HERE/"delivery.py",self.root/"tideglass.bbmodel","--id","reef:tideglass",
             "--mc","1.21.4","--preset","sword","--itemsadder","modern","--out",target]
        subprocess.run(cmd,check=True,capture_output=True)
        self.assertTrue(read(target/"qa.json")["geometry_uv_png_roundtrip"])
        with zipfile.ZipFile(target/"resourcepack.zip") as z:
            self.assertIn("pack.mcmeta",z.namelist())
        self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)
        cfg=target/"ItemsAdder/contents/reef/configs/tideglass.yml"
        cfg.write_text(cfg.read_text().replace("item/tideglass","item/broken"))
        self.assertIn("Missing ItemsAdder",str(studio.validate_pack(target)["errors"]))

if __name__=="__main__":
    unittest.main(verbosity=2)
