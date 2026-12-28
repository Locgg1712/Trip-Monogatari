"""Compile the 7 editable Lux V5 Blockbench VFX props to Zero-Shader MC 26.3 item_display assets."""

from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any, Callable

import numpy as np
from PIL import Image

from boss_studio import decode
from build_datapack_boss_rigs import ConsolidatedPart, build_part_model_json
from shogun_motion import ITEM_SPRITES, rotation

ROOT = Path(__file__).resolve().parents[1]
PROPS_DIR = ROOT / "models/vfx/lux"
ATLAS_NAME = "v5_lux_atlas"


@dataclass(frozen=True)
class PropSpec:
    name: str
    root_scale: float
    ticks: int
    loop: bool = False
    pitch_x_deg: float = 0.0
    glow_bones: frozenset[str] = frozenset()


PROP_SPECS: tuple[PropSpec, ...] = (
    PropSpec("lux_warning", 4.0, 36, False, 0.0, frozenset({"clock"})),
    PropSpec("lux_meteor", 1.0, 24, False, 0.0, frozenset({"core"})),
    PropSpec("lux_vent", 2.0, 32, False, 0.0, frozenset({"lava", "flame_0", "flame_1", "flame_2", "flame_3", "flame_4", "flame_5"})),
    PropSpec("lux_shelter", 2.0, 20, True, 0.0, frozenset({"rune"})),
    PropSpec("lux_fractured_sun", 2.0, 40, False, 90.0, frozenset({"shard0", "shard1", "shard2", "shard3", "corona"})),
    PropSpec("lux_uplift", 1.0, 14, False, 0.0, frozenset({"wave"})),
    PropSpec("lux_uplift_wide", 1.0, 14, False, 0.0, frozenset({"wave"})),
)
PROP_BY_NAME: dict[str, PropSpec] = {p.name: p for p in PROP_SPECS}


def _catmull_rom(p0: np.ndarray, p1: np.ndarray, p2: np.ndarray, p3: np.ndarray, u: float) -> np.ndarray:
    u2 = u * u
    u3 = u2 * u
    return 0.5 * (
        (2.0 * p1)
        + (-p0 + p2) * u
        + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * u2
        + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * u3
    )


def _sample_channel(track: list[tuple[float, np.ndarray, str]], time_s: float, default: np.ndarray) -> np.ndarray:
    if not track:
        return default.copy()
    if len(track) == 1 or time_s <= track[0][0]:
        return track[0][1].copy()
    if time_s >= track[-1][0]:
        return track[-1][1].copy()
    for i in range(len(track) - 1):
        t1, v1, interp = track[i]
        t2, v2, _ = track[i + 1]
        if t1 <= time_s <= t2:
            span = t2 - t1
            u = 0.0 if span <= 1e-9 else (time_s - t1) / span
            if interp == "catmullrom":
                v0 = track[i - 1][1] if i > 0 else v1
                v3 = track[i + 2][1] if i + 2 < len(track) else v2
                return _catmull_rom(v0, v1, v2, v3, u)
            if interp == "step":
                return v1.copy()
            return v1 + (v2 - v1) * u
    return track[-1][1].copy()


def _parse_tracks(clip: dict[str, Any]) -> dict[tuple[str, str], list[tuple[float, np.ndarray, str]]]:
    out: dict[tuple[str, str], list[tuple[float, np.ndarray, str]]] = {}
    for group in clip.get("animators", {}).values():
        bname = group["name"]
        for kf in group.get("keyframes", []):
            ch = kf["channel"]
            if ch not in ("position", "rotation", "scale"):
                continue
            dp = kf["data_points"][0]
            vec = np.array([float(dp["x"]), float(dp["y"]), float(dp["z"])], dtype=float)
            interp = str(kf.get("interpolation", "linear")).lower()
            out.setdefault((bname, ch), []).append((float(kf["time"]), vec, interp))
    for key in out:
        out[key].sort(key=lambda item: item[0])
    return out


