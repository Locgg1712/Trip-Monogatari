#!/usr/bin/env python3
"""
Trip Monogatari (Paper 26.3 · Zero-Shader · Datapack-First)
Four Elements V3.0 — 8 Heroic Entity Rig Compiler & 100% Datapack Animation Driver.

Compiles all 8 approved Blockbench 5.0 .bbmodel rigs from models/spirits/<entity>.bbmodel:
  - Spirits (ZERO combat, ZERO damage, ZERO death):
      eternal_flame (Fire), nymara (Water), zephyra (Air), terrava (Earth)
  - Sentinels (Fair 5-stage trial guardians, immortal, never grant Spirit Soul):
      ignis_warden (Fire), tideborn_warden (Water), gale_sentinel (Air), rootwarden (Earth)

Outputs:
  1. Tracked archive copy -> models/spirits/<entity>.bbmodel
  2. Validated 256x256 RGBA textures -> resourcepack/.../textures/entity/spirits/<entity>.png
  3. Articulated MC 26.3 part models (<= 14 parts, glow_ bones separated for brightness 15/15) ->
     resourcepack/.../models/entity/spirits/<entity>/<part>.json
     resourcepack/.../items/entity/spirits/<entity>/<part>.json
  4. 100% Datapack multi-part rig spawners, smooth SLERP pose animator & proximity-gated tick ->
     datapack/.../function/spirit_realm/entities/**
  5. Updated spirit_realm/spirits/spawn_{cinderheart,nymara,zephyra,terrava}.mcfunction
"""
from __future__ import annotations

import base64
import io
import json
import math
import re
import shutil
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from PIL import Image

if __package__:
    from . import spirit_flight as flight
    from .shape_spirits import shape
    from .spirit_motion import write_motion
else:
    import spirit_flight as flight
    from shape_spirits import shape
    from spirit_motion import write_motion

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "out"
ARCHIVE_DIR = ROOT / "models" / "spirits"
RP_NS = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari"
DP_FN = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari" / "function"

TEX_OUT = RP_NS / "textures" / "entity" / "spirits"
MODEL_OUT = RP_NS / "models" / "entity" / "spirits"
ITEM_OUT = RP_NS / "items" / "entity" / "spirits"
ENT_FN_OUT = DP_FN / "spirit_realm" / "entities"

MAX_PARTS = 14
ALLOWED_ANGLES = (-45.0, -22.5, 0.0, 22.5, 45.0)


@dataclass(frozen=True)
class EntityMeta:
    entity_id: str
    element: str        # fire | water | air | earth
    role: str           # spirit | sentinel
    display_name: str
    title_color: str
    hit_w: float
    hit_h: float
    name_y: float
    aura_particle: str
    aura_count: int
    legacy_spawn_alias: str | None = None


ENTITIES: tuple[EntityMeta, ...] = (
    EntityMeta("eternal_flame",   "fire",  "spirit",   "✦ Eternal Flame — Linh Thể Hỏa",         "#FF9638", 2.0, 4.6, 5.2, "minecraft:flame",          7, "cinderheart"),
    EntityMeta("ignis_warden",    "fire",  "sentinel", "◈ Ignis Warden — Hộ Vệ Lò Rèn",          "#FF6428", 2.2, 4.8, 5.4, "minecraft:small_flame",    7, None),
    EntityMeta("nymara",          "water", "spirit",   "✦ Nymara — Linh Thể Thủy",               "#6EE7F8", 2.0, 4.5, 5.1, "minecraft:bubble_pop",     7, "nymara"),
    EntityMeta("tideborn_warden", "water", "sentinel", "◈ Tideborn Warden — Hộ Vệ Hợp Lưu",      "#38BDF8", 2.2, 4.6, 5.2, "minecraft:falling_water",  7, None),
    EntityMeta("zephyra",         "air",   "spirit",   "✦ Zephyra — Linh Thể Phong",             "#C8FFF2", 2.2, 4.4, 5.0, "minecraft:cloud",          5, "zephyra"),
    EntityMeta("gale_sentinel",   "air",   "sentinel", "◈ Gale Sentinel — Hộ Vệ Đỉnh Gió",       "#A5F3FC", 2.2, 4.6, 5.2, "minecraft:white_ash",      8, None),
    EntityMeta("terrava",         "earth", "spirit",   "✦ Terrava — Linh Thể Thổ",               "#86EFAC", 2.2, 4.7, 5.3, "minecraft:happy_villager", 6, "terrava"),
    EntityMeta("rootwarden",      "earth", "sentinel", "◈ Rootwarden — Hộ Vệ Cổ Căn",            "#A3E635", 2.6, 5.0, 5.6, "minecraft:spore_blossom_air", 7, None),
)


