#!/usr/bin/env python3
"""bbgen.py - tiny builder for .bbmodel (free format, per-face UV) + pixel-art texture helpers.

Usage (import):
    import sys; sys.path.insert(0, "scripts")
    from bbgen import Model, Atlas, RAMPS
    m = Model("my_mob", tex_w=64, tex_h=64)
    atlas = Atlas(64, 64)
    uv = atlas.paint_box(0, 0, (8, 8, 8), "steel")        # allocates a pixel-art box net, returns face uvs
    root = m.group("root", pivot=(0, 0, 0))
    head = m.group("h_head", pivot=(0, 24, 0), parent=root)
    m.cube(head, "head", (-4, 24, -4), (4, 32, 4), uv=uv)
    m.save("out/my_mob.bbmodel", atlas)

Coordinates are Blockbench/Java space: 16 units = 1 block, model faces north (-Z), +Y up.
"""
import base64, io, json, math, random, uuid as _uuid

FACES = ("north", "east", "south", "west", "up", "down")

# 4-tone ramps (dark -> light), from MC_LOOK_COOKBOOK
RAMPS = {
    "stone":   ["#2b2d33", "#3d4048", "#575b66", "#767b88"],
    "steel":   ["#3a4150", "#566073", "#7d8aa0", "#a9b6c9"],
    "bone":    ["#8a7f6a", "#b5aa94", "#d8d0bb", "#efe9d8"],
    "gold":    ["#7a5a14", "#b58a1f", "#e0b73a", "#f7dc7a"],
    "nether":  ["#2a1216", "#3e1b20", "#5a2a2e", "#7a3a3c"],
    "magma":   ["#a8350f", "#d9561a", "#f58a2a", "#ffd25a"],
    "cloth_r": ["#4a1115", "#7a1a22", "#a82a30", "#cf4a4a"],
    "cloth_p": ["#1e1736", "#33265a", "#4e3a86", "#7a5fc0"],
    "ice":     ["#1f4a58", "#2f7a85", "#4fb0aa", "#9be3d6"],
    "acid":    ["#2a5a1c", "#47a02e", "#7fe05a", "#c4ff9a"],
    "hide":    ["#3a2616", "#58391f", "#7a5430", "#9c7448"],
}
EMISSIVE = {"magma", "acid"}


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


def _uid():
    return str(_uuid.uuid4())


