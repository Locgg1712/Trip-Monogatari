#!/usr/bin/env python3
"""
Trip Monogatari (Paper 26.3 · Zero-Shader · Articulated Vanilla ItemDisplay Rigs)
Quirky Wildlife & Ribbits (80–90% Modrinth-faithful frog-folk) Asset Builder:

1. 8 tracked Blockbench 5.0 .bbmodel archives ->
     models/wildlife/{raccoon,seagull,crow,ribbit_nitwit,ribbit_merchant,ribbit_fisherman,ribbit_gardener,ribbit_sorcerer}.bbmodel
2. 8 crisp 64x64 RGBA entity textures + 1 shared props atlas ->
     resourcepack/.../textures/entity/wildlife/*.png
3. Articulated MC 26.3 RP joint-pivoted part models (joint sits at [8,8,8] for drift-free Java SLERP):
     - Raccoon (5 parts): raccoon_{body,head,legs_a,legs_b,tail}   [polished eyes + horizontal tail rings!]
     - Seagull (4 parts): seagull_{body,head,wing_l,wing_r}
     - Crow    (4 parts): crow_{body,head,wing_l,wing_r}
     - Ribbits (5 profs x {body,head} + shared {arm_l,arm_r,leg_l,leg_r})
     - Dynamic Props: ribbit_umbrella, ribbit_inst_{guitar,bongo,flute,cello}, ribbit_tool_{rod,can,staff}
4. 4 custom 16x16 item icons + models/items + canonical MC 26.3 loot tables ->
     wildlife/{raccoon_tail,crow_feather,frontier_cap,ribbit_maraca}
5. Native MC 26.3 equipment/frontier_cap.json + 64x32 humanoid texture.

Zero BetterModel, MythicMobs, Oraxen, or shader files.
"""
from __future__ import annotations

import base64
import gzip
import io
import json
import struct
import uuid
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = ROOT / "models" / "wildlife"
RP = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari"
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"
NS = "trip_monogatari"

TEX_SIZE = 64


def write_json(path: Path, data: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def det_uuid(seed: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_DNS, f"trip_monogatari.wildlife.{seed}"))