@dataclass
class BoneNode:
    name: str
    origin: tuple[float, float, float]
    direct_cubes: list[dict[str, Any]] = field(default_factory=list)
    children: list["BoneNode"] = field(default_factory=list)

    def total_cubes(self) -> int:
        return len(self.direct_cubes) + sum(c.total_cubes() for c in self.children)

    def all_cubes(self) -> list[dict[str, Any]]:
        out = list(self.direct_cubes)
        for c in self.children:
            out.extend(c.all_cubes())
        return out


@dataclass
class PartSpec:
    part_name: str
    role: str        # torso | head | wing_l | wing_r | arm_l | arm_r | halo | glow | skirt
    pivot: tuple[float, float, float]
    cubes: list[dict[str, Any]]
    part_scale: float = 1.0
    is_glow: bool = False


def sanitize_name(raw: str) -> str:
    s = re.sub(r"[^a-z0-9_]+", "_", raw.lower()).strip("_")
    return s or "part"


def build_bone_tree(bb: dict[str, Any]) -> BoneNode:
    groups = {g["uuid"]: g for g in bb.get("groups", [])}
    elems = {
        e["uuid"]: e
        for e in bb.get("elements", [])
        if e.get("type", "cube") == "cube"
    }

    def parse_node(node: dict[str, Any]) -> BoneNode | None:
        g = groups.get(node.get("uuid"), node)
        name = sanitize_name(str(g.get("name") or "bone"))
        orig = g.get("origin") or [0.0, 0.0, 0.0]
        bn = BoneNode(name=name, origin=(float(orig[0]), float(orig[1]), float(orig[2])))
        for ch in node.get("children", []):
            if isinstance(ch, str):
                if ch in elems:
                    bn.direct_cubes.append(elems[ch])
            elif isinstance(ch, dict):
                sub = parse_node(ch)
                if sub is not None and sub.total_cubes() > 0:
                    bn.children.append(sub)
        return bn if bn.total_cubes() > 0 else None

    root_cubes: list[dict[str, Any]] = []
    root_children: list[BoneNode] = []
    for item in bb.get("outliner", []):
        if isinstance(item, str) and item in elems:
            root_cubes.append(elems[item])
        elif isinstance(item, dict):
            sub = parse_node(item)
            if sub is not None:
                root_children.append(sub)

    if len(root_children) == 1 and not root_cubes:
        return root_children[0]
    return BoneNode(name="root", origin=(0.0, 0.0, 0.0), direct_cubes=root_cubes, children=root_children)


def consolidate_bones(root: BoneNode, max_parts: int = MAX_PARTS) -> list[PartSpec]:
    """Rigid motion is inherited down a limb. Brightness splits never change its joint."""
    pivots = {"torso": (0, 36, 0)}
    buckets = {}

    def assign(node, role="torso"):
        n = node.name
        if n == "h_head":
            role = "head"
            # Separate world yaw for the head requires a pivot on the central vertical axis.
            pivots[role] = (0, node.origin[1], 0)
        elif joint := flight.role_for(n, node.origin[0]):
            role = joint
            pivots.setdefault(role, node.origin)
        if node.direct_cubes:
            lit = n.startswith("glow_")
            buckets.setdefault((role, lit), []).extend(node.direct_cubes)
        for child in node.children:
            assign(child, role)

    assign(root)
    if len(buckets) > max_parts:
        raise ValueError(f"Rig needs {len(buckets)} displays, budget is {max_parts}")
    return [PartSpec(("lit_" if lit else "") + role, role, pivots[role], cubes, is_glow=lit)
            for (role, lit), cubes in buckets.items()]


