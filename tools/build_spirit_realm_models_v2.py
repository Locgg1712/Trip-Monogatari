#!/usr/bin/env python3
"""
Trip Monogatari — Spirit Realm 8-Model Blockbench Redesign & MC 26.3 RP Exporter (V2).
Implements TRIP_MONOGATARI_SPIRIT_REALM_BLOCKBENCH_REDRAW_SPEC.md verbatim:
  - 4 Ancient Spirit Keepers: Cinderheart (2.4b), Nymara (2.3b), Zephyra (2.2b), Terrava (2.7b)
  - 4 Elemental Trial Guardians: Flame Sentinel (2.1b), Water Warden (2.1b), Gale Spirit (2.0b), Stone Guardian (2.5b)
  - Clean 128x128 hand-crafted Minecraft voxel pixel-art atlases (zero diagonal stripe noise)
  - Exact group hierarchy (root -> body/head/arms/legs/ornaments) + joint pivots + 6 animation clips
  - Deliverables:
      spirit_realm_models/{ancient_spirits,trial_guardians}/<name>/{.bbmodel, .png, _uv.png, _turnaround.png}
      spirit_realm_models/production_sheets/{palette_reference.png, scale_comparison.png}
      resourcepack/trip_monogatari/assets/trip_monogatari/{models/spirit,textures/entity/spirit,items/spirit}/*
"""
from __future__ import annotations

import base64
import io
import json
import math
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
RP = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari"
DELIV = ROOT / "spirit_realm_models"
NS = "trip_monogatari"
ATLAS_SZ = 128