class CompiledProp:
    def __init__(
        self,
        spec: PropSpec,
        source_dir: Path = PROPS_DIR,
        *,
        boss_subdir: str = "lux",
        atlas_name: str = ATLAS_NAME,
    ):
        self.spec = spec
        self.boss_subdir = boss_subdir
        self.atlas_name = atlas_name
        self.model = json.loads((source_dir / f"{spec.name}.bbmodel").read_text(encoding="utf-8"))
        self.texture: Image.Image = decode(self.model["textures"][0]).convert("RGBA")
        self.bones = {g["uuid"]: g for g in self.model["groups"]}
        cubes = {e["uuid"]: e for e in self.model["elements"] if e.get("type", "cube") == "cube"}

        self.parts: dict[str, ConsolidatedPart] = {}
        self.models: dict[str, dict[str, Any]] = {}
        self.nodes: dict[str, tuple[str | None, np.ndarray]] = {}

        def visit(node: dict[str, Any], parent: str | None = None) -> None:
            uid = node["uuid"]
            g = self.bones[uid]
            bname = g["name"]
            origin = np.array(g.get("origin", [0, 0, 0]), dtype=float)
            self.nodes[bname] = (parent, origin)
            direct = [cubes[c] for c in node.get("children", []) if isinstance(c, str) and c in cubes]
            if direct:
                part = ConsolidatedPart(bname, "", tuple(origin), direct)
                self.parts[bname] = part
                self.models[bname] = build_part_model_json(
                    part, self.atlas_name, *self.texture.size, texture_dir=ITEM_SPRITES
                )
            for child in node.get("children", []):
                if isinstance(child, dict):
                    visit(child, bname)

        for root in self.model.get("outliner", []):
            if isinstance(root, dict):
                visit(root)

        clip = self.model["animations"][0]
        self.length_s = float(clip["length"])
        self.tracks = _parse_tracks(clip)

    def pose(self, tick: int) -> list[tuple[str, str, np.ndarray]]:
        """Return list of (bone_name, mc_matrix_str, matrix_4x4) at integer tick."""
        time_s = min(self.length_s, max(0.0, tick / 20.0))
        flip = np.diag([-1.0, 1.0, -1.0])
        root_basis = rotation([self.spec.pitch_x_deg, 0.0, 0.0]) if self.spec.pitch_x_deg else np.eye(3)
        root_scale = self.spec.root_scale
        transforms: dict[str | None, tuple[np.ndarray, np.ndarray]] = {None: (root_basis, np.zeros(3))}
        out: list[tuple[str, str, np.ndarray]] = []
        for bname, (parent, origin) in self.nodes.items():
            p_basis, p_shift = transforms[parent]
            pos = _sample_channel(self.tracks.get((bname, "position"), []), time_s, np.zeros(3))
            rot = _sample_channel(self.tracks.get((bname, "rotation"), []), time_s, np.zeros(3))
            scl = _sample_channel(self.tracks.get((bname, "scale"), []), time_s, np.ones(3))
            pivot = p_basis @ (origin + pos) + p_shift
            axes = p_basis @ rotation(rot) @ np.diag(scl)
            transforms[bname] = (axes, pivot - axes @ origin)
            if bname in self.parts:
                part = self.parts[bname]
                m = np.eye(4)
                m[:3, :3] = (flip @ axes @ flip) * (part.part_scale * root_scale)
                m[:3, 3] = (flip @ pivot) * (root_scale / 16.0)
                if not np.isfinite(m).all():
                    raise ValueError(f"Non-finite matrix in prop {self.spec.name}/{bname} tick {tick}")
                mat_str = "[" + ",".join(f"{float(v):.5f}f" for v in m.flat) + "]"
                out.append((bname, mat_str, m))
        return out

    def export(self, assets_dir: Path) -> None:
        tex_dir = assets_dir / "textures" / ITEM_SPRITES
        tex_dir.mkdir(parents=True, exist_ok=True)
        atlas_path = tex_dir / f"{self.atlas_name}.png"
        if not atlas_path.exists():
            self.texture.save(atlas_path)
        for bname, model_json in self.models.items():
            rel = f"vfx/{self.boss_subdir}/{self.spec.name}/{bname}"
            item_json = {"model": {"type": "minecraft:model", "model": f"trip_monogatari:{rel}"}}
            for folder, data in (("models", model_json), ("items", item_json)):
                target = assets_dir / folder / f"{rel}.json"
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")


WORLD_PROP_SPECS: dict[str, tuple[PropSpec, ...]] = {
    "void_worm": (
        PropSpec("void_rift_ring", 2.0, 40, False, 0.0, frozenset({"outer_ring", "shard_0", "shard_1", "shard_2", "shard_3"})),
        PropSpec("void_portal_gate", 2.2, 36, False, 0.0, frozenset({"core", "fangs"})),
        PropSpec("void_stitch_anchor", 1.5, 32, False, 0.0, frozenset({"thread"})),
    ),
    "tremorzilla": (
        PropSpec("tremor_spine_pillar", 1.8, 36, False, 0.0, frozenset({"crystal"})),
        PropSpec("tremor_fault_slab", 1.6, 32, False, 0.0, frozenset({"fissure"})),
        PropSpec("tremor_reactor_orb", 1.8, 36, False, 0.0, frozenset({"core", "ring_a", "ring_b"})),
    ),
    "hullbreaker": (
        PropSpec("hull_maelstrom_funnel", 2.4, 44, False, 0.0, frozenset({"funnel_low", "funnel_mid", "funnel_top"})),
        PropSpec("hull_bubble_bell", 2.8, 36, True, 0.0, frozenset({"dome", "bubbles"})),
        PropSpec("hull_wreck_beam", 2.0, 30, False, 0.0, frozenset({"kelp_glow"})),
    ),
}