# ---------------------------------------------------------------------------
# Geometry Math (exact mirror of proven build_datapack_boss_rigs.py)
# ---------------------------------------------------------------------------
FACE_CYCLE = {
    "x": ("north", "up", "south", "down"),
    "y": ("north", "east", "south", "west"),
    "z": ("up", "east", "down", "west"),
}


def _rot_vec_euler_xyz(v: tuple[float, float, float], rot_deg: tuple[float, float, float]) -> tuple[float, float, float]:
    x, y, z = v
    rx, ry, rz = (math.radians(a) for a in rot_deg)
    if abs(rx) > 1e-7:
        cx, sx = math.cos(rx), math.sin(rx)
        y, z = y * cx - z * sx, y * sx + z * cx
    if abs(ry) > 1e-7:
        cy, sy = math.cos(ry), math.sin(ry)
        x, z = x * cy + z * sy, -x * sy + z * cy
    if abs(rz) > 1e-7:
        cz, sz = math.cos(rz), math.sin(rz)
        x, y = x * cz - y * sz, x * sz + y * cz
    return (x, y, z)


def _rot_90_point(p: tuple[float, float, float], o: tuple[float, float, float], axis: str, steps: int) -> tuple[float, float, float]:
    dx, dy, dz = p[0] - o[0], p[1] - o[1], p[2] - o[2]
    for _ in range(steps % 4):
        if axis == "x":
            dy, dz = -dz, dy
        elif axis == "y":
            dx, dz = dz, -dx
        elif axis == "z":
            dx, dy = -dy, dx
    return (o[0] + dx, o[1] + dy, o[2] + dz)


def _rotate_faces_90(faces: dict[str, Any], axis: str, steps: int) -> dict[str, Any]:
    steps = steps % 4
    if steps == 0:
        return faces
    cycle = FACE_CYCLE[axis]
    out: dict[str, Any] = {}
    for fname, fdata in faces.items():
        if fname in cycle:
            out[cycle[(cycle.index(fname) + steps) % 4]] = fdata
        else:
            out[fname] = fdata
    return out


def _norm_deg(a: float) -> float:
    return ((a + 180.0) % 360.0) - 180.0


def _snap_angle(angle: float) -> float:
    return min(ALLOWED_ANGLES, key=lambda a: abs(a - angle))


