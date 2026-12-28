"""Build original Lux V5 prop studies as editable Blockbench 5 projects."""
import base64
import io
import json
import math
from pathlib import Path
import random
import uuid

from PIL import Image

DEST = Path(__file__).resolve().parent / "props"
PALETTE = ["241c33", "46374d", "715261", "ad6750", "a52a21", "f35117",
           "ffac26", "fff29c", "9de8e6", "fffde7", "745692", "32214c"]


def uid(path):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "trip/v5/lux/" + path))


def texture():
    rng = random.Random(268)
    atlas = Image.new("RGB", (64, 64))
    for i, color in enumerate(PALETTE):
        rgb = bytes.fromhex(color)
        for x in range(16):
            for y in range(16):
                d = rng.choice((-12, -6, 0, 0, 0, 5, 12)) + (9 if y == 0 else -8 if y == 15 else 0)
                atlas.putpixel((16*(i % 4)+x, 16*(i//4)+y),
                               tuple(max(0, min(255, c+d)) for c in rgb))
    buf = io.BytesIO()
    atlas.save(buf, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


class Prop:
    def __init__(self, name):
        self.name = name
        self.parts = []
        self.bones = {}
        self.keys = {}

    def box(self, bone, xyz, size, color, angle=0):
        self.bones.setdefault(bone, [])
        key = uid(f"{self.name}/{bone}/{len(self.parts)}")
        self.bones[bone].append(key)
        u, v = 16*(color % 4), 16*(color//4)
        w, h, d = size
        faces = {}
        for side in ("north", "south", "east", "west", "up", "down"):
            a, b = (w, h) if side in ("north", "south") else (d, h) if side in ("east", "west") else (w, d)
            faces[side] = dict(uv=[u, v, u+min(a, 16), v+min(b, 16)], texture=0)
        self.parts.append(dict(name=bone+"_"+str(len(self.parts)), type="cube", uuid=key,
                               origin=list(xyz), rotation=[0, angle, 0], box_uv=False,
                               faces=faces, visibility=True, export=True, autouv=0,
                               **{k: [a+s*b/2 for a,b in zip(xyz, size)]
                                  for k,s in (("from",-1),("to",1))}))

    def track(self, bone, channel, samples):
        keys = self.keys.setdefault(bone, [])
        for tick, values in samples:
            keys.append(dict(channel=channel, time=tick/20, interpolation="linear",
                             uuid=uid(f"{self.name}/{bone}/key/{len(keys)}"),
                             data_points=[{a: str(v) for a,v in zip("xyz",values)}]))

    def save(self, length):
        groups, outline, animators = [], [], {}
        for name, children in self.bones.items():
            key = uid(self.name+"/"+name)
            groups.append(dict(uuid=key, name=name, origin=[0,0,0], rotation=[0,0,0],
                               visibility=True, export=True, isOpen=True))
            outline.append(dict(uuid=key, children=children))
            if name in self.keys:
                animators[key] = dict(name=name, type="bone", keyframes=self.keys[name])
        assert self.keys.keys() <= self.bones.keys()
        model = dict(meta=dict(format_version="5.0", model_format="free", box_uv=False),
                     name=self.name, model_identifier=self.name, resolution=dict(width=64,height=64),
                     elements=self.parts, groups=groups, outliner=outline,
                     animations=[dict(name=self.name, uuid=uid(self.name+"/anim"), loop="once",
                                      length=length/20, snapping=20, animators=animators)],
                     textures=[dict(name="lux_atlas.png", uuid=uid(self.name+"/atlas"), id="0",
                                    width=64, height=64, uv_width=64, uv_height=64,
                                    internal=True, saved=False, source=texture())])
        DEST.mkdir(exist_ok=True)
        (DEST/(self.name+".bbmodel")).write_text(json.dumps(model, separators=(",",":"))+"\n")


def ring(p, bone, radius, y, width, height, count, colors, gaps=False):
    for i in range(count):
        a = i*360/count
        if gaps and min(a % 180, 180-a % 180) < 25:
            continue
        p.box(bone, (radius*math.sin(math.radians(a)), y, radius*math.cos(math.radians(a))),
              (2*radius*math.tan(math.pi/count)*1.02, height, width), colors[i % len(colors)], a)


def meteor():
    p = Prop("lux_meteor")
    p.box("core",(0,0,0),(22,22,22),6)
    rng = random.Random(857)
    for axis in range(3):
        for side in (-1,1):
            for x in (-8,0,8):
                for z in (-8,0,8):
                    depth = 14 - (abs(x)+abs(z))/4
                    pos = [x,z]
                    pos.insert(axis, side*depth)
                    size = [rng.choice((6,7,7.5)), rng.choice((6,7,7.5))]
                    size.insert(axis, 6)
                    p.box("core",pos,size,rng.choice((0,0,1,1,1,2,4)))
    p.track("core","rotation",[(t,(t*4,t*7,-t*2)) for t in range(0,25,4)])
    p.save(24)
    p = Prop("lux_warning")
    ring(p,"limit",55,.5,2,1,48,[5,6,6,7])
    ring(p,"clock",53,1,1.5,1,36,[7,6])
    for a in range(0,360,90):
        if a < 180:
            p.box("limit",(0,.5,0),(12,1,1),7,a)
        for j in range(3):
            r = 51-j*3
            p.box("limit",(r*math.sin(math.radians(a)),1,r*math.cos(math.radians(a))),
                  (10-j*3,1,3),7,a)
    p.track("clock","scale",[(0,(1,1,1)),(36,(.02,1,.02))])
    p.save(36)


def vent():
    p = Prop("lux_vent")
    for i in range(3):
        ring(p,"rim",25-5*i,3+5*i,10,7,12,[0,1,2,1])
    ring(p,"rim",10,17,4,2,12,[4,5,6])
    p.box("lava",(0,9,0),(13,18,13),5)
    p.box("lava",(0,9,0),(9,19,15),6)
    p.box("lava",(0,9,0),(16,19,5),7)
    for i in range(6):
        angle = i*math.pi/3
        p.box("lava",(10*math.cos(angle),14+i%3*3,10*math.sin(angle)),(3,4,3),5+i%3)
    p.track("rim","scale",[(0,(1,.03,1)),(12,(1,1,1)),(28,(1,1,1)),(32,(.62,1.6,.62))])
    p.track("lava","scale",[(0,(1,.01,1)),(18,(1,1,1)),(20,(1,3.5,1)),
                            (24,(1,3.5,1)),(28,(1,1,1)),(32,(1,.01,1))])
    p.save(32)
    p = Prop("lux_shelter")
    for j in range(3):
        for i in range(3):
            h = 32 - 4*((i+2*j)%3)
            p.box("basalt",((i-1)*12,h/2,(j-1)*12),(12,h,12),1+(i+j)%2)
    ring(p,"rune",17,19,2,2,12,[8,9])
    p.track("rune","position",[(0,(0,0,0)),(10,(0,3,0)),(20,(0,0,0))])
    p.save(20)


def cataclysm():
    p = Prop("lux_fractured_sun")
    for i in range(4):
        a = i*90
        x,z = 8*math.cos(math.radians(a)),8*math.sin(math.radians(a))
        p.box("shard"+str(i),(x,0,z),(15,8,15),6)
        p.box("shard"+str(i),(x,0,z),(11,10,11),7)
        p.track("shard"+str(i),"position",[(0,(0,0,0)),(24,(x*.15,0,z*.15)),(40,(x*.8,0,z*.8))])
    ring(p,"corona",27,0,5,5,20,[5,4,5,6])
    for i in range(12):
        a=i*30
        p.box("corona",(34*math.sin(math.radians(a)),0,34*math.cos(math.radians(a))),(4,3,10),6,a)
    p.track("corona","rotation",[(0,(0,0,0)),(24,(0,30,0)),(40,(0,120,0))])
    p.save(40)
    p=Prop("lux_uplift")
    ring(p,"wave",15,1,2,2,36,[3,4,5,6],True)
    for i in range(0,360,10):
        a=math.radians(i)
        if 30 <= i%180 <= 150:
            h=3+i%7
            p.box("wave",(15*math.sin(a),h/2,15*math.cos(a)),(1.5,h,1.5),6 if i%30 else 7,i)
    p.track("wave","scale",[(0,(.1,.25,.1)),(14,(224/15,2,224/15))])
    p.save(14)


if __name__ == "__main__":
    meteor()
    vent()
    cataclysm()
