"""Build isolated Boss V5 World Boss Titans pack (Lux + Void Worm + Tremorzilla + Hullbreaker = 26 moves)."""

from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
import json
import math
from pathlib import Path
import shutil
import tempfile
from typing import Any

import numpy as np

from boss_studio import decode
import build_boss_v4 as v4
from build_boss_v5_lux import build_lux_v5
from build_datapack_boss_rigs import ConsolidatedPart, build_part_model_json
from shogun_motion import ITEM_SPRITES, rotation, sample
from v4_rig import compile_tracks
from v4_world_clips import WORM_PARTS
from v5_ai import WORLD_BOSS_MOVES, V5Move, emit_boss_ai
from v5_props import compile_boss_props, emit_boss_prop_functions
from v5_world_boss_clips import V5_WORLD_CLIP_LENGTHS, build_world_boss_v5_model

ROOT = Path(__file__).resolve().parents[1]
NS = "trip_monogatari"
OPEN = "#trip_monogatari:v4_clear"
UID = "if score @s tm.boss_uid = #v5 tm.boss_uid"
TURN = f"{UID} if score @s v5.turn = #v5 v5.turn"

WORLD_META: dict[str, dict[str, str]] = {
    "void_worm": {"carrier": "blaze", "dmg_type": "minecraft:magic", "label": "Void Worm"},
    "tremorzilla": {"carrier": "iron_golem", "dmg_type": "minecraft:magic", "label": "Tremorzilla"},
    "hullbreaker": {"carrier": "elder_guardian", "dmg_type": "minecraft:magic", "label": "Hullbreaker"},
}


class WorldBossV5Rig:
    """Bounded 18-part V5 rig built in memory from models/bosses/<boss_id>.bbmodel + 6 V5 clips."""

    def __init__(self, boss_id: str) -> None:
        self.name = boss_id
        self.model = build_world_boss_v5_model(boss_id)
        self.skill_names = set(V5_WORLD_CLIP_LENGTHS[boss_id])
        self.texture = decode(self.model["textures"][0])
        bones = {g["uuid"]: g for g in self.model["groups"]}
        cubes = {e["uuid"]: e for e in self.model["elements"] if e.get("type", "cube") == "cube"}
        self.clips = {
            a["name"]: (float(a["length"]), compile_tracks(a))
            for a in self.model["animations"]
            if a["name"] in ("idle", "walk", "hurt") or a["name"] in self.skill_names
        }
        self.nodes: dict[str, tuple[str | None, np.ndarray]] = {}
        direct: dict[str, list[dict[str, Any]]] = defaultdict(list)

        def scan(node: dict[str, Any], parent: str | None) -> None:
            uid = node["uuid"]
            self.nodes[uid] = (parent, np.array(bones[uid]["origin"], dtype=float))
            for child in node["children"]:
                if isinstance(child, dict):
                    scan(child, uid)
                elif child in cubes:
                    direct[uid].append(cubes[child])

        root = self.model["outliner"][0]
        scan(root, None)

        score: dict[str, float] = defaultdict(float)
        for clip, (_, data) in self.clips.items():
            w = 80.0 if clip in self.skill_names else {"walk": 10.0, "idle": 5.0, "hurt": 1.0}[clip]
            for uid, _ in data:
                score[uid] += w
        for uid in self.nodes:
            score[uid] += min(4.0, len(direct.get(uid, ())) * 0.5)
        score[root["uuid"]] = 2000.0
        chosen = set(sorted(self.nodes, key=score.get, reverse=True)[:18])
        if boss_id == "void_worm":
            chosen = {uid for uid, b in bones.items() if b["name"] in WORM_PARTS}
            assert len(chosen) == 18

        grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for uid, elements in direct.items():
            owner = uid
            while owner not in chosen:
                owner = self.nodes[owner][0]  # type: ignore[assignment]
            grouped[owner].extend(elements)

        self.parts = {
            k: ConsolidatedPart(f"v5_{i}", "", tuple(self.nodes[k][1]), elements)
            for i, (k, elements) in enumerate(grouped.items())
            if elements
        }
        assert sum(len(p.cubes) for p in self.parts.values()) == len(cubes)
        self.models = {
            p.part_name: build_part_model_json(p, self.name, *self.texture.size, texture_dir=ITEM_SPRITES)
            for p in self.parts.values()
        }

    def export(self, assets: Path) -> None:
        tex_dir = assets / "textures" / ITEM_SPRITES
        tex_dir.mkdir(parents=True, exist_ok=True)
        self.texture.save(tex_dir / f"{self.name}.png")
        for part, model in self.models.items():
            rel = f"boss/{self.name}/{part}"
            item = {"model": {"type": "minecraft:model", "model": f"{NS}:{rel}"}}
            for folder, data in (("items", item), ("models", model)):
                target = assets / folder / f"{rel}.json"
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")

    def pose(self, clip: str, tick: int, length_t: int) -> list[tuple[str, str]]:
        length_s, anim = self.clips[clip]
        t = min(length_s, max(0.0, length_s * tick / max(1, length_t)))
        transforms: dict[str | None, tuple[np.ndarray, np.ndarray]] = {None: (np.eye(3), np.zeros(3))}
        flip = np.diag([-1.0, 1.0, -1.0])
        out: list[tuple[str, str]] = []
        for uid, (parent, origin) in self.nodes.items():
            basis, shift = transforms[parent]
            pivot = basis @ (origin + sample(anim, uid, "position", t)) + shift
            axes = basis @ rotation(sample(anim, uid, "rotation", t))
            if (uid, "scale") in anim:
                axes = axes @ np.diag(sample(anim, uid, "scale", t))
            transforms[uid] = (axes, pivot - axes @ origin)
            if uid in self.parts:
                part = self.parts[uid]
                m = np.eye(4)
                m[:3, :3] = flip @ axes @ flip * part.part_scale
                m[:3, 3] = flip @ pivot / 16.0
                assert np.isfinite(m).all()
                out.append((part.part_name, "[" + ",".join(f"{float(v):.5f}f" for v in m.flat) + "]"))
        return out