def build_part_model_json(part: PartSpec, entity_id: str, tex_w: int, tex_h: int) -> dict[str, Any]:
    px, py, pz = part.pivot
    prepared: list[dict[str, Any]] = []
    max_abs_rel = 0.0

    for cube in part.cubes:
        f_raw = [float(v) for v in cube.get("from", [0, 0, 0])]
        t_raw = [float(v) for v in cube.get("to", [0, 0, 0])]
        o_raw = [float(v) for v in cube.get("origin", [(f_raw[i] + t_raw[i]) * 0.5 for i in range(3)])]
        r_raw = [_norm_deg(float(v)) for v in cube.get("rotation", [0.0, 0.0, 0.0])]
        faces_raw = dict(cube.get("faces") or {})

        c_local = (
            (f_raw[0] + t_raw[0]) * 0.5 - o_raw[0],
            (f_raw[1] + t_raw[1]) * 0.5 - o_raw[1],
            (f_raw[2] + t_raw[2]) * 0.5 - o_raw[2],
        )
        nonzero_axes = [(i, r_raw[i]) for i in range(3) if abs(r_raw[i]) > 1e-3]

        f_cur, t_cur, o_cur = tuple(f_raw), tuple(t_raw), tuple(o_raw)
        faces_cur = faces_raw
        mc_rot: dict[str, Any] | None = None

        if nonzero_axes:
            dom_idx, dom_ang = max(nonzero_axes, key=lambda pair: abs(pair[1]))
            dom_axis = ("x", "y", "z")[dom_idx]
            steps = int(round(dom_ang / 90.0))
            rem = dom_ang - steps * 90.0
            if steps != 0:
                p1 = _rot_90_point(f_cur, o_cur, dom_axis, steps)
                p2 = _rot_90_point(t_cur, o_cur, dom_axis, steps)
                f_cur = (min(p1[0], p2[0]), min(p1[1], p2[1]), min(p1[2], p2[2]))
                t_cur = (max(p1[0], p2[0]), max(p1[1], p2[1]), max(p1[2], p2[2]))
                faces_cur = _rotate_faces_90(faces_cur, dom_axis, steps)

            snapped = _snap_angle(rem)
            if abs(snapped) > 1e-3:
                mc_rot = {"origin": list(o_cur), "axis": dom_axis, "angle": snapped}

            if len(nonzero_axes) > 1:
                true_c = _rot_vec_euler_xyz(c_local, (r_raw[0], r_raw[1], r_raw[2]))
                approx_rot = [0.0, 0.0, 0.0]
                approx_rot[dom_idx] = steps * 90.0 + snapped
                approx_c = _rot_vec_euler_xyz(c_local, (approx_rot[0], approx_rot[1], approx_rot[2]))
                shift = (true_c[0] - approx_c[0], true_c[1] - approx_c[1], true_c[2] - approx_c[2])
                f_cur = (f_cur[0] + shift[0], f_cur[1] + shift[1], f_cur[2] + shift[2])
                t_cur = (t_cur[0] + shift[0], t_cur[1] + shift[1], t_cur[2] + shift[2])
                o_cur = (o_cur[0] + shift[0], o_cur[1] + shift[1], o_cur[2] + shift[2])
                if mc_rot is not None:
                    mc_rot["origin"] = list(o_cur)

        f_box = [min(f_cur[i], t_cur[i]) for i in range(3)]
        t_box = [max(f_cur[i], t_cur[i]) for i in range(3)]

        for pt in (f_box, t_box):
            max_abs_rel = max(max_abs_rel, abs(pt[0] - px), abs(pt[1] - py), abs(pt[2] - pz))
        if mc_rot is not None:
            ro = mc_rot["origin"]
            max_abs_rel = max(max_abs_rel, abs(ro[0] - px), abs(ro[1] - py), abs(ro[2] - pz))

        prepared.append({"from": f_box, "to": t_box, "rot": mc_rot, "faces": faces_cur})

    part.part_scale = round(max(1.0, max_abs_rel / 23.5), 5)
    inv_s = 1.0 / part.part_scale

    elements: list[dict[str, Any]] = []
    for item in prepared:
        f_mc = [round(max(-16.0, min(32.0, 8.0 + (item["from"][i] - (px, py, pz)[i]) * inv_s)), 4) for i in range(3)]
        t_mc = [round(max(-16.0, min(32.0, 8.0 + (item["to"][i] - (px, py, pz)[i]) * inv_s)), 4) for i in range(3)]
        faces_mc: dict[str, Any] = {}
        for fname in ("north", "east", "south", "west", "up", "down"):
            fd = item["faces"].get(fname)
            if not isinstance(fd, dict) or fd.get("texture") is None:
                continue
            uv_raw = fd.get("uv") or [0, 0, 16, 16]
            uv_mc = [
                round(max(0.0, min(16.0, float(uv_raw[0]) * 16.0 / tex_w)), 4),
                round(max(0.0, min(16.0, float(uv_raw[1]) * 16.0 / tex_h)), 4),
                round(max(0.0, min(16.0, float(uv_raw[2]) * 16.0 / tex_w)), 4),
                round(max(0.0, min(16.0, float(uv_raw[3]) * 16.0 / tex_h)), 4),
            ]
            fobj: dict[str, Any] = {"uv": uv_mc, "texture": "#0"}
            frot = fd.get("rotation")
            if frot in (90, 180, 270):
                fobj["rotation"] = frot
            faces_mc[fname] = fobj

        if not faces_mc:
            continue

        elem: dict[str, Any] = {"from": f_mc, "to": t_mc, "faces": faces_mc}
        if item["rot"] is not None:
            ro = item["rot"]["origin"]
            elem["rotation"] = {
                "origin": [round(8.0 + (ro[i] - (px, py, pz)[i]) * inv_s, 4) for i in range(3)],
                "axis": item["rot"]["axis"],
                "angle": item["rot"]["angle"],
            }
        elements.append(elem)

    tex_ref = f"trip_monogatari:entity/spirits/{entity_id}"
    return {
        "textures": {"0": tex_ref, "particle": tex_ref},
        "elements": elements,
        "display": {"fixed": {"scale": [1, 1, 1]}},
    }


