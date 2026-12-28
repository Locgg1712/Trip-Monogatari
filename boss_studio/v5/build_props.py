"""Build original Lux V5 prop studies as editable Blockbench 5 projects."""
import base64
import io
import json
import math
from pathlib import Path
import random
import uuid

from PIL import Image

DEST = Path(__file__).resolve().parents[2] / "models/vfx/lux"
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
            faces[side] = dict(uv=[u, v, u+max(1, min(round(a), 16)), v+max(1, min(round(b), 16))], texture=0)
        self.parts.append(dict(name=bone+"_"+str(len(self.parts)), type="cube", uuid=key,
                               origin=list(xyz), rotation=[0, angle, 0], box_uv=False,
                               faces=faces, visibility=True, export=True, autouv=0,
                               **{k: [a+s*b/2 for a,b in zip(xyz, size)]
                                  for k,s in (("from",-1),("to",1))}))

    def track(self, bone, channel, samples, interpolation="linear"):
        keys = self.keys.setdefault(bone, [])
        for tick, values in samples:
            keys.append(dict(channel=channel, time=tick/20, interpolation=interpolation,
                             uuid=uid(f"{self.name}/{bone}/key/{len(keys)}"),
                             data_points=[{a: str(v) for a,v in zip("xyz",values)}]))

    def save(self, length, loop=False):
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
                     animations=[dict(name=self.name, uuid=uid(self.name+"/anim"), loop="loop" if loop else "once",
                                      length=length/20, snapping=20, animators=animators)],
                     textures=[dict(name="lux_atlas.png", uuid=uid(self.name+"/atlas"), id="0",
                                    width=64, height=64, uv_width=64, uv_height=64,
                                    internal=True, saved=False, source=texture())])
        DEST.mkdir(parents=True, exist_ok=True)
        (DEST/(self.name+".bbmodel")).write_text(json.dumps(model, separators=(",",":"))+"\n")


def radial(p, bone, radius, a, y, size, color, offset=0):
    """Place around +Z. Exchange X/Z at quarter turns for the Java rotation subset."""
    theta = math.radians(a)
    x = radius*math.sin(theta) + offset*math.cos(theta)
    z = radius*math.cos(theta) - offset*math.sin(theta)
    turns = round(a/90)
    if turns % 2:
        size = (size[2], size[1], size[0])
    p.box(bone, (round(x, 5), y, round(z, 5)), size, color, a-90*turns)


def ring(p, bone, radius, y, depth, height, colors):
    for i in range(16):
        radial(p, bone, radius, i*22.5, y,
               (2*radius*math.tan(math.pi/16), height, depth), colors[i % len(colors)])


def meteor():
    # Keep the diameter bounded when the object turns. Inset plates leave
    # irregular lanes of hot rock visible instead of a uniform voxel grid.
    p = Prop("lux_meteor")
    p.box("core", (0, 0, 0), (20, 20, 20), 5)
    p.box("core", (0, 0, 0), (21, 11, 21), 6)
    for i in range(8):
        a = i*45
        radial(p, "core", 12, a, (i % 3)-1, (9, 12+i%3, 5), (1, 0, 2, 1)[i%4])
        radial(p, "core", 14.6, a, 1-i%4, (5, 6, 2), (0, 1, 4, 2)[i%4])
        for sign in (-1, 1):
            radial(p, "core", 8.5, a, sign*10, (6, 6, 6), (1, 0, 2)[(i+sign)%3])
    for sign in (-1, 1):
        p.box("core", (0, sign*12, 0), (10, 6, 10), 1)
        p.box("core", (1, sign*15.5, 0), (3, 1, 8), 5)
    p.track("core","rotation",[(t,(t*3.75,t*7.5,0)) for t in range(0,25,4)])
    p.save(24)

    # Root scale 4. The outside of the stationary band is 14u * 4 = 3.5 blocks.
    p = Prop("lux_warning")
    ring(p, "limit", 13, .5, 2, 1, [0])
    ring(p, "limit", 13.5, 1.5, 1, 1, [7, 5, 6, 5])
    ring(p, "clock", 10.5, 1.5, 1, 1, [7, 6])
    for a in range(0,360,90):
        radial(p, "limit", 11, a, 1, (3, 1, 2), 6)
        radial(p, "limit", 9, a, 1, (1, 1, 2), 7)
    p.box("limit", (0,.5,0), (4,1,1), 7)
    p.box("limit", (0,.5,-1.25), (1,1,1.5), 7)
    p.box("limit", (0,.5,1.25), (1,1,1.5), 7)
    p.track("clock","scale",[(0,(1,1,1)),(36,(.02,1,.02))])
    p.save(36)