class Atlas:
    """Pixel-art texture painter. Every face is painted with a 4-tone ramp (no noise, no checker)."""

    def __init__(self, w=64, h=64, seed=7):
        from PIL import Image
        self.w, self.h = w, h
        self.img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.emit = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.rng = random.Random(seed)

    def rect(self, x, y, w, h, ramp, kind="solid"):
        """Paint a w*h pixel rect. kind: solid | steel | stone | cloth | fur | bone."""
        if min(x, y, w, h) < 0 or x+w > self.w or y+h > self.h:
            raise ValueError("Atlas overflow: enlarge the sheet or move the UV island")
        r = [_hex(c) for c in RAMPS[ramp]]
        px = self.img.load()
        for j in range(h):
            for i in range(w):
                if not (0 <= x + i < self.w and 0 <= y + j < self.h):
                    continue
                c = r[1]
                if kind == "steel":
                    c = r[3] if j == 0 else r[0] if j == h - 1 else (r[2] if (i % 6 == 2 and j == 2) else r[1])
                elif kind == "cloth":                     # 1px vertical pleats, never checker
                    c = r[1] if i % 2 == 0 else r[2]
                elif kind == "fur":                       # vertical strokes
                    c = r[2] if (i * 7 + j // 3) % 5 == 0 else r[0] if (i * 3 + j // 2) % 7 == 0 else r[1]
                elif kind == "stone":
                    t = self.rng.random()
                    c = r[0] if t < .1 else r[3] if t > .9 else r[1 + (t > .5)]
                    if t < .02 and j > 0:
                        c = r[0]
                elif kind == "bone":
                    c = r[1] if i >= w * 3 // 4 else r[2]
                    if j == 0 or i == 0:
                        c = r[3]
                px[x + i, y + j] = c
                if ramp in EMISSIVE:
                    self.emit.load()[x + i, y + j] = c

    def eye(self, x, y, w=2, h=1, color="magma"):
        """2x1 or 2x2 emissive eye pixels."""
        for j in range(h):
            for i in range(w):
                c = _hex(RAMPS[color][3])
                self.img.load()[x + i, y + j] = c
                self.emit.load()[x + i, y + j] = c

    def paint_box(self, u, v, size, ramp, kind="solid"):
        """Vanilla-style box net at (u,v) for size (w,h,d). Returns per-face uv dict (integer pixels)."""
        w, h, d = (max(1, round(s)) if s > 0 else 0 for s in size)
        # net: top(d,w)@(u+d,v) bottom(d,w)@(u+d+w,v) / west(d,h) front(w,h) east(d,h) back(w,h) at v+d
        spots = {"up": (u + d, v, w, d), "down": (u + d + w, v, w, d),
                 "west": (u, v + d, d, h), "north": (u + d, v + d, w, h),
                 "east": (u + d + w, v + d, d, h), "south": (u + 2 * d + w, v + d, w, h)}
        uv = {}
        for f, (x, y, ww, hh) in spots.items():
            self.rect(x, y, ww, hh, ramp, kind)
            uv[f] = [x, y, x + ww, y + hh]
        return uv

    def save(self, path):
        from pathlib import Path
        path = Path(path)
        self.img.save(path)
        if self.emit.getbbox():
            self.emit.save(path.with_name(path.stem + "_e.png"))

    def data_url(self):
        b = io.BytesIO()
        self.img.save(b, "PNG")
        return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


class Model:
    def __init__(self, name, tex_w=64, tex_h=64):
        self.name, self.tw, self.th = name, tex_w, tex_h
        self.elements, self.outliner, self.groups, self.anims = [], [], {}, []

    # ---- structure -------------------------------------------------------
    def group(self, name, pivot=(0, 0, 0), parent=None, rotation=(0, 0, 0)):
        if name in self.groups:
            raise ValueError(f"Duplicate group {name}")
        g = {"name": name, "origin": list(pivot), "rotation": list(rotation),
             "uuid": _uid(), "children": [], "color": 0}
        (self.groups[parent]["children"] if parent else self.outliner).append(g)
        self.groups[name] = g
        return name

    def cube(self, group, name, frm, to, uv=None, rotation=(0, 0, 0), origin=None, inflate=0):
        origin = origin or [(frm[i] + to[i]) / 2 for i in range(3)]
        uv = uv or {f: [0, 0, 1, 1] for f in FACES}
        # Blockbench 5.0 requires ALL 6 face keys on every cube; omitted faces must have texture: None
        faces = {
            f: ({"uv": uv[f], "texture": 0} if f in uv else {"uv": [0, 0, 0, 0], "texture": None})
            for f in FACES
        }
        e = {"name": name, "type": "cube", "uuid": _uid(), "from": list(frm), "to": list(to),
             "origin": list(origin), "rotation": list(rotation), "inflate": inflate,
             "box_uv": False, "rescale": False, "locked": False, "autouv": 0, "color": 0,
             "faces": faces}
        self.elements.append(e)
        self.groups[group]["children"].append(e["uuid"])
        return e["uuid"]

    def plane(self, group, name, frm, to, uv, rotation=(0, 0, 0), axis="z"):
        """Zero-thickness alpha-cutout plane (fins, capes, wing membranes). Both faces are mapped."""
        f, t = list(frm), list(to)
        idx = "xyz".index(axis)
        t[idx] = f[idx]
        faces = ("north", "south") if axis == "z" else ("east", "west") if axis == "x" else ("up", "down")
        return self.cube(group, name, f, t, {k: uv for k in faces}, rotation)

    # ---- animation -------------------------------------------------------
    def animation(self, name, length, loop="loop", tracks=None, interpolation="catmullrom", snapping=20):
        """tracks = {bone: {"rotation": [(t,(x,y,z)),...], "position": [...]}}"""
        an = {"uuid": _uid(), "name": name, "loop": loop, "override": False, "length": length,
              "snapping": snapping, "animators": {}}
        for bone, chans in (tracks or {}).items():
            kfs = []
            for ch, pts in chans.items():
                for pt in pts:
                    t, (x, y, z) = pt[:2]
                    mode = pt[2] if len(pt) == 3 else interpolation
                    if mode not in ("catmullrom", "linear", "step"):
                        raise ValueError(f"Unsupported interpolation: {mode}")
                    if not (0 <= t <= length) or abs(t*snapping - round(t*snapping)) > 1e-5:
                        raise ValueError(f"{name}.{bone}.{ch}: {t}s outside clip or {snapping} fps grid")
                    kfs.append({"channel": ch, "time": t, "interpolation": mode, "uuid": _uid(),
                                "color": -1, "data_points": [{"x": str(x), "y": str(y), "z": str(z)}]})
            an["animators"][self.groups[bone]["uuid"]] = {"name": bone, "type": "bone", "keyframes": kfs}
        self.anims.append(an)

    # ---- output ----------------------------------------------------------
    def to_dict(self, atlas=None):
        groups_v5 = []

        def convert_outliner(nodes):
            res = []
            for node in nodes:
                if isinstance(node, dict):
                    groups_v5.append({
                        "name": node["name"], "origin": node["origin"], "rotation": node["rotation"],
                        "bedrock_binding": "", "color": node.get("color", 0), "uuid": node["uuid"],
                        "export": True, "mirror_uv": False, "isOpen": True, "locked": False,
                        "visibility": True, "autouv": 0,
                    })
                    res.append({"uuid": node["uuid"], "isOpen": True, "children": convert_outliner(node["children"])})
                else:
                    res.append(node)
            return res

        outliner_v5 = convert_outliner(self.outliner)
        d = {"meta": {"format_version": "5.0", "model_format": "free", "box_uv": False},
             "name": self.name, "model_identifier": self.name,
             "resolution": {"width": self.tw, "height": self.th},
             "elements": self.elements, "groups": groups_v5, "outliner": outliner_v5, "animations": self.anims,
             "textures": [], "variable_placeholders": "", "variable_placeholder_buttons": [], "timeline_setups": []}
        if atlas:
            d["textures"].append({"name": self.name + ".png", "id": "0", "uuid": _uid(),
                                  "width": self.tw, "height": self.th, "uv_width": self.tw,
                                  "uv_height": self.th, "render_mode": "default", "render_sides": "double",
                                  "visible": True, "internal": True, "saved": True, "source": atlas.data_url()})
        return d

    def save(self, path, atlas=None):
        import os
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w") as f:
            json.dump(self.to_dict(atlas), f)
        if atlas:
            atlas.save(os.path.splitext(path)[0] + ".png")


def rot_xyz(dx, dy, dz, rx_d, ry_d, rz_d):
    """Blockbench intrinsic XYZ Euler: where does offset (dx,dy,dz) land after rotation? Use for child pivots."""
    rx, ry, rz = map(math.radians, (rx_d, ry_d, rz_d))
    y1, z1 = dy * math.cos(rx) - dz * math.sin(rx), dy * math.sin(rx) + dz * math.cos(rx)
    x2, z2 = dx * math.cos(ry) + z1 * math.sin(ry), -dx * math.sin(ry) + z1 * math.cos(ry)
    x3, y3 = x2 * math.cos(rz) - y1 * math.sin(rz), x2 * math.sin(rz) + y1 * math.cos(rz)
    return x3, y3, z2


def mirror_x(frm, to):
    """Mirror a cube across X=0. Only valid for parts centered on X=0 chains (see references)."""
    return [-to[0], frm[1], frm[2]], [-frm[0], to[1], to[2]]