def hex_rgba(h: str, a: int = 255) -> tuple[int, int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def get_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    cands = (
        ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
        if bold
        else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    )
    for c in cands:
        if Path(c).exists():
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


# ---------------------------------------------------------------------------
# Procedural Material Pixel-Art 128x128 Atlas Packer (Clean Minecraft Voxel Style)
# ---------------------------------------------------------------------------

class PixelAtlas:
    """Packs non-overlapping integer UV boxes onto a 128x128 RGBA texture with clean Minecraft pixel art."""

    def __init__(self, size: int = ATLAS_SZ) -> None:
        self.size = size
        self.img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        self.uv_img = Image.new("RGBA", (size, size), (18, 22, 32, 255))
        self.px = self.img.load()
        self.uv_draw = ImageDraw.Draw(self.uv_img)
        self.cx = 1
        self.cy = 1
        self.row_h = 0

    def alloc(self, w: int, h: int, label_color: tuple[int, int, int, int] = (90, 200, 240, 255)) -> tuple[int, int]:
        w = max(2, int(w))
        h = max(2, int(h))
        if self.cx + w + 1 > self.size:
            self.cx = 1
            self.cy += self.row_h + 1
            self.row_h = 0
        if self.cy + h + 1 > self.size:
            # Clamp cleanly to bottom-right reusable swatch if an ultra-dense model exceeds 128x128
            return (max(1, self.size - w - 1), max(1, self.size - h - 1))
        x, y = self.cx, self.cy
        self.cx += w + 1
        self.row_h = max(self.row_h, h)
        self.uv_draw.rectangle([x, y, x + w - 1, y + h - 1], outline=label_color, fill=(label_color[0] // 4, label_color[1] // 4, label_color[2] // 4, 255))
        return x, y

    def paint_patch(
        self,
        w: int,
        h: int,
        ramp: list[tuple[int, int, int, int]],
        style: str = "plate",
        accent: tuple[int, int, int, int] | None = None,
        highlight: tuple[int, int, int, int] | None = None,
        seed: int = 0,
    ) -> tuple[int, int, int, int]:
        """Paint a clean Minecraft-style material patch (no diagonal stripe noise!)."""
        pw = max(4, min(18, int(round(w))))
        ph = max(4, min(18, int(round(h))))
        u, v = self.alloc(pw, ph, accent or ramp[-1])
        c0 = ramp[0]
        c1 = ramp[min(1, len(ramp) - 1)]
        c2 = ramp[min(2, len(ramp) - 1)]
        c3 = ramp[min(3, len(ramp) - 1)]
        acc = accent or c3
        hi = highlight or c3

        for dy in range(ph):
            for dx in range(pw):
                border = (dx == 0 or dy == 0 or dx == pw - 1 or dy == ph - 1)
                top_edge = (dy == 0 or (dy == 1 and 0 < dx < pw - 1))
                bot_edge = (dy == ph - 1)
                col = c1

                if style == "basalt":
                    # Broad dark basalt plates with stepped fracture seams, zero diagonal stripes
                    col = c0 if bot_edge else (c2 if top_edge else c1)
                    if border and not top_edge:
                        col = c0
                    elif ((dx + seed) % 5 == 0 and dy in (ph // 2, ph // 2 + 1)) or (dx == pw // 2 and dy == ph - 2):
                        col = c2
                elif style == "basalt_crack":
                    col = c0 if border else c1
                    if dy == ph // 2 and 1 <= dx <= pw - 2:
                        col = acc if (dx % 2 == 0) else hi
                    elif dx == pw // 2 and 1 <= dy <= ph - 2:
                        col = acc
                elif style == "furnace_core":
                    # Concentric square furnace core: obsidian frame -> orange -> gold -> bright core center
                    if border:
                        col = c0
                    elif dx == 1 or dy == 1 or dx == pw - 2 or dy == ph - 2:
                        col = acc
                    elif dx == 2 or dy == 2 or dx == pw - 3 or dy == ph - 3:
                        col = c3
                    else:
                        col = hi
                elif style == "flame":
                    # Vertical stepped flame gradient (hot bottom -> bright middle -> orange tips)
                    frac = dy / max(1, ph - 1)
                    if frac > 0.65:
                        col = hi
                    elif frac > 0.35:
                        col = c3
                    elif frac > 0.12:
                        col = acc
                    else:
                        col = c2
                    if (dx == 0 or dx == pw - 1) and frac < 0.55:
                        col = acc
                elif style == "water_armor":
                    # Stepped ocean facets with crisp cyan highlight rim
                    col = c0 if bot_edge else (c2 if dy < ph // 3 else c1)
                    if dx == 0 or dx == pw - 1:
                        col = c0
                    if top_edge and 1 <= dx <= pw - 2:
                        col = c3
                    if dy == ph // 2 and 1 <= dx <= pw - 2:
                        col = c2
                elif style == "water_crystal":
                    # Faceted cyan crystal with moonlit specular edge
                    col = c2 if border else c3
                    if dx <= pw // 2 and dy <= ph // 2 and not border:
                        col = hi
                    if dx == pw - 1 or dy == ph - 1:
                        col = c1
                elif style == "pearl_core":
                    if border:
                        col = c0
                    elif dx == 1 or dy == 1 or dx == pw - 2 or dy == ph - 2:
                        col = c2
                    elif dx == 2 or dy == 2 or dx == pw - 3 or dy == ph - 3:
                        col = acc
                    else:
                        col = hi
                elif style == "cloudstone":
                    # Clean ivory-white planes with subtle pale cyan trim seams
                    col = c1 if border else c2
                    if top_edge and 1 <= dx <= pw - 2:
                        col = hi
                    if bot_edge:
                        col = c0
                    if dy == ph - 2 and 1 <= dx <= pw - 2:
                        col = c3
                elif style == "wind_sigil":
                    if border:
                        col = c0
                    elif dx == 1 or dy == 1 or dx == pw - 2 or dy == ph - 2:
                        col = c3
                    elif abs(dx - pw // 2) <= 1 and abs(dy - ph // 2) <= 1:
                        col = acc
                    else:
                        col = hi
                elif style == "wind_ribbon":
                    col = c3 if (dx == 0 or dx == pw - 1) else c2
                    if dy == 0 or dy == ph - 1:
                        col = hi
                    elif dy == ph // 2:
                        col = acc
                elif style == "stone_plate":
                    # Layered fortress masonry with subtle horizontal block courses
                    col = c0 if border else (c2 if dy < ph // 2 else c1)
                    if dy == ph // 2 and 1 <= dx <= pw - 2:
                        col = c0
                    if (dx == 1 or dy == 1) and not border:
                        col = c2
                elif style == "moss_stone":
                    col = c0 if bot_edge else c1
                    if dy <= max(1, ph // 3):
                        col = c3 if (dx + seed) % 3 != 0 else acc
                    elif dy == ph // 3 + 1 and (dx + seed) % 2 == 0:
                        col = c3
                elif style == "root_wood":
                    # Vertical bark/root ridges
                    col = c0 if (dx % 3 == 0) else (c2 if (dx % 3 == 1) else c1)
                    if dy == 0 or dy == ph - 1:
                        col = c0
                elif style == "mineral_crystal":
                    col = c2 if border else acc
                    if dx <= pw // 2 and dy <= ph // 2 and not border:
                        col = hi
                elif style == "mineral_core":
                    if border:
                        col = c0
                    elif dx == 1 or dy == 1 or dx == pw - 2 or dy == ph - 2:
                        col = c1
                    elif dx == 2 or dy == 2 or dx == pw - 3 or dy == ph - 3:
                        col = acc
                    else:
                        col = hi
                elif style == "face_mask":
                    # Crisp dark sculpted mask with recessed glowing horizontal eye slit!
                    col = c0 if border else c1
                    if top_edge:
                        col = c2
                    ey = max(2, ph // 2)
                    if dy == ey and 1 <= dx <= pw - 2:
                        # Two distinct glowing eye segments separated by nose bridge
                        mid = pw // 2
                        if pw >= 6:
                            if dx in (mid - 2, mid - 1, mid, mid + 1) and dx != mid:
                                col = hi if dx in (mid - 1, mid + 1) else acc
                            elif dx == mid:
                                col = c0
                            else:
                                col = c0
                        else:
                            col = hi
                    elif dy == ey - 1 and 1 <= dx <= pw - 2:
                        col = c0  # recessed overhanging brow shadow!
                elif style == "face_visor":
                    # Deep-sea / knight narrow horizontal glowing visor slit
                    col = c0 if border else c1
                    if top_edge:
                        col = c2
                    ey = max(2, ph // 2)
                    if dy == ey and 1 <= dx <= pw - 2:
                        col = hi if (pw // 3 <= dx <= (2 * pw) // 3) else acc
                    elif dy in (ey - 1, ey + 1) and 1 <= dx <= pw - 2:
                        col = c0

                self.px[u + dx, v + dy] = col
        return (u, v, u + pw, v + ph)


# ---------------------------------------------------------------------------
# Blockbench + MC 26.3 Unified Model Builder
# ---------------------------------------------------------------------------

@dataclass
class CubeSpec:
    name: str
    group: str
    frm: tuple[float, float, float]
    to: tuple[float, float, float]
    style: str
    front_style: str | None = None
    rot: tuple[float, float, float] = (0.0, 0.0, 0.0)
    origin: tuple[float, float, float] | None = None
    ramp_key: str = "main"
    uv_all: tuple[int, int, int, int] = (0, 0, 4, 4)
    uv_front: tuple[int, int, int, int] | None = None
    uid: str = field(default_factory=lambda: str(uuid.uuid4()))


class SpiritModelBuilder:
    """Constructs one redesigned Spirit/Guardian in Blockbench world coords (X centered 0, Y>=0 ground, Z front=-Z)."""

    def __init__(
        self,
        model_id: str,
        display_name: str,
        category: str,  # ancient_spirits | trial_guardians
        target_height_blocks: float,
        ramps: dict[str, list[tuple[int, int, int, int]]],
        accent: tuple[int, int, int, int],
        highlight: tuple[int, int, int, int],
        palette_swatches: list[tuple[str, str]],
        floating: bool = False,
    ) -> None:
        self.model_id = model_id
        self.display_name = display_name
        self.category = category
        self.target_height_blocks = target_height_blocks
        self.ramps = ramps
        self.accent = accent
        self.highlight = highlight
        self.palette_swatches = palette_swatches
        self.floating = floating
        self.cubes: list[CubeSpec] = []
        self.pivots: dict[str, tuple[float, float, float]] = {
            "root": (0.0, 0.0, 0.0),
            "body": (0.0, 14.0, 0.0),
            "head": (0.0, 26.0, 0.0),
            "left_arm": (-9.0, 24.0, 0.0),
            "right_arm": (9.0, 24.0, 0.0),
            "left_leg": (-3.5, 11.0, 0.0),
            "right_leg": (3.5, 11.0, 0.0),
            "ornaments": (0.0, 18.0, 0.0),
        }
        self.atlas = PixelAtlas(ATLAS_SZ)

    def set_pivot(self, group: str, xyz: tuple[float, float, float]) -> None:
        self.pivots[group] = xyz

    def box(
        self,
        name: str,
        group: str,
        center_or_from: tuple[float, float, float],
        size_whd: tuple[float, float, float],
        style: str = "basalt",
        *,
        front_style: str | None = None,
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        origin: tuple[float, float, float] | None = None,
        ramp_key: str = "main",
        centered_xz: bool = True,
    ) -> None:
        """Add a cuboid. If centered_xz=True, center_or_from is (cx, y_bottom, cz)."""
        w, h, d = size_whd
        if centered_xz:
            cx, yb, cz = center_or_from
            frm = (cx - w * 0.5, yb, cz - d * 0.5)
            to = (cx + w * 0.5, yb + h, cz + d * 0.5)
        else:
            x0, y0, z0 = center_or_from
            frm = (x0, y0, z0)
            to = (x0 + w, y0 + h, z0 + d)
        # Snap rotation to single-axis MC 26.3 legal angles {-45, -22.5, 0, 22.5, 45}
        allowed = (-45.0, -22.5, 0.0, 22.5, 45.0)
        rx, ry, rz = rot
        # Keep only dominant single axis so Java item JSON matches Blockbench 1:1
        mags = [abs(rx), abs(ry), abs(rz)]
        dom = mags.index(max(mags))
        srot = [0.0, 0.0, 0.0]
        if mags[dom] > 1e-3:
            val = rot[dom]
            srot[dom] = min(allowed, key=lambda a: abs(a - val))
        orig = origin if origin is not None else ((frm[0] + to[0]) * 0.5, (frm[1] + to[1]) * 0.5, (frm[2] + to[2]) * 0.5)
        self.cubes.append(CubeSpec(name, group, frm, to, style, front_style, tuple(srot), orig, ramp_key))

    def paint_all(self) -> None:
        for idx, c in enumerate(self.cubes):
            w = c.to[0] - c.frm[0]
            h = c.to[1] - c.frm[1]
            d = c.to[2] - c.frm[2]
            ramp = self.ramps.get(c.ramp_key, self.ramps["main"])
            c.uv_all = self.atlas.paint_patch(max(w, d), h, ramp, style=c.style, accent=self.accent, highlight=self.highlight, seed=idx)
            if c.front_style:
                c.uv_front = self.atlas.paint_patch(w, h, ramp, style=c.front_style, accent=self.accent, highlight=self.highlight, seed=idx + 17)

    def build_animations(self) -> list[dict[str, Any]]:
        """Generate Spec §10.4 animation clips (idle, walk/float, talk/alert, summon/attack, hurt, defeat/reward)."""
        def kf(t: float, x: float, y: float, z: float, ch: str = "rotation") -> dict[str, Any]:
            return {
                "channel": ch,
                "data_points": [{"x": str(round(x, 2)), "y": str(round(y, 2)), "z": str(round(z, 2))}],
                "uuid": str(uuid.uuid4()),
                "time": t,
                "color": -1,
                "interpolation": "catmullrom",
            }

        def anim(name: str, length: float, loop: str, animators: dict[str, list[dict[str, Any]]]) -> dict[str, Any]:
            out_anim = {}
            for gname, kfs in animators.items():
                out_anim[gname] = {"name": gname, "type": "bone", "keyframes": kfs}
            return {
                "uuid": str(uuid.uuid4()),
                "name": name,
                "loop": loop,
                "override": False,
                "length": length,
                "snapping": 24,
                "animators": out_anim,
            }

        hover_y = 2.0 if self.floating else 0.7
        clips = [
            anim("idle", 2.0, "loop", {
                "body": [kf(0.0, 0, 0, 0, "position"), kf(1.0, 0, hover_y, 0, "position"), kf(2.0, 0, 0, 0, "position")],
                "head": [kf(0.0, 0, 0, 0), kf(1.0, -4, 3, 0), kf(2.0, 0, 0, 0)],
                "ornaments": [kf(0.0, 0, 0, 0), kf(1.0, 0, 180, 0), kf(2.0, 0, 360, 0)],
            }),
            anim("float" if self.floating else "walk", 1.2, "loop", {
                "body": [kf(0.0, 4, 0, 0), kf(0.6, 8, 0, 0), kf(1.2, 4, 0, 0)],
                "left_arm": [kf(0.0, -14, 0, 0), kf(0.6, 14, 0, 0), kf(1.2, -14, 0, 0)],
                "right_arm": [kf(0.0, 14, 0, 0), kf(0.6, -14, 0, 0), kf(1.2, 14, 0, 0)],
                "left_leg": [kf(0.0, 16, 0, 0), kf(0.6, -16, 0, 0), kf(1.2, 16, 0, 0)],
                "right_leg": [kf(0.0, -16, 0, 0), kf(0.6, 16, 0, 0), kf(1.2, -16, 0, 0)],
            }),
            anim("talk" if self.category == "ancient_spirits" else "alert", 1.5, "once", {
                "head": [kf(0.0, 0, 0, 0), kf(0.5, -8, -10, 4), kf(1.0, -4, 8, -4), kf(1.5, 0, 0, 0)],
                "left_arm": [kf(0.0, 0, 0, 0), kf(0.7, -18, 0, -12), kf(1.5, 0, 0, 0)],
                "right_arm": [kf(0.0, 0, 0, 0), kf(0.7, -18, 0, 12), kf(1.5, 0, 0, 0)],
            }),
            anim("summon" if self.category == "ancient_spirits" else "attack", 1.2, "once", {
                "body": [kf(0.0, 0, 0, 0), kf(0.45, -14, 0, 0), kf(0.65, 22, 0, 0), kf(1.2, 0, 0, 0)],
                "left_arm": [kf(0.0, 0, 0, 0), kf(0.45, -65, 0, -25), kf(0.65, 42, 0, 8), kf(1.2, 0, 0, 0)],
                "right_arm": [kf(0.0, 0, 0, 0), kf(0.45, -65, 0, 25), kf(0.65, 42, 0, -8), kf(1.2, 0, 0, 0)],
                "ornaments": [kf(0.0, 0, 0, 0), kf(0.65, 0, 180, 0), kf(1.2, 0, 360, 0)],
            }),
            anim("hurt", 0.5, "once", {
                "body": [kf(0.0, 0, 0, 0), kf(0.15, -16, 0, 6), kf(0.5, 0, 0, 0)],
                "head": [kf(0.0, 0, 0, 0), kf(0.15, -20, 10, 0), kf(0.5, 0, 0, 0)],
            }),
            anim("reward" if self.category == "ancient_spirits" else "defeat", 1.8, "hold", {
                "body": [kf(0.0, 0, 0, 0), kf(1.0, 14 if self.category == "ancient_spirits" else 72, 0, 0), kf(1.8, 0 if self.category == "ancient_spirits" else 84, 0, 0)],
                "left_arm": [kf(0.0, 0, 0, 0), kf(1.0, -35, 0, -35), kf(1.8, 0, 0, 0)],
                "right_arm": [kf(0.0, 0, 0, 0), kf(1.0, -35, 0, 35), kf(1.8, 0, 0, 0)],
            }),
        ]
        return clips

    def export_bbmodel(self, out_path: Path) -> None:
        buf = io.BytesIO()
        self.atlas.img.save(buf, format="PNG")
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")
        tex_uid = str(uuid.uuid4())

        elements = []
        by_group: dict[str, list[str]] = {}
        for c in self.cubes:
            by_group.setdefault(c.group, []).append(c.uid)
            u0, v0, u1, v1 = c.uv_all
            fu = c.uv_front or c.uv_all
            faces = {
                "north": {"uv": [fu[0], fu[1], fu[2], fu[3]], "texture": 0},
                "south": {"uv": [u0, v0, u1, v1], "texture": 0},
                "east":  {"uv": [u0, v0, u1, v1], "texture": 0},
                "west":  {"uv": [u0, v0, u1, v1], "texture": 0},
                "up":    {"uv": [u0, v0, u1, v1], "texture": 0},
                "down":  {"uv": [u0, v0, u1, v1], "texture": 0},
            }
            el: dict[str, Any] = {
                "name": c.name,
                "box_uv": False,
                "rescale": False,
                "locked": False,
                "from": [round(v, 3) for v in c.frm],
                "to": [round(v, 3) for v in c.to],
                "autouv": 0,
                "color": 0,
                "origin": [round(v, 3) for v in (c.origin or (0.0, 0.0, 0.0))],
                "faces": faces,
                "type": "cube",
                "uuid": c.uid,
            }
            if any(abs(r) > 1e-4 for r in c.rot):
                el["rotation"] = [round(r, 2) for r in c.rot]
            elements.append(el)

        # Spec §1.3 consistent group hierarchy
        child_groups = []
        for gname in ("body", "head", "left_arm", "right_arm", "left_leg", "right_leg", "ornaments"):
            kids = by_group.get(gname, [])
            if kids:
                child_groups.append({
                    "name": gname,
                    "origin": list(self.pivots.get(gname, (0.0, 0.0, 0.0))),
                    "color": 0,
                    "uuid": str(uuid.uuid4()),
                    "export": True,
                    "mirror_uv": False,
                    "isOpen": True,
                    "locked": False,
                    "visibility": True,
                    "autouv": 0,
                    "children": kids,
                })

        outliner = [{
            "name": "root",
            "origin": [0.0, 0.0, 0.0],
            "color": 0,
            "uuid": str(uuid.uuid4()),
            "export": True,
            "mirror_uv": False,
            "isOpen": True,
            "locked": False,
            "visibility": True,
            "autouv": 0,
            "children": child_groups,
        }]

        bb = {
            "meta": {"format_version": "4.10", "model_format": "free", "box_uv": False},
            "name": self.model_id,
            "model_identifier": f"{NS}:{self.model_id}",
            "visible_box": [2, 3, 0],
            "resolution": {"width": ATLAS_SZ, "height": ATLAS_SZ},
            "elements": elements,
            "outliner": outliner,
            "textures": [{
                "path": f"{self.model_id}.png",
                "name": f"{self.model_id}.png",
                "folder": "",
                "namespace": NS,
                "id": "0",
                "width": ATLAS_SZ,
                "height": ATLAS_SZ,
                "uv_width": ATLAS_SZ,
                "uv_height": ATLAS_SZ,
                "visible": True,
                "mode": "bitmap",
                "saved": True,
                "uuid": tex_uid,
                "source": f"data:image/png;base64,{b64}",
            }],
            "animations": self.build_animations(),
        }
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(bb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def export_mc26_item_model(self, model_path: Path, item_def_path: Path, tex_path: Path) -> None:
        """Export MC 26.3 Java item JSON strictly clamped inside [-16, 32] with UVs in [0, 16]."""
        tex_path.parent.mkdir(parents=True, exist_ok=True)
        self.atlas.img.save(tex_path)

        # Compute bounding box and normalize into Java item [-14, 30] centered on X=8, Z=8, Y_min=-12..30
        all_min = [min(c.frm[i] for c in self.cubes) for i in range(3)]
        all_max = [max(c.to[i] for c in self.cubes) for i in range(3)]
        span_x = max(all_max[0] - all_min[0], 1.0)
        span_y = max(all_max[1] - all_min[1], 1.0)
        span_z = max(all_max[2] - all_min[2], 1.0)
        max_span = max(span_x, span_y, span_z)

        # Fit comfortably inside 42 units ([-13, 29]) with exact aspect ratio preserved
        k = min(1.0, 42.0 / max_span)
        cx = (all_min[0] + all_max[0]) * 0.5
        cy_min = all_min[1]
        cz = (all_min[2] + all_max[2]) * 0.5
        y_base = -12.0 if (span_y * k) > 36.0 else -6.0

        def xform(pt: tuple[float, float, float]) -> list[float]:
            nx = 8.0 + (pt[0] - cx) * k
            ny = y_base + (pt[1] - cy_min) * k
            nz = 8.0 + (pt[2] - cz) * k
            return [round(max(-15.5, min(31.5, nx)), 3), round(max(-15.5, min(31.5, ny)), 3), round(max(-15.5, min(31.5, nz)), 3)]

        uv_scale = 16.0 / ATLAS_SZ
        elements = []
        for c in self.cubes:
            u0, v0, u1, v1 = [round(v * uv_scale, 4) for v in c.uv_all]
            fu = [round(v * uv_scale, 4) for v in (c.uv_front or c.uv_all)]
            el: dict[str, Any] = {
                "from": xform(c.frm),
                "to": xform(c.to),
                "faces": {
                    "north": {"uv": fu, "texture": "#0"},
                    "south": {"uv": [u0, v0, u1, v1], "texture": "#0"},
                    "east":  {"uv": [u0, v0, u1, v1], "texture": "#0"},
                    "west":  {"uv": [u0, v0, u1, v1], "texture": "#0"},
                    "up":    {"uv": [u0, v0, u1, v1], "texture": "#0"},
                    "down":  {"uv": [u0, v0, u1, v1], "texture": "#0"},
                },
            }
            rx, ry, rz = c.rot
            if abs(rx) > 1e-4 or abs(ry) > 1e-4 or abs(rz) > 1e-4:
                if abs(rx) >= abs(ry) and abs(rx) >= abs(rz):
                    axis, ang = "x", rx
                elif abs(ry) >= abs(rz):
                    axis, ang = "y", ry
                else:
                    axis, ang = "z", rz
                el["rotation"] = {
                    "angle": ang,
                    "axis": axis,
                    "origin": xform(c.origin or ((c.frm[0] + c.to[0]) * 0.5, (c.frm[1] + c.to[1]) * 0.5, (c.frm[2] + c.to[2]) * 0.5)),
                }
            elements.append(el)

        # Compute fixed display scale so world height matches Spec §1.2 target_height_blocks (item_display spawns at 1.65x/1.6x)
        # In Minecraft fixed item_display, 16 model units = 1.0 block before entity scale (~1.6x).
        # Target model height in blocks = (span_y * k) / 16.0 * fixed_scale * 1.62
        raw_blocks = (span_y * k) / 16.0
        fixed_s = round(max(0.55, min(1.45, self.target_height_blocks / (raw_blocks * 1.62))), 3)

        model_json = {
            "credit": "Trip Monogatari Spirit Realm V2 — Zero-Shader Voxel Redesign",
            "texture_size": [ATLAS_SZ, ATLAS_SZ],
            "textures": {
                "0": f"{NS}:entity/spirit/{self.model_id}",
                "particle": f"{NS}:entity/spirit/{self.model_id}",
            },
            "elements": elements,
            "display": {
                "fixed": {"rotation": [0, 180, 0], "translation": [0, 3.0, 0], "scale": [fixed_s, fixed_s, fixed_s]},
                "gui": {"rotation": [20, 145, 0], "translation": [0, -1.5, 0], "scale": [0.46, 0.46, 0.46]},
                "head": {"translation": [0, 8, 0], "scale": [1.0, 1.0, 1.0]},
            },
        }
        model_path.parent.mkdir(parents=True, exist_ok=True)
        model_path.write_text(json.dumps(model_json, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        item_def_path.parent.mkdir(parents=True, exist_ok=True)
        item_def_path.write_text(json.dumps({
            "model": {"type": "minecraft:model", "model": f"{NS}:spirit/{self.model_id}"}
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Fast Orthographic & 3/4 Z-Buffered Renderer for Turnaround & Scale Sheets
# ---------------------------------------------------------------------------

def _rot_pt(p: np.ndarray, origin: np.ndarray, rot: tuple[float, float, float]) -> np.ndarray:
    v = p - origin
    for axis, deg in zip(("x", "y", "z"), rot):
        if abs(deg) < 1e-5:
            continue
        a = math.radians(deg)
        ca, sa = math.cos(a), math.sin(a)
        if axis == "x":
            v = np.array([v[0], v[1] * ca - v[2] * sa, v[1] * sa + v[2] * ca])
        elif axis == "y":
            v = np.array([v[0] * ca + v[2] * sa, v[1], -v[0] * sa + v[2] * ca])
        else:
            v = np.array([v[0] * ca - v[1] * sa, v[0] * sa + v[1] * ca, v[2]])
    return v + origin


def render_builder(
    b: SpiritModelBuilder,
    width: int,
    height: int,
    yaw_deg: float,
    pitch_deg: float,
    *,
    fixed_scale: float | None = None,
    focus_y_range: tuple[float, float] | None = None,
) -> Image.Image:
    tex_arr = np.array(b.atlas.img.convert("RGBA"))
    tw, th = b.atlas.size, b.atlas.size
    face_shades = {"up": 1.0, "north": 0.96, "east": 0.80, "west": 0.85, "south": 0.74, "down": 0.62}

    quads = []
    for c in b.cubes:
        x0, y0, z0 = c.frm
        x1, y1, z1 = c.to
        orig = np.array(c.origin or ((x0 + x1) * 0.5, (y0 + y1) * 0.5, (z0 + z1) * 0.5), dtype=float)
        # Front of model faces -Z (north). Camera at yaw=0 looks at -Z front (so +Z goes away, wait: let's flip Z so north faces camera at yaw=0!)
        # Actually map model (x, y, z) -> render coords (x, y, -z) so north (-Z) becomes +Z towards camera!
        fverts = {
            "north": [(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)],
            "south": [(x1, y1, z1), (x0, y1, z1), (x0, y0, z1), (x1, y0, z1)],
            "west":  [(x0, y1, z1), (x0, y1, z0), (x0, y0, z0), (x0, y0, z1)],
            "east":  [(x1, y1, z0), (x1, y1, z1), (x1, y0, z1), (x1, y0, z0)],
            "up":    [(x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0)],
            "down":  [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],
        }
        for fname, verts in fverts.items():
            pts = np.array([_rot_pt(np.array(v, dtype=float), orig, c.rot) for v in verts])
            pts[:, 2] = -pts[:, 2]  # so north (-Z) faces +Z camera!
            uv = c.uv_front if (fname == "north" and c.uv_front) else c.uv_all
            quads.append((pts, (uv[0] / tw, uv[1] / th, uv[2] / tw, uv[3] / th), face_shades[fname]))

    yaw = math.radians(yaw_deg)
    pitch = math.radians(pitch_deg)
    cy, sy = math.cos(yaw), math.sin(yaw)
    cp, sp = math.cos(pitch), math.sin(pitch)
    R_y = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]], dtype=float)
    R_x = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]], dtype=float)
    R = R_x @ R_y

    all_pts = np.vstack([q[0] for q in quads])
    if focus_y_range is not None:
        ymin_f, ymax_f = focus_y_range
        center = np.array([0.0, (ymin_f + ymax_f) * 0.5, 0.0])
    else:
        center = np.array([0.0, (all_pts[:, 1].min() + all_pts[:, 1].max()) * 0.5, 0.0])

    proj = []
    min_x, max_x, min_y, max_y = 1e9, -1e9, 1e9, -1e9
    for pts, uv, shade in quads:
        tp = (pts - center) @ R.T
        min_x = min(min_x, float(tp[:, 0].min()))
        max_x = max(max_x, float(tp[:, 0].max()))
        min_y = min(min_y, float(tp[:, 1].min()))
        max_y = max(max_y, float(tp[:, 1].max()))
        proj.append((tp, uv, shade))

    if fixed_scale is not None:
        scale = fixed_scale
        cx = width * 0.5
        # Align Y=0 ground cleanly near bottom
        g_pt = (np.array([0.0, 0.0, 0.0]) - center) @ R.T
        cy_off = height * 0.88 + g_pt[1] * scale
    elif focus_y_range is not None:
        span_f = max(focus_y_range[1] - focus_y_range[0], 10.0)
        scale = (height * 0.84) / span_f
        cx = width * 0.5
        cy_off = height * 0.5
    else:
        scale = min((width * 0.84) / max(max_x - min_x, 1.0), (height * 0.84) / max(max_y - min_y, 1.0))
        cx = width * 0.5 - (min_x + max_x) * 0.5 * scale
        cy_off = height * 0.5 + (min_y + max_y) * 0.5 * scale

    color_buf = np.zeros((height, width, 4), dtype=np.uint8)
    z_buf = np.full((height, width), -1e9, dtype=np.float32)

    def rtri(p0, p1, p2, t0, t1, t2, shade: float) -> None:
        x_min = max(0, int(math.floor(min(p0[0], p1[0], p2[0]))))
        x_max = min(width - 1, int(math.ceil(max(p0[0], p1[0], p2[0]))))
        y_min = max(0, int(math.floor(min(p0[1], p1[1], p2[1]))))
        y_max = min(height - 1, int(math.ceil(max(p0[1], p1[1], p2[1]))))
        if x_min > x_max or y_min > y_max:
            return
        area = (p1[0] - p0[0]) * (p2[1] - p0[1]) - (p2[0] - p0[0]) * (p1[1] - p0[1])
        if abs(area) < 1e-4:
            return
        inv_a = 1.0 / area
        gx = np.arange(x_min, x_max + 1, dtype=np.float32) + 0.5
        gy = np.arange(y_min, y_max + 1, dtype=np.float32) + 0.5
        XX, YY = np.meshgrid(gx, gy)
        w0 = ((p1[0] - XX) * (p2[1] - YY) - (p2[0] - XX) * (p1[1] - YY)) * inv_a
        w1 = ((p2[0] - XX) * (p0[1] - YY) - (p0[0] - XX) * (p2[1] - YY)) * inv_a
        w2 = 1.0 - w0 - w1
        mask = (w0 >= -1e-4) & (w1 >= -1e-4) & (w2 >= -1e-4)
        if not np.any(mask):
            return
        zz = w0 * p0[2] + w1 * p1[2] + w2 * p2[2]
        zmask = mask & (zz > z_buf[y_min : y_max + 1, x_min : x_max + 1])
        if not np.any(zmask):
            return
        uu = w0[zmask] * t0[0] + w1[zmask] * t1[0] + w2[zmask] * t2[0]
        vv = w0[zmask] * t0[1] + w1[zmask] * t1[1] + w2[zmask] * t2[1]
        tx = np.clip((uu * tw).astype(np.int32), 0, tw - 1)
        ty = np.clip((vv * th).astype(np.int32), 0, th - 1)
        samp = tex_arr[ty, tx]
        aok = samp[:, 3] > 20
        if not np.any(aok):
            return
        yi, xi = np.where(zmask)
        yi = yi[aok] + y_min
        xi = xi[aok] + x_min
        z_buf[yi, xi] = zz[zmask][aok]
        color_buf[yi, xi, :3] = np.clip(samp[aok, :3].astype(np.float32) * shade, 0, 255).astype(np.uint8)
        color_buf[yi, xi, 3] = 255

    for tp, (u0, v0, u1, v1), shade in proj:
        sp = np.zeros((4, 3), dtype=np.float32)
        sp[:, 0] = tp[:, 0] * scale + cx
        sp[:, 1] = -tp[:, 1] * scale + cy_off
        sp[:, 2] = tp[:, 2]
        uvs = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
        rtri(sp[0], sp[1], sp[2], uvs[0], uvs[1], uvs[2], shade)
        rtri(sp[0], sp[2], sp[3], uvs[0], uvs[2], uvs[3], shade)

    return Image.fromarray(color_buf, "RGBA")


def save_turnaround_sheet(b: SpiritModelBuilder, out_path: Path) -> None:
    """Spec §10.2 Turnaround sheet: Front, Back, Left, Right, Front 3/4, Face/Core Close-Up."""
    W, H = 1440, 620
    sheet = Image.new("RGBA", (W, H), (16, 20, 30, 255))
    dr = ImageDraw.Draw(sheet)
    f_h1 = get_font(22, bold=True)
    f_sm = get_font(13, bold=True)
    f_xs = get_font(12)

    dr.text((22, 14), f"{b.display_name}  ({b.target_height_blocks} blocks • {len(b.cubes)} cubes • 128x128 Zero-Shader)", fill=b.highlight, font=f_h1)
    # Palette swatches top-right
    sx = W - 22 - len(b.palette_swatches) * 74
    for i, (lname, hcol) in enumerate(b.palette_swatches):
        x = sx + i * 74
        dr.rounded_rectangle([x, 12, x + 66, 34], radius=5, fill=hex_rgba(hcol), outline=(220, 226, 240, 255), width=1)
        dr.text((x + 4, 38), hcol, fill=(185, 196, 214, 255), font=f_xs)

    views = [
        ("1. Front (0°)", 0.0, 4.0, None),
        ("2. Back (180°)", 180.0, 4.0, None),
        ("3. Left (90°)", 90.0, 4.0, None),
        ("4. Right (-90°)", -90.0, 4.0, None),
        ("5. Front 3/4", -32.0, 14.0, None),
        ("6. Face & Core", -18.0, 6.0, (b.pivots["body"][1] + 2.0, b.pivots["head"][1] + 10.0)),
    ]
    cw, ch, gap = 224, 520, 12
    for i, (label, yaw, pitch, fy) in enumerate(views):
        x0 = 18 + i * (cw + gap)
        y0 = 70
        dr.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=12, fill=(22, 27, 40, 255), outline=(62, 74, 98, 255), width=1)
        ren = render_builder(b, cw - 12, ch - 46, yaw, pitch, focus_y_range=fy)
        sheet.alpha_composite(ren, (x0 + 6, y0 + 6))
        dr.text((x0 + 12, y0 + ch - 30), label, fill=(215, 226, 242, 255), font=f_sm)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.convert("RGB").save(out_path)


# ===========================================================================
# PART I — FOUR ANCIENT SPIRIT KEEPERS (Spec Sections 2, 3, 4, 5)
# ===========================================================================

def build_cinderheart() -> SpiritModelBuilder:
    """Spec §2: Volcanic monarch, 2.4b, 3-pronged flame crown, broad asymmetrical pauldrons, recessed furnace core, split rock-robe."""
    pal = [
        ("Obsidian", "#211D27"), ("Basalt", "#3B2930"), ("Heated", "#71362D"),
        ("Ember", "#E66A24"), ("Gold", "#FFC34D"), ("Core", "#FFF0A0"),
    ]
    b = SpiritModelBuilder(
        "cinderheart", "Cinderheart — Ancient Spirit of Fire", "ancient_spirits", 2.4,
        ramps={"main": [hex_rgba("#211D27"), hex_rgba("#3B2930"), hex_rgba("#71362D"), hex_rgba("#FFC34D")]},
        accent=hex_rgba("#E66A24"), highlight=hex_rgba("#FFF0A0"), palette_swatches=pal, floating=False,
    )
    b.set_pivot("body", (0, 13, 0))
    b.set_pivot("head", (0, 27, 0))
    b.set_pivot("left_arm", (-9.5, 25, 0))
    b.set_pivot("right_arm", (9.5, 25, 0))

    # Lower body: split volcanic rock-robe plates (6 cubes, NOT a single trouser cube!)
    b.box("leg_core_l", "left_leg", (-3.0, 0, 0.2), (4.2, 12.5, 4.6), "basalt")
    b.box("leg_core_r", "right_leg", (3.0, 0, 0.2), (4.2, 12.5, 4.6), "basalt")
    b.box("robe_front_l", "left_leg", (-3.8, 2.2, -2.5), (3.8, 11.5, 1.4), "basalt_crack", rot=(0, 0, 0))
    b.box("robe_front_r", "right_leg", (3.8, 2.2, -2.5), (3.8, 11.5, 1.4), "basalt")
    b.box("robe_side_l", "left_leg", (-5.6, 3.0, 0.4), (1.6, 10.5, 4.8), "basalt", rot=(0, 0, -22.5), origin=(-5.2, 12.5, 0.4))
    b.box("robe_side_r", "right_leg", (5.6, 3.0, 0.4), (1.6, 10.5, 4.8), "basalt", rot=(0, 0, 22.5), origin=(5.2, 12.5, 0.4))
    b.box("pelvis_belt", "body", (0, 12.0, 0), (9.4, 3.4, 5.8), "basalt_crack")

    # Torso: tapered volcanic monarch chest (wider at shoulders, narrower waist) + recessed furnace core!
    b.box("waist_taper", "body", (0, 14.5, 0.2), (8.6, 4.5, 5.2), "basalt")
    b.box("chest_upper", "body", (0, 18.5, 0), (12.4, 7.6, 6.8), "basalt")
    b.box("chest_collar", "body", (0, 25.5, 0.3), (10.0, 2.0, 5.8), "basalt_crack")
    # Recessed square chest furnace with layered frame
    b.box("furnace_frame_top", "body", (0, 23.8, -3.6), (6.4, 1.4, 1.6), "basalt")
    b.box("furnace_frame_bot", "body", (0, 18.0, -3.6), (6.4, 1.4, 1.6), "basalt")
    b.box("furnace_frame_l", "body", (-2.6, 19.2, -3.6), (1.4, 4.8, 1.6), "basalt")
    b.box("furnace_frame_r", "body", (2.6, 19.2, -3.6), (1.4, 4.8, 1.6), "basalt")
    b.box("chest_furnace_core", "body", (0, 19.4, -3.3), (4.2, 4.4, 1.2), "furnace_core", front_style="furnace_core")

    # Back: 2 swept basalt volcanic fins with glowing cracks
    b.box("back_fin_l", "body", (-3.8, 18.5, 4.4), (2.2, 10.5, 3.4), "basalt_crack", rot=(22.5, 0, 0), origin=(-3.8, 19.5, 3.4))
    b.box("back_fin_r", "body", (3.8, 18.5, 4.4), (2.2, 10.5, 3.4), "basalt_crack", rot=(22.5, 0, 0), origin=(3.8, 19.5, 3.4))

    # Asymmetrical Volcanic Pauldrons (left jagged elevated monarch ridge; right broken volcanic plate!)
    b.box("pauldron_l_base", "left_arm", (-9.0, 22.8, 0), (6.4, 5.2, 7.4), "basalt")
    b.box("pauldron_l_ridge", "left_arm", (-10.6, 26.8, -0.4), (3.8, 4.2, 5.8), "basalt_crack", rot=(0, 0, -22.5), origin=(-9.2, 26.8, -0.4))
    b.box("pauldron_l_ember", "left_arm", (-11.6, 29.8, 0), (2.0, 3.0, 2.4), "flame")
    b.box("pauldron_r_base", "right_arm", (8.8, 22.6, 0), (5.8, 4.6, 6.8), "basalt")
    b.box("pauldron_r_broken", "right_arm", (10.2, 26.2, 0.8), (3.2, 2.6, 4.0), "basalt_crack", rot=(0, 0, 22.5), origin=(9.2, 26.2, 0.8))

    # Arms: segmented basalt forearms with ember seams + heavy angular stone gauntlets
    b.box("arm_l_upper", "left_arm", (-9.0, 17.5, 0), (3.8, 5.8, 4.0), "basalt")
    b.box("arm_l_fore", "left_arm", (-9.4, 12.2, -0.6), (4.6, 5.8, 4.8), "basalt_crack")
    b.box("gauntlet_l", "left_arm", (-9.5, 9.2, -1.0), (5.0, 3.4, 5.2), "basalt")
    b.box("arm_r_upper", "right_arm", (9.0, 17.5, 0), (3.8, 5.8, 4.0), "basalt")
    b.box("arm_r_fore", "right_arm", (9.4, 12.2, -0.6), (4.6, 5.8, 4.8), "basalt_crack")
    b.box("gauntlet_r", "right_arm", (9.5, 9.2, -1.0), (5.0, 3.4, 5.2), "basalt")

    # Head: angular basalt mask with recessed glowing golden eye slit + brow + jaw
    b.box("head_skull", "head", (0, 27.2, 0), (7.2, 7.2, 7.2), "basalt", front_style="face_mask")
    b.box("head_brow", "head", (0, 32.4, -3.5), (7.8, 2.0, 1.8), "basalt")
    b.box("head_cheek_l", "head", (-3.6, 27.4, -2.6), (1.4, 4.4, 2.8), "basalt")
    b.box("head_cheek_r", "head", (3.6, 27.4, -2.6), (1.4, 4.4, 2.8), "basalt")
    b.box("head_chin", "head", (0, 26.6, -3.2), (4.8, 1.6, 1.6), "basalt_crack")

    # 3-Pronged Stepped Flame Crown rising from skull (6 cubes!)
    b.box("crown_center_base", "head", (0, 34.2, -0.6), (2.8, 4.2, 2.6), "flame")
    b.box("crown_center_tip", "head", (0, 38.0, -0.6), (1.6, 3.2, 1.6), "flame")
    b.box("crown_left_base", "head", (-3.2, 34.0, -0.2), (2.2, 3.6, 2.2), "flame", rot=(0, 0, -22.5), origin=(-2.6, 34.2, -0.2))
    b.box("crown_left_tip", "head", (-4.2, 37.2, -0.2), (1.4, 2.6, 1.4), "flame", rot=(0, 0, -22.5), origin=(-3.8, 37.2, -0.2))
    b.box("crown_right_base", "head", (3.2, 34.0, -0.2), (2.2, 3.6, 2.2), "flame", rot=(0, 0, 22.5), origin=(2.6, 34.2, -0.2))
    b.box("crown_right_tip", "head", (4.2, 37.2, -0.2), (1.4, 2.6, 1.4), "flame", rot=(0, 0, 22.5), origin=(3.8, 37.2, -0.2))

    # Floating ember sparks
    b.box("ember_orb_l", "ornaments", (-13.5, 20.5, -2.5), (1.8, 1.8, 1.8), "flame")
    b.box("ember_orb_r", "ornaments", (13.2, 24.5, 2.2), (1.6, 1.6, 1.6), "flame")

    b.paint_all()
    return b


def build_nymara() -> SpiritModelBuilder:
    """Spec §3: Graceful water oracle, 2.3b, wide stepped crescent crest, slim layered robe, pearl core, waist water ring with front gap, 4 orbiting droplets."""
    pal = [
        ("Abyss", "#10334D"), ("Ocean", "#155A78"), ("Teal", "#167E91"),
        ("Cyan", "#51C9D8"), ("Ice", "#B9F4F2"), ("Pearl", "#E8FFFF"),
    ]
    b = SpiritModelBuilder(
        "nymara", "Nymara — Ancient Spirit of Water", "ancient_spirits", 2.3,
        ramps={"main": [hex_rgba("#10334D"), hex_rgba("#155A78"), hex_rgba("#167E91"), hex_rgba("#51C9D8")]},
        accent=hex_rgba("#B9F4F2"), highlight=hex_rgba("#E8FFFF"), palette_swatches=pal, floating=True,
    )
    b.set_pivot("body", (0, 14, 0))
    b.set_pivot("head", (0, 27, 0))
    b.set_pivot("left_arm", (-7.5, 24.5, 0))
    b.set_pivot("right_arm", (7.5, 24.5, 0))

    # Flowing split robe panels (hovers slightly above ground, graceful downward flow)
    b.box("robe_core", "body", (0, 3.0, 0.2), (6.6, 11.0, 4.4), "water_armor")
    b.box("robe_front_l", "left_leg", (-2.6, 1.8, -2.2), (3.0, 11.5, 1.2), "water_armor")
    b.box("robe_front_r", "right_leg", (2.6, 1.8, -2.2), (3.0, 11.5, 1.2), "water_armor")
    b.box("robe_back_tail", "body", (0, 1.2, 2.8), (6.2, 13.0, 1.4), "water_crystal", rot=(22.5, 0, 0), origin=(0, 13.5, 2.2))
    b.box("robe_side_l", "left_leg", (-4.4, 3.4, 0.4), (1.4, 10.5, 4.0), "water_crystal", rot=(0, 0, -22.5), origin=(-3.8, 13.0, 0.4))
    b.box("robe_side_r", "right_leg", (4.4, 3.4, 0.4), (1.4, 10.5, 4.0), "water_crystal", rot=(0, 0, 22.5), origin=(3.8, 13.0, 0.4))

    # Slim ceremonial aquatic torso + chest pearl in dark abyss frame
    b.box("waist_sash", "body", (0, 13.5, 0), (7.6, 3.0, 4.8), "water_crystal")
    b.box("torso_main", "body", (0, 16.2, 0), (9.0, 9.2, 5.2), "water_armor")
    b.box("chest_layer_top", "body", (0, 22.6, -0.4), (10.2, 3.0, 5.8), "water_armor")
    b.box("pearl_frame", "body", (0, 18.6, -2.65), (4.6, 4.6, 0.9), "water_armor")
    b.box("chest_pearl", "body", (0, 19.4, -3.25), (3.0, 3.0, 0.9), "pearl_core", front_style="pearl_core")
    b.box("back_mantle", "body", (0, 16.0, 3.1), (7.2, 9.0, 1.4), "water_armor")

    # Back-swept aquatic shoulder fins (4 cubes)
    b.box("shoulder_fin_l1", "left_arm", (-6.8, 22.8, 0.4), (4.2, 3.2, 4.8), "water_armor")
    b.box("shoulder_fin_l2", "left_arm", (-9.4, 24.4, 1.8), (4.2, 2.2, 3.0), "water_crystal", rot=(0, 0, -22.5), origin=(-7.6, 24.6, 1.8))
    b.box("shoulder_fin_r1", "right_arm", (6.8, 22.8, 0.4), (4.2, 3.2, 4.8), "water_armor")
    b.box("shoulder_fin_r2", "right_arm", (9.4, 24.4, 1.8), (4.2, 2.2, 3.0), "water_crystal", rot=(0, 0, 22.5), origin=(7.6, 24.6, 1.8))

    # Slim segmented arms with ornate water cuffs (6 cubes)
    b.box("arm_l_up", "left_arm", (-7.4, 18.0, 0), (2.8, 5.2, 3.0), "water_armor")
    b.box("arm_l_fore", "left_arm", (-8.0, 12.8, -0.8), (2.8, 5.4, 3.2), "water_armor")
    b.box("arm_l_cuff", "left_arm", (-8.2, 11.4, -1.0), (3.6, 2.0, 3.8), "water_crystal")
    b.box("arm_r_up", "right_arm", (7.4, 18.0, 0), (2.8, 5.2, 3.0), "water_armor")
    b.box("arm_r_fore", "right_arm", (8.0, 12.8, -0.8), (2.8, 5.4, 3.2), "water_armor")
    b.box("arm_r_cuff", "right_arm", (8.2, 11.4, -1.0), (3.6, 2.0, 3.8), "water_crystal")

    # Head: smooth stepped water-mask + wide stepped crescent crest (wider than head!)
    b.box("head_mask", "head", (0, 26.2, 0), (6.6, 6.8, 6.2), "water_armor", front_style="face_mask")
    b.box("head_diadem", "head", (0, 32.0, -1.2), (7.4, 1.8, 4.4), "water_crystal")
    b.box("crest_l1", "head", (-4.8, 32.4, -0.4), (3.2, 2.4, 2.2), "water_crystal", rot=(0, 0, -22.5), origin=(-3.4, 32.8, -0.4))
    b.box("crest_l2", "head", (-6.8, 34.4, -0.4), (2.2, 4.2, 1.8), "water_crystal", rot=(0, 0, -22.5), origin=(-6.2, 34.8, -0.4))
    b.box("crest_l3", "head", (-5.8, 38.0, -0.4), (1.8, 2.4, 1.4), "water_crystal", rot=(0, 0, 22.5), origin=(-6.2, 38.2, -0.4))
    b.box("crest_r1", "head", (4.8, 32.4, -0.4), (3.2, 2.4, 2.2), "water_crystal", rot=(0, 0, 22.5), origin=(3.4, 32.8, -0.4))
    b.box("crest_r2", "head", (6.8, 34.4, -0.4), (2.2, 4.2, 1.8), "water_crystal", rot=(0, 0, 22.5), origin=(6.2, 34.8, -0.4))
    b.box("crest_r3", "head", (5.8, 38.0, -0.4), (1.8, 2.4, 1.4), "water_crystal", rot=(0, 0, -22.5), origin=(6.2, 38.2, -0.4))

    # Waist segmented water ring with VISIBLE FRONT GAP (Spec §3.3!)
    b.box("wring_back", "ornaments", (0, 12.2, 8.6), (11.0, 1.6, 1.8), "water_crystal")
    b.box("wring_bl", "ornaments", (-7.8, 12.2, 5.8), (5.6, 1.6, 1.8), "water_crystal", rot=(0, 45.0, 0))
    b.box("wring_br", "ornaments", (7.8, 12.2, 5.8), (5.6, 1.6, 1.8), "water_crystal", rot=(0, -45.0, 0))
    b.box("wring_l", "ornaments", (-9.8, 12.2, -0.6), (1.8, 1.6, 8.2), "water_crystal")
    b.box("wring_r", "ornaments", (9.8, 12.2, -0.6), (1.8, 1.6, 8.2), "water_crystal")
    b.box("wring_fl", "ornaments", (-7.4, 12.2, -6.2), (4.6, 1.6, 1.6), "water_crystal", rot=(0, -45.0, 0))
    b.box("wring_fr", "ornaments", (7.4, 12.2, -6.2), (4.6, 1.6, 1.6), "water_crystal", rot=(0, 45.0, 0))

    # 4 Separate Floating Water Droplets at staggered heights
    b.box("drop_1", "ornaments", (-12.5, 21.0, -3.5), (1.8, 3.0, 1.8), "pearl_core")
    b.box("drop_2", "ornaments", (12.8, 18.5, -2.5), (1.8, 3.0, 1.8), "pearl_core")
    b.box("drop_3", "ornaments", (-11.2, 28.5, 3.5), (1.6, 2.6, 1.6), "water_crystal")
    b.box("drop_4", "ornaments", (11.0, 30.0, 2.8), (1.6, 2.6, 1.6), "water_crystal")

    b.paint_all()
    return b


def build_zephyra() -> SpiritModelBuilder:
    """Spec §4: Floating air monk, 2.2b, shallow-V shoulder mantle, sweeping cuboid wind sleeves (NOT angel wings), back halo behind upper body, floating tapered robe."""
    pal = [
        ("Shadow", "#829DA2"), ("Slate", "#A9C8C8"), ("Cloud", "#E6F4ED"),
        ("Wind", "#A8E9E2"), ("Gold", "#DCCF91"), ("High", "#F8FFFF"),
    ]
    b = SpiritModelBuilder(
        "zephyra", "Zephyra — Ancient Spirit of Air", "ancient_spirits", 2.2,
        ramps={"main": [hex_rgba("#829DA2"), hex_rgba("#A9C8C8"), hex_rgba("#E6F4ED"), hex_rgba("#A8E9E2")]},
        accent=hex_rgba("#DCCF91"), highlight=hex_rgba("#F8FFFF"), palette_swatches=pal, floating=True,
    )
    b.set_pivot("body", (0, 15, 0))
    b.set_pivot("head", (0, 26, 0))
    b.set_pivot("left_arm", (-6.5, 24, 0))
    b.set_pivot("right_arm", (6.5, 24, 0))

    # Tapered floating lower robe (hovering cleanly above Y=0 — NO heavy boots!)
    b.box("robe_mid", "body", (0, 11.0, 0), (5.8, 5.5, 4.0), "cloudstone")
    b.box("robe_flap_front", "body", (0, 4.2, -1.8), (3.8, 8.2, 1.0), "wind_ribbon", rot=(-22.5, 0, 0), origin=(0, 12.0, -1.8))
    b.box("robe_flap_back", "body", (0, 3.5, 2.0), (4.4, 9.2, 1.0), "cloudstone", rot=(22.5, 0, 0), origin=(0, 12.2, 2.0))
    b.box("robe_flap_l", "left_leg", (-3.2, 5.2, 0), (1.2, 7.6, 3.0), "wind_ribbon", rot=(0, 0, -22.5), origin=(-2.8, 12.2, 0))
    b.box("robe_flap_r", "right_leg", (3.2, 5.2, 0), (1.2, 7.6, 3.0), "wind_ribbon", rot=(0, 0, 22.5), origin=(2.8, 12.2, 0))

    # Narrow ceremonial robe torso + pale gold chest wind sigil
    b.box("torso_core", "body", (0, 16.0, 0), (7.4, 9.2, 4.6), "cloudstone")
    b.box("chest_sigil", "body", (0, 19.2, -2.5), (4.0, 4.0, 0.8), "wind_sigil", front_style="wind_sigil")
    b.box("sash_gold", "body", (0, 15.2, 0), (7.8, 1.6, 5.0), "wind_sigil")

    # Shallow-V stepped shoulder mantle angled outward (4 cubes)
    b.box("mantle_l1", "left_arm", (-6.2, 22.8, 0), (5.2, 2.4, 5.4), "cloudstone", rot=(0, 0, -22.5), origin=(-3.8, 24.2, 0))
    b.box("mantle_l2", "left_arm", (-10.2, 24.0, 0.4), (4.4, 1.8, 4.2), "wind_ribbon", rot=(0, 0, -22.5), origin=(-8.2, 24.4, 0.4))
    b.box("mantle_r1", "right_arm", (6.2, 22.8, 0), (5.2, 2.4, 5.4), "cloudstone", rot=(0, 0, 22.5), origin=(3.8, 24.2, 0))
    b.box("mantle_r2", "right_arm", (10.2, 24.0, 0.4), (4.4, 1.8, 4.2), "wind_ribbon", rot=(0, 0, 22.5), origin=(8.2, 24.4, 0.4))

    # Broad sweeping segmented cuboid wind sleeves (8 cubes — ceremonial air monk silhouette!)
    b.box("sleeve_l1", "left_arm", (-6.8, 18.2, -0.4), (2.8, 5.2, 3.0), "cloudstone")
    b.box("sleeve_l2", "left_arm", (-9.4, 15.0, -0.4), (4.6, 5.0, 2.2), "wind_ribbon", rot=(0, 0, -22.5), origin=(-7.6, 18.2, -0.4))
    b.box("sleeve_l3", "left_arm", (-13.0, 12.8, 0.2), (4.8, 3.8, 1.6), "wind_ribbon", rot=(0, 0, -22.5), origin=(-11.2, 15.0, 0.2))
    b.box("sleeve_l4", "left_arm", (-16.2, 11.4, 0.8), (3.8, 2.2, 1.2), "cloudstone")
    b.box("sleeve_r1", "right_arm", (6.8, 18.2, -0.4), (2.8, 5.2, 3.0), "cloudstone")
    b.box("sleeve_r2", "right_arm", (9.4, 15.0, -0.4), (4.6, 5.0, 2.2), "wind_ribbon", rot=(0, 0, 22.5), origin=(7.6, 18.2, -0.4))
    b.box("sleeve_r3", "right_arm", (13.0, 12.8, 0.2), (4.8, 3.8, 1.6), "wind_ribbon", rot=(0, 0, 22.5), origin=(11.2, 15.0, 0.2))
    b.box("sleeve_r4", "right_arm", (16.2, 11.4, 0.8), (3.8, 2.2, 1.2), "cloudstone")

    # Small calm mask head + 3 floating feather/crystal crown pieces
    b.box("head_mask", "head", (0, 25.8, 0), (5.8, 6.0, 5.6), "cloudstone", front_style="face_mask")
    b.box("head_collar", "head", (0, 25.0, 0.4), (6.8, 1.6, 6.0), "wind_sigil")
    b.box("crown_mid", "head", (0, 33.2, -0.4), (1.8, 4.4, 1.4), "wind_sigil")
    b.box("crown_l", "head", (-3.4, 32.4, 0), (1.6, 3.4, 1.2), "wind_ribbon", rot=(0, 0, -22.5))
    b.box("crown_r", "head", (3.4, 32.4, 0), (1.6, 3.4, 1.2), "wind_ribbon", rot=(0, 0, 22.5))

    # Circular segmented wind halo BEHIND upper body & head (8 cubes!)
    hy, hz, hr = 27.5, 4.8, 9.2
    for i in range(8):
        ang = i * (2 * math.pi / 8)
        hx = math.cos(ang) * hr
        dy = math.sin(ang) * hr
        zrot = (i % 4) * 45.0 if (i % 4) in (0, 1) else (-45.0 if (i % 4) == 3 else 0.0)
        sz = (4.2, 1.6, 1.4) if i in (2, 6) else ((1.6, 4.2, 1.4) if i in (0, 4) else (3.6, 1.6, 1.4))
        b.box(f"halo_{i}", "ornaments", (hx, hy + dy - sz[1] * 0.5, hz), sz, "wind_sigil" if i % 2 == 0 else "wind_ribbon", rot=(0, 0, zrot))

    # 3 Floating feather prisms
    b.box("feather_1", "ornaments", (-14.5, 24.5, -2.0), (1.4, 3.6, 1.2), "wind_sigil")
    b.box("feather_2", "ornaments", (14.5, 24.5, -2.0), (1.4, 3.6, 1.2), "wind_sigil")
    b.box("feather_3", "ornaments", (0, 38.8, 3.2), (1.6, 3.0, 1.2), "wind_ribbon")

    b.paint_all()
    return b


def build_terrava() -> SpiritModelBuilder:
    """Spec §5: Ancient root titan, 2.7b (largest!), oversized asymmetrical boulder shoulders (one moss-covered), mineral heart, root arms, broad flat feet, 4 back/waist roots."""
    pal = [
        ("Soil", "#3E352D"), ("Stone", "#665342"), ("Slate", "#77786E"),
        ("Moss", "#4E7042"), ("Crystal", "#8BAE54"), ("Gold", "#C5A45F"),
    ]
    b = SpiritModelBuilder(
        "terrava", "Terrava — Ancient Spirit of Earth", "ancient_spirits", 2.7,
        ramps={
            "main": [hex_rgba("#3E352D"), hex_rgba("#665342"), hex_rgba("#77786E"), hex_rgba("#4E7042")],
            "crystal": [hex_rgba("#3E352D"), hex_rgba("#4E7042"), hex_rgba("#8BAE54"), hex_rgba("#C5A45F")],
        },
        accent=hex_rgba("#8BAE54"), highlight=hex_rgba("#C5A45F"), palette_swatches=pal, floating=False,
    )
    b.set_pivot("body", (0, 14, 0))
    b.set_pivot("head", (0, 30, 0))
    b.set_pivot("left_arm", (-12, 27, 0))
    b.set_pivot("right_arm", (12, 27, 0))

    # Broad grounded legs & heavy flat feet (6 cubes)
    b.box("foot_l", "left_leg", (-5.0, 0, -0.6), (6.4, 3.2, 8.2), "stone_plate")
    b.box("leg_l", "left_leg", (-4.8, 3.0, 0), (5.6, 10.0, 6.2), "root_wood")
    b.box("knee_l", "left_leg", (-4.8, 7.6, -3.4), (4.6, 3.4, 1.8), "moss_stone")
    b.box("foot_r", "right_leg", (5.0, 0, -0.6), (6.4, 3.2, 8.2), "stone_plate")
    b.box("leg_r", "right_leg", (4.8, 3.0, 0), (5.6, 10.0, 6.2), "root_wood")
    b.box("knee_r", "right_leg", (4.8, 7.6, -3.4), (4.6, 3.4, 1.8), "stone_plate")

    # Heavy layered stone torso with root seams & green-gold mineral heart (8 cubes)
    b.box("pelvis", "body", (0, 12.2, 0), (13.6, 4.2, 8.2), "root_wood")
    b.box("torso_lower", "body", (0, 16.0, 0), (14.4, 6.2, 8.6), "stone_plate")
    b.box("torso_upper", "body", (0, 21.8, -0.2), (16.4, 8.2, 9.6), "moss_stone")
    b.box("chest_frame_top", "body", (0, 26.8, -5.2), (7.6, 1.8, 2.0), "stone_plate")
    b.box("chest_frame_bot", "body", (0, 20.6, -5.2), (7.6, 1.8, 2.0), "stone_plate")
    b.box("chest_mineral_heart", "body", (0, 22.0, -5.0), (5.2, 5.2, 1.6), "mineral_core", front_style="mineral_core", ramp_key="crystal")
    b.box("back_monolith", "body", (0, 18.0, 5.4), (12.0, 12.0, 3.2), "moss_stone")
    b.box("back_ridge", "body", (0, 29.0, 4.4), (9.0, 3.6, 4.2), "moss_stone")

    # Oversized asymmetrical boulder shoulder plates (visibly larger than head; left moss-covered!)
    b.box("sh_l_boulder", "left_arm", (-12.2, 24.0, 0), (8.6, 7.8, 9.8), "moss_stone")
    b.box("sh_l_cap", "left_arm", (-13.2, 31.2, 0.4), (6.6, 3.0, 7.2), "moss_stone", rot=(0, 0, -22.5), origin=(-11.5, 31.4, 0.4))
    b.box("sh_l_crystal", "left_arm", (-14.5, 33.4, -0.6), (2.2, 3.8, 2.2), "mineral_crystal", ramp_key="crystal", rot=(0, 0, -22.5))
    b.box("sh_r_boulder", "right_arm", (12.0, 23.6, 0), (8.0, 7.2, 9.2), "stone_plate")
    b.box("sh_r_slab", "right_arm", (13.4, 29.8, 0.2), (5.4, 2.4, 6.2), "stone_plate", rot=(0, 0, 22.5), origin=(11.5, 30.0, 0.2))

    # Thick segmented stone arms & blocky fists wrapped in roots (8 cubes)
    b.box("arm_l_up", "left_arm", (-12.2, 17.0, 0), (5.6, 7.4, 5.8), "root_wood")
    b.box("arm_l_fore", "left_arm", (-12.8, 9.6, -0.8), (6.4, 7.8, 6.6), "stone_plate")
    b.box("arm_l_root", "left_arm", (-13.0, 12.2, -1.2), (6.8, 2.2, 7.0), "root_wood")
    b.box("fist_l", "left_arm", (-12.8, 5.6, -1.2), (6.8, 4.4, 6.8), "moss_stone")
    b.box("arm_r_up", "right_arm", (12.2, 17.0, 0), (5.6, 7.4, 5.8), "root_wood")
    b.box("arm_r_fore", "right_arm", (12.8, 9.6, -0.8), (6.4, 7.8, 6.6), "stone_plate")
    b.box("arm_r_root", "right_arm", (13.0, 12.2, -1.2), (6.8, 2.2, 7.0), "root_wood")
    b.box("fist_r", "right_arm", (12.8, 5.6, -1.2), (6.8, 4.4, 6.8), "stone_plate")

    # Head: recessed stone mask under thick mineral brow + 3 uneven green mineral crystal shards
    b.box("head_mask", "head", (0, 29.6, -1.0), (7.6, 7.4, 7.4), "stone_plate", front_style="face_mask")
    b.box("head_brow", "head", (0, 35.2, -4.4), (8.6, 2.4, 2.4), "moss_stone")
    b.box("head_jaw", "head", (0, 28.6, -4.0), (6.0, 2.0, 2.0), "stone_plate")
    b.box("crown_shard_c", "head", (0.4, 37.0, -0.8), (2.6, 5.8, 2.4), "mineral_crystal", ramp_key="crystal")
    b.box("crown_shard_l", "head", (-2.8, 36.6, -0.4), (2.2, 4.4, 2.2), "mineral_crystal", ramp_key="crystal", rot=(0, 0, -22.5))
    b.box("crown_shard_r", "head", (3.2, 36.4, 0.2), (2.0, 3.8, 2.0), "mineral_crystal", ramp_key="crystal", rot=(0, 0, 22.5))

    # 4 Gnarled cuboid roots extending from back/waist down to ground
    b.box("root_tail_l1", "ornaments", (-6.2, 8.0, 6.2), (2.6, 10.5, 2.8), "root_wood", rot=(22.5, 0, 0), origin=(-6.2, 16.5, 5.0))
    b.box("root_tail_l2", "ornaments", (-7.6, 0.0, 8.6), (3.0, 8.5, 3.2), "root_wood", rot=(22.5, 0, 0), origin=(-7.6, 8.0, 7.8))
    b.box("root_tail_r1", "ornaments", (6.2, 8.0, 6.2), (2.6, 10.5, 2.8), "root_wood", rot=(22.5, 0, 0), origin=(6.2, 16.5, 5.0))
    b.box("root_tail_r2", "ornaments", (7.6, 0.0, 8.6), (3.0, 8.5, 3.2), "root_wood", rot=(22.5, 0, 0), origin=(7.6, 8.0, 7.8))

    b.paint_all()
    return b


# ===========================================================================
# PART II — FOUR ELEMENTAL TRIAL GUARDIANS (Spec Sections 6, 7, 8, 9)
# ===========================================================================

def build_flame_sentinel() -> SpiritModelBuilder:
    """Spec §6: Aggressive furnace knight, 2.1b, forward-leaning stance, 2 upright furnace horns, square orange furnace window, oversized smash gauntlets, back ember vents."""
    pal = [
        ("Obsidian", "#1C1620"), ("Crimson", "#4E1D24"), ("Basalt", "#7A2A24"),
        ("Ember", "#EB651E"), ("Molten", "#FFBE3D"), ("Hot", "#FFF2A8"),
    ]
    b = SpiritModelBuilder(
        "flame_sentinel", "Flame Sentinel — Trial Guardian of Fire", "trial_guardians", 2.1,
        ramps={"main": [hex_rgba("#1C1620"), hex_rgba("#4E1D24"), hex_rgba("#7A2A24"), hex_rgba("#FFBE3D")]},
        accent=hex_rgba("#EB651E"), highlight=hex_rgba("#FFF2A8"), palette_swatches=pal, floating=False,
    )
    b.set_pivot("body", (0, 12, 0))
    b.set_pivot("head", (0, 24, -1.5))
    b.set_pivot("left_arm", (-9.5, 22, -1.0))
    b.set_pivot("right_arm", (9.5, 22, -1.0))

    # Split armored combat legs
    b.box("boot_l", "left_leg", (-3.8, 0, 0.4), (4.4, 3.2, 5.8), "basalt")
    b.box("greave_l", "left_leg", (-3.8, 3.0, 0.6), (4.0, 8.8, 4.6), "basalt_crack")
    b.box("boot_r", "right_leg", (3.8, 0, 0.4), (4.4, 3.2, 5.8), "basalt")
    b.box("greave_r", "right_leg", (3.8, 3.0, 0.6), (4.0, 8.8, 4.6), "basalt_crack")
    b.box("hip_plate", "body", (0, 11.2, 0.2), (10.0, 3.2, 6.0), "basalt")

    # Forward-leaning furnace knight torso + blazing square furnace window
    b.box("torso_mid", "body", (0, 14.0, -0.4), (10.6, 5.4, 6.4), "basalt")
    b.box("torso_chest", "body", (0, 18.6, -1.2), (13.2, 6.6, 7.6), "basalt")
    b.box("furnace_window_frame", "body", (0, 18.4, -5.2), (6.4, 5.2, 1.4), "basalt")
    b.box("furnace_window_glow", "body", (0, 19.2, -5.4), (4.6, 3.6, 1.2), "furnace_core", front_style="furnace_core")

    # Twin back-mounted ember exhaust vents
    b.box("vent_l", "body", (-4.0, 19.6, 4.0), (3.0, 6.8, 3.2), "basalt_crack", rot=(22.5, 0, 0), origin=(-4.0, 21.0, 3.0))
    b.box("vent_l_glow", "body", (-4.0, 25.8, 5.4), (2.0, 2.2, 2.0), "flame")
    b.box("vent_r", "body", (4.0, 19.6, 4.0), (3.0, 6.8, 3.2), "basalt_crack", rot=(22.5, 0, 0), origin=(4.0, 21.0, 3.0))
    b.box("vent_r_glow", "body", (4.0, 25.8, 5.4), (2.0, 2.2, 2.0), "flame")

    # Heavy asymmetrical shoulder armor + oversized smash forearms/gauntlets
    b.box("sh_l_heavy", "left_arm", (-9.4, 21.2, -1.0), (6.4, 5.6, 7.4), "basalt")
    b.box("sh_l_spike", "left_arm", (-11.4, 26.2, -1.0), (3.0, 3.4, 3.6), "basalt_crack", rot=(0, 0, -22.5))
    b.box("arm_l_up", "left_arm", (-9.6, 15.8, -1.0), (4.0, 5.8, 4.2), "basalt")
    b.box("gauntlet_l_big", "left_arm", (-10.2, 8.0, -2.4), (6.2, 8.4, 6.6), "basalt_crack")
    b.box("knuckle_l_glow", "left_arm", (-10.2, 8.8, -5.8), (4.6, 3.0, 1.2), "flame")

    b.box("sh_r_plate", "right_arm", (9.2, 21.0, -1.0), (5.8, 5.0, 6.8), "basalt_crack")
    b.box("arm_r_up", "right_arm", (9.6, 15.8, -1.0), (4.0, 5.8, 4.2), "basalt")
    b.box("gauntlet_r_big", "right_arm", (10.2, 8.0, -2.4), (6.2, 8.4, 6.6), "basalt_crack")
    b.box("knuckle_r_glow", "right_arm", (10.2, 8.8, -5.8), (4.6, 3.0, 1.2), "flame")

    # Narrow angular knight mask + 2 separated upright furnace horns!
    b.box("helm_core", "head", (0, 24.4, -2.2), (6.2, 6.4, 6.8), "basalt", front_style="face_visor")
    b.box("helm_crest", "head", (0, 30.2, -2.0), (2.0, 2.2, 6.6), "basalt_crack")
    b.box("horn_l_low", "head", (-3.8, 29.0, -2.4), (2.0, 4.4, 2.2), "basalt_crack", rot=(0, 0, -22.5))
    b.box("horn_l_tip", "head", (-4.8, 33.0, -2.4), (1.6, 4.0, 1.8), "flame")
    b.box("horn_r_low", "head", (3.8, 29.0, -2.4), (2.0, 4.4, 2.2), "basalt_crack", rot=(0, 0, 22.5))
    b.box("horn_r_tip", "head", (4.8, 33.0, -2.4), (1.6, 4.0, 1.8), "flame")

    b.paint_all()
    return b


def build_water_warden() -> SpiritModelBuilder:
    """Spec §7: Deep-sea temple protector, 2.1b, stepped rounded diver helmet with cyan visor slit, broad layered armor, back-angled shoulder fins, grooved forearms, sturdy legs."""
    pal = [
        ("Navy", "#0D253D"), ("Deep", "#134766"), ("Teal", "#1A758A"),
        ("Cyan", "#4BC5D6"), ("Aqua", "#A5F0F5"), ("Visor", "#E5FFFF"),
    ]
    b = SpiritModelBuilder(
        "water_warden", "Water Warden — Trial Guardian of Water", "trial_guardians", 2.1,
        ramps={"main": [hex_rgba("#0D253D"), hex_rgba("#134766"), hex_rgba("#1A758A"), hex_rgba("#4BC5D6")]},
        accent=hex_rgba("#A5F0F5"), highlight=hex_rgba("#E5FFFF"), palette_swatches=pal, floating=False,
    )
    b.set_pivot("body", (0, 12, 0))
    b.set_pivot("head", (0, 24, 0))
    b.set_pivot("left_arm", (-10, 22, 0))
    b.set_pivot("right_arm", (10, 22, 0))

    # Short sturdy grounded combat legs
    b.box("boot_l", "left_leg", (-4.0, 0, -0.4), (5.2, 3.4, 6.8), "water_armor")
    b.box("leg_l", "left_leg", (-4.0, 3.2, 0), (4.8, 8.4, 5.4), "water_armor")
    b.box("boot_r", "right_leg", (4.0, 0, -0.4), (5.2, 3.4, 6.8), "water_armor")
    b.box("leg_r", "right_leg", (4.0, 3.2, 0), (4.8, 8.4, 5.4), "water_armor")

    # Waist + side aquatic fins
    b.box("waist", "body", (0, 11.2, 0), (11.2, 3.6, 6.6), "water_armor")
    b.box("waist_fin_l", "body", (-7.4, 11.4, 0.8), (3.8, 2.2, 4.4), "water_crystal", rot=(0, 0, -22.5))
    b.box("waist_fin_r", "body", (7.4, 11.4, 0.8), (3.8, 2.2, 4.4), "water_crystal", rot=(0, 0, 22.5))

    # Broad heavy layered temple armor torso + glowing cyan core
    b.box("chest_base", "body", (0, 14.4, 0), (13.4, 9.8, 7.8), "water_armor")
    b.box("chest_layer_front", "body", (0, 16.6, -4.0), (11.0, 6.8, 1.8), "water_armor")
    b.box("chest_core_ring", "body", (0, 17.8, -4.8), (4.6, 4.6, 1.2), "pearl_core", front_style="pearl_core")
    b.box("back_tank_l", "body", (-3.2, 16.0, 4.8), (3.8, 8.0, 3.0), "water_armor")
    b.box("back_tank_r", "body", (3.2, 16.0, 4.8), (3.8, 8.0, 3.0), "water_armor")
    b.box("back_fin_spine", "body", (0, 17.0, 6.2), (1.6, 8.5, 3.4), "water_crystal")

    # Back-angled fin shoulders + thick water-channel forearms
    b.box("sh_l_armor", "left_arm", (-9.4, 20.6, 0), (6.0, 5.0, 6.8), "water_armor")
    b.box("sh_l_fin1", "left_arm", (-11.6, 23.4, 2.4), (5.2, 2.6, 4.6), "water_crystal", rot=(0, -22.5, 0))
    b.box("arm_l_up", "left_arm", (-9.8, 15.2, 0), (4.2, 5.8, 4.4), "water_armor")
    b.box("arm_l_fore", "left_arm", (-10.2, 8.8, -1.0), (5.2, 6.8, 5.6), "water_armor")
    b.box("arm_l_groove", "left_arm", (-12.8, 10.2, -1.0), (1.0, 4.6, 2.8), "water_crystal")

    b.box("sh_r_armor", "right_arm", (9.4, 20.6, 0), (6.0, 5.0, 6.8), "water_armor")
    b.box("sh_r_fin1", "right_arm", (11.6, 23.4, 2.4), (5.2, 2.6, 4.6), "water_crystal", rot=(0, 22.5, 0))
    b.box("arm_r_up", "right_arm", (9.8, 15.2, 0), (4.2, 5.8, 4.4), "water_armor")
    b.box("arm_r_fore", "right_arm", (10.2, 8.8, -1.0), (5.2, 6.8, 5.6), "water_armor")
    b.box("arm_r_groove", "right_arm", (12.8, 10.2, -1.0), (1.0, 4.6, 2.8), "water_crystal")

    # Stepped rounded deep-sea diver helmet with narrow glowing cyan visor slit!
    b.box("helm_collar", "head", (0, 23.8, 0), (9.2, 2.2, 8.4), "water_armor")
    b.box("helm_mid", "head", (0, 25.6, -0.2), (8.2, 5.8, 7.8), "water_armor", front_style="face_visor")
    b.box("helm_dome", "head", (0, 31.2, -0.2), (6.4, 2.0, 6.2), "water_armor")
    b.box("helm_fin_top", "head", (0, 32.4, 1.2), (1.6, 3.6, 5.2), "water_crystal", rot=(22.5, 0, 0))
    b.box("helm_ear_l", "head", (-4.6, 27.0, 0.2), (1.4, 3.4, 3.4), "water_crystal")
    b.box("helm_ear_r", "head", (4.6, 27.0, 0.2), (1.4, 3.4, 3.4), "water_crystal")

    b.paint_all()
    return b


def build_gale_spirit() -> SpiritModelBuilder:
    """Spec §8: Fast floating duelist, 2.0b, sharp compact combat silhouette, 2 swept-back head fins, asymmetrical arm wind-blades, floating tapered waist, 3 back shards, diagonal halo."""
    pal = [
        ("Slate", "#6E8B94"), ("Mist", "#9EC4C8"), ("Cloud", "#E5F4EF"),
        ("Cyan", "#94EBE2"), ("Gold", "#DFD292"), ("Flash", "#F8FFFF"),
    ]
    b = SpiritModelBuilder(
        "gale_spirit", "Gale Spirit — Trial Guardian of Air", "trial_guardians", 2.0,
        ramps={"main": [hex_rgba("#6E8B94"), hex_rgba("#9EC4C8"), hex_rgba("#E5F4EF"), hex_rgba("#94EBE2")]},
        accent=hex_rgba("#DFD292"), highlight=hex_rgba("#F8FFFF"), palette_swatches=pal, floating=True,
    )
    b.set_pivot("body", (0, 14, 0))
    b.set_pivot("head", (0, 24, -1.0))
    b.set_pivot("left_arm", (-7.0, 22, -0.8))
    b.set_pivot("right_arm", (7.0, 22, -0.8))

    # Split floating tapered waist (hovering high — NO legs!)
    b.box("waist_tip", "body", (0, 6.0, 1.0), (2.8, 3.8, 2.8), "wind_ribbon")
    b.box("waist_mid", "body", (0, 10.6, 0.4), (5.0, 4.4, 3.8), "cloudstone")

    # Compact forward-leaning duelist torso + glowing wind core
    b.box("chest_core_body", "body", (0, 15.6, -0.6), (8.4, 7.6, 5.0), "cloudstone")
    b.box("chest_wind_core", "body", (0, 17.6, -3.2), (3.8, 3.8, 1.0), "wind_sigil", front_style="wind_sigil")
    b.box("sh_guard_l", "left_arm", (-6.2, 21.0, -0.6), (4.6, 2.8, 4.6), "cloudstone", rot=(0, 0, -22.5))
    b.box("sh_guard_r", "right_arm", (6.2, 21.0, -0.6), (4.6, 2.8, 4.6), "wind_sigil", rot=(0, 0, 22.5))

    # Asymmetrical cuboid arm wind-blades (left sweeping dual-edge blade, right compact thrust blade!)
    b.box("arm_l_up", "left_arm", (-7.4, 17.2, -0.8), (2.6, 4.4, 2.6), "cloudstone")
    b.box("blade_l_main", "left_arm", (-10.8, 14.0, -3.4), (2.2, 3.4, 10.6), "wind_ribbon", rot=(0, -22.5, 0))
    b.box("blade_l_tip", "left_arm", (-13.0, 14.4, -9.2), (1.4, 2.2, 5.2), "wind_sigil", rot=(0, -22.5, 0))
    b.box("blade_l_fin", "left_arm", (-10.2, 17.4, 1.2), (1.6, 2.6, 4.4), "wind_ribbon")

    b.box("arm_r_up", "right_arm", (7.4, 17.2, -0.8), (2.6, 4.4, 2.6), "cloudstone")
    b.box("blade_r_main", "right_arm", (10.0, 15.0, -2.6), (2.2, 3.0, 8.0), "wind_ribbon", rot=(0, 22.5, 0))
    b.box("blade_r_tip", "right_arm", (11.4, 15.4, -7.2), (1.4, 1.8, 4.2), "wind_sigil", rot=(0, 22.5, 0))

    # Small angular mask + 2 swept-back aerodynamic head fins!
    b.box("head_mask", "head", (0, 23.8, -1.6), (5.4, 5.4, 5.8), "cloudstone", front_style="face_visor")
    b.box("head_fin_l1", "head", (-3.6, 26.8, 1.4), (1.4, 2.6, 5.8), "wind_ribbon", rot=(22.5, 0, 0))
    b.box("head_fin_l2", "head", (-4.4, 28.6, 5.4), (1.2, 1.8, 3.8), "wind_sigil", rot=(22.5, 0, 0))
    b.box("head_fin_r1", "head", (3.6, 26.8, 1.4), (1.4, 2.6, 5.8), "wind_ribbon", rot=(22.5, 0, 0))
    b.box("head_fin_r2", "head", (4.4, 28.6, 5.4), (1.2, 1.8, 3.8), "wind_sigil", rot=(22.5, 0, 0))

    # 3 Separated sharp wind shards trailing behind back
    b.box("shard_top", "ornaments", (0, 23.0, 7.6), (1.8, 6.4, 2.0), "wind_sigil", rot=(45.0, 0, 0))
    b.box("shard_left", "ornaments", (-6.8, 17.4, 6.8), (1.8, 5.6, 2.0), "wind_ribbon", rot=(45.0, 0, 0))
    b.box("shard_right", "ornaments", (6.8, 17.4, 6.8), (1.8, 5.6, 2.0), "wind_ribbon", rot=(45.0, 0, 0))

    # Small diagonally-tilted segmented halo behind torso (6 cubes!)
    for i, (dx, dy, dz, sz, zr) in enumerate([
        (-7.2, 27.0, 4.2, (4.2, 1.4, 1.4), -22.5),
        (-2.2, 28.6, 4.4, (4.6, 1.4, 1.4), -22.5),
        (3.2, 27.6, 4.4, (4.4, 1.4, 1.4), -22.5),
        (7.4, 24.4, 4.2, (1.4, 4.2, 1.4), -22.5),
        (4.0, 19.6, 4.2, (4.4, 1.4, 1.4), -22.5),
        (-5.6, 22.0, 4.2, (1.4, 4.2, 1.4), -22.5),
    ]):
        b.box(f"dhalo_{i}", "ornaments", (dx, dy, dz), sz, "wind_sigil" if i % 2 == 0 else "wind_ribbon", rot=(0, 0, zr))

    b.paint_all()
    return b


def build_stone_guardian() -> SpiritModelBuilder:
    """Spec §9: Fortress golem, 2.5b, wide & low-slung walking citadel, small recessed head buried between enormous boulder shoulders, colossal fists, short thick pillar legs, fortress masonry back."""
    pal = [
        ("DarkGrey", "#333336"), ("Brown", "#5A4B3C"), ("Stone", "#74736A"),
        ("Moss", "#4B6E3F"), ("Mineral", "#87AE52"), ("CoreGold", "#CBB062"),
    ]
    b = SpiritModelBuilder(
        "stone_guardian", "Stone Guardian — Trial Guardian of Earth", "trial_guardians", 2.5,
        ramps={
            "main": [hex_rgba("#333336"), hex_rgba("#5A4B3C"), hex_rgba("#74736A"), hex_rgba("#4B6E3F")],
            "crystal": [hex_rgba("#333336"), hex_rgba("#4B6E3F"), hex_rgba("#87AE52"), hex_rgba("#CBB062")],
        },
        accent=hex_rgba("#87AE52"), highlight=hex_rgba("#CBB062"), palette_swatches=pal, floating=False,
    )
    b.set_pivot("body", (0, 11, 0))
    b.set_pivot("head", (0, 23, -3.5))
    b.set_pivot("left_arm", (-14, 23, 0))
    b.set_pivot("right_arm", (14, 23, 0))

    # Short thick pillar legs (wide stance!)
    b.box("pillar_foot_l", "left_leg", (-6.2, 0, -0.6), (7.4, 3.6, 9.0), "stone_plate")
    b.box("pillar_leg_l", "left_leg", (-6.2, 3.4, 0), (6.6, 7.6, 7.4), "moss_stone")
    b.box("pillar_foot_r", "right_leg", (6.2, 0, -0.6), (7.4, 3.6, 9.0), "stone_plate")
    b.box("pillar_leg_r", "right_leg", (6.2, 3.4, 0), (6.6, 7.6, 7.4), "stone_plate")

    # Massive wide fortress torso + recessed green mineral core
    b.box("pelvis_block", "body", (0, 10.4, 0), (16.4, 4.4, 9.8), "stone_plate")
    b.box("torso_fortress", "body", (0, 14.4, 0), (19.6, 12.6, 11.4), "stone_plate")
    b.box("torso_upper_wall", "body", (0, 25.0, 1.0), (18.4, 4.2, 9.2), "moss_stone")
    b.box("core_frame_l", "body", (-4.2, 16.4, -6.0), (2.2, 6.8, 2.2), "stone_plate")
    b.box("core_frame_r", "body", (4.2, 16.4, -6.0), (2.2, 6.8, 2.2), "stone_plate")
    b.box("core_frame_bot", "body", (0, 15.2, -6.0), (10.4, 2.0, 2.2), "moss_stone")
    b.box("fortress_core", "body", (0, 17.2, -6.1), (6.2, 5.4, 1.4), "mineral_core", front_style="mineral_core", ramp_key="crystal")

    # Small recessed head buried LOW beneath thick brow & enormous shoulders!
    b.box("head_recessed", "head", (0, 22.8, -4.6), (6.2, 5.6, 5.8), "stone_plate", front_style="face_visor")
    b.box("head_heavy_brow", "head", (0, 27.6, -5.6), (7.6, 2.4, 4.8), "moss_stone")
    b.box("head_moss_shard", "head", (-1.4, 29.8, -4.2), (2.0, 3.0, 2.0), "mineral_crystal", ramp_key="crystal")

    # Enormous overlapping boulder shoulders (towering above head!)
    b.box("sh_l_fort1", "left_arm", (-13.4, 21.0, 0), (9.8, 9.4, 11.8), "moss_stone")
    b.box("sh_l_fort2", "left_arm", (-14.2, 30.0, 0.6), (8.2, 3.6, 9.4), "moss_stone")
    b.box("sh_l_battlement", "left_arm", (-16.6, 33.0, -1.8), (3.4, 2.8, 3.6), "stone_plate")
    b.box("sh_r_fort1", "right_arm", (13.4, 21.0, 0), (9.8, 9.4, 11.8), "stone_plate")
    b.box("sh_r_fort2", "right_arm", (14.2, 29.8, 0.4), (7.8, 3.4, 8.8), "stone_plate")
    b.box("sh_r_crystal", "right_arm", (15.8, 32.8, 1.0), (2.6, 4.2, 2.6), "mineral_crystal", ramp_key="crystal", rot=(0, 0, 22.5))

    # Colossal crushing forearms & massive stone fists with root/moss joints
    b.box("joint_l", "left_arm", (-14.2, 15.2, -0.4), (6.6, 6.2, 6.8), "root_wood")
    b.box("forearm_l", "left_arm", (-15.0, 7.2, -1.6), (8.6, 8.8, 8.8), "stone_plate")
    b.box("fist_l_crush", "left_arm", (-15.0, 2.2, -2.0), (9.4, 5.4, 9.6), "moss_stone")
    b.box("joint_r", "right_arm", (14.2, 15.2, -0.4), (6.6, 6.2, 6.8), "root_wood")
    b.box("forearm_r", "right_arm", (15.0, 7.2, -1.6), (8.6, 8.8, 8.8), "stone_plate")
    b.box("fist_r_crush", "right_arm", (15.0, 2.2, -2.0), (9.4, 5.4, 9.6), "stone_plate")

    # Broken fortress masonry back plates
    b.box("back_wall_c", "body", (0, 16.0, 6.8), (11.0, 14.0, 3.6), "stone_plate")
    b.box("back_crenel_l", "body", (-5.4, 29.4, 6.6), (4.2, 4.2, 3.8), "moss_stone")
    b.box("back_crenel_r", "body", (5.4, 28.6, 6.6), (4.2, 3.4, 3.8), "stone_plate")

    b.paint_all()
    return b


# ---------------------------------------------------------------------------
# Production Sheets (Spec §11: palette_reference.png & scale_comparison.png)
# ---------------------------------------------------------------------------

def build_production_sheets(models: list[SpiritModelBuilder]) -> None:
    ps = DELIV / "production_sheets"
    ps.mkdir(parents=True, exist_ok=True)

    # 1. scale_comparison.png (All 8 models rendered at IDENTICAL scale with 1-block grid lines!)
    W, H = 2160, 680
    sc = Image.new("RGBA", (W, H), (14, 18, 28, 255))
    dr = ImageDraw.Draw(sc)
    f_h1 = get_font(26, bold=True)
    f_nm = get_font(15, bold=True)
    f_sm = get_font(12)

    dr.text((28, 16), "SPIRIT REALM V2 — SCALE & SILHOUETTE COMPARISON SHEET (1-BLOCK VOXEL GRID)", fill=(130, 232, 255, 255), font=f_h1)
    dr.text((28, 50), "Trai: 4 Ancient Spirit Keepers (Cinderheart 2.4b • Nymara 2.3b • Zephyra 2.2b • Terrava 2.7b)  |  Phai: 4 Trial Guardians (2.0b - 2.5b)", fill=(182, 196, 218, 255), font=f_sm)

    # Grid lines (scale = 7.8 px per model unit -> 16 units = 124.8 px = 1 block!)
    px_per_unit = 7.8
    ground_y = 550
    for b_idx in range(0, 4):
        gy = int(ground_y - b_idx * 16 * px_per_unit)
        col = (90, 108, 138, 255) if b_idx == 0 else (36, 44, 62, 255)
        dr.line([(20, gy), (W - 20, gy)], fill=col, width=2 if b_idx == 0 else 1)
        dr.text((24, gy - 16), f"{b_idx}.0b", fill=(120, 138, 168, 255), font=f_sm)

    col_w = (W - 100) // 8
    for i, m in enumerate(models):
        cx0 = 48 + i * col_w
        if i == 4:
            dr.line([(cx0 - 8, 86), (cx0 - 8, H - 20)], fill=(96, 114, 146, 255), width=2)
        if m.model_id == "cinderheart":
            import build_cinderheart_v4 as _c4
            cm = _c4.CinderheartV4()
            raw_h_units = max(c.to[1] for c in cm.cubes) - min(c.frm[1] for c in cm.cubes)
            desired_px_h = cm.target_height_blocks * 16.0 * px_per_unit
            eff_scale = desired_px_h / max(raw_h_units, 1.0)
            rw = col_w + 80
            ren = _c4.render_cinderheart(cm, rw, 500, yaw_deg=-26.0, pitch_deg=10.0, fixed_scale=eff_scale)
            sc.alpha_composite(ren, (cx0 - 40, ground_y - 440))
            dr.text((cx0 + 10, ground_y + 14), "Cinderheart V4", fill=(255, 248, 196, 255), font=f_nm)
            dr.text((cx0 + 10, ground_y + 36), f"{cm.target_height_blocks}b • {len(cm.cubes)} cubes", fill=(188, 200, 220, 255), font=f_sm)
            dr.text((cx0 + 10, ground_y + 54), "Ancient Spirit", fill=(138, 152, 178, 255), font=f_sm)
            continue
        if m.model_id == "zephyra":
            import build_zephyra_v3 as _z3
            zm = _z3.ZephyraV3()
            raw_h_units = max(c.to[1] for c in zm.cubes) - min(c.frm[1] for c in zm.cubes)
            desired_px_h = zm.target_height_blocks * 16.0 * px_per_unit
            eff_scale = desired_px_h / max(raw_h_units, 1.0)
            rw = col_w + 90
            ren = _z3.render_zephyra(zm, rw, 500, yaw_deg=-26.0, pitch_deg=10.0, fixed_scale=eff_scale)
            sc.alpha_composite(ren, (cx0 - 45, ground_y - 440))
            dr.text((cx0 + 10, ground_y + 14), "Zephyra V3", fill=(190, 248, 252, 255), font=f_nm)
            dr.text((cx0 + 10, ground_y + 36), f"{zm.target_height_blocks}b • {len(zm.cubes)} cubes", fill=(188, 200, 220, 255), font=f_sm)
            dr.text((cx0 + 10, ground_y + 54), "Ancient Spirit", fill=(138, 152, 178, 255), font=f_sm)
            continue
        if m.model_id == "terrava":
            import build_terrava_v3 as _t3
            tm = _t3.TerravaV3()
            raw_h_units = max(c.to[1] for c in tm.cubes) - min(c.frm[1] for c in tm.cubes)
            desired_px_h = tm.target_height_blocks * 16.0 * px_per_unit
            eff_scale = desired_px_h / max(raw_h_units, 1.0)
            rw = col_w + 90
            ren = _t3.render_terrava(tm, rw, 500, yaw_deg=-26.0, pitch_deg=10.0, fixed_scale=eff_scale)
            sc.alpha_composite(ren, (cx0 - 45, ground_y - 440))
            dr.text((cx0 + 10, ground_y + 14), "Terrava V3", fill=(198, 242, 106, 255), font=f_nm)
            dr.text((cx0 + 10, ground_y + 36), f"{tm.target_height_blocks}b • {len(tm.cubes)} cubes", fill=(188, 200, 220, 255), font=f_sm)
            dr.text((cx0 + 10, ground_y + 54), "Ancient Spirit", fill=(138, 152, 178, 255), font=f_sm)
            continue
        if m.model_id == "flame_sentinel":
            import build_flame_sentinel_v3 as _fs3
            fm = _fs3.FlameSentinelV3()
            raw_h_units = max(c.to[1] for c in fm.cubes) - min(c.frm[1] for c in fm.cubes)
            # Render at ~3.0b visual height on the 0..3.5b Spirit Realm lineup chart while noting 5.5b full spec scale
            desired_px_h = 3.05 * 16.0 * px_per_unit
            eff_scale = desired_px_h / max(raw_h_units, 1.0)
            rw = col_w + 110
            ren = _fs3.render_flame_sentinel(fm, rw, 500, yaw_deg=-26.0, pitch_deg=10.0, fixed_scale=eff_scale)
            sc.alpha_composite(ren, (cx0 - 55, ground_y - 440))
            dr.text((cx0 + 10, ground_y + 14), "Flame Sentinel V3", fill=(255, 230, 127, 255), font=f_nm)
            dr.text((cx0 + 10, ground_y + 36), f"{fm.target_height_blocks}b • {len(fm.cubes)} cubes", fill=(188, 200, 220, 255), font=f_sm)
            dr.text((cx0 + 10, ground_y + 54), "Trial Guardian", fill=(138, 152, 178, 255), font=f_sm)
            continue
        raw_h_units = max(c.to[1] for c in m.cubes) - min(c.frm[1] for c in m.cubes)
        desired_px_h = m.target_height_blocks * 16.0 * px_per_unit
        eff_scale = desired_px_h / max(raw_h_units, 1.0)
        rw = col_w + 80
        ren = render_builder(m, rw, 500, yaw_deg=-26.0, pitch_deg=10.0, fixed_scale=eff_scale)
        sc.alpha_composite(ren, (cx0 - 40, ground_y - 440))
        dr.text((cx0 + 10, ground_y + 14), m.model_id.replace("_", " ").title(), fill=m.highlight, font=f_nm)
        dr.text((cx0 + 10, ground_y + 36), f"{m.target_height_blocks}b • {len(m.cubes)} cubes", fill=(188, 200, 220, 255), font=f_sm)
        dr.text((cx0 + 10, ground_y + 54), "Ancient Spirit" if m.category == "ancient_spirits" else "Trial Guardian", fill=(138, 152, 178, 255), font=f_sm)

    sc.convert("RGB").save(ps / "scale_comparison.png")

    # 2. palette_reference.png
    PW, PH = 1280, 620
    pr = Image.new("RGBA", (PW, PH), (16, 20, 30, 255))
    pdr = ImageDraw.Draw(pr)
    pdr.text((24, 16), "SPIRIT REALM V2 — OFFICIAL MATERIAL PALETTE REFERENCE (ZERO-SHADER)", fill=(248, 214, 112, 255), font=f_h1)
    for i, m in enumerate(models):
        y = 66 + i * 66
        pdr.text((24, y + 12), f"{m.model_id.replace('_', ' ').title()}", fill=m.highlight, font=f_nm)
        for j, (lname, hcol) in enumerate(m.palette_swatches):
            x = 240 + j * 166
            pdr.rounded_rectangle([x, y, x + 154, y + 48], radius=8, fill=hex_rgba(hcol), outline=(200, 210, 228, 255), width=1)
            lum = sum(hex_rgba(hcol)[:3]) / 3.0
            tcol = (18, 20, 28, 255) if lum > 150 else (242, 246, 255, 255)
            pdr.text((x + 10, y + 8), lname, fill=tcol, font=f_sm)
            pdr.text((x + 10, y + 26), hcol, fill=tcol, font=f_sm)
    pr.convert("RGB").save(ps / "palette_reference.png")


def main() -> None:
    builders = [
        build_cinderheart(),
        build_nymara(),
        build_zephyra(),
        build_terrava(),
        build_flame_sentinel(),
        build_water_warden(),
        build_gale_spirit(),
        build_stone_guardian(),
    ]

    for b in builders:
        if b.model_id == "cinderheart":
            import build_cinderheart_v4 as _c4
            _c4.main()
            continue
        if b.model_id == "zephyra":
            import build_zephyra_v3 as _z3
            _z3.main()
            continue
        if b.model_id == "terrava":
            import build_terrava_v3 as _t3
            _t3.main()
            continue
        if b.model_id == "flame_sentinel":
            import build_flame_sentinel_v3 as _fs3
            _fs3.main()
            continue
        out_dir = DELIV / b.category / b.model_id
        out_dir.mkdir(parents=True, exist_ok=True)
        b.export_bbmodel(out_dir / f"{b.model_id}.bbmodel")
        b.atlas.img.save(out_dir / f"{b.model_id}.png")
        b.atlas.uv_img.save(out_dir / f"{b.model_id}_uv.png")
        save_turnaround_sheet(b, out_dir / f"{b.model_id}_turnaround.png")

        # Export directly into MC 26.3 Resource Pack!
        b.export_mc26_item_model(
            RP / "models" / "spirit" / f"{b.model_id}.json",
            RP / "items" / "spirit" / f"{b.model_id}.json",
            RP / "textures" / "entity" / "spirit" / f"{b.model_id}.png",
        )
        print(f"[OK] {b.model_id:15s} | {len(b.cubes):2d} cubes | target={b.target_height_blocks}b | 128x128 atlas + .bbmodel + turnaround + RP JSON")

    build_production_sheets(builders)
    print("[OK] Generated spirit_realm_models/production_sheets/{scale_comparison,palette_reference}.png")


if __name__ == "__main__":
    main()