def vent():
    p = Prop("lux_vent")
    for i in range(3):
        ring(p, "rim", 13-i*3, 1.5+i*2.5, 5, 3, [0,1,2,1])
    ring(p, "rim", 5, 8, 2, 1, [4,5,6])
    p.box("lava", (0,5,0), (6,10,6), 5)
    p.box("lava", (0,5,0), (4,10,7), 6)
    p.box("lava", (0,5,0), (7,10,2), 7)
    p.track("rim","scale",[(0,(1,.05,1)),(12,(1,1,1)),(28,(1,1,1)),(32,(.62,1.6,.62))])
    p.track("lava","scale",[(0,(1,.01,1)),(18,(1,.9,1)),(20,(1,4,1)),
                            (24,(.8,3.3,.8)),(28,(1,1,1)),(32,(1,.01,1))])
    for i in range(6):
        # Small tongues reach the crest behind the main column.
        bone = f"flame_{i}"
        a = math.radians(60*i)
        x,z = math.sin(a), math.cos(a)
        p.box(bone, (0,1,0), (2,2,2), 5+i%3)
        p.box(bone, (0,3,0), (1,2,1), 6+i%2)
        k = 21+i%3
        p.track(bone,"position",[(0,(0,0,0)),(10,(0,2,0)),(18,(x*3,6,z*3)),
                                (k,(x*5,25+i%4*3,z*5)),(30,(x*9,6,z*9)),(32,(0,0,0))], "catmullrom")
    p.save(32)

    p = Prop("lux_shelter")
    for j in range(3):
        for i in range(3):
            h = 16 - 2*((i+2*j)%3)
            p.box("basalt",((i-1)*6.4,h/2,(j-1)*6.4),(6.4,h,6.4),1+(i+j)%2)
    # Broken lines on the four faces, outside the stone rather than buried inside.
    for a in range(0,360,90):
        for k in (-1,0,1):
            radial(p,"rune",10.1,a,8+abs(k),(4,1,1),8 if k else 9,5*k)
    p.track("rune","position",[(0,(0,0,0)),(2,(0,0,0)),(4,(0,.5,0)),(10,(0,2,0)),
                               (16,(0,.5,0)),(18,(0,0,0)),(20,(0,0,0))])
    p.save(20, loop=True)


def cataclysm():
    p = Prop("lux_fractured_sun")
    for i in range(4):
        a = i*90
        x,z = round(4*math.cos(math.radians(a))),round(4*math.sin(math.radians(a)))
        bone = f"shard{i}"
        # Quadrants tile a single disk, avoiding the old overlapping cross.
        x,z = x-z, x+z
        p.box(bone,(x,0,z),(7,4,7),6)
        p.box(bone,(x,0,z),(5,5,5),7)
        p.track(bone,"position",[(0,(0,0,0)),(24,(x*.15,0,z*.15)),(40,(x*.8,0,z*.8))])
    ring(p,"corona",11,0,2,2,[5,4,5,6])
    for i in range(16):
        radial(p,"corona",13.5,i*22.5,0,(2,1,5 if i%2==0 else 3),6)
    p.track("corona","rotation",[(0,(0,0,0)),(24,(0,30,0)),(40,(0,120,0))], "catmullrom")
    p.save(40)
    for gap in (50,70):
        p=Prop("lux_uplift" if gap==50 else "lux_uplift_wide")
        for i in range(16):
            center = i*22.5
            # Clip the end facets against the safe sectors on both sides.
            lo = max(-11.25, gap/2 - center%180)
            hi = min(11.25, 180-gap/2 - center%180)
            if lo >= hi:
                continue
            left, right = (14*math.tan(math.radians(d)) for d in (lo,hi))
            width, shift = right-left, (left+right)/2
            radial(p,"wave",14,center,.5,(width,1,1),4,shift)
            radial(p,"wave",14,center,1.5,(width,1,1),6,shift)
            h = 3+(i*7)%5
            radial(p,"wave",14,center,2+h/2,(1,h,1),7,shift)
        p.track("wave","scale",[(0,(.02,.25,.02)),(14,(16,2,16))])
        p.save(14)


if __name__ == "__main__":
    meteor()
    vent()
    cataclysm()