def _write(path: Path, lines: list[str] | tuple[str, ...]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _at(tick: int | str, cmd: str) -> str:
    wrapped: list[str] = []
    for line in cmd.splitlines():
        if line.startswith("execute "):
            wrapped.append(f"execute if score @s v5.time matches {tick} {line[len('execute '):]}")
        else:
            wrapped.append(f"execute if score @s v5.time matches {tick} run {line}")
    return "\n".join(wrapped)


def _build_one_world_boss(out: Path, boss_id: str) -> None:
    meta = WORLD_META[boss_id]
    carrier = meta["carrier"]
    dmg_type = meta["dmg_type"]
    moves = WORLD_BOSS_MOVES[boss_id]
    by_id = {m.id: m for m in moves}
    dp_root = out / "core/data" / NS
    dp_boss_dir = dp_root / "function/dp_boss"
    fn_base = dp_boss_dir / f"v5/{boss_id}"
    assets = out / "resources/assets" / NS
    call = f"function {NS}:dp_boss/v5/{boss_id}/"
    boss_tag = f"tm.v5.{boss_id}"
    prop_tag = f"tm.v5.wprop.{boss_id}"
    mark_tag = f"tm.v5.wmark.{boss_id}"
    rig_tag = f"tm.v5.wrig.{boss_id}"
    cast_tag = f"tm.v5.casting.{boss_id}"
    anchor_tag = f"tm.v5.wanchor.{boss_id}"
    store_hit = f"{NS}:v5_hit_{boss_id}"
    anchor_sel = f"as @e[type=marker,tag=tm.dp_anchor,tag=tm.bid.{boss_id},distance=..48] {UID}"

    def fn(key: str, *lines: str) -> None:
        _write(fn_base / f"{key}.mcfunction", [l for l in lines if l is not None])

    def hit_cmd(dmg: int, guard: str = "") -> str:
        prefix = f"execute {guard} " if guard else "execute "
        return "\n".join(
            [
                f"data modify storage {store_hit} dmg set value {dmg}",
                f"{prefix}run {call}hit_apply with storage {store_hit}",
            ]
        )

    # 1. Rig & props export.
    rig = WorldBossV5Rig(boss_id)
    rig.export(assets)
    (out / "models").mkdir(parents=True, exist_ok=True)
    (out / "models" / f"{boss_id}_v5.bbmodel").write_text(
        json.dumps(rig.model, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
    )
    props = compile_boss_props(boss_id)
    emit_boss_prop_functions(boss_id, props, assets, fn, call, UID)

    # 2. Rewrite spawn/<boss_id>.mcfunction with V5 tags & 18-part rig.
    spawn_path = dp_boss_dir / f"spawn/{boss_id}.mcfunction"
    lines = spawn_path.read_text(encoding="utf-8").splitlines()
    idx = next(i for i, l in enumerate(lines) if l.startswith("summon minecraft:item_display"))
    lines = [
        l.replace('"tm.v4.arena"', f'"tm.v4.arena","{boss_tag}"')
        .replace('"tm.v4.anchor"', f'"tm.v4.anchor","{anchor_tag}"')
        for l in lines
        if not l.startswith("summon minecraft:item_display")
    ]
    lines[0] = f"# V5 world {boss_id} - {len(rig.parts)} parts + {len(props)} VFX props"
    lines[idx:idx] = [
        f'summon minecraft:item_display ~ ~ ~ {{Tags:["tm.dp_part","{rig_tag}","tm.dp_new","tm.bid.{boss_id}","tm.v5.p.{part}"],'
        f'item:{{id:"minecraft:flint",count:1,components:{{"minecraft:item_model":"{NS}:boss/{boss_id}/{part}"}}}},'
        f'item_display:"fixed",teleport_duration:2,interpolation_duration:2,transformation:{mat}}}'
        for part, mat in rig.pose("idle", 0, 48)
    ]
    _write(spawn_path, lines)

    # 3. Adaptive AI emitter.
    emit_boss_ai(boss_id, carrier, moves, fn, call, UID, OPEN)

    # 4. Patch dispatch hooks cleanly.
    def patch_file(rel: str, before: str, after: str) -> None:
        p = dp_boss_dir / rel
        text = p.read_text(encoding="utf-8")
        assert text.count(before) == 1, (rel, before)
        p.write_text(text.replace(before, after), encoding="utf-8")

    patch_file(
        "v4/arena/tick.mcfunction",
        f"execute if entity @s[tag=tm.bid.{boss_id}] run function trip_monogatari:dp_boss/v4/arena/{boss_id}/brain",
        f"execute if entity @s[tag={boss_tag}] run return run {call}tick",
    )
    patch_file(
        "handle_anchor_death.mcfunction",
        "execute if entity @s[tag=tm.v4.anchor] run function trip_monogatari:dp_boss/v4/arena/cleanup",
        f"execute if entity @s[tag={anchor_tag}] run {call}cleanup_all\nexecute if entity @s[tag=tm.v4.anchor] run function trip_monogatari:dp_boss/v4/arena/cleanup",
    )
    patch_file(
        "tick_2t.mcfunction",
        "# Belt-and-suspenders",
        f"{call}global_tick\n# Belt-and-suspenders",
    )

    # 5. Body pose functions (idle, walk, hurt, and 6 V5 clips).
    pose_defs = [
        ("idle", "idle", 48, 6),
        ("walk", "walk", 24, 4),
        ("hurt", "hurt", 16, 4),
        *[(m.key, m.id, m.total_t, 2) for m in moves],
    ]
    for state, clip, length_t, step in pose_defs:
        calls: list[str] = []
        last: dict[str, str] = {}
        for t in range(0, length_t + 1, step):
            frame_lines: list[str] = []
            for part, mat in rig.pose(clip, t, length_t):
                if last.get(part) == mat:
                    continue
                last[part] = mat
                frame_lines.append(
                    f"execute as @e[type=item_display,tag={rig_tag},tag=tm.v5.p.{part},distance=..48] {UID} run data merge entity @s {{start_interpolation:0,interpolation_duration:{step},transformation:{mat}}}"
                )
            if frame_lines:
                fn(f"pose/{state}/{t}", *frame_lines)
                calls.append(_at(t, f"{call}pose/{state}/{t}"))
        fn(f"pose/{state}", *calls)

    # 6. Shared hit, cleanup, orphan sweep, begin/rest/release.
    fn(
        "hit_apply",
        "$execute if entity @s[tag=tm.v5.hit.$(uid).$(turn)] run return 0",
        "$tag @s add tm.v5.hit.$(uid).$(turn)",
        f"$scoreboard players add @n[type=minecraft:{carrier},tag={cast_tag},distance=..48] v5.hits 1",
        f"$damage @s $(dmg) {dmg_type} by @n[type=minecraft:{carrier},tag={cast_tag},distance=..48]",
    )
    fn(
        "cleanup_turn",
        f"execute as @e[type=item_display,tag={prop_tag},distance=..64] {TURN} run kill @s",
        f"execute as @e[type=marker,tag={mark_tag},distance=..64] {TURN} run kill @s",
    )
    fn(
        "cleanup_all",
        f"execute as @e[type=item_display,tag={prop_tag},distance=..64] {UID} run kill @s",
        f"execute as @e[type=marker,tag={mark_tag},distance=..64] {UID} run kill @s",
    )
    fn(
        "cleanup_orphans",
        "scoreboard players operation #chk tm.boss_uid = @s tm.boss_uid",
        "scoreboard players set #alive v5.hits 0",
        f"execute as @e[type=minecraft:{carrier},tag={boss_tag},distance=..64] if score @s tm.boss_uid = #chk tm.boss_uid run scoreboard players set #alive v5.hits 1",
        "execute if score #alive v5.hits matches 0 run kill @s",
    )
    fn(
        "global_tick",
        f"execute as @e[type=item_display,tag={prop_tag}] at @s run {call}cleanup_orphans",
        f"execute as @e[type=marker,tag={mark_tag}] at @s run {call}cleanup_orphans",
    )
    fn(
        "mark/bind",
        f"tag @s add {mark_tag}",
        "tag @s add tm.dp_part",
        "scoreboard players operation @s tm.boss_uid = #v5 tm.boss_uid",
        "scoreboard players operation @s v5.turn = #v5 v5.turn",
    )
    fn(
        "begin_common",
        "scoreboard players add @s v5.turn 1",
        "scoreboard players set @s v5.time 0",
        "scoreboard players set @s v5.hits 0",
        "tag @s add tm.v4.lock",
        "tag @s add tm.v5.winding",
        "data merge entity @s {NoAI:1b,Motion:[0d,0d,0d]}",
        "tp @s ~ ~ ~ ~ 0",
        f"execute {anchor_sel} run tp @s ~ ~ ~ ~ 0",
        "playsound minecraft:block.note_block.bell hostile @a[distance=..40] ~ ~ ~ 1 0.75",
    )
    fn(
        "rest",
        "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
        "scoreboard players operation #v5 v5.turn = @s v5.turn",
        f"{call}cleanup_turn",
        "scoreboard players operation @s v5.wait = @s v5.rec_t",
        "scoreboard players set @s v5.mode 99",
        "scoreboard players set @s v5.time 0",
        "tag @s remove tm.v5.winding",
        "tag @s add tm.v4.open",
        f"{call}pose/hurt",
        "execute at @s run function trip_monogatari:vfx/shared/recovery/cue",
    )
    fn(
        "release",
        "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
        "scoreboard players operation #v5 v5.turn = @s v5.turn",
        f"{call}cleanup_turn",
        "data merge entity @s {NoAI:0b}",
        "scoreboard players set @s v5.mode 0",
        "scoreboard players set @s v5.time 0",
        "tag @s remove tm.v4.open",
        "tag @s remove tm.v4.lock",
        "tag @s remove tm.v5.winding",
        f"tag @a[tag=tm.v5.in_gap.{boss_id},distance=..48] remove tm.v5.in_gap.{boss_id}",
    )

    def write_begin(m: V5Move, extra: list[str] | None = None) -> None:
        fn(
            f"{m.key}/begin",
            f"# {m.id} ({m.title})",
            f"{call}begin_common",
            "scoreboard players operation @s v5.prev3 = @s v5.prev2",
            "scoreboard players operation @s v5.prev2 = @s v5.prev1",
            f"scoreboard players set @s v5.prev1 {m.slot}",
            f"scoreboard players set @s v5.prev_style {m.style_id}",
            f"scoreboard players set @s v5.prev_u {1 if m.is_ultimate else 0}",
            f"scoreboard players set @s v5.prev_cc {1 if m.is_cc else 0}",
            f"scoreboard players set @s v5.mode {m.slot}",
            f"scoreboard players set @s v5.cd{m.slot} {m.cooldown_t}",
            f"scoreboard players set @s v5.rec_t {m.recovery_t}",
            "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
            "scoreboard players operation #v5 v5.turn = @s v5.turn",
            f"execute store result storage {store_hit} uid int 1 run scoreboard players get @s tm.boss_uid",
            f"execute store result storage {store_hit} turn int 1 run scoreboard players get @s v5.turn",
            *(extra or []),
        )

    def write_move(mid: str, begin_extra: list[str], cast_lines: list[str]) -> None:
        m = by_id[mid]
        write_begin(m, begin_extra)
        fn(f"{m.key}/cast", f"{call}pose/{m.key}", *cast_lines, _at(m.total_t, f"{call}rest"))

    # 7. Boss-specific move implementations (exact CHIEU.md & DAO_CU.md timings/damage caps).
    if boss_id == "void_worm":
        # 1: VoidWormBeam (t20, 16x2 line, 9 HP)
        write_move(
            "VoidWormBeam",
            ["playsound minecraft:entity.enderman.teleport hostile @a[distance=..40] ~ ~ ~ 1.0 0.6"],
            [
                _at("0..18", "particle minecraft:reverse_portal ^ ^1.2 ^4 0.3 0.3 2.5 0.02 6 normal @a[distance=..40]"),
                *[
                    _at(20, hit_cmd(9, guard=f"positioned ^ ^1 ^{d} as @a[gamemode=survival,distance=..1.4]"))
                    for d in (2, 5, 8, 11, 14)
                ],
                _at(20, "particle minecraft:end_rod ^ ^1.2 ^8 0.3 0.3 6.0 0.03 24 normal @a[distance=..44]"),
                _at(20, "playsound minecraft:entity.guardian.attack hostile @a[distance=..40] ~ ~ ~ 1.2 0.7"),
            ],
        )
        # 2: VoidWormCoilCrush (t22/30/38, explicit rear tail safe gap)
        gap_tag = f"tm.v5.in_gap.{boss_id}"
        fn(
            "voidwormcoilcrush/mark_tail_gap",
            f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}",
            f"execute positioned ^ ^ ^-6 run tag @a[gamemode=survival,distance=..3.5] add {gap_tag}",
            f"execute positioned ^ ^ ^-9 run tag @a[gamemode=survival,distance=..3.0] add {gap_tag}",
        )
        write_move(
            "VoidWormCoilCrush",
            ["playsound minecraft:entity.enderman.scream hostile @a[distance=..40] ~ ~ ~ 1.0 0.8"],
            [
                _at("0..20", "particle minecraft:end_rod ^ ^0.5 ^-7 1.2 0.2 1.2 0.01 3 force @a[distance=..40]"),
                *[
                    line
                    for t, r in ((22, 6.0), (30, 4.5), (38, 3.0))
                    for line in (
                        _at(t, f"{call}voidwormcoilcrush/mark_tail_gap"),
                        _at(t, hit_cmd(9, guard=f"as @a[gamemode=survival,tag=!{gap_tag},distance=..{r:.1f}]")),
                        _at(t, f"particle minecraft:portal ~ ~1.0 ~ {r * 0.5:.1f} 0.6 {r * 0.5:.1f} 0.1 20 normal @a[distance=..40]"),
                        _at(t, f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}"),
                    )
                ],
            ],
        )
        # 3: VoidWormRiftCollapse (U, rift ring t34..50, center collapse r<=3.25 at t56, 12 HP)
        write_move(
            "VoidWormRiftCollapse",
            [
                f"execute at @s run {call}prop/void_rift_ring/spawn",
                "playsound minecraft:block.portal.travel hostile @a[distance=..48] ~ ~ ~ 1.2 0.6",
            ],
            [
                _at("0..40", "scoreboard players operation #pt v5.time = @s v5.time"),
                _at("0..40", f"{call}prop/void_rift_ring/animate"),
                _at(34, "particle minecraft:reverse_portal ~ ~1.2 ~ 6.0 0.5 6.0 0.05 28 normal @a[distance=..48]"),
                _at(44, "particle minecraft:reverse_portal ~ ~1.2 ~ 3.5 0.5 3.5 0.05 24 normal @a[distance=..48]"),
                _at(56, hit_cmd(12, guard="as @a[gamemode=survival,distance=..3.25]")),
                _at(56, "playsound minecraft:entity.generic.explode hostile @a[distance=..48] ~ ~ ~ 1.3 0.6"),
                _at(56, f"{call}prop/void_rift_ring/clear"),
            ],
        )
        # 4: VoidTwinGate (Gate A + B, lunge t24, miss punish if v5.hits matches 0)
        fn("voidtwingate/bind_b", f"{call}mark/bind", "tag @s add tm.v5.gate_b")
        write_move(
            "VoidTwinGate",
            [
                f"execute at @s positioned ^ ^ ^3 run {call}prop/void_portal_gate/spawn",
                f"execute at @s positioned ^ ^ ^9 summon minecraft:marker run {call}voidtwingate/bind_b",
                f"execute at @s positioned ^ ^ ^9 run {call}prop/void_portal_gate/spawn",
                "playsound minecraft:entity.enderman.teleport hostile @a[distance=..40] ~ ~ ~ 1.2 1.2",
            ],
            [
                _at("0..36", "scoreboard players operation #pt v5.time = @s v5.time"),
                _at("0..36", f"{call}prop/void_portal_gate/animate"),
                _at(24, f"execute as @e[type=marker,tag=tm.v5.gate_b,distance=..48] {TURN} at @s run {call}voidtwingate/emerge"),
                _at(26, "execute if score @s v5.hits matches 0 run scoreboard players set @s v5.rec_t 48"),
                _at(26, "execute if score @s v5.hits matches 0 run tag @s add tm.v4.open"),
                _at(26, "execute if score @s v5.hits matches 0 run particle minecraft:crit ~ ~2 ~ 0.8 0.5 0.8 0.05 16 normal @a[distance=..40]"),
                _at(40, f"{call}prop/void_portal_gate/clear"),
            ],
        )
        fn(
            "voidtwingate/emerge",
            "particle minecraft:end_rod ^ ^1 ^3 0.3 0.3 2.5 0.02 14 force @a[distance=..40]",
            hit_cmd(8, guard="positioned ^ ^1 ^3 as @a[gamemode=survival,distance=..2.8]"),
        )
        # 5: VoidMolt (5 scales outward t26 + offset return t44, 8 HP)
        write_move(
            "VoidMolt",
            ["playsound minecraft:block.amethyst_cluster.break hostile @a[distance=..40] ~ ~ ~ 1.1 0.8"],
            [
                *[
                    _at(26, hit_cmd(8, guard=f"positioned ^{dx} ^1 ^{dz} as @a[gamemode=survival,distance=..1.8]"))
                    for dx, dz in ((-4, 6), (-2, 8), (0, 9), (2, 8), (4, 6))
                ],
                _at(26, "particle minecraft:witch ^ ^1.2 ^7 2.5 0.3 1.5 0.05 18 normal @a[distance=..40]"),
                *[
                    _at(44, hit_cmd(8, guard=f"positioned ^{dx} ^1 ^{dz} as @a[gamemode=survival,distance=..1.8]"))
                    for dx, dz in ((-3, 5), (-1, 6), (1, 6), (3, 5))
                ],
                _at(44, "particle minecraft:reverse_portal ^ ^1.2 ^5 2.0 0.3 1.5 0.08 18 normal @a[distance=..40]"),
            ],
        )
        # 6: VoidStitch (3 anchors Z-stitch t28/36/44, 10 HP)
        for i, (dx, dz) in enumerate(((-4, 4), (4, 7), (-4, 10)), 1):
            fn(f"voidstitch/bind_{i}", f"{call}mark/bind", f"tag @s add tm.v5.stitch_{i}")
        write_move(
            "VoidStitch",
            [
                *[f"execute at @s positioned ^{dx} ^ ^{dz} summon minecraft:marker run {call}voidstitch/bind_{i}" for i, (dx, dz) in enumerate(((-4, 4), (4, 7), (-4, 10)), 1)],
                *[f"execute at @s positioned ^{dx} ^ ^{dz} run {call}prop/void_stitch_anchor/spawn" for dx, dz in ((-4, 4), (4, 7), (-4, 10))],
            ],
            [
                _at("0..32", "scoreboard players operation #pt v5.time = @s v5.time"),
                _at("0..32", f"{call}prop/void_stitch_anchor/animate"),
                _at(28, hit_cmd(10, guard="positioned ^0 ^1 ^5.5 as @a[gamemode=survival,distance=..2.6]")),
                _at(36, hit_cmd(10, guard="positioned ^0 ^1 ^8.5 as @a[gamemode=survival,distance=..2.6]")),
                _at(44, hit_cmd(10, guard="positioned ^-2 ^1 ^10.0 as @a[gamemode=survival,distance=..2.6]")),
                _at(50, f"{call}prop/void_stitch_anchor/clear"),
            ],
        )

    elif boss_id == "tremorzilla":
        # 1: TremorAtomicBreath (t24/30/36 angled beams -14/0/+14, 17b long, 10 HP)
        write_move(
            "TremorAtomicBreath",
            ["playsound minecraft:entity.ravager.roar hostile @a[distance=..48] ~ ~ ~ 1.2 0.5"],
            [
                _at("0..22", "particle minecraft:soul_fire_flame ^ ^2.8 ^2 0.6 0.6 0.6 0.02 6 normal @a[distance=..44]"),
                *[
                    line
                    for t, ang in ((24, -14), (30, 0), (36, 14))
                    for line in (
                        *[
                            _at(
                                t,
                                hit_cmd(
                                    10,
                                    guard=f"positioned ^{math.sin(math.radians(ang)) * d:.2f} ^1 ^{math.cos(math.radians(ang)) * d:.2f} as @a[gamemode=survival,distance=..1.8]",
                                ),
                            )
                            for d in (4, 8, 12, 16)
                        ],
                        _at(t, f"particle minecraft:soul_fire_flame ^{math.sin(math.radians(ang)) * 9:.2f} ^1.3 ^{math.cos(math.radians(ang)) * 9:.2f} 0.4 0.3 4.0 0.02 18 normal @a[distance=..48]"),
                    )
                ],
            ],
        )
        # 2: TremorTailQuake (t20, r=3..9b safe close-in <3b, 9 HP)
        write_move(
            "TremorTailQuake",
            ["playsound minecraft:block.basalt.break hostile @a[distance=..40] ~ ~ ~ 1.3 0.5"],
            [
                _at(20, hit_cmd(9, guard="as @a[gamemode=survival,distance=3.0..9.0]")),
                _at(20, "particle minecraft:poof ~ ~0.6 ~ 4.5 0.3 4.5 0.05 24 normal @a[distance=..48]"),
            ],
        )
        # 3: TremorNuclearMeltdown (U, t36/44/52 rings 8..14b, safe inner zone <6b, 13 HP)
        write_move(
            "TremorNuclearMeltdown",
            [
                f"execute at @s positioned ^ ^3.5 ^1.5 run {call}prop/tremor_reactor_orb/spawn",
                "playsound minecraft:block.beacon.activate hostile @a[distance=..48] ~ ~ ~ 1.4 0.5",
            ],
            [
                _at("0..36", "scoreboard players operation #pt v5.time = @s v5.time"),
                _at("0..36", f"{call}prop/tremor_reactor_orb/animate"),
                *[
                    line
                    for t, r_lo, r_hi in ((36, 6.0, 9.5), (44, 9.0, 12.0), (52, 11.5, 14.5))
                    for line in (
                        _at(t, hit_cmd(13, guard=f"as @a[gamemode=survival,distance={r_lo:.1f}..{r_hi:.1f}]")),
                        _at(t, f"particle minecraft:soul_fire_flame ~ ~0.8 ~ {r_hi * 0.5:.1f} 0.4 {r_hi * 0.5:.1f} 0.08 26 normal @a[distance=..48]"),
                        _at(t, "playsound minecraft:entity.generic.explode hostile @a[distance=..48] ~ ~ ~ 1.2 0.65"),
                    )
                ],
                _at(58, f"{call}prop/tremor_reactor_orb/clear"),
            ],
        )
        # 4: TremorSpines (3 oblique spine rows t22, electric discharge t36, 8 HP)
        write_move(
            "TremorSpines",
            [
                *[f"execute at @s positioned ^{dx} ^ ^{dz} run {call}prop/tremor_spine_pillar/spawn" for dx, dz in ((-4, 6), (0, 8), (4, 10))],
                "playsound minecraft:block.amethyst_block.chime hostile @a[distance=..40] ~ ~ ~ 1.2 0.6",
            ],
            [
                _at("0..36", "scoreboard players operation #pt v5.time = @s v5.time"),
                _at("0..36", f"{call}prop/tremor_spine_pillar/animate"),
                *[
                    _at(36, hit_cmd(8, guard=f"positioned ^{dx} ^1 ^{dz} as @a[gamemode=survival,distance=..1.8]"))
                    for dx, dz in ((-4, 6), (0, 8), (4, 10))
                ],
                _at(36, "particle minecraft:electric_spark ^ ^1.5 ^8 3.5 0.6 2.0 0.08 22 normal @a[distance=..44]"),
                _at(42, f"{call}prop/tremor_spine_pillar/clear"),
            ],
        )
        # 5: TremorFault (zigzag 12b fault slabs, t26 erupt ±1.5b, 9 HP)
        write_move(
            "TremorFault",
            [
                *[f"execute at @s positioned ^{dx} ^ ^{dz} run {call}prop/tremor_fault_slab/spawn" for dx, dz in ((-1.2, 4), (1.2, 7.5), (-1.2, 11))],
            ],
            [
                _at("0..32", "scoreboard players operation #pt v5.time = @s v5.time"),
                _at("0..32", f"{call}prop/tremor_fault_slab/animate"),
                *[
                    _at(26, hit_cmd(9, guard=f"positioned ^{dx} ^1 ^{dz} as @a[gamemode=survival,distance=..1.8]"))
                    for dx, dz in ((-1.2, 4), (1.2, 7.5), (-1.2, 11))
                ],
                _at(26, "playsound minecraft:block.anvil.land hostile @a[distance=..40] ~ ~ ~ 1.2 0.5"),
                _at(36, f"{call}prop/tremor_fault_slab/clear"),
            ],
        )
        # 6: TremorReactor (slow orb along 10b line, t42 hemisphere r=3, 10 HP)
        fn("tremorreactor/bind_orb", f"{call}mark/bind", "tag @s add tm.v5.reactor_m")
        write_move(
            "TremorReactor",
            [
                f"execute at @s positioned ^ ^1.5 ^2 summon minecraft:marker run {call}tremorreactor/bind_orb",
                f"execute at @s positioned ^ ^1.5 ^2 run {call}prop/tremor_reactor_orb/spawn",
            ],
            [
                _at("0..36", "scoreboard players operation #pt v5.time = @s v5.time"),
                _at("0..36", f"{call}prop/tremor_reactor_orb/animate"),
                *[
                    _at(t, f"execute at @s positioned ^ ^1.5 ^{2.0 + (idx + 1) * 1.1:.1f} as @e[type=item_display,tag=tm.v5.prop.tremor_reactor_orb,distance=..48] {TURN} run tp @s ~ ~ ~")
                    for idx, t in enumerate(range(28, 42, 2))
                ],
                _at(42, hit_cmd(10, guard="positioned ^ ^1 ^10 as @a[gamemode=survival,distance=..3.0]")),
                _at(42, "particle minecraft:soul_fire_flame ^ ^1.5 ^10 1.8 1.2 1.8 0.08 28 normal @a[distance=..48]"),
                _at(44, f"{call}prop/tremor_reactor_orb/clear"),
            ],
        )

    else:  # hullbreaker
        gap_tag = f"tm.v5.in_gap.{boss_id}"
        # 1: HullbreakerAbyssalLunge (10b tube r=1.6 at t24, 10 HP)
        write_move(
            "HullbreakerAbyssalLunge",
            ["playsound minecraft:entity.dolphin.splash hostile @a[distance=..40] ~ ~ ~ 1.2 0.6"],
            [
                *[
                    _at(24 + (i * 2), hit_cmd(10, guard=f"positioned ^ ^0.5 ^{2 + i * 2} as @a[gamemode=survival,distance=..1.6]"))
                    for i in range(5)
                ],
                _at(24, "particle minecraft:bubble ^ ^0.8 ^6 0.6 0.6 4.0 0.08 24 normal @a[distance=..44]"),
            ],
        )
        # 2: HullbreakerMaelstrom (funnel pull t24..42, center collapse r<=2 at t44, 8 HP)
        write_move(
            "HullbreakerMaelstrom",
            [
                f"execute at @s run {call}prop/hull_maelstrom_funnel/spawn",
                "playsound minecraft:block.bubble_column.whirlpool_inside hostile @a[distance=..44] ~ ~ ~ 1.4 0.7",
            ],
            [
                _at("0..44", "scoreboard players operation #pt v5.time = @s v5.time"),
                _at("0..44", f"{call}prop/hull_maelstrom_funnel/animate"),
                *[
                    _at(t, f"execute as @a[gamemode=survival,distance=2.2..11.0] at @s facing entity @n[type=minecraft:{carrier},tag={cast_tag},distance=..24] feet rotated ~ 0 if block ^ ^ ^0.4 {OPEN} run tp @s ^ ^ ^0.4")
                    for t in range(24, 43, 4)
                ],
                _at(44, hit_cmd(8, guard="as @a[gamemode=survival,distance=..2.0]")),
                _at(44, "particle minecraft:splash ~ ~1.0 ~ 1.5 1.0 1.5 0.1 24 normal @a[distance=..44]"),
                _at(48, f"{call}prop/hull_maelstrom_funnel/clear"),
            ],
        )
        # 3: HullbreakerDepthCrush (U, bubble bell safe zone r<=2, walls t34..58, 12 HP)
        fn("hullbreakerdepthcrush/bind_safe", f"{call}mark/bind", "tag @s add tm.v5.bubble_safe")
        write_move(
            "HullbreakerDepthCrush",
            [
                f"execute at @s positioned ^ ^ ^6 summon minecraft:marker run {call}hullbreakerdepthcrush/bind_safe",
                f"execute at @s positioned ^ ^ ^6 run {call}prop/hull_bubble_bell/spawn",
                "playsound minecraft:entity.elder_guardian.curse hostile @a[distance=..48] ~ ~ ~ 0.9 0.7",
            ],
            [
                _at("0..36", "scoreboard players operation #pt v5.time = @s v5.time"),
                _at("0..36", f"{call}prop/hull_bubble_bell/animate"),
                _at(34, f"execute as @e[type=marker,tag=tm.v5.bubble_safe,distance=..48] {TURN} at @s run tag @a[gamemode=survival,distance=..2.0] add {gap_tag}"),
                _at(34, hit_cmd(12, guard=f"as @a[gamemode=survival,tag=!{gap_tag},distance=..15.0]")),
                _at(34, f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}"),
                _at(62, f"{call}prop/hull_bubble_bell/clear"),
            ],
        )
        # 4: HullbreakerHarpoon (3 vertical coral bolts spaced 2.5b, t22, 8 HP)
        write_move(
            "HullbreakerHarpoon",
            ["playsound minecraft:item.trident.throw hostile @a[distance=..40] ~ ~ ~ 1.2 0.7"],
            [
                *[
                    _at(22, hit_cmd(8, guard=f"positioned ^ ^{dy} ^8 as @a[gamemode=survival,distance=..1.6]"))
                    for dy in (0.5, 3.0, 5.5)
                ],
                _at(22, "particle minecraft:bubble_column_up ^ ^2.5 ^8 0.4 2.5 0.4 0.08 18 normal @a[distance=..40]"),
            ],
        )
        # 5: HullbreakerBreach (requires ceiling>=6, dual waves to 6b at t26, 9 HP)
        write_move(
            "HullbreakerBreach",
            [
                f"execute at @s run {call}ai/measure_ceiling",
                f"execute if score @s v5.ceil matches ..5 run return run {call}release",
                "playsound minecraft:entity.generic.splash hostile @a[distance=..44] ~ ~ ~ 1.4 0.5",
            ],
            [
                _at(26, hit_cmd(9, guard="as @a[gamemode=survival,distance=..6.0]")),
                _at(26, "particle minecraft:splash ~ ~1.0 ~ 3.5 0.8 3.5 0.1 28 normal @a[distance=..48]"),
                _at(34, "particle minecraft:bubble ~ ~1.2 ~ 4.5 0.5 4.5 0.08 20 normal @a[distance=..48]"),
            ],
        )
        # 6: HullbreakerWreck (keel archway + glowing kelp safe gap, sliding beams t28..50, 10 HP)
        fn("hullbreakerwreck/bind_gap", f"{call}mark/bind", "tag @s add tm.v5.wreck_gap")
        write_move(
            "HullbreakerWreck",
            [
                f"execute at @s positioned ^ ^ ^5 summon minecraft:marker run {call}hullbreakerwreck/bind_gap",
                f"execute at @s positioned ^ ^ ^5 run {call}prop/hull_wreck_beam/spawn",
                "playsound minecraft:block.wood.break hostile @a[distance=..44] ~ ~ ~ 1.3 0.5",
            ],
            [
                _at("0..30", "scoreboard players operation #pt v5.time = @s v5.time"),
                _at("0..30", f"{call}prop/hull_wreck_beam/animate"),
                _at(28, f"execute as @e[type=marker,tag=tm.v5.wreck_gap,distance=..48] {TURN} at @s run tag @a[gamemode=survival,distance=..2.2] add {gap_tag}"),
                _at(28, hit_cmd(10, guard=f"as @a[gamemode=survival,tag=!{gap_tag},distance=..10.0]")),
                _at(28, f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}"),
                _at(50, f"{call}prop/hull_wreck_beam/clear"),
            ],
        )

    # 8. Main tick, idle, active controllers.
    fn(
        "tick",
        "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
        "scoreboard players operation #v5 v5.turn = @s v5.turn",
        f"execute unless score @s v5.mode matches 0..99 run {call}ai/init_boss",
        f"{call}ai/tick_timers",
        f"execute if score @s v5.mode matches 0 run return run {call}idle",
        f"execute {anchor_sel} run tag @s add tm.v5.focus",
        f"execute unless entity @n[type=marker,tag=tm.v5.focus,distance=..48] run return run {call}release",
        f"tag @s add {cast_tag}",
        f"execute at @n[type=marker,tag=tm.v5.focus,distance=..48] run {call}active",
        f"tag @s remove {cast_tag}",
        "tag @e[type=marker,tag=tm.v5.focus,distance=..48] remove tm.v5.focus",
        f"execute at @s rotated ~ 0 as @e[type=item_display,tag={rig_tag},distance=..48] {UID} run tp @s ~ ~ ~ ~ 0",
        "execute at @s run function trip_monogatari:dp_boss/hitbox_sync_dispatch",
    )
    fn(
        "idle",
        "execute if score @s v5.time matches 48.. run scoreboard players set @s v5.time 0",
        "execute if score @s tm.boss_moving matches 1 if score @s v5.time matches 24.. run scoreboard players set @s v5.time 0",
        f"execute if score @s tm.boss_moving matches 1 run {call}pose/walk",
        f"execute unless score @s tm.boss_moving matches 1 run {call}pose/idle",
        "scoreboard players add @s v5.time 2",
        "execute if score @s v5.wait matches 1.. run return 0",
        "scoreboard players set @s v5.wait 6",
        f"{call}ai/choose",
    )
    fn(
        "active",
        "scoreboard players operation #v5_state v5.mode = @s v5.mode",
        *[f"execute if score #v5_state v5.mode matches {m.slot} run {call}{m.key}/cast" for m in moves],
        f"execute if score #v5_state v5.mode matches 99 run {call}pose/hurt",
        f"execute if score #v5_state v5.mode matches 99 if score @s v5.wait matches ..0 run {call}release",
        "execute if score #v5_state v5.mode = @s v5.mode run scoreboard players add @s v5.time 2",
    )

    # 9. QA force-cast controls + native MC 26.3 dialog.
    for m in moves:
        fn(f"force/{m.key}", f"execute as @n[type=minecraft:{carrier},tag={boss_tag},distance=..48] at @s run {call}{m.key}/begin")
    fn("mode_auto", f"execute as @n[type=minecraft:{carrier},tag={boss_tag},distance=..48] run scoreboard players set @s v5.manual 0")
    fn("mode_manual", f"execute as @n[type=minecraft:{carrier},tag={boss_tag},distance=..48] run scoreboard players set @s v5.manual 1")
    fn("debug_on", f"execute as @n[type=minecraft:{carrier},tag={boss_tag},distance=..48] run scoreboard players set @s v5.debug 1")
    fn("debug_off", f"execute as @n[type=minecraft:{carrier},tag={boss_tag},distance=..48] run scoreboard players set @s v5.debug 0")
    fn("abort", f"execute as @n[type=minecraft:{carrier},tag={boss_tag},distance=..48] at @s run {call}release")

    dialog_actions = [
        {
            "label": f"{m.slot}. {m.title} ({m.id})",
            "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/{boss_id}/force/{m.key}"},
        }
        for m in moves
    ]
    dialog_actions.extend(
        [
            {"label": "AI: Auto", "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/{boss_id}/mode_auto"}},
            {"label": "AI: Manual", "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/{boss_id}/mode_manual"}},
            {"label": "Debug: On", "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/{boss_id}/debug_on"}},
            {"label": "Debug: Off", "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/{boss_id}/debug_off"}},
            {"label": "Abort Cast", "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/{boss_id}/abort"}},
        ]
    )
    dialog = {
        "type": "minecraft:multi_action",
        "title": {"text": f"{meta['label']} V5 Control", "color": "gold"},
        "body": [{"type": "minecraft:plain_message", "contents": f"Force any of the {len(moves)} V5 moves for {meta['label']}, switch AI Auto/Manual, toggle debug log, or abort."}],
        "columns": 2,
        "actions": dialog_actions,
    }
    dialog_path = dp_root / f"dialog/v5_{boss_id}_control.json"
    dialog_path.parent.mkdir(parents=True, exist_ok=True)
    dialog_path.write_text(json.dumps(dialog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(
        f"V5 {boss_id}: {len(rig.parts)} body parts, {len(props)} VFX props, "
        f"{len(list(fn_base.rglob('*.mcfunction')))} functions"
    )


def build_world_v5(out: Path) -> None:
    v4.build(out)
    build_lux_v5(out)
    for boss_id in ("void_worm", "tremorzilla", "hullbreaker"):
        _build_one_world_boss(out, boss_id)


def package(dest: Path, *, local: bool = False) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        build_world_v5(out)
        shutil.copytree(out / "models", dest / "models", dirs_exist_ok=True)
        release = v4.trial.release
        release.RP = out / "resources"
        release.zip_dir(out / "core", dest / "zzzz_trip_monogatari_26_3.zip")
        if local:
            release.zip_dir(out / "resources", dest / "boss_v5_world_local.zip")
            print("Local V5 World Boss pack only:", dest)
            return
        release.EXT_RP = ROOT / "external-packs/resourcepacks-26.3"
        for dep in json.loads((ROOT / "external-packs/MANIFEST_26_3.json").read_bytes())["resourcepacks"]:
            path = ROOT / dep["file"]
            if not path.exists() or hashlib.sha512(path.read_bytes()).hexdigest() != dep["sha512"]:
                raise ValueError(f"Expected pack from manifest: {path}")
        print(release.build_unified_rp(dest / "boss_v5_world_unified.zip", strip_shaders=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", action="store_true", help="Build offline pack with Trip resources only")
    args = parser.parse_args()
    package(ROOT / "out/boss_v5_world", local=args.local)