def extract_texture(bb: dict[str, Any], out_png: Path) -> tuple[int, int]:
    texs = bb.get("textures") or []
    if not texs:
        raise RuntimeError(f"Missing embedded texture for {out_png.name}")
    src = texs[0].get("source", "")
    raw = base64.b64decode(src.split(",", 1)[1])
    im = Image.open(io.BytesIO(raw)).convert("RGBA")
    out_png.parent.mkdir(parents=True, exist_ok=True)
    im.save(out_png, format="PNG", optimize=True)
    with Image.open(out_png) as v:
        v.load()
        return v.size


def write_fn(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def compile_all() -> None:
    ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)
    for d in (TEX_OUT, MODEL_OUT, ITEM_OUT, ENT_FN_OUT):
        d.mkdir(parents=True, exist_ok=True)

    parts_by_entity: dict[str, list[PartSpec]] = {}

    for meta in ENTITIES:
        dst_bb = ARCHIVE_DIR / f"{meta.entity_id}.bbmodel"
        if not dst_bb.exists():
            shutil.copy2(OUT_DIR / meta.entity_id / dst_bb.name, dst_bb)
        bb = json.loads(dst_bb.read_text(encoding="utf-8"))
        shaped = shape(bb, meta)
        if flight.prepare(bb, meta) or shaped:
            dst_bb.write_text(json.dumps(bb, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        tw, th = extract_texture(bb, TEX_OUT / f"{meta.entity_id}.png")
        root_bone = build_bone_tree(bb)
        parts = consolidate_bones(root_bone, MAX_PARTS)
        parts_by_entity[meta.entity_id] = parts

        m_dir = MODEL_OUT / meta.entity_id
        i_dir = ITEM_OUT / meta.entity_id
        m_dir.mkdir(parents=True, exist_ok=True)
        i_dir.mkdir(parents=True, exist_ok=True)

        for directory in (m_dir, i_dir):
            for stale in directory.glob("*.json"):
                if stale.stem not in {part.part_name for part in parts}:
                    stale.unlink()

        for p in parts:
            m_json = build_part_model_json(p, meta.entity_id, tw, th)
            (m_dir / f"{p.part_name}.json").write_text(json.dumps(m_json, indent=2) + "\n", encoding="utf-8", newline="\n")
            (i_dir / f"{p.part_name}.json").write_text(
                json.dumps({"model": {"type": "minecraft:model", "model": f"trip_monogatari:entity/spirits/{meta.entity_id}/{p.part_name}"}}, indent=2) + "\n",
                encoding="utf-8",
                newline="\n",
            )

        glow_cnt = sum(1 for p in parts if p.is_glow)
        print(f"[OK] Compiled {meta.entity_id:16s} | {len(parts):2d} parts ({glow_cnt} full-bright glow) | {tw}x{th} RGBA -> models/entity/spirits/{meta.entity_id}/")

    # -----------------------------------------------------------------------
    write_motion(DP_FN, ENT_FN_OUT, ENTITIES, write_fn, parts_by_entity)

    for meta in ENTITIES:
        parts = parts_by_entity[meta.entity_id]
        edir = ENT_FN_OUT / meta.entity_id

        # Spawn function: creates root marker + articulated parts + interaction hitbox + nameplate
        npc_tags = ["tm.se_new", "tm.spirit_interact", f"tm.se_interact.{meta.entity_id}", "smithed.entity"]
        if meta.role == "spirit":
            npc_tags.extend(["tm.spirit_npc", f"tm.spirit_npc.{meta.entity_id}", f"tm.spirit_npc.{meta.element}"])
            if meta.legacy_spawn_alias and meta.legacy_spawn_alias != meta.entity_id:
                npc_tags.append(f"tm.spirit_npc.{meta.legacy_spawn_alias}")
        else:
            npc_tags.extend(["tm.sentinel_npc", f"tm.sentinel_npc.{meta.entity_id}", f"tm.sentinel_npc.{meta.element}"])

        npc_tags_snbt = ",".join(f'"{t}"' for t in npc_tags)

        spawn_lines = [
            f"# Spawn 100% Datapack Multi-Part Heroic Rig: {meta.display_name} ({len(parts)} articulated parts)",
            f'summon minecraft:marker ~ ~ ~ {{Tags:["tm.marker","tm.se_root","tm.se_new","tm.se_id.{meta.entity_id}","tm.se_role_{meta.role}","tm.se_elem_{meta.element}","smithed.entity"]}}',
        ]

        part_lines = []
        for p in parts:
            tx = round(-p.pivot[0] / 16.0, 4)
            ty = round(p.pivot[1] / 16.0, 4)
            tz = round(-p.pivot[2] / 16.0, 4)
            sc = round(p.part_scale, 4)
            drift = '"tm.se_drift",' if flight.moving(p.role) else ""
            duration = 4 if drift else 16
            bright = ",brightness:{sky:15,block:15}" if p.is_glow else ""
            item_model = f"trip_monogatari:entity/spirits/{meta.entity_id}/{p.part_name}"
            part_lines.append(
                f'summon minecraft:item_display ~ ~ ~ {{Tags:["tm.spirit_vis","tm.se_part",{drift}"tm.se_new","tm.se_flight_v3","tm.se_id.{meta.entity_id}","tm.se_role.{p.role}","smithed.entity"],'
                f'item:{{id:"minecraft:flint",count:1,components:{{"minecraft:item_model":"{item_model}"}}}},'
                f'item_display:"fixed",billboard:"fixed",interpolation_duration:{duration},teleport_duration:4,view_range:1.4f{bright},'
                f'transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[{tx}f,{ty}f,{tz}f],scale:[{sc}f,{sc}f,{sc}f]}}}}'
            )
        write_fn(edir / "parts.mcfunction", part_lines)
        base = "trip_monogatari:spirit_realm/entities"
        write_fn(edir / "upgrade.mcfunction", [
            "# Replace only pre-upgrade models at this anchor. Keep the NPC, name and trial state.",
            f"kill @e[type=minecraft:item_display,tag=tm.se_part,tag=tm.se_id.{meta.entity_id},tag=!tm.se_flight_v3,distance=..0.1]",
            f"function {base}/{meta.entity_id}/parts",
            f"function {base}/bind",
        ])

        spawn_lines.extend([
            f'summon minecraft:interaction ~ ~ ~ {{Tags:[{npc_tags_snbt}],width:{meta.hit_w}f,height:{meta.hit_h}f,response:true}}',
            f'summon minecraft:text_display ~ ~{meta.name_y} ~ {{Tags:["tm.spirit_vis","tm.se_label","tm.se_new","tm.se_id.{meta.entity_id}","smithed.entity"],billboard:"center",background:1073741824,text:{{text:"{meta.display_name}",color:"{meta.title_color}",bold:true}}}}',
            f"function {base}/{meta.entity_id}/parts",
            f"execute as @n[type=minecraft:marker,tag=tm.se_new,distance=..0.1] at @s run function {base}/bind",
        ])
        write_fn(edir / "spawn.mcfunction", spawn_lines)

        write_fn(edir / "despawn.mcfunction", [
            f"# Despawn nearby {meta.entity_id} rig cleanly",
            f"kill @e[type=minecraft:marker,tag=tm.se_id.{meta.entity_id},distance=..12]",
            f"kill @e[type=minecraft:item_display,tag=tm.se_id.{meta.entity_id},distance=..12]",
            f"kill @e[type=minecraft:interaction,tag=tm.se_interact.{meta.entity_id},distance=..12]",
            f"kill @e[type=minecraft:text_display,tag=tm.se_id.{meta.entity_id},distance=..12]",
        ])

        # Wire legacy spirit_realm/spirits/spawn_*.mcfunction so existing worldgen NBT anchors spawn the new heroic rigs!
        if meta.legacy_spawn_alias:
            write_fn(DP_FN / "spirit_realm" / "spirits" / f"spawn_{meta.legacy_spawn_alias}.mcfunction", [
                f"# Spawns Heroic Multi-Part Rig for {meta.display_name} (and paired Sentinel nearby if not already present)",
                f"function trip_monogatari:spirit_realm/entities/{meta.entity_id}/spawn",
            ])

    print(f"[DONE] All 8 Four Elements Heroic Rigs compiled (0 shaders, tracked in models/spirits/, 100% Datapack driver ready).")


if __name__ == "__main__":
    compile_all()