class BoxAtlas:
    """Clean integer-pixel 64x64 box-UV atlas painter."""

    def __init__(self, size: int = TEX_SIZE) -> None:
        self.size = size
        self.img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        self.px = self.img.load()

    def _fill_rect(
        self, x: int, y: int, w: int, h: int,
        ramp: tuple[tuple[int, int, int, int], ...],
        mode: str = "fur",
    ) -> None:
        c_hi, c_mid, c_sh, c_dk = ramp
        for dy in range(h):
            for dx in range(w):
                if mode == "ring_h":
                    # Clean horizontal bands along Y (length of tail top/side UV)
                    band = (dy // 2) % 2
                    c = c_dk if band == 0 else (c_hi if dy % 2 == 0 else c_mid)
                elif mode == "ring_v":
                    # Clean vertical bands along X (side face of horizontal tail!)
                    band = (dx // 2) % 2
                    c = c_dk if band == 0 else (c_hi if dx % 2 == 0 else c_mid)
                elif mode == "solid":
                    if dy == 0 and h >= 2:
                        c = c_hi
                    elif dy == h - 1 and h >= 3:
                        c = c_sh
                    else:
                        c = c_mid
                elif mode == "wood":
                    c = c_dk if (dx == 0 or dx == w - 1) else (c_hi if dy % 3 == 0 else c_mid)
                else:
                    if dy == 0 and h >= 2:
                        c = c_hi
                    elif dy == h - 1 and h >= 3:
                        c = c_sh
                    elif (dx == 0 or dx == w - 1) and w >= 4:
                        c = c_sh
                    elif (dx + dy * 3) % 7 == 0:
                        c = c_sh
                    else:
                        c = c_mid
                xx, yy = x + dx, y + dy
                if 0 <= xx < self.size and 0 <= yy < self.size:
                    self.px[xx, yy] = c

    def paint_box(
        self,
        u: int,
        v: int,
        dims: tuple[int, int, int],
        ramp: tuple[tuple[int, int, int, int], ...],
        mode: str = "fur",
    ) -> dict[str, list[float]]:
        w, h, d = dims
        faces = {
            "up": [u + d, v, u + d + w, v + d],
            "down": [u + d + w, v, u + d + 2 * w, v + d],
            "east": [u, v + d, u + d, v + d + h],
            "north": [u + d, v + d, u + d + w, v + d + h],
            "west": [u + d + w, v + d, u + 2 * d + w, v + d + h],
            "south": [u + 2 * d + w, v + d, u + 2 * d + 2 * w, v + d + h],
        }
        hi, mid, sh, dk = ramp
        if mode == "ring_tail":
            # Tail runs along Z axis -> up/down ring across dy, east/west ring across dx!
            self._fill_rect(u + d, v, w, d, ramp, mode="ring_h")
            self._fill_rect(u + d + w, v, w, d, ramp, mode="ring_h")
            self._fill_rect(u, v + d, d, h, ramp, mode="ring_v")
            self._fill_rect(u + d, v + d, w, h, (mid, sh, dk, dk), mode="solid")
            self._fill_rect(u + d + w, v + d, d, h, ramp, mode="ring_v")
            self._fill_rect(u + 2 * d + w, v + d, w, h, (sh, dk, dk, dk), mode="solid")
        else:
            self._fill_rect(u + d, v, w, d, (hi, hi, mid, sh), mode=mode)
            self._fill_rect(u + d + w, v, w, d, (sh, sh, dk, dk), mode=mode)
            self._fill_rect(u, v + d, d, h, ramp, mode=mode)
            self._fill_rect(u + d, v + d, w, h, ramp, mode=mode)
            self._fill_rect(u + d + w, v + d, d, h, ramp, mode=mode)
            self._fill_rect(u + 2 * d + w, v + d, w, h, ramp, mode=mode)
        return faces

    def rect_on_face(self, face_uv: list[float], x: int, y: int, w: int, h: int, color: tuple[int, int, int, int]) -> None:
        ox, oy = int(face_uv[0]), int(face_uv[1])
        for dy in range(h):
            for dx in range(w):
                xx, yy = ox + x + dx, oy + y + dy
                if 0 <= xx < self.size and 0 <= yy < self.size:
                    self.px[xx, yy] = color

    def to_b64_png(self) -> str:
        buf = io.BytesIO()
        self.img.save(buf, format="PNG")
        return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def cube(
    name: str,
    f: list[float],
    t: list[float],
    faces_px: dict[str, list[float]],
    rot: dict[str, Any] | None = None,
) -> dict[str, Any]:
    return {"name": name, "from": f, "to": t, "faces_px": faces_px, "rot": rot}


def export_bbmodel(mob_id: str, atlas: BoxAtlas, cubes: list[dict[str, Any]]) -> None:
    elements = []
    outliner_children = []
    for i, c in enumerate(cubes):
        eid = det_uuid(f"{mob_id}.el.{i}.{c['name']}")
        el_faces = {fn: {"uv": c["faces_px"][fn], "texture": 0} for fn in ("north", "east", "south", "west", "up", "down")}
        el: dict[str, Any] = {
            "name": c["name"],
            "box_uv": False,
            "rescale": False,
            "locked": False,
            "type": "cube",
            "uuid": eid,
            "from": [round(c["from"][0] - 8.0, 3), round(c["from"][1], 3), round(c["from"][2] - 8.0, 3)],
            "to": [round(c["to"][0] - 8.0, 3), round(c["to"][1], 3), round(c["to"][2] - 8.0, 3)],
            "origin": [0.0, 0.0, 0.0],
            "faces": el_faces,
        }
        if c["rot"]:
            r = c["rot"]
            rot_vec = [0.0, 0.0, 0.0]
            rot_vec[{"x": 0, "y": 1, "z": 2}[r["axis"]]] = float(r["angle"])
            el["origin"] = [round(r["origin"][0] - 8.0, 3), round(r["origin"][1], 3), round(r["origin"][2] - 8.0, 3)]
            el["rotation"] = rot_vec
        elements.append(el)
        outliner_children.append(eid)

    write_json(MODELS_DIR / f"{mob_id}.bbmodel", {
        "meta": {"format_version": "5.0", "model_format": "free", "box_uv": False},
        "name": mob_id,
        "resolution": {"width": TEX_SIZE, "height": TEX_SIZE},
        "elements": elements,
        "outliner": [{"name": "root", "origin": [0, 0, 0], "uuid": det_uuid(f"{mob_id}.root"), "children": outliner_children}],
        "textures": [{
            "name": f"{mob_id}.png",
            "id": "0",
            "uuid": det_uuid(f"{mob_id}.tex"),
            "width": TEX_SIZE,
            "height": TEX_SIZE,
            "source": atlas.to_b64_png(),
        }],
        "animations": [],
    })


def export_rp_part(
    part_name: str,
    tex_name: str,
    cubes: list[dict[str, Any]],
    pivot_px: tuple[float, float, float],
    scale: float = 1.0,
    tex_size: int = TEX_SIZE,
) -> None:
    """Shift cubes so `pivot_px` maps identically to model center [8,8,8] for drift-free Java ItemDisplay rotation."""
    sx, sy, sz = 8.0 - pivot_px[0], 8.0 - pivot_px[1], 8.0 - pivot_px[2]
    elements = []
    for c in cubes:
        f = [
            max(-16.0, min(32.0, round(c["from"][0] + sx, 3))),
            max(-16.0, min(32.0, round(c["from"][1] + sy, 3))),
            max(-16.0, min(32.0, round(c["from"][2] + sz, 3))),
        ]
        t = [
            max(-16.0, min(32.0, round(c["to"][0] + sx, 3))),
            max(-16.0, min(32.0, round(c["to"][1] + sy, 3))),
            max(-16.0, min(32.0, round(c["to"][2] + sz, 3))),
        ]
        faces = {}
        for fn in ("north", "east", "south", "west", "up", "down"):
            u1, v1, u2, v2 = c["faces_px"][fn]
            faces[fn] = {
                "uv": [round(u1 * 16.0 / tex_size, 4), round(v1 * 16.0 / tex_size, 4),
                       round(u2 * 16.0 / tex_size, 4), round(v2 * 16.0 / tex_size, 4)],
                "texture": "#0",
            }
        el: dict[str, Any] = {"from": f, "to": t, "faces": faces}
        if c["rot"]:
            r = c["rot"]
            el["rotation"] = {
                "origin": [round(r["origin"][0] + sx, 3), round(r["origin"][1] + sy, 3), round(r["origin"][2] + sz, 3)],
                "axis": r["axis"],
                "angle": float(r["angle"]),
            }
        elements.append(el)

    tex_ref = f"{NS}:entity/wildlife/{tex_name}"
    write_json(RP / "models" / "entity" / "wildlife" / f"{part_name}.json", {
        "textures": {"0": tex_ref, "particle": tex_ref},
        "elements": elements,
        "display": {
            "none": {"rotation": [0, 180, 0], "translation": [0, 0, 0], "scale": [scale, scale, scale]},
            "fixed": {"rotation": [0, 180, 0], "translation": [0, 0, 0], "scale": [scale, scale, scale]},
            "gui": {"rotation": [22, 135, 0], "translation": [0, 2, 0], "scale": [1.0, 1.0, 1.0]},
        },
    })
    write_json(RP / "items" / "entity" / "wildlife" / f"{part_name}.json", {
        "model": {"type": "minecraft:model", "model": f"{NS}:entity/wildlife/{part_name}"}
    })


def save_entity_tex(name: str, atlas: BoxAtlas) -> None:
    p = RP / "textures" / "entity" / "wildlife" / f"{name}.png"
    p.parent.mkdir(parents=True, exist_ok=True)
    atlas.img.save(p)


# ---------------------------------------------------------------------------
# 1. RACCOON (Polished eyes + horizontal ringed tail + 5 articulated parts)
# ---------------------------------------------------------------------------
def build_raccoon() -> None:
    atlas = BoxAtlas()
    fur = ((164, 152, 138, 255), (126, 114, 102, 255), (96, 86, 78, 255), (62, 56, 52, 255))
    mask = ((68, 64, 68, 255), (42, 38, 42, 255), (28, 25, 28, 255), (18, 16, 18, 255))
    cream = ((236, 228, 214, 255), (212, 202, 186, 255), (184, 174, 158, 255), (146, 138, 126, 255))
    ring_tail = ((206, 196, 184, 255), (154, 144, 132, 255), (68, 62, 58, 255), (30, 26, 24, 255))

    head_uv = atlas.paint_box(0, 0, (6, 5, 5), fur)
    # Bandit mask + cute dark eyes (snout lowered 0.5px so dark pupil + tiny shine show clearly!)
    atlas.rect_on_face(head_uv["north"], 0, 2, 6, 2, (28, 24, 28, 255))
    atlas.rect_on_face(head_uv["north"], 1, 2, 1, 1, (14, 12, 16, 255))
    atlas.rect_on_face(head_uv["north"], 4, 2, 1, 1, (14, 12, 16, 255))
    atlas.rect_on_face(head_uv["north"], 0, 4, 2, 1, (226, 218, 206, 255))
    atlas.rect_on_face(head_uv["north"], 4, 4, 2, 1, (226, 218, 206, 255))
    atlas.rect_on_face(head_uv["north"], 0, 1, 6, 1, (216, 206, 194, 255))  # brow highlight
    # White eye corner sclera on outer edge (authentic MC wolf/fox/raccoon eyes!)
    atlas.rect_on_face(head_uv["north"], 0, 2, 1, 1, (242, 244, 248, 255))
    atlas.rect_on_face(head_uv["north"], 5, 2, 1, 1, (242, 244, 248, 255))

    snout_uv = atlas.paint_box(24, 0, (3, 2, 2), cream)
    atlas.rect_on_face(snout_uv["north"], 1, 0, 1, 1, (22, 18, 18, 255))
    ear_uv = atlas.paint_box(36, 0, (2, 2, 1), mask)
    atlas.rect_on_face(ear_uv["north"], 0, 0, 2, 1, (224, 214, 200, 255))
    body_uv = atlas.paint_box(0, 12, (6, 5, 9), fur)
    atlas.rect_on_face(body_uv["down"], 1, 1, 4, 7, (198, 188, 174, 255))
    leg_uv = atlas.paint_box(32, 12, (2, 4, 2), mask)
    tail_uv = atlas.paint_box(0, 28, (4, 4, 9), ring_tail, mode="ring_tail")

    body = [cube("body", [5, 4, 4], [11, 9, 13], body_uv)]
    head = [
        cube("head", [5, 6, -1], [11, 11, 4], head_uv),
        cube("snout", [6.5, 5.5, -3], [9.5, 7.5, -1], snout_uv),
        cube("ear_l", [4.5, 10.5, 1], [6.5, 12.5, 2], ear_uv),
        cube("ear_r", [9.5, 10.5, 1], [11.5, 12.5, 2], ear_uv),
    ]
    legs_a = [cube("leg_fl", [5, 0, 4.5], [7, 4, 6.5], leg_uv)]
    legs_b = [cube("leg_fr", [9, 0, 4.5], [11, 4, 6.5], leg_uv)]
    legs_bl = [cube("leg_bl", [5, 0, 10.5], [7, 4, 12.5], leg_uv)]
    legs_br = [cube("leg_br", [9, 0, 10.5], [11, 4, 12.5], leg_uv)]
    tail = [cube("tail", [6, 5.5, 12.5], [10, 9.5, 21.5], tail_uv)]
    tail_bb = [cube("tail", [6, 5.5, 12.5], [10, 9.5, 21.5], tail_uv, {"origin": [8, 7.5, 13], "axis": "x", "angle": -22.5})]

    save_entity_tex("raccoon", atlas)
    export_bbmodel("raccoon", atlas, body + head + legs_a + legs_b + legs_bl + legs_br + tail_bb)
    export_rp_part("raccoon_body", "raccoon", body, (8, 6.5, 8), scale=1.15)
    export_rp_part("raccoon_head", "raccoon", head, (8, 8, 4), scale=1.15)
    export_rp_part("raccoon_leg_fl", "raccoon", legs_a, (6, 4, 5.5), scale=1.15)
    export_rp_part("raccoon_leg_fr", "raccoon", legs_b, (10, 4, 5.5), scale=1.15)
    export_rp_part("raccoon_leg_bl", "raccoon", legs_bl, (6, 4, 11.5), scale=1.15)
    export_rp_part("raccoon_leg_br", "raccoon", legs_br, (10, 4, 11.5), scale=1.15)
    export_rp_part("raccoon_tail", "raccoon", tail, (8, 7.5, 13), scale=1.15)


# ---------------------------------------------------------------------------
# 2. SEAGULL & CROW (4 articulated parts each with shoulder-pivoted wings!)
# ---------------------------------------------------------------------------
def build_seagull() -> None:
    atlas = BoxAtlas()
    white = ((252, 253, 255, 255), (234, 240, 246, 255), (206, 214, 224, 255), (174, 184, 198, 255))
    wing = ((156, 168, 184, 255), (118, 130, 148, 255), (72, 82, 98, 255), (36, 40, 52, 255))
    beak = ((253, 224, 71, 255), (245, 190, 24, 255), (210, 148, 16, 255), (220, 38, 38, 255))

    body_uv = atlas.paint_box(0, 0, (5, 4, 7), white)
    head_uv = atlas.paint_box(24, 0, (4, 4, 4), white)
    atlas.rect_on_face(head_uv["east"], 1, 1, 1, 1, (20, 22, 28, 255))
    atlas.rect_on_face(head_uv["west"], 2, 1, 1, 1, (20, 22, 28, 255))
    beak_uv = atlas.paint_box(40, 0, (2, 1, 3), beak, mode="solid")
    atlas.rect_on_face(beak_uv["north"], 0, 0, 2, 1, (220, 38, 38, 255))
    wing_uv = atlas.paint_box(0, 14, (7, 1, 5), wing, mode="solid")
    atlas.rect_on_face(wing_uv["up"], 0, 0, 2, 5, (42, 46, 58, 255))
    tail_uv = atlas.paint_box(0, 26, (4, 1, 4), white, mode="solid")
    leg_uv = atlas.paint_box(18, 26, (1, 3, 1), beak, mode="solid")

    body = [
        cube("body", [5.5, 3, 5], [10.5, 7, 12], body_uv),
        cube("tail", [6, 5, 12], [10, 6, 16], tail_uv, {"origin": [8, 5.5, 12], "axis": "x", "angle": 22.5}),
        cube("leg_l", [6, 0, 7.5], [7, 3, 8.5], leg_uv),
        cube("leg_r", [9, 0, 7.5], [10, 3, 8.5], leg_uv),
    ]
    head = [
        cube("head", [6, 6.5, 3], [10, 10.5, 7], head_uv),
        cube("beak", [7, 7.5, 0], [9, 8.5, 3], beak_uv),
    ]
    wing_l = [cube("wing_l", [-1.5, 6, 5.5], [5.5, 7, 10.5], wing_uv)]
    wing_r = [cube("wing_r", [10.5, 6, 5.5], [17.5, 7, 10.5], wing_uv)]
    wing_l_bb = [cube("wing_l", [-1.5, 6, 5.5], [5.5, 7, 10.5], wing_uv, {"origin": [5.5, 6.5, 8], "axis": "z", "angle": -22.5})]
    wing_r_bb = [cube("wing_r", [10.5, 6, 5.5], [17.5, 7, 10.5], wing_uv, {"origin": [10.5, 6.5, 8], "axis": "z", "angle": 22.5})]

    save_entity_tex("seagull", atlas)
    export_bbmodel("seagull", atlas, body + head + wing_l_bb + wing_r_bb)
    export_rp_part("seagull_body", "seagull", body, (8, 5, 8.5), scale=1.1)
    export_rp_part("seagull_head", "seagull", head, (8, 7, 5), scale=1.1)
    export_rp_part("seagull_wing_l", "seagull", wing_l, (5.5, 6.5, 8), scale=1.1)
    export_rp_part("seagull_wing_r", "seagull", wing_r, (10.5, 6.5, 8), scale=1.1)


def build_crow() -> None:
    atlas = BoxAtlas()
    plumage = ((64, 68, 96, 255), (36, 38, 56, 255), (22, 22, 34, 255), (14, 14, 22, 255))
    beak = ((100, 106, 124, 255), (72, 76, 92, 255), (50, 52, 66, 255), (34, 36, 46, 255))

    body_uv = atlas.paint_box(0, 0, (4, 4, 6), plumage, mode="solid")
    head_uv = atlas.paint_box(22, 0, (3, 3, 4), plumage, mode="solid")
    atlas.rect_on_face(head_uv["east"], 1, 1, 1, 1, (226, 232, 240, 255))
    atlas.rect_on_face(head_uv["west"], 2, 1, 1, 1, (226, 232, 240, 255))
    beak_uv = atlas.paint_box(38, 0, (1, 1, 3), beak, mode="solid")
    wing_uv = atlas.paint_box(0, 12, (7, 1, 5), plumage, mode="solid")
    tail_uv = atlas.paint_box(0, 24, (3, 1, 4), plumage, mode="solid")
    leg_uv = atlas.paint_box(16, 24, (1, 3, 1), beak, mode="solid")

    body = [
        cube("body", [6, 3, 5.5], [10, 7, 11.5], body_uv),
        cube("tail", [6.5, 4.5, 11.5], [9.5, 5.5, 15.5], tail_uv, {"origin": [8, 5, 11.5], "axis": "x", "angle": 22.5}),
        cube("leg_l", [6.5, 0, 8], [7.5, 3, 9], leg_uv),
        cube("leg_r", [8.5, 0, 8], [9.5, 3, 9], leg_uv),
    ]
    head = [
        cube("head", [6.5, 6.5, 3.5], [9.5, 9.5, 7.5], head_uv),
        cube("beak", [7.5, 7.2, 0.5], [8.5, 8.2, 3.5], beak_uv),
    ]
    wing_l = [cube("wing_l", [-1, 6, 6], [6, 7, 11], wing_uv)]
    wing_r = [cube("wing_r", [10, 6, 6], [17, 7, 11], wing_uv)]
    wing_l_bb = [cube("wing_l", [-1, 6, 6], [6, 7, 11], wing_uv, {"origin": [6, 6.5, 8.5], "axis": "z", "angle": -22.5})]
    wing_r_bb = [cube("wing_r", [10, 6, 6], [17, 7, 11], wing_uv, {"origin": [10, 6.5, 8.5], "axis": "z", "angle": 22.5})]

    save_entity_tex("crow", atlas)
    export_bbmodel("crow", atlas, body + head + wing_l_bb + wing_r_bb)
    export_rp_part("crow_body", "crow", body, (8, 5, 8.5), scale=1.05)
    export_rp_part("crow_head", "crow", head, (8, 6.8, 5.5), scale=1.05)
    export_rp_part("crow_wing_l", "crow", wing_l, (6, 6.5, 8.5), scale=1.05)
    export_rp_part("crow_wing_r", "crow", wing_r, (10, 6.5, 8.5), scale=1.05)


# ---------------------------------------------------------------------------
# 3. RIBBITS (~90% Screenshot-Faithful Squat Cube Frog-Folk — 5 Professions!)
# ---------------------------------------------------------------------------
def build_ribbits() -> None:
    """Redesigned directly from user's 5 Modrinth screenshots:
    - Single squat olive-lime cube frog (10x9x8) with mottled sides & vertical-ribbed cream belly
    - Wide dark-teal frog mouth slit (no pink cheeks, no separate neck/head)
    - Iconic bulging square top-front eyes: jet-black outer corners + warm amber-gold inner iris!
    - Stubby outward arms + tiny legs with thin webbed frog toes.
    """
    olive_skin = ((156, 186, 92, 255), (124, 156, 72, 255), (86, 118, 52, 255), (52, 82, 42, 255))
    olive_arm = ((166, 196, 98, 255), (138, 170, 78, 255), (98, 130, 58, 255), (68, 96, 44, 255))
    web_foot = ((164, 194, 96, 255), (132, 162, 74, 255), (92, 122, 54, 255), (62, 88, 42, 255))

    profs = [
        ("nitwit", None),
        ("merchant", "backpack"),
        ("fisherman", "fisherman"),
        ("gardener", "straw_flower"),
        ("sorcerer", "wizard_hat"),
    ]

    # Remove obsolete split head models from previous iteration
    for old_prof, _ in profs:
        for sub in ("models", "items"):
            p = RP / sub / "entity" / "wildlife" / f"ribbit_{old_prof}_head.json"
            if p.exists():
                p.unlink()

    shared_limbs_exported = False
    for prof, style in profs:
        atlas = BoxAtlas()
        body_uv = atlas.paint_box(0, 0, (10, 9, 8), olive_skin, mode="solid")

        # Mottled darker olive-green frog spots on left/right/back/top faces
        for fx in ("east", "west"):
            atlas.rect_on_face(body_uv[fx], 0, 2, 2, 3, (78, 108, 50, 255))
            atlas.rect_on_face(body_uv[fx], 3, 5, 2, 2, (92, 126, 56, 255))
            atlas.rect_on_face(body_uv[fx], 5, 1, 2, 2, (74, 104, 48, 255))
            atlas.rect_on_face(body_uv[fx], 2, 0, 3, 1, (168, 198, 100, 255))
        atlas.rect_on_face(body_uv["south"], 1, 2, 2, 3, (76, 106, 48, 255))
        atlas.rect_on_face(body_uv["south"], 6, 3, 3, 3, (82, 114, 52, 255))
        atlas.rect_on_face(body_uv["south"], 3, 6, 3, 2, (72, 100, 46, 255))
        atlas.rect_on_face(body_uv["up"], 1, 1, 3, 2, (168, 200, 104, 255))
        atlas.rect_on_face(body_uv["up"], 6, 4, 2, 3, (96, 128, 58, 255))

        # Front face: iconic Ribbits upper brow, wide dark-teal mouth slit, vertical-ribbed cream-tan belly!
        atlas.rect_on_face(body_uv["north"], 0, 0, 10, 1, (172, 202, 102, 255))  # sunlit brow
        atlas.rect_on_face(body_uv["north"], 1, 1, 8, 1, (132, 162, 76, 255))
        atlas.rect_on_face(body_uv["north"], 0, 2, 10, 1, (38, 72, 52, 255))     # wide dark-teal mouth slit!
        atlas.rect_on_face(body_uv["north"], 0, 2, 1, 1, (64, 96, 54, 255))
        atlas.rect_on_face(body_uv["north"], 9, 2, 1, 1, (64, 96, 54, 255))
        # Vertical-ribbed cream-tan belly (exact match to Screenshots 1, 2, 3, 4, 5!)
        belly_cols = [
            (194, 168, 114, 255), (222, 198, 138, 255), (206, 182, 124, 255), (232, 210, 150, 255),
            (218, 196, 136, 255), (234, 212, 152, 255), (204, 180, 122, 255), (226, 202, 142, 255),
            (212, 186, 126, 255), (186, 160, 108, 255),
        ]
        for bx, col in enumerate(belly_cols):
            atlas.rect_on_face(body_uv["north"], bx, 3, 1, 6, col)
        # Soft dark crease under mouth corners
        atlas.rect_on_face(body_uv["north"], 1, 3, 2, 1, (162, 136, 88, 255))
        atlas.rect_on_face(body_uv["north"], 7, 3, 2, 1, (162, 136, 88, 255))
        atlas.rect_on_face(body_uv["down"], 1, 1, 8, 6, (214, 190, 132, 255))

        # Bulging top-front eyes: jet-black OUTER corners + warm amber-gold INNER iris band!
        eye_l_uv = atlas.paint_box(0, 18, (3, 3, 3), olive_skin, mode="solid")
        eye_r_uv = atlas.paint_box(16, 18, (3, 3, 3), olive_skin, mode="solid")
        # NOTE: In Blockbench facing -Z, north face u=0 is East(+X, viewer's LEFT) and u=2 is West(-X, viewer's RIGHT)!
        # Right-side-on-screen bump (eye_l, x=3..6): INNER edge is u=0 (amber-gold), OUTER edge is u=1..2 (black)
        atlas.rect_on_face(eye_l_uv["north"], 0, 0, 1, 3, (226, 146, 28, 255))
        atlas.rect_on_face(eye_l_uv["north"], 0, 1, 1, 1, (248, 186, 52, 255))
        atlas.rect_on_face(eye_l_uv["north"], 1, 0, 2, 3, (18, 14, 24, 255))
        atlas.rect_on_face(eye_l_uv["up"], 0, 0, 1, 2, (226, 146, 28, 255))
        atlas.rect_on_face(eye_l_uv["up"], 1, 0, 2, 2, (20, 16, 26, 255))
        atlas.rect_on_face(eye_l_uv["west"], 1, 0, 2, 3, (18, 14, 24, 255))
        # Left-side-on-screen bump (eye_r, x=10..13): OUTER edge is u=0..1 (black), INNER edge is u=2 (amber-gold)
        atlas.rect_on_face(eye_r_uv["north"], 0, 0, 2, 3, (18, 14, 24, 255))
        atlas.rect_on_face(eye_r_uv["north"], 2, 0, 1, 3, (226, 146, 28, 255))
        atlas.rect_on_face(eye_r_uv["north"], 2, 1, 1, 1, (248, 186, 52, 255))
        atlas.rect_on_face(eye_r_uv["up"], 0, 0, 2, 2, (20, 16, 26, 255))
        atlas.rect_on_face(eye_r_uv["up"], 2, 0, 1, 2, (226, 146, 28, 255))
        atlas.rect_on_face(eye_r_uv["east"], 0, 0, 2, 3, (18, 14, 24, 255))

        arm_uv = atlas.paint_box(32, 18, (2, 4, 2), olive_arm, mode="solid")
        leg_uv = atlas.paint_box(42, 18, (2, 2, 2), olive_arm, mode="solid")
        foot_uv = atlas.paint_box(50, 18, (3, 1, 3), web_foot, mode="solid")

        body_cubes = [
            cube("body", [3, 1.5, 4], [13, 10.5, 12], body_uv),
            cube("eye_l", [3.0, 10.5, 3.8], [6.0, 13.0, 6.8], eye_l_uv),
            cube("eye_r", [10.0, 10.5, 3.8], [13.0, 13.0, 6.8], eye_r_uv),
        ]
        arm_l = [cube("arm_l", [1.0, 3.0, 6.5], [3.0, 7.2, 8.5], arm_uv)]
        arm_r = [cube("arm_r", [13.0, 3.0, 6.5], [15.0, 7.2, 8.5], arm_uv)]
        leg_l = [
            cube("leg_l", [4.5, 0.4, 6.8], [6.5, 2.0, 8.8], leg_uv),
            cube("foot_l", [4.0, 0.0, 5.2], [7.0, 0.5, 8.8], foot_uv),
        ]
        leg_r = [
            cube("leg_r", [9.5, 0.4, 6.8], [11.5, 2.0, 8.8], leg_uv),
            cube("foot_r", [9.0, 0.0, 5.2], [12.0, 0.5, 8.8], foot_uv),
        ]

        # Profession outfits matching the 5 uploaded screenshots!
        if style == "backpack":
            leather = ((112, 76, 48, 255), (82, 52, 32, 255), (56, 34, 22, 255), (36, 22, 14, 255))
            leather_lt = ((148, 102, 62, 255), (122, 82, 48, 255), (92, 60, 34, 255), (66, 42, 24, 255))
            stitch = (162, 124, 78, 255)
            gold = ((246, 204, 52, 255), (212, 162, 24, 255), (168, 122, 14, 255), (120, 86, 10, 255))
            moss = ((132, 166, 86, 255), (98, 134, 62, 255), (68, 98, 44, 255), (46, 70, 32, 255))
            bedroll_ramp = ((222, 198, 142, 255), (196, 170, 114, 255), (156, 132, 86, 255), (118, 98, 62, 255))
            copper = ((196, 128, 78, 255), (162, 98, 56, 255), (118, 68, 38, 255), (82, 46, 26, 255))
            flower_gold = ((254, 226, 84, 255), (242, 188, 36, 255), (206, 146, 18, 255), (152, 102, 12, 255))

            pack_uv = atlas.paint_box(0, 26, (9, 8, 4), leather, mode="wood")
            # Warm dark-leather border with subtle saddle-tan stitches (clean, not zebra-striped)
            atlas.rect_on_face(pack_uv["south"], 0, 0, 9, 1, leather[2])
            atlas.rect_on_face(pack_uv["south"], 0, 7, 9, 1, leather[3])
            atlas.rect_on_face(pack_uv["south"], 0, 0, 1, 8, leather[2])
            atlas.rect_on_face(pack_uv["south"], 8, 0, 1, 8, leather[2])
            for sx in (2, 4, 6):
                atlas.rect_on_face(pack_uv["south"], sx, 0, 1, 1, stitch)
            for sy in (2, 5):
                atlas.rect_on_face(pack_uv["south"], 0, sy, 1, 1, stitch)
                atlas.rect_on_face(pack_uv["south"], 8, sy, 1, 1, stitch)
            # Subtle warm leather center panel + diagonal X-straps + stitched moss patch
            atlas.rect_on_face(pack_uv["south"], 1, 1, 7, 6, leather[1])
            for i in range(3):
                atlas.rect_on_face(pack_uv["south"], 1 + i, 1 + i, 1, 1, leather[2])
                atlas.rect_on_face(pack_uv["south"], 7 - i, 1 + i, 1, 1, leather[2])
            atlas.rect_on_face(pack_uv["south"], 1, 1, 2, 2, moss[1])
            atlas.rect_on_face(pack_uv["south"], 1, 1, 1, 1, moss[0])
            # 3 crisp brass corner rivets (top-right, bottom-left, bottom-right)
            atlas.rect_on_face(pack_uv["south"], 7, 1, 1, 1, gold[0])
            atlas.rect_on_face(pack_uv["south"], 1, 6, 1, 1, gold[1])
            atlas.rect_on_face(pack_uv["south"], 7, 6, 1, 1, gold[1])
            # Side leather straps & stitching
            for fx in ("east", "west"):
                atlas.rect_on_face(pack_uv[fx], 0, 0, 4, 1, leather[2])
                atlas.rect_on_face(pack_uv[fx], 0, 7, 4, 1, leather[3])
                atlas.rect_on_face(pack_uv[fx], 1, 1, 2, 6, leather_lt[2])
                atlas.rect_on_face(pack_uv[fx], 1, 2, 1, 1, stitch)
                atlas.rect_on_face(pack_uv[fx], 2, 5, 1, 1, stitch)
            atlas.rect_on_face(pack_uv["up"], 0, 1, 9, 1, leather_lt[1])
            atlas.rect_on_face(pack_uv["up"], 2, 1, 1, 1, stitch)
            atlas.rect_on_face(pack_uv["up"], 6, 1, 1, 1, stitch)

            # Lower satchel pocket + overlapping flap + symmetric crisp brass buckle
            pouch_uv = atlas.paint_box(27, 26, (6, 3, 2), leather_lt, mode="solid")
            atlas.rect_on_face(pouch_uv["south"], 0, 0, 6, 1, leather[3])  # shadow under flap
            atlas.rect_on_face(pouch_uv["south"], 1, 2, 1, 1, leather[2])
            atlas.rect_on_face(pouch_uv["south"], 4, 2, 1, 1, leather[2])
            flap_uv = atlas.paint_box(44, 26, (6, 2, 2), leather, mode="solid")
            for sx in (1, 4):
                atlas.rect_on_face(flap_uv["south"], sx, 1, 1, 1, stitch)
            atlas.rect_on_face(flap_uv["south"], 0, 0, 1, 1, gold[1])
            atlas.rect_on_face(flap_uv["south"], 5, 0, 1, 1, gold[1])
            buckle_uv = atlas.paint_box(27, 32, (2, 2, 1), gold, mode="solid")
            atlas.rect_on_face(buckle_uv["south"], 0, 0, 2, 1, gold[0])
            atlas.rect_on_face(buckle_uv["south"], 0, 1, 2, 1, gold[2])

            # Shoulder strap stubs anchoring backpack to top-back of frog body
            strap_uv = atlas.paint_box(34, 32, (1, 3, 3), leather_lt, mode="solid")
            atlas.rect_on_face(strap_uv["up"], 0, 1, 1, 1, gold[1])

            # Rolled sleeping mat / bedroll across the top + 2 dark leather cinch straps
            cinch_uv = atlas.paint_box(43, 32, (1, 2, 3), leather, mode="solid")
            atlas.rect_on_face(cinch_uv["south"], 0, 1, 1, 1, gold[0])
            bedroll_uv = atlas.paint_box(0, 40, (10, 2, 3), bedroll_ramp, mode="wood")
            for bx in range(0, 10, 2):
                atlas.rect_on_face(bedroll_uv["south"], bx, 0, 1, 2, moss[1])
                atlas.rect_on_face(bedroll_uv["up"], bx, 0, 1, 3, moss[1])
            # Spiral swirl on bedroll ends
            for fx in ("east", "west"):
                atlas.rect_on_face(bedroll_uv[fx], 0, 0, 3, 2, bedroll_ramp[0])
                atlas.rect_on_face(bedroll_uv[fx], 1, 0, 1, 1, moss[1])
                atlas.rect_on_face(bedroll_uv[fx], 1, 1, 1, 1, bedroll_ramp[3])

            # Side copper canteen flask (frog's right, +X)
            canteen_uv = atlas.paint_box(27, 40, (2, 3, 2), copper, mode="solid")
            for fx in ("east", "west", "south", "north"):
                atlas.rect_on_face(canteen_uv[fx], 0, 1, 2, 1, leather[3])
            cork_uv = atlas.paint_box(36, 40, (1, 1, 1), leather_lt, mode="solid")

            # Opposite side pouch + tucked swamp leaf + tiny golden wildflower (-X)
            side_pouch_uv = atlas.paint_box(41, 40, (2, 3, 2), leather_lt, mode="solid")
            atlas.rect_on_face(side_pouch_uv["west"], 0, 0, 2, 1, leather[2])
            atlas.rect_on_face(side_pouch_uv["west"], 1, 2, 1, 1, stitch)
            leaf_uv = atlas.paint_box(50, 40, (1, 2, 1), moss, mode="solid")
            wf_uv = atlas.paint_box(55, 40, (1, 1, 1), flower_gold, mode="solid")
            atlas.rect_on_face(wf_uv["south"], 0, 0, 1, 1, (254, 240, 138, 255))

            body_cubes.extend([
                cube("backpack", [3.5, 2.2, 12.0], [12.5, 10.2, 16.0], pack_uv),
                cube("strap_l", [3.5, 9.5, 9.0], [4.7, 10.75, 12.1], strap_uv),
                cube("strap_r", [11.3, 9.5, 9.0], [12.5, 10.75, 12.1], strap_uv),
                cube("pouch", [5.2, 2.8, 15.8], [10.8, 6.2, 17.6], pouch_uv),
                cube("pouch_flap", [5.0, 5.7, 15.8], [11.0, 7.2, 17.85], flap_uv),
                cube("buckle", [7.3, 5.0, 17.45], [8.7, 6.5, 18.1], buckle_uv),
                cube("bedroll", [3.2, 10.1, 12.2], [12.8, 12.3, 14.8], bedroll_uv),
                cube("cinch_l", [4.6, 10.0, 12.05], [5.6, 12.5, 14.95], cinch_uv),
                cube("cinch_r", [10.4, 10.0, 12.05], [11.4, 12.5, 14.95], cinch_uv),
                cube("canteen", [12.4, 3.8, 12.8], [14.2, 6.6, 14.8], canteen_uv),
                cube("canteen_cork", [12.9, 6.6, 13.4], [13.7, 7.5, 14.2], cork_uv),
                cube("side_pouch", [1.9, 3.4, 12.8], [3.6, 6.0, 14.8], side_pouch_uv),
                cube("pack_leaf", [2.2, 5.7, 13.3], [3.2, 8.1, 14.3], leaf_uv,
                     {"origin": [2.7, 5.7, 13.8], "axis": "z", "angle": 22.5}),
                cube("pack_flower", [1.4, 7.5, 13.2], [2.7, 8.8, 14.5], wf_uv),
            ])

        elif style == "fisherman":
            # Subtle mossy/tan reed collar + fisherman carries striped bamboo pinwheel rod!
            reed = ((168, 156, 98, 255), (132, 122, 72, 255), (96, 86, 48, 255), (68, 60, 34, 255))
            scarf_uv = atlas.paint_box(0, 28, (10, 1, 8), reed, mode="wood")
            body_cubes.append(cube("reed_band", [2.8, 1.5, 3.8], [13.2, 2.4, 12.2], scarf_uv))

        elif style == "straw_flower":
            # Conical woven A-frame straw sun-hat hugging cleanly over the bulging eyes (Screenshot 4)!
            straw = ((236, 210, 128, 255), (208, 180, 98, 255), (174, 146, 72, 255), (138, 112, 52, 255))
            straw_in = ((146, 118, 60, 255), (118, 92, 46, 255), (88, 66, 34, 255), (64, 48, 24, 255))
            flower = ((232, 102, 84, 255), (196, 74, 58, 255), (144, 48, 38, 255), (98, 32, 26, 255))
            leaf = ((146, 192, 86, 255), (104, 152, 56, 255), (72, 112, 40, 255), (48, 80, 28, 255))

            cap_back_uv = atlas.paint_box(0, 26, (9, 3, 5), straw_in, mode="wood")
            cap_front_uv = atlas.paint_box(29, 26, (4, 4, 3), straw_in, mode="solid")
            flw_uv = atlas.paint_box(44, 26, (3, 1, 3), flower, mode="solid")
            atlas.rect_on_face(flw_uv["up"], 1, 1, 1, 1, (252, 212, 82, 255))
            atlas.rect_on_face(flw_uv["up"], 0, 0, 1, 1, flower[2])
            atlas.rect_on_face(flw_uv["up"], 2, 0, 1, 1, flower[2])
            atlas.rect_on_face(flw_uv["up"], 0, 2, 1, 1, flower[2])
            atlas.rect_on_face(flw_uv["up"], 2, 2, 1, 1, flower[2])
            atlas.rect_on_face(flw_uv["north"], 1, 0, 1, 1, flower[2])
            atlas.rect_on_face(flw_uv["west"], 1, 0, 1, 1, flower[2])
            leaf_uv = atlas.paint_box(56, 26, (2, 1, 1), leaf, mode="solid")

            wing_l_uv = atlas.paint_box(0, 35, (7, 1, 11), straw, mode="wood")
            wing_r_uv = atlas.paint_box(0, 48, (7, 1, 11), straw, mode="wood")
            # Richer cross-woven straw stripes on tops of both angled wings
            for wuv in (wing_l_uv, wing_r_uv):
                for sz in (1, 4, 7, 10):
                    atlas.rect_on_face(wuv["up"], 0, sz, 7, 1, straw[0] if sz % 2 == 1 else straw[2])
                atlas.rect_on_face(wuv["down"], 0, 0, 7, 11, straw_in[1])
                atlas.rect_on_face(wuv["north"], 0, 0, 7, 1, straw[2])
                atlas.rect_on_face(wuv["south"], 0, 0, 7, 1, straw[2])
            ridge_uv = atlas.paint_box(37, 35, (4, 1, 9), straw, mode="wood")
            atlas.rect_on_face(ridge_uv["up"], 1, 0, 2, 9, straw[0])
            peak_uv = atlas.paint_box(37, 46, (3, 1, 3), straw, mode="solid")
            atlas.rect_on_face(peak_uv["up"], 1, 1, 1, 1, straw[0])

            body_cubes.extend([
                # Snug inner cap hugging skull behind and between the eyes (zero floating gap!)
                cube("straw_cap_back", [3.3, 10.4, 6.8], [12.7, 13.0, 11.9], cap_back_uv),
                cube("straw_cap_front", [6.0, 10.4, 4.4], [10.0, 14.3, 6.9], cap_front_uv),
                # Two symmetric angled straw brim wings meeting seamlessly inside the ridge
                cube("straw_wing_l", [0.6, 15.15, 2.2], [8.0, 16.0, 13.8], wing_l_uv,
                     {"origin": [8.0, 15.15, 8.0], "axis": "z", "angle": 22.5}),
                cube("straw_wing_r", [8.0, 15.15, 2.2], [15.4, 16.0, 13.8], wing_r_uv,
                     {"origin": [8.0, 15.15, 8.0], "axis": "z", "angle": -22.5}),
                # Central woven crown ridge sealing the front & back wing seam cleanly
                cube("straw_ridge", [6.1, 14.8, 2.15], [9.9, 16.25, 13.85], ridge_uv),
                cube("straw_peak", [6.6, 16.0, 6.2], [9.4, 16.95, 9.8], peak_uv),
                # Thinner coral blossom + crisp yellow center + leaf resting flush on the sloped wing!
                cube("hat_flower", [10.2, 15.95, 3.0], [13.0, 16.55, 5.8], flw_uv,
                     {"origin": [8.0, 15.15, 8.0], "axis": "z", "angle": -22.5}),
                cube("hat_leaf", [12.6, 15.95, 4.4], [14.2, 16.4, 5.6], leaf_uv,
                     {"origin": [8.0, 15.15, 8.0], "axis": "z", "angle": -22.5}),
            ])

        elif style == "wizard_hat":
            robe = ((102, 62, 158, 255), (70, 40, 116, 255), (48, 26, 84, 255), (30, 14, 52, 255))
            robe_in = ((58, 32, 92, 255), (42, 22, 68, 255), (28, 14, 48, 255), (18, 8, 32, 255))
            gold = ((254, 240, 138, 255), (250, 204, 21, 255), (202, 138, 4, 255), (161, 98, 7, 255))

            cap_back_uv = atlas.paint_box(37, 0, (8, 3, 4), robe_in, mode="solid")
            cloak_uv = atlas.paint_box(0, 26, (10, 3, 8), robe, mode="solid")
            atlas.rect_on_face(cloak_uv["north"], 4, 0, 2, 1, gold[1])  # tiny front clasp
            t1_uv = atlas.paint_box(37, 26, (7, 3, 6), robe, mode="solid")
            atlas.rect_on_face(t1_uv["north"], 1, 1, 1, 1, gold[0])  # starry pixel accents
            atlas.rect_on_face(t1_uv["west"], 3, 1, 1, 1, gold[0])
            atlas.rect_on_face(t1_uv["east"], 2, 0, 1, 1, gold[0])
            band_uv = atlas.paint_box(37, 36, (7, 1, 6), gold, mode="solid")
            wing_l_uv = atlas.paint_box(0, 38, (7, 1, 11), robe, mode="solid")
            wing_r_uv = atlas.paint_box(0, 51, (7, 1, 11), robe, mode="solid")
            for wuv, edge_fx in ((wing_l_uv, "west"), (wing_r_uv, "east")):
                atlas.rect_on_face(wuv[edge_fx], 0, 0, 11, 1, gold[1])  # golden stitched brim trim
                atlas.rect_on_face(wuv["down"], 0, 0, 7, 11, robe_in[1])
                atlas.rect_on_face(wuv["north"], 0, 0, 7, 1, robe[2])
                atlas.rect_on_face(wuv["south"], 0, 0, 7, 1, robe[2])
            atlas.rect_on_face(wing_l_uv["up"], 2, 3, 1, 1, gold[0])
            atlas.rect_on_face(wing_r_uv["up"], 4, 7, 1, 1, gold[0])
            t2_uv = atlas.paint_box(37, 44, (5, 4, 5), robe, mode="solid")
            atlas.rect_on_face(t2_uv["north"], 3, 1, 1, 1, gold[0])
            atlas.rect_on_face(t2_uv["south"], 1, 2, 1, 1, gold[0])
            tip_uv = atlas.paint_box(37, 54, (3, 3, 3), robe, mode="solid")
            atlas.rect_on_face(tip_uv["up"], 1, 1, 1, 1, gold[0])
            cap_front_uv = atlas.paint_box(50, 54, (4, 3, 2), robe_in, mode="solid")

            body_cubes.extend([
                cube("cloak", [2.7, 1.4, 3.7], [13.3, 4.4, 12.3], cloak_uv),
                # Snug skull lining behind and between the eyes (no floating pancake gap!)
                cube("wiz_cap_back", [3.3, 10.4, 6.8], [12.7, 13.0, 11.9], cap_back_uv),
                cube("wiz_cap_front", [6.0, 10.4, 4.6], [10.0, 14.2, 6.9], cap_front_uv),
                # Two symmetric angled side brim flaps + clean center ridge sealing the seam
                cube("wiz_wing_l", [0.4, 15.2, 2.2], [8.0, 16.0, 13.8], wing_l_uv,
                     {"origin": [8.0, 15.2, 8.0], "axis": "z", "angle": 22.5}),
                cube("wiz_wing_r", [8.0, 15.2, 2.2], [15.6, 16.0, 13.8], wing_r_uv,
                     {"origin": [8.0, 15.2, 8.0], "axis": "z", "angle": -22.5}),
                cube("wiz_ridge", [6.2, 14.9, 2.15], [9.8, 16.1, 13.85], cap_front_uv),
                # Golden band & crooked starry crown seated directly onto the sloped peak
                cube("wiz_band", [4.6, 14.6, 4.8], [11.4, 15.7, 11.2], band_uv),
                cube("wiz_t1", [4.7, 15.6, 4.9], [11.3, 18.65, 11.1], t1_uv),
                cube("wiz_t2", [5.7, 18.15, 5.7], [10.3, 22.05, 10.3], t2_uv,
                     {"origin": [8, 18.15, 8], "axis": "x", "angle": 22.5}),
                cube("wiz_tip", [6.6, 21.35, 7.2], [9.4, 24.35, 10.0], tip_uv,
                     {"origin": [8, 21.35, 8.6], "axis": "x", "angle": 45}),
            ])

        save_entity_tex(f"ribbit_{prof}", atlas)
        export_bbmodel(f"ribbit_{prof}", atlas, body_cubes + arm_l + arm_r + leg_l + leg_r)
        export_rp_part(f"ribbit_{prof}_body", f"ribbit_{prof}", body_cubes, (8, 6.0, 8), scale=0.88)

        if not shared_limbs_exported:
            export_rp_part("ribbit_arm_l", "ribbit_nitwit", arm_l, (3.0, 7.0, 7.5), scale=0.88)
            export_rp_part("ribbit_arm_r", "ribbit_nitwit", arm_r, (13.0, 7.0, 7.5), scale=0.88)
            export_rp_part("ribbit_leg_l", "ribbit_nitwit", leg_l, (5.5, 2.0, 7.8), scale=0.88)
            export_rp_part("ribbit_leg_r", "ribbit_nitwit", leg_r, (10.5, 2.0, 7.8), scale=0.88)
            shared_limbs_exported = True

    build_ribbit_props()


def build_ribbit_props() -> None:
    """Export 9 richly detailed Ribbit 3D props on a 128x128 non-overlapping UV atlas
    (guided by Nano Banana 3x3 concept sheet + Modrinth screenshots)."""
    ps = 128
    atlas = BoxAtlas(ps)

    # Cozy RPG palettes
    leaf = ((148, 212, 92, 255), (104, 168, 56, 255), (68, 124, 38, 255), (42, 84, 28, 255))
    leaf_rim = ((102, 158, 58, 255), (72, 122, 42, 255), (48, 90, 30, 255), (32, 62, 22, 255))
    stem = ((96, 144, 56, 255), (68, 110, 42, 255), (48, 82, 30, 255), (34, 60, 22, 255))
    lotus = ((252, 186, 206, 255), (236, 134, 168, 255), (198, 88, 128, 255), (146, 56, 90, 255))
    daisy_w = ((255, 255, 253, 255), (242, 240, 234, 255), (218, 214, 204, 255), (190, 186, 176, 255))
    daisy_y = ((254, 230, 88, 255), (242, 190, 34, 255), (206, 146, 18, 255), (164, 110, 12, 255))
    spruce = ((208, 156, 96, 255), (178, 124, 68, 255), (138, 92, 48, 255), (96, 62, 30, 255))
    walnut = ((118, 72, 42, 255), (86, 50, 28, 255), (58, 32, 18, 255), (38, 20, 12, 255))
    mahogany = ((164, 78, 44, 255), (128, 56, 30, 255), (88, 36, 18, 255), (54, 20, 12, 255))
    ebony = ((56, 46, 48, 255), (38, 30, 32, 255), (24, 18, 20, 255), (14, 10, 12, 255))
    cream = ((250, 238, 208, 255), (228, 210, 170, 255), (194, 172, 132, 255), (156, 136, 98, 255))
    gold = ((254, 234, 120, 255), (234, 182, 44, 255), (186, 134, 24, 255), (134, 92, 16, 255))
    iron = ((132, 138, 148, 255), (92, 98, 108, 255), (58, 62, 70, 255), (36, 38, 44, 255))
    bamboo = ((188, 212, 118, 255), (140, 172, 78, 255), (98, 128, 54, 255), (68, 90, 38, 255))
    bamboo_rod = ((190, 212, 116, 255), (132, 164, 72, 255), (96, 68, 42, 255), (62, 42, 24, 255))
    coral = ((246, 112, 98, 255), (218, 76, 68, 255), (172, 52, 46, 255), (120, 34, 30, 255))
    copper = ((206, 136, 86, 255), (168, 102, 58, 255), (126, 70, 38, 255), (86, 46, 24, 255))
    water = ((132, 198, 246, 255), (82, 152, 216, 255), (52, 108, 172, 255), (34, 76, 128, 255))
    bob_top = ((78, 54, 38, 255), (56, 38, 26, 255), (38, 26, 18, 255), (24, 16, 12, 255))
    bob_bot = ((232, 206, 164, 255), (198, 168, 124, 255), (156, 126, 86, 255), (118, 92, 60, 255))
    amethyst = ((240, 222, 255, 255), (200, 140, 255, 255), (150, 62, 232, 255), (92, 28, 148, 255))

    # --- Row A (y=0..18): Umbrellas ---
    stem_uv = atlas.paint_box(0, 0, (1, 10, 1), stem, mode="solid")
    stem_base_uv = atlas.paint_box(6, 0, (2, 2, 2), stem, mode="solid")
    lily_top_uv = atlas.paint_box(16, 0, (14, 1, 7), leaf, mode="solid")
    lily_fl_uv = atlas.paint_box(16, 9, (6, 1, 7), leaf, mode="solid")
    lily_fr_uv = atlas.paint_box(43, 9, (6, 1, 7), leaf, mode="solid")
    # Paint lush lilypad rim & radial veins
    atlas.rect_on_face(lily_top_uv["up"], 0, 0, 14, 1, leaf_rim[1])
    atlas.rect_on_face(lily_top_uv["up"], 0, 0, 1, 7, leaf_rim[1])
    atlas.rect_on_face(lily_top_uv["up"], 13, 0, 1, 7, leaf_rim[1])
    atlas.rect_on_face(lily_top_uv["up"], 6, 1, 2, 6, stem[0])
    atlas.rect_on_face(lily_top_uv["up"], 2, 5, 4, 1, leaf[0])
    atlas.rect_on_face(lily_top_uv["up"], 8, 5, 4, 1, leaf[0])
    atlas.rect_on_face(lily_top_uv["up"], 3, 2, 2, 2, leaf[0])
    atlas.rect_on_face(lily_top_uv["up"], 9, 2, 2, 2, leaf[0])
    for wuv, edge_x, v_x in ((lily_fl_uv, 0, 5), (lily_fr_uv, 5, 0)):
        atlas.rect_on_face(wuv["up"], 0, 6, 6, 1, leaf_rim[1])
        atlas.rect_on_face(wuv["up"], edge_x, 0, 1, 7, leaf_rim[1])
        atlas.rect_on_face(wuv["up"], v_x, 0, 1, 7, leaf_rim[0])
        atlas.rect_on_face(wuv["up"], 2, 2, 2, 2, leaf[0])
        atlas.rect_on_face(wuv["up"], 1, 0, 4, 1, stem[0])
    lotus_outer_uv = atlas.paint_box(70, 0, (3, 2, 3), lotus, mode="solid")
    atlas.rect_on_face(lotus_outer_uv["up"], 1, 1, 1, 1, daisy_y[1])
    lotus_inner_uv = atlas.paint_box(84, 0, (2, 2, 2), lotus, mode="solid")
    atlas.rect_on_face(lotus_inner_uv["up"], 0, 0, 2, 2, lotus[0])

    daisy_pet_uv = atlas.paint_box(94, 0, (7, 1, 3), daisy_w, mode="solid")
    atlas.rect_on_face(daisy_pet_uv["up"], 0, 1, 7, 1, daisy_w[0])
    daisy_mid1_uv = atlas.paint_box(70, 6, (4, 1, 4), daisy_y, mode="solid")
    atlas.rect_on_face(daisy_mid1_uv["up"], 1, 1, 2, 2, daisy_y[0])
    atlas.rect_on_face(daisy_mid1_uv["up"], 0, 0, 1, 1, daisy_y[2])
    atlas.rect_on_face(daisy_mid1_uv["up"], 3, 3, 1, 1, daisy_y[2])
    daisy_mid2_uv = atlas.paint_box(88, 6, (2, 1, 2), daisy_y, mode="solid")
    atlas.rect_on_face(daisy_mid2_uv["up"], 0, 0, 2, 2, daisy_y[0])
    calyx_uv = atlas.paint_box(98, 6, (5, 1, 5), leaf, mode="solid")

    # --- Row B (y=19..40): Guitar & Cello ---
    gtr_low_uv = atlas.paint_box(0, 19, (6, 4, 2), spruce, mode="wood")
    gtr_up_uv = atlas.paint_box(17, 19, (5, 3, 2), spruce, mode="wood")
    gtr_waist_uv = atlas.paint_box(32, 19, (4, 2, 2), spruce, mode="wood")
    # Paint cream rosette ring, dark soundhole & strings on guitar front & back
    for fx in ("north", "south"):
        atlas.rect_on_face(gtr_low_uv[fx], 1, 0, 4, 4, spruce[1])
        atlas.rect_on_face(gtr_low_uv[fx], 2, 2, 2, 1, walnut[3])  # bridge base
        atlas.rect_on_face(gtr_low_uv[fx], 2, 0, 2, 1, cream[0])
        atlas.rect_on_face(gtr_up_uv[fx], 1, 1, 3, 2, cream[0])   # rosette ring
        atlas.rect_on_face(gtr_up_uv[fx], 2, 1, 1, 1, ebony[3])   # soundhole
        atlas.rect_on_face(gtr_up_uv[fx], 2, 0, 1, 1, cream[0])   # string line
        atlas.rect_on_face(gtr_waist_uv[fx], 1, 0, 2, 2, ebony[2])
        atlas.rect_on_face(gtr_waist_uv[fx], 1, 1, 1, 1, cream[1])
    gtr_neck_uv = atlas.paint_box(45, 19, (1, 7, 1), walnut, mode="solid")
    for fy in (1, 3, 5):
        atlas.rect_on_face(gtr_neck_uv["north"], 0, fy, 1, 1, cream[2])  # fret markers
        atlas.rect_on_face(gtr_neck_uv["south"], 0, fy, 1, 1, cream[2])
    gtr_head_uv = atlas.paint_box(50, 19, (2, 2, 1), walnut, mode="solid")
    gold_peg_uv = atlas.paint_box(57, 19, (3, 1, 1), gold, mode="solid")
    bridge_uv = atlas.paint_box(66, 19, (3, 1, 1), walnut, mode="solid")
    atlas.rect_on_face(bridge_uv["north"], 1, 0, 1, 1, cream[0])

    cel_low_uv = atlas.paint_box(0, 28, (6, 5, 3), mahogany, mode="wood")
    cel_up_uv = atlas.paint_box(19, 28, (5, 4, 3), mahogany, mode="wood")
    cel_waist_uv = atlas.paint_box(36, 28, (4, 3, 3), mahogany, mode="wood")
    for fx in ("north", "south"):
        atlas.rect_on_face(cel_low_uv[fx], 1, 1, 1, 3, ebony[2])   # F-hole L
        atlas.rect_on_face(cel_low_uv[fx], 4, 1, 1, 3, ebony[2])   # F-hole R
        atlas.rect_on_face(cel_low_uv[fx], 2, 1, 2, 1, cream[1])   # maple bridge
        atlas.rect_on_face(cel_low_uv[fx], 2, 3, 2, 2, ebony[1])   # tailpiece
        atlas.rect_on_face(cel_up_uv[fx], 2, 0, 1, 4, ebony[1])    # fingerboard run
        atlas.rect_on_face(cel_waist_uv[fx], 1, 0, 1, 3, mahogany[0])
        atlas.rect_on_face(cel_waist_uv[fx], 2, 0, 1, 3, ebony[2])
    cel_neck_uv = atlas.paint_box(51, 28, (1, 8, 1), ebony, mode="solid")
    cel_scroll_uv = atlas.paint_box(56, 28, (2, 2, 2), mahogany, mode="solid")
    atlas.rect_on_face(cel_scroll_uv["north"], 0, 0, 2, 1, gold[1])
    bow_uv = atlas.paint_box(65, 28, (10, 1, 1), walnut, mode="solid")
    atlas.rect_on_face(bow_uv["down"], 1, 0, 8, 1, cream[0])       # horsehair bottom
    atlas.rect_on_face(bow_uv["north"], 0, 0, 1, 1, ebony[1])
    atlas.rect_on_face(bow_uv["north"], 9, 0, 1, 1, cream[0])
    endpin_uv = atlas.paint_box(88, 28, (1, 3, 1), iron, mode="solid")
    tailpiece_uv = atlas.paint_box(93, 28, (2, 3, 1), ebony, mode="solid")

    # --- Row C (y=42..60): Bongos & Flute ---
    bongo_lg_uv = atlas.paint_box(0, 42, (5, 5, 5), walnut, mode="wood")
    bongo_sm_uv = atlas.paint_box(21, 42, (4, 4, 4), walnut, mode="wood")
    # Paint cream parchment drumheads & zigzag leather lacing!
    atlas.rect_on_face(bongo_lg_uv["up"], 0, 0, 5, 5, cream[1])
    atlas.rect_on_face(bongo_lg_uv["up"], 1, 1, 3, 3, cream[0])
    atlas.rect_on_face(bongo_sm_uv["up"], 0, 0, 4, 4, cream[1])
    atlas.rect_on_face(bongo_sm_uv["up"], 1, 1, 2, 2, cream[0])
    for buv, bw, bh in ((bongo_lg_uv, 5, 5), (bongo_sm_uv, 4, 4)):
        for fx in ("north", "east", "south", "west"):
            atlas.rect_on_face(buv[fx], 0, 0, bw, 1, walnut[3])  # rim shadow
            atlas.rect_on_face(buv[fx], 0, bh - 1, bw, 1, walnut[0])
            for lx in range(0, bw, 2):
                atlas.rect_on_face(buv[fx], lx, 1, 1, 1, cream[1])
            for lx in range(1, bw, 2):
                atlas.rect_on_face(buv[fx], lx, 2, 1, 1, cream[2])
    bongo_rim_lg_uv = atlas.paint_box(38, 42, (6, 1, 6), copper, mode="solid")
    atlas.rect_on_face(bongo_rim_lg_uv["up"], 1, 1, 4, 4, cream[0])
    bongo_rim_sm_uv = atlas.paint_box(63, 42, (5, 1, 5), copper, mode="solid")
    atlas.rect_on_face(bongo_rim_sm_uv["up"], 1, 1, 3, 3, cream[0])
    bongo_bar_uv = atlas.paint_box(84, 42, (2, 2, 2), walnut, mode="solid")

    flute_body_uv = atlas.paint_box(0, 54, (11, 1, 1), bamboo, mode="solid")
    for hx in (1, 4, 6, 9):  # well-spaced blowhole + finger holes so bamboo stays crisp & green
        atlas.rect_on_face(flute_body_uv["up"], hx, 0, 1, 1, ebony[2])
    for hx in (4, 6):
        atlas.rect_on_face(flute_body_uv["north"], hx, 0, 1, 1, ebony[2])
        atlas.rect_on_face(flute_body_uv["south"], hx, 0, 1, 1, ebony[2])
    flute_node_uv = atlas.paint_box(26, 54, (1, 2, 2), bamboo_rod, mode="solid")
    tassel_uv = atlas.paint_box(34, 54, (1, 3, 1), coral, mode="solid")
    tassel_knot_uv = atlas.paint_box(40, 54, (1, 1, 1), gold, mode="solid")

    # --- Row D (y=62..90): Fishing Rod, Watering Can, Amethyst Staff ---
    rod_uv = atlas.paint_box(0, 62, (1, 12, 1), bamboo_rod, mode="ring_tail")
    pin_blade_uv = atlas.paint_box(6, 62, (4, 4, 1), daisy_w, mode="solid")
    atlas.rect_on_face(pin_blade_uv["west"], 1, 1, 2, 2, daisy_w[0])
    atlas.rect_on_face(pin_blade_uv["east"], 1, 1, 2, 2, daisy_w[0])
    pin_hub_uv = atlas.paint_box(17, 62, (1, 1, 1), gold, mode="solid")
    line_uv = atlas.paint_box(22, 62, (1, 10, 1), cream, mode="solid")
    bob_top_uv = atlas.paint_box(27, 62, (2, 1, 2), bob_top, mode="solid")
    bob_bot_uv = atlas.paint_box(36, 62, (2, 2, 2), bob_bot, mode="solid")

    can_body_uv = atlas.paint_box(46, 62, (5, 5, 5), copper, mode="wood")
    for fx in ("north", "east", "south", "west"):
        atlas.rect_on_face(can_body_uv[fx], 0, 1, 5, 1, iron[2])  # iron hoop top
        atlas.rect_on_face(can_body_uv[fx], 0, 4, 5, 1, iron[2])  # iron hoop bottom
    can_water_uv = atlas.paint_box(67, 62, (4, 1, 4), water, mode="solid")
    atlas.rect_on_face(can_water_uv["up"], 1, 1, 2, 2, water[0])
    can_handle_uv = atlas.paint_box(84, 62, (1, 4, 1), walnut, mode="solid")
    can_spout_uv = atlas.paint_box(89, 62, (1, 1, 6), copper, mode="solid")
    can_rose_uv = atlas.paint_box(104, 62, (3, 3, 2), gold, mode="solid")
    # Sprinkler rose perforations
    for rx, ry in ((0, 0), (2, 0), (1, 1), (0, 2), (2, 2)):
        atlas.rect_on_face(can_rose_uv["north"], rx, ry, 1, 1, walnut[3])

    staff_uv = atlas.paint_box(0, 77, (1, 11, 1), walnut, mode="wood")
    staff_grip_uv = atlas.paint_box(6, 77, (2, 4, 2), copper, mode="solid")
    atlas.rect_on_face(staff_grip_uv["north"], 0, 1, 2, 1, walnut[3])
    atlas.rect_on_face(staff_grip_uv["north"], 0, 3, 2, 1, walnut[3])
    ferrule_uv = atlas.paint_box(15, 77, (3, 2, 3), gold, mode="solid")
    prong_uv = atlas.paint_box(28, 77, (1, 3, 1), gold, mode="solid")
    gem_main_uv = atlas.paint_box(34, 77, (3, 5, 3), amethyst, mode="solid")
    atlas.rect_on_face(gem_main_uv["up"], 0, 0, 3, 3, amethyst[0])
    atlas.rect_on_face(gem_main_uv["north"], 1, 0, 1, 2, amethyst[0])
    gem_side_uv = atlas.paint_box(48, 77, (2, 4, 2), amethyst, mode="solid")
    atlas.rect_on_face(gem_side_uv["up"], 0, 0, 2, 2, amethyst[0])

    save_entity_tex("ribbit_props", atlas)

    # 1. Acoustic Guitar (two-bout body, rosette, bridge, frets, headstock & gold pegs)
    export_rp_part("ribbit_inst_guitar", "ribbit_props", [
        cube("lower_bout", [5.0, 2.5, 7.0], [11.0, 6.5, 9.0], gtr_low_uv),
        cube("waist", [6.0, 6.2, 7.1], [10.0, 8.0, 8.9], gtr_waist_uv),
        cube("upper_bout", [5.5, 7.5, 7.0], [10.5, 10.5, 9.0], gtr_up_uv),
        cube("bridge", [6.5, 3.8, 6.6], [9.5, 4.4, 7.1], bridge_uv),
        cube("neck", [7.4, 10.3, 7.45], [8.6, 17.0, 8.55], gtr_neck_uv),
        cube("headstock", [7.0, 16.9, 7.35], [9.0, 19.2, 8.65], gtr_head_uv),
        cube("pegs_l", [6.2, 17.5, 7.6], [7.1, 18.0, 8.4], gold_peg_uv),
        cube("pegs_r", [8.9, 17.5, 7.6], [9.8, 18.0, 8.4], gold_peg_uv),
        cube("pegs_l2", [6.2, 18.4, 7.6], [7.1, 18.9, 8.4], gold_peg_uv),
        cube("pegs_r2", [8.9, 18.4, 7.6], [9.8, 18.9, 8.4], gold_peg_uv),
    ], (8, 8, 8), scale=0.92, tex_size=ps)

    # 2. Twin Conjoined Bongos (big + small drum, copper rims, cream laced drumheads, center bar)
    export_rp_part("ribbit_inst_bongo", "ribbit_props", [
        cube("drum_lg", [2.6, 4.0, 5.5], [7.6, 8.8, 10.5], bongo_lg_uv),
        cube("rim_lg", [2.2, 8.2, 5.1], [8.0, 9.1, 10.9], bongo_rim_lg_uv),
        cube("bridge_bar", [7.3, 5.5, 7.2], [9.4, 7.1, 8.8], bongo_bar_uv),
        cube("drum_sm", [9.1, 4.4, 6.0], [13.1, 8.4, 10.0], bongo_sm_uv),
        cube("rim_sm", [8.7, 7.9, 5.6], [13.5, 8.8, 10.4], bongo_rim_sm_uv),
    ], (8, 6.5, 8), scale=0.95, tex_size=ps)

    # 3. Bamboo Transverse Flute (segmented node rings + finger holes + coral tassel)
    export_rp_part("ribbit_inst_flute", "ribbit_props", [
        cube("flute", [2.5, 7.4, 7.4], [13.5, 8.6, 8.6], flute_body_uv),
        cube("node_1", [4.8, 7.25, 7.25], [5.4, 8.75, 8.75], flute_node_uv),
        cube("node_2", [8.6, 7.25, 7.25], [9.2, 8.75, 8.75], flute_node_uv),
        cube("node_3", [12.1, 7.25, 7.25], [12.7, 8.75, 8.75], flute_node_uv),
        cube("tassel_knot", [12.0, 6.6, 7.6], [12.8, 7.3, 8.4], tassel_knot_uv),
        cube("tassel_tail", [12.1, 4.0, 7.7], [12.7, 6.65, 8.3], tassel_uv),
    ], (8, 8, 8), scale=1.0, tex_size=ps)

    # 4. Rich Mahogany Cello (sculpted bouts, F-holes, maple bridge, endpin, scroll, diagonal bow)
    export_rp_part("ribbit_inst_cello", "ribbit_props", [
        cube("endpin", [7.6, -0.5, 7.6], [8.4, 2.2, 8.4], endpin_uv),
        cube("lower_bout", [4.6, 2.0, 6.7], [11.4, 6.8, 9.3], cel_low_uv),
        cube("waist", [5.8, 6.5, 6.8], [10.2, 8.8, 9.2], cel_waist_uv),
        cube("upper_bout", [5.2, 8.4, 6.7], [10.8, 12.0, 9.3], cel_up_uv),
        cube("tailpiece", [7.1, 2.6, 6.2], [8.9, 5.2, 6.8], tailpiece_uv),
        cube("bridge", [6.7, 5.3, 6.1], [9.3, 6.1, 6.8], bridge_uv),
        cube("neck", [7.35, 11.8, 7.35], [8.65, 19.2, 8.65], cel_neck_uv),
        cube("scroll", [7.0, 19.0, 7.0], [9.0, 21.0, 9.0], cel_scroll_uv),
        cube("bow", [2.6, 7.0, 5.3], [13.4, 7.75, 6.0], bow_uv,
             {"origin": [8.0, 7.35, 5.65], "axis": "z", "angle": -22.5}),
    ], (8, 8.5, 8), scale=0.88, tex_size=ps)

    # 5. Notched Green Lilypad Umbrella + Tiny Pink Lotus Bud
    export_rp_part("ribbit_umbrella", "ribbit_props", [
        cube("handle_base", [7.1, -2.5, 7.1], [8.9, 0.2, 8.9], stem_base_uv),
        cube("handle", [7.5, 0.0, 7.5], [8.5, 9.2, 8.5], stem_uv),
        cube("pad_back", [1.0, 9.0, 8.0], [15.0, 10.0, 15.0], lily_top_uv),
        cube("pad_fl", [1.0, 9.05, 1.0], [7.0, 10.05, 8.2], lily_fl_uv),
        cube("pad_fr", [9.0, 9.05, 1.0], [15.0, 10.05, 8.2], lily_fr_uv),
        cube("lotus_out", [9.2, 10.0, 9.2], [12.2, 11.4, 12.2], lotus_outer_uv),
        cube("lotus_in", [9.8, 10.9, 9.8], [11.6, 12.3, 11.6], lotus_inner_uv),
    ], (8, 5, 8), scale=1.05, tex_size=ps)

    # 6. 8-Petal White Daisy Umbrella (staggered Y = ZERO z-fighting + green calyx underneath)
    export_rp_part("ribbit_umbrella_daisy", "ribbit_props", [
        cube("handle", [7.5, -2.0, 7.5], [8.5, 9.1, 8.5], stem_uv),
        cube("calyx", [5.6, 8.4, 5.6], [10.4, 9.2, 10.4], calyx_uv),
        cube("pet_ew", [0.0, 9.15, 6.2], [16.0, 9.85, 9.8], daisy_pet_uv),
        cube("pet_ns", [6.2, 9.2, 0.0], [9.8, 9.9, 16.0], daisy_pet_uv),
        cube("pet_d1", [1.0, 8.95, 6.4], [15.0, 9.65, 9.6], daisy_pet_uv,
             {"origin": [8.0, 9.3, 8.0], "axis": "y", "angle": 45}),
        cube("pet_d2", [6.4, 9.0, 1.0], [9.6, 9.7, 15.0], daisy_pet_uv,
             {"origin": [8.0, 9.35, 8.0], "axis": "y", "angle": 45}),
        cube("mid_1", [5.7, 9.65, 5.7], [10.3, 10.55, 10.3], daisy_mid1_uv),
        cube("mid_2", [6.7, 10.4, 6.7], [9.3, 11.1, 9.3], daisy_mid2_uv),
    ], (8, 5, 8), scale=1.05, tex_size=ps)

    # 7. Striped Bamboo Fishing Rod + 4-Blade Paper Pinwheel + Reel + Two-Tone Bobber
    export_rp_part("ribbit_tool_rod", "ribbit_props", [
        cube("rod", [7.4, 4.0, 9.9], [8.6, 15.6, 11.1], rod_uv,
             {"origin": [8.0, 4.0, 10.5], "axis": "x", "angle": -45}),
        cube("reel", [7.1, 5.2, 8.0], [8.9, 6.6, 9.4], bongo_rim_sm_uv),
        # Crisp 4-blade diagonal white paper pinwheel at exact tip (8, 12.2, 2.3)
        cube("pin_blade_a", [8.7, 9.8, 1.55], [9.0, 14.6, 3.05], pin_blade_uv,
             {"origin": [8.85, 12.2, 2.3], "axis": "x", "angle": 45}),
        cube("pin_blade_b", [8.68, 11.45, -0.1], [8.98, 12.95, 4.7], pin_blade_uv,
             {"origin": [8.85, 12.2, 2.3], "axis": "x", "angle": 45}),
        cube("pin_hub", [8.55, 11.75, 1.85], [9.35, 12.65, 2.75], pin_hub_uv),
        cube("line", [7.8, 3.3, 2.1], [8.2, 12.2, 2.5], line_uv),
        cube("bob_top", [7.0, 2.6, 1.3], [9.0, 3.7, 3.3], bob_top_uv),
        cube("bob_bot", [7.0, 1.0, 1.3], [9.0, 2.6, 3.3], bob_bot_uv),
    ], (8, 6, 8), scale=0.95, tex_size=ps)

    # 8. Rustic Copper-and-Oak Watering Can (water rim, arched handles, upward spout, brass rose head)
    export_rp_part("ribbit_tool_can", "ribbit_props", [
        cube("body", [5.2, 4.0, 6.2], [10.8, 9.4, 11.8], can_body_uv),
        cube("water", [5.9, 9.05, 6.9], [10.1, 9.55, 11.1], can_water_uv),
        # Arched top carry handle
        cube("top_h_l", [5.2, 9.2, 8.4], [6.1, 12.0, 9.6], can_handle_uv),
        cube("top_h_r", [9.9, 9.2, 8.4], [10.8, 12.0, 9.6], can_handle_uv),
        cube("top_h_bar", [5.2, 11.6, 8.4], [10.8, 12.5, 9.6], can_handle_uv),
        # Back loop handle
        cube("back_h_top", [7.4, 8.2, 11.7], [8.6, 9.1, 13.8], can_handle_uv),
        cube("back_h_bot", [7.4, 4.8, 11.7], [8.6, 5.7, 13.8], can_handle_uv),
        cube("back_h_v", [7.4, 4.8, 13.3], [8.6, 9.1, 14.2], can_handle_uv),
        # Long UPWARD-angled copper spout (+22.5° lifts -Z upward!) + flared brass rose sprinkler head
        cube("spout", [7.4, 5.5, 1.0], [8.6, 6.7, 6.6], can_spout_uv,
             {"origin": [8.0, 6.1, 6.2], "axis": "x", "angle": 22.5}),
        cube("rose", [6.6, 6.7, 0.2], [9.4, 9.5, 2.0], can_rose_uv,
             {"origin": [8.0, 8.1, 1.4], "axis": "x", "angle": 22.5}),
    ], (8, 7.5, 8), scale=0.95, tex_size=ps)

    # 9. Gnarled Oak Sorcerer Staff (copper grip wrap, golden prongs, 3-crystal amethyst cluster)
    export_rp_part("ribbit_tool_staff", "ribbit_props", [
        cube("shaft", [7.4, 0.5, 7.4], [8.6, 11.8, 8.6], staff_uv),
        cube("grip", [7.2, 3.6, 7.2], [8.8, 7.0, 8.8], staff_grip_uv),
        cube("ferrule", [6.8, 11.4, 6.8], [9.2, 12.6, 9.2], ferrule_uv),
        cube("prong_l", [6.0, 12.3, 7.5], [6.9, 15.0, 8.5], prong_uv,
             {"origin": [6.9, 12.3, 8.0], "axis": "z", "angle": 22.5}),
        cube("prong_r", [9.1, 12.3, 7.5], [10.0, 15.0, 8.5], prong_uv,
             {"origin": [9.1, 12.3, 8.0], "axis": "z", "angle": -22.5}),
        cube("prong_f", [7.5, 12.3, 6.0], [8.5, 14.5, 6.9], prong_uv,
             {"origin": [8.0, 12.3, 6.9], "axis": "x", "angle": -22.5}),
        cube("prong_b", [7.5, 12.3, 9.1], [8.5, 14.5, 10.0], prong_uv,
             {"origin": [8.0, 12.3, 9.1], "axis": "x", "angle": 22.5}),
        cube("gem_main", [6.8, 12.5, 6.8], [9.2, 17.2, 9.2], gem_main_uv),
        cube("gem_l", [5.9, 12.8, 7.1], [7.3, 15.8, 8.5], gem_side_uv,
             {"origin": [6.9, 12.8, 7.8], "axis": "z", "angle": 22.5}),
        cube("gem_r", [8.7, 12.8, 7.3], [10.1, 15.6, 8.7], gem_side_uv,
             {"origin": [9.1, 12.8, 8.0], "axis": "z", "angle": -22.5}),
    ], (8, 8, 8), scale=0.92, tex_size=ps)


# ---------------------------------------------------------------------------
# 3B. WORLDGEN RIBBIT SWAMP VILLAGE (29x14x29 GZIP .nbt + MC 26.3 Worldgen)
# ---------------------------------------------------------------------------
TAG_END, TAG_BYTE, TAG_SHORT, TAG_INT, TAG_LONG, TAG_FLOAT, TAG_DOUBLE, TAG_STRING, TAG_LIST, TAG_COMPOUND = 0, 1, 2, 3, 4, 5, 6, 8, 9, 10


def _nbt_str(s: str) -> bytes:
    b = s.encode("utf-8")
    return struct.pack(">H", len(b)) + b


def _nbt_payload(tt: int, v: Any) -> bytes:
    if tt == TAG_BYTE: return struct.pack(">b", v)
    if tt == TAG_SHORT: return struct.pack(">h", v)
    if tt == TAG_INT: return struct.pack(">i", v)
    if tt == TAG_LONG: return struct.pack(">q", v)
    if tt == TAG_FLOAT: return struct.pack(">f", v)
    if tt == TAG_DOUBLE: return struct.pack(">d", v)
    if tt == TAG_STRING: return _nbt_str(v)
    if tt == TAG_LIST:
        et, items = v
        buf = bytearray(struct.pack(">bi", et, len(items)))
        for it in items:
            buf.extend(_nbt_payload(et, it))
        return bytes(buf)
    if tt == TAG_COMPOUND:
        buf = bytearray()
        for k, (ctt, cv) in v.items():
            buf.append(ctt)
            buf.extend(_nbt_str(k))
            buf.extend(_nbt_payload(ctt, cv))
        buf.append(TAG_END)
        return bytes(buf)
    raise ValueError(f"Unsupported NBT tag: {tt}")


def build_ribbit_swamp_village() -> None:
    W, H, D = 29, 14, 29
    palette: list[tuple[str, dict[str, str]]] = []
    pal_idx: dict[tuple[str, tuple[tuple[str, str], ...]], int] = {}
    blocks: dict[tuple[int, int, int], int] = {}

    def sid(name: str, props: dict[str, str] | None = None) -> int:
        p = props or {}
        key = (name, tuple(sorted(p.items())))
        if key not in pal_idx:
            pal_idx[key] = len(palette)
            palette.append((name, p))
        return pal_idx[key]

    def put(x: int, y: int, z: int, name: str, props: dict[str, str] | None = None) -> None:
        if 0 <= x < W and 0 <= y < H and 0 <= z < D:
            blocks[(x, y, z)] = sid(name, props)

    def fill(x1: int, y1: int, z1: int, x2: int, y2: int, z2: int, name: str, props: dict[str, str] | None = None) -> None:
        for x in range(min(x1, x2), max(x1, x2) + 1):
            for y in range(min(y1, y2), max(y1, y2) + 1):
                for z in range(min(z1, z2), max(z1, z2) + 1):
                    put(x, y, z, name, props)

    # 1. Swamp island base (mud, grass, moss, central shallow Lilypad Music Pond)
    cx, cz = 14, 14
    for x in range(W):
        for z in range(D):
            dist = ((x - cx) ** 2 + (z - cz) ** 2) ** 0.5
            if dist <= 13.5:
                put(x, 0, z, "minecraft:mud")
                if dist <= 4.3:
                    put(x, 1, z, "minecraft:water")
                    if (x + z) % 5 == 0 and dist >= 1.5:
                        put(x, 2, z, "minecraft:lily_pad")
                elif (x * 7 + z * 11) % 6 == 0:
                    put(x, 1, z, "minecraft:coarse_dirt")
                elif (x * 3 + z * 5) % 5 == 0:
                    put(x, 1, z, "minecraft:moss_block")
                else:
                    put(x, 1, z, "minecraft:grass_block")
                    if (x * 13 + z * 17) % 19 == 0 and dist > 6.5:
                        put(x, 2, z, "minecraft:red_mushroom")

    # 2. Wooden boardwalk ring & fishing pier
    fill(9, 1, 14, 19, 1, 14, "minecraft:oak_planks")
    fill(14, 1, 9, 14, 1, 19, "minecraft:oak_planks")
    for x in (9, 19):
        for z in (12, 13, 14, 15, 16):
            put(x, 1, z, "minecraft:spruce_planks")
    for z in (9, 19):
        for x in (12, 13, 14, 15, 16):
            put(x, 1, z, "minecraft:spruce_planks")
    # Cozy bridge lanterns
    for lx, lz in ((10, 10), (18, 10), (10, 18), (18, 18)):
        put(lx, 2, lz, "minecraft:oak_fence")
        put(lx, 3, lz, "minecraft:oak_fence")
        put(lx, 4, lz, "minecraft:lantern")

    # 3. Build 3 elevated cozy swamp huts (birch + oak + mossy roofs inspired by Screenshots 1 & 5)
    def hut(ox: int, oz: int, door_dir: str, roof_mat: str, decor: str) -> None:
        # Oak log stilts
        for sx in (ox, ox + 6):
            for sz in (oz, oz + 6):
                put(sx, 1, sz, "minecraft:oak_log")
                put(sx, 2, sz, "minecraft:oak_log")
                put(sx, 3, sz, "minecraft:oak_log")
                put(sx, 4, sz, "minecraft:oak_log")
                put(sx, 5, sz, "minecraft:oak_log")
        # Floor deck
        fill(ox, 2, oz, ox + 6, 2, oz + 6, "minecraft:oak_planks")
        # Walls (birch + moss patchwork!)
        for y in (3, 4, 5):
            for i in range(1, 6):
                wmat = "minecraft:birch_planks" if (i + y) % 3 != 0 else "minecraft:stripped_birch_wood"
                put(ox + i, y, oz, wmat)
                put(ox + i, y, oz + 6, wmat)
                put(ox, y, oz + i, wmat)
                put(ox + 6, y, oz + i, wmat)
        # Interior air
        fill(ox + 1, 3, oz + 1, ox + 5, 5, oz + 5, "minecraft:air")
        # Doorway facing center plaza
        if door_dir == "s":
            put(ox + 3, 3, oz + 6, "minecraft:air")
            put(ox + 3, 4, oz + 6, "minecraft:air")
        elif door_dir == "n":
            put(ox + 3, 3, oz, "minecraft:air")
            put(ox + 3, 4, oz, "minecraft:air")
        elif door_dir == "e":
            put(ox + 6, 3, oz + 3, "minecraft:air")
            put(ox + 6, 4, oz + 3, "minecraft:air")
        elif door_dir == "w":
            put(ox, 3, oz + 3, "minecraft:air")
            put(ox, 4, oz + 3, "minecraft:air")
        # Pitched mossy roof
        fill(ox - 1, 6, oz - 1, ox + 7, 6, oz + 7, roof_mat)
        fill(ox, 7, oz, ox + 6, 7, oz + 6, "minecraft:moss_block")
        fill(ox + 1, 8, oz + 1, ox + 5, 8, oz + 5, "minecraft:spruce_planks")
        fill(ox + 2, 9, oz + 2, ox + 4, 9, oz + 4, "minecraft:moss_block")
        put(ox + 3, 10, oz + 3, "minecraft:lantern")
        # Interior props by profession theme
        put(ox + 1, 3, oz + 1, "minecraft:crafting_table")
        put(ox + 5, 3, oz + 1, "minecraft:barrel")
        if decor == "merchant":
            put(ox + 5, 3, oz + 5, "minecraft:chest")
            put(ox + 3, 5, oz + 3, "minecraft:lantern")
        elif decor == "sorcerer":
            put(ox + 5, 3, oz + 5, "minecraft:cauldron")
            put(ox + 1, 3, oz + 5, "minecraft:amethyst_block")
            put(ox + 1, 4, oz + 5, "minecraft:amethyst_cluster")
        elif decor == "gardener":
            put(ox + 5, 3, oz + 5, "minecraft:composter")
            put(ox + 1, 3, oz + 5, "minecraft:flower_pot")

    hut(3, 3, "s", "minecraft:oak_planks", "merchant")     # NW Merchant Hut
    hut(19, 3, "s", "minecraft:spruce_planks", "sorcerer")  # NE Sorcerer Hut
    hut(3, 19, "n", "minecraft:oak_planks", "gardener")     # SW Gardener Hut

    # 4. SE Cozy Fenced Crop Garden for Gardener
    fill(19, 1, 19, 24, 1, 24, "minecraft:farmland", {"moisture": "7"})
    put(21, 1, 21, "minecraft:water")
    put(22, 1, 21, "minecraft:water")
    for x in range(19, 25):
        for z in range(19, 25):
            if (x, z) not in ((21, 21), (22, 21)):
                crop = "minecraft:wheat" if (x + z) % 2 == 0 else "minecraft:carrots"
                put(x, 2, z, crop, {"age": "3"})
    for x in range(18, 26):
        put(x, 2, 18, "minecraft:oak_fence")
        put(x, 2, 25, "minecraft:oak_fence")
    for z in range(18, 26):
        put(18, 2, z, "minecraft:oak_fence")
        put(25, 2, z, "minecraft:oak_fence")
    put(18, 2, 21, "minecraft:oak_fence_gate")

    # Convert to GZIP NBT format
    nbt_palette = []
    for name, props in palette:
        entry: dict[str, Any] = {"Name": (TAG_STRING, name)}
        if props:
            entry["Properties"] = (TAG_COMPOUND, {k: (TAG_STRING, v) for k, v in props.items()})
        nbt_palette.append(entry)

    nbt_blocks = [{"pos": (TAG_LIST, (TAG_INT, [x, y, z])), "state": (TAG_INT, state)} for (x, y, z), state in sorted(blocks.items())]
    nbt_entities = [{
        "blockPos": (TAG_LIST, (TAG_INT, [cx, 2, cz])),
        "pos": (TAG_LIST, (TAG_DOUBLE, [cx + 0.5, 2.0, cz + 0.5])),
        "nbt": (TAG_COMPOUND, {
            "id": (TAG_STRING, "minecraft:marker"),
            "Tags": (TAG_LIST, (TAG_STRING, ["tm.marker", "tm.ribbit_village_hub", "smithed.entity"])),
        }),
    }]
    root = {
        "DataVersion": (TAG_INT, 3463),
        "size": (TAG_LIST, (TAG_INT, [W, H, D])),
        "palette": (TAG_LIST, (TAG_COMPOUND, nbt_palette)),
        "blocks": (TAG_LIST, (TAG_COMPOUND, nbt_blocks)),
        "entities": (TAG_LIST, (TAG_COMPOUND, nbt_entities)),
    }
    nbt_path = DP / "structure" / "ribbit_swamp_village.nbt"
    nbt_path.parent.mkdir(parents=True, exist_ok=True)
    raw = bytes([TAG_COMPOUND]) + _nbt_str("") + _nbt_payload(TAG_COMPOUND, root)
    with gzip.open(nbt_path, "wb") as f:
        f.write(raw)

    # 4 MC 26.3 Worldgen JSONs
    write_json(DP / "tags" / "worldgen" / "biome" / "has_structure" / "ribbit_swamp_village.json", {
        "replace": False,
        "values": [
            "minecraft:swamp",
            "minecraft:mangrove_swamp",
            {"id": "terralith:orchid_swamp", "required": False},
        ],
    })
    write_json(DP / "worldgen" / "template_pool" / "ribbit_swamp_village.json", {
        "name": f"{NS}:ribbit_swamp_village",
        "fallback": "minecraft:empty",
        "elements": [{
            "weight": 1,
            "element": {
                "location": f"{NS}:ribbit_swamp_village",
                "processors": "minecraft:empty",
                "projection": "rigid",
                "element_type": "minecraft:single_pool_element",
            },
        }],
    })
    write_json(DP / "worldgen" / "structure" / "ribbit_swamp_village.json", {
        "type": "minecraft:jigsaw",
        "biomes": f"#{NS}:has_structure/ribbit_swamp_village",
        "spawn_overrides": {},
        "start_pool": f"{NS}:ribbit_swamp_village",
        "size": 1,
        "step": "surface_structures",
        "terrain_adaptation": "beard_thin",
        "start_height": {"absolute": -1},
        "project_start_to_heightmap": "WORLD_SURFACE_WG",
        "max_distance_from_center": 48,
        "use_expansion_hack": False,
    })
    write_json(DP / "worldgen" / "structure_set" / "ribbit_swamp_village.json", {
        "structures": [{"structure": f"{NS}:ribbit_swamp_village", "weight": 1}],
        "placement": {
            "type": "minecraft:random_spread",
            "spacing": 28,
            "separation": 12,
            "salt": 51847293,
        },
    })


# ---------------------------------------------------------------------------
# 4. CUSTOM ITEM ICONS, EQUIPMENT & LOOT TABLES
# ---------------------------------------------------------------------------
def paint_16(rows: list[str], palette: dict[str, tuple[int, int, int, int]]) -> Image.Image:
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = im.load()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in palette:
                px[x, y] = palette[ch]
    return im


def build_items_and_frontier_cap() -> None:
    tex_dir = RP / "textures" / "item" / "wildlife"
    tex_dir.mkdir(parents=True, exist_ok=True)

    # 1. Raccoon Tail (Vanilla MC 16x16 Jappa-style — crisp alternating fur rings)
    paint_16([
        "................",
        "..........OOO...",
        "........OODDDDO.",
        ".......OODddddO.",
        ".......OLLgLLDO.",
        "......OGLLgGGO..",
        "......ODddddDO..",
        ".....ODDDDDDO...",
        ".....OgLLLgGO...",
        "....OLLggGGO....",
        "...OdddDDDO.....",
        "..ODDDddOO......",
        ".OgLLgOO........",
        ".OLgOO..........",
        "..OO............",
        "................",
    ], {
        "O": (23, 21, 22, 255), "D": (44, 41, 40, 255),
        "d": (74, 70, 68, 255), "G": (124, 119, 112, 255),
        "g": (172, 166, 158, 255), "L": (226, 222, 214, 255),
    }).save(tex_dir / "raccoon_tail.png")

    # 2. Crow Feather (Vanilla MC 16x16 Jappa-style)
    paint_16([
        "................",
        "...........OOO..",
        ".........OObbBO.",
        "........ObbIBbO.",
        ".......ObILbBBO.",
        "......ObIbbBBO..",
        "......OObIbBO...",
        ".....ObLbbBBO...",
        "....ObIbbBBO....",
        "....ObBbbBO.....",
        "...ObBbbBO......",
        "...OqbBBO.......",
        "..OqQOOO........",
        ".OqQO...........",
        ".OQQO...........",
        "..OO............",
    ], {
        "O": (15, 15, 24, 255), "B": (30, 33, 50, 255),
        "b": (48, 52, 78, 255), "I": (78, 72, 148, 255),
        "L": (124, 120, 218, 255), "q": (164, 160, 152, 255),
        "Q": (226, 222, 208, 255),
    }).save(tex_dir / "crow_feather.png")

    # 3. Frontier Cap (Vanilla MC 16x16 Jappa-style — crisp brim separation)
    paint_16([
        "................",
        "....OOOOOOO.....",
        "...OOHHhbbOO....",
        "..OHhHbbbbbBO...",
        "..OhbbbbbbbBO...",
        ".OOTTTTttttTBO..",
        ".OTBbbbbbbbBBO..",
        ".OBBbbbbbbbBBO..",
        "..OOBBDDDDDBBO..",
        "....OOOOOOgGO...",
        "..........OLgO..",
        ".........OddDO..",
        ".........OLggO..",
        "........OddDO...",
        "........OOOO....",
        "................",
    ], {
        "O": (34, 22, 16, 255), "H": (184, 134, 86, 255),
        "h": (154, 106, 64, 255), "b": (120, 78, 46, 255),
        "B": (86, 54, 32, 255), "T": (164, 118, 74, 255),
        "t": (128, 86, 50, 255), "D": (50, 32, 22, 255),
        "d": (62, 58, 56, 255), "G": (128, 124, 118, 255),
        "g": (170, 166, 158, 255), "L": (218, 214, 206, 255),
    }).save(tex_dir / "frontier_cap.png")

    # 4. Ribbit Maraca (Vanilla MC 16x16 Jappa-style)
    paint_16([
        "................",
        "........OOOOO...",
        ".......OGgYYWO..",
        "......OGYRRYYWO.",
        "......OYRgGGYRO.",
        ".....OGYRGgGYRO.",
        ".....OYRRYYGggO.",
        ".....OGgGYRRGgO.",
        "......OwwGggGO..",
        ".....OwwWwwwOO..",
        "....OwWWwOOO....",
        "...OwWWwO.......",
        "..OwWWwO........",
        ".OwWWwO.........",
        ".OwwwO..........",
        "..OOO...........",
    ], {
        "O": (58, 32, 20, 255), "W": (196, 136, 76, 255),
        "w": (146, 92, 46, 255), "G": (76, 196, 112, 255),
        "g": (44, 142, 78, 255), "Y": (248, 206, 68, 255),
        "R": (226, 88, 72, 255),
    }).save(tex_dir / "ribbit_maraca.png")

    for iid in ("raccoon_tail", "crow_feather", "frontier_cap", "ribbit_maraca"):
        write_json(RP / "models" / "item" / "wildlife" / f"{iid}.json", {
            "parent": "minecraft:item/generated",
            "textures": {"layer0": f"{NS}:item/wildlife/{iid}"},
        })
        write_json(RP / "items" / "wildlife" / f"{iid}.json", {
            "model": {"type": "minecraft:model", "model": f"{NS}:item/wildlife/{iid}"},
        })

    # Native MC 26.3 equipment/frontier_cap.json + 64x32 armor texture
    write_json(RP / "equipment" / "frontier_cap.json", {
        "layers": {"humanoid": [{"texture": f"{NS}:frontier_cap"}]}
    })
    hum_dir = RP / "textures" / "entity" / "equipment" / "humanoid"
    hum_dir.mkdir(parents=True, exist_ok=True)
    cap_tex = Image.new("RGBA", (64, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(cap_tex)
    fur_mid, fur_dk, fur_hi = (128, 98, 72, 255), (74, 56, 42, 255), (176, 152, 128, 255)
    d.rectangle([8, 0, 23, 7], fill=fur_mid, outline=fur_dk)
    d.rectangle([0, 8, 31, 12], fill=fur_mid, outline=fur_dk)
    d.line([0, 11, 31, 11], fill=fur_hi)
    d.rectangle([26, 10, 29, 15], fill=(42, 36, 34, 255))
    d.line([26, 11, 29, 11], fill=(196, 186, 174, 255))
    d.line([26, 13, 29, 13], fill=(196, 186, 174, 255))
    cap_tex.save(hum_dir / "frontier_cap.png")

    # Clean out obsolete 1-piece pose JSONs so RP stays lean
    for old_pose in ("raccoon_idle", "raccoon_wash", "seagull_idle", "seagull_fly", "crow_idle", "crow_fly"):
        for sub in ("models", "items"):
            p = RP / sub / "entity" / "wildlife" / f"{old_pose}.json"
            if p.exists():
                p.unlink()

    # 4 Canonical MC 26.3 Loot Tables
    write_json(DP / "loot_table" / "item" / "wildlife" / "raccoon_tail.json", {
        "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:flint", "modifier": [
            {"type": "minecraft:set_components", "components": {
                "minecraft:item_name": {"text": "Đuôi Gấu Mèo (Raccoon Tail)", "color": "#CBD5E1", "bold": True},
                "minecraft:item_model": f"{NS}:wildlife/raccoon_tail",
                "minecraft:rarity": "uncommon",
                "minecraft:custom_data": {f"{NS}:item": "raccoon_tail"},
                "minecraft:lore": [
                    {"text": "Quirky Wildlife • Chiến Lợi Phẩm Gấu Mèo", "color": "gold", "italic": False},
                    {"text": "✦ Cầm kèm Mũ Da chuột phải vào Gấu Mèo đã thuần hóa để dệt Mũ Lông Gấu Mèo (+8% Tốc Chạy).", "color": "#CBD5E1", "italic": False},
                ],
            }}
        ]}]}]
    })
    write_json(DP / "loot_table" / "item" / "wildlife" / "crow_feather.json", {
        "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:flint", "modifier": [
            {"type": "minecraft:set_components", "components": {
                "minecraft:item_name": {"text": "Lông Quạ Đen (Crow Feather)", "color": "#818CF8", "bold": True},
                "minecraft:item_model": f"{NS}:wildlife/crow_feather",
                "minecraft:rarity": "uncommon",
                "minecraft:custom_data": {f"{NS}:item": "crow_feather"},
                "minecraft:lore": [
                    {"text": "Quirky Wildlife • Chiến Lợi Phẩm Quạ Đen", "color": "gold", "italic": False},
                    {"text": "✦ Tặng Quạ Đen đã thuần hóa để nhận 60s Nhìn Đêm + Tốc Chạy I.", "color": "#818CF8", "italic": False},
                ],
            }}
        ]}]}]
    })
    write_json(DP / "loot_table" / "item" / "wildlife" / "frontier_cap.json", {
        "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:iron_helmet", "modifier": [
            {"type": "minecraft:set_components", "components": {
                "minecraft:item_name": {"text": "Mũ Lông Gấu Mèo (Frontier Cap)", "color": "#FDE047", "bold": True},
                "minecraft:item_model": f"{NS}:wildlife/frontier_cap",
                "minecraft:max_stack_size": 1,
                "minecraft:rarity": "rare",
                "minecraft:equippable": {"slot": "head", "asset_id": f"{NS}:frontier_cap"},
                "minecraft:custom_data": {f"{NS}:item": "frontier_cap"},
            }},
            {"type": "minecraft:set_lore", "entity": "this", "mode": "replace_all", "lore": [
                {"text": "Quirky Wildlife • Cổ Điển Alex's Mobs", "color": "gold", "italic": False},
                {"text": "✦ +8% Tốc độ di chuyển • Dệt từ Mũ Da + Đuôi Gấu Mèo.", "color": "#FDE047", "italic": False},
            ]},
            {"type": "minecraft:set_attributes", "modifiers": [
                {"id": f"{NS}:frontier_cap_armor", "attribute": "minecraft:armor", "amount": 2.0, "operation": "add_value", "slot": "head"},
                {"id": f"{NS}:frontier_cap_speed", "attribute": "minecraft:movement_speed", "amount": 0.08, "operation": "add_multiplied_base", "slot": "head"},
            ]},
        ]}]}]
    })
    write_json(DP / "loot_table" / "item" / "wildlife" / "ribbit_maraca.json", {
        "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:flint", "modifier": [
            {"type": "minecraft:set_components", "components": {
                "minecraft:item_name": {"text": "Xúc Xắc Nhạc Ếch (Maraca)", "color": "#4ADE80", "bold": True},
                "minecraft:item_model": f"{NS}:wildlife/ribbit_maraca",
                "minecraft:max_stack_size": 1,
                "minecraft:rarity": "rare",
                "minecraft:use_cooldown": {"seconds": 0.4, "cooldown_group": f"{NS}:ribbit_maraca"},
                "minecraft:custom_data": {f"{NS}:item": "ribbit_maraca"},
                "minecraft:lore": [
                    {"text": "Ribbits • Nhạc Cụ Đầm Lầy", "color": "gold", "italic": False},
                    {"text": "✦ Chuột Phải lắc Maraca để gọi Ếch Nhạc Công (Nitwit) quanh 16b mở Ban Nhạc hòa tấu!", "color": "#4ADE80", "italic": False},
                    {"text": "Mua từ Ếch Thương Nhân bằng 3 Amethyst Shard.", "color": "gray", "italic": True},
                ],
            }}
        ]}]}]
    })


def main() -> int:
    build_raccoon()
    build_seagull()
    build_crow()
    build_ribbits()
    build_ribbit_swamp_village()
    build_items_and_frontier_cap()
    print("[WILDLIFE+RIBBITS] Built 8 .bbmodel archives (~90% Ribbits redesign), articulated parts, Lilypad+Daisy umbrellas, 29x14x29 ribbit_swamp_village.nbt & worldgen JSONs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