def compile_boss_props(boss_id: str) -> list[CompiledProp]:
    source_dir = ROOT / "models/vfx" / boss_id
    atlas_name = f"v5_{boss_id}_atlas"
    return [
        CompiledProp(spec, source_dir, boss_subdir=boss_id, atlas_name=atlas_name)
        for spec in WORLD_PROP_SPECS[boss_id]
    ]


def compile_all_props(source_dir: Path = PROPS_DIR) -> list[CompiledProp]:
    return [CompiledProp(spec, source_dir, boss_subdir="lux", atlas_name=ATLAS_NAME) for spec in PROP_SPECS]


def emit_prop_functions(
    props: list[CompiledProp],
    assets_dir: Path,
    fn: Callable[..., None],
    call_prefix: str,
    uid_guard: str,
    *,
    owner_tag: str = "tm.v5.prop",
) -> None:
    """Export all prop models and emit spawn/frame/clear mcfunctions tagged by UID+turn."""
    for prop in props:
        prop.export(assets_dir)
        name = prop.spec.name
        subdir = prop.boss_subdir
        base = f"{call_prefix}prop/{name}/"
        turn_guard = f"{uid_guard} if score @s v5.turn = #v5 v5.turn"

        spawn_lines: list[str] = []
        for bname, mat_str, _ in prop.pose(0):
            glow = ",brightness:{sky:15,block:15}" if bname in prop.spec.glow_bones else ""
            part_tag = f"tm.v5.p.{name}.{bname}"
            spawn_lines.append(
                f'summon minecraft:item_display ~ ~ ~ {{Tags:["tm.dp_part","{owner_tag}","tm.v5.new",'
                f'"tm.v5.prop.{name}","{part_tag}"],item:{{id:"minecraft:flint",count:1,'
                f'components:{{"minecraft:item_model":"trip_monogatari:vfx/{subdir}/{name}/{bname}"}}}},'
                f'item_display:"fixed",teleport_duration:2,interpolation_duration:2,view_range:2.0f{glow},'
                f"transformation:{mat_str}}}"
            )
        spawn_lines.append(
            "execute as @e[type=item_display,tag=tm.v5.new,distance=..2] run scoreboard players operation @s tm.boss_uid = #v5 tm.boss_uid"
        )
        spawn_lines.append(
            "execute as @e[type=item_display,tag=tm.v5.new,distance=..2] run scoreboard players operation @s v5.turn = #v5 v5.turn"
        )
        spawn_lines.append("tag @e[type=item_display,tag=tm.v5.new,distance=..2] remove tm.v5.new")
        fn(f"prop/{name}/spawn", *spawn_lines)

        prev: dict[str, str] = {}
        frame_calls: list[str] = []
        local_calls: list[str] = []
        for t in range(0, prop.spec.ticks + 1, 2):
            lines: list[str] = []
            local_lines: list[str] = []
            for bname, mat_str, _ in prop.pose(t):
                if prev.get(bname) == mat_str:
                    continue
                prev[bname] = mat_str
                part_tag = f"tm.v5.p.{name}.{bname}"
                lines.append(
                    f"execute as @e[type=item_display,tag={part_tag},distance=..48] {turn_guard} run data merge entity @s {{start_interpolation:0,interpolation_duration:2,transformation:{mat_str}}}"
                )
                local_lines.append(
                    f"execute as @e[type=item_display,tag={part_tag},distance=..3] {turn_guard} run data merge entity @s {{start_interpolation:0,interpolation_duration:2,transformation:{mat_str}}}"
                )
            if lines:
                fn(f"prop/{name}/f_{t}", *lines)
                fn(f"prop/{name}/fl_{t}", *local_lines)
                frame_calls.append(f"execute if score #pt v5.time matches {t} run {base}f_{t}")
                local_calls.append(f"execute if score #pt v5.time matches {t} run {base}fl_{t}")
        fn(f"prop/{name}/animate", *frame_calls)
        fn(f"prop/{name}/animate_local", *local_calls)

        fn(
            f"prop/{name}/clear",
            f"execute as @e[type=item_display,tag=tm.v5.prop.{name},distance=..48] {turn_guard} run kill @s",
        )


def emit_boss_prop_functions(
    boss_id: str,
    props: list[CompiledProp],
    assets_dir: Path,
    fn: Callable[..., None],
    call_prefix: str,
    uid_guard: str,
) -> None:
    emit_prop_functions(props, assets_dir, fn, call_prefix, uid_guard, owner_tag=f"tm.v5.wprop.{boss_id}")
