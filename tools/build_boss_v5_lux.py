"""Build an isolated Boss V5 Luxtructosaurus pilot pack layered on top of V4 without touching release packs."""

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

import build_boss_v4 as v4
from build_datapack_boss_rigs import ConsolidatedPart, build_part_model_json
from boss_studio import decode
from shogun_motion import ITEM_SPRITES, rotation, sample
from v4_rig import compile_tracks
from v5_ai import LUX_BY_ID, LUX_MOVES, V5Move, emit_lux_ai
from v5_lux_clips import V5_LUX_CLIP_LENGTHS, build_lux_v5_model
from v5_props import compile_all_props, emit_prop_functions

ROOT = Path(__file__).resolve().parents[1]
NS = "trip_monogatari"
CALL = f"function {NS}:dp_boss/v5/lux/"
UID = "if score @s tm.boss_uid = #v5 tm.boss_uid"
TURN = f"{UID} if score @s v5.turn = #v5 v5.turn"
OPEN = "#trip_monogatari:v4_clear"
DMG_TYPE = "trip_monogatari:boss_lux_fire"
CARRIER = "iron_golem"
ANCHOR = f"as @e[type=marker,tag=tm.dp_anchor,tag=tm.bid.luxtructosaurus,distance=..48] {UID}"
RIG_SEL = f"@e[type=item_display,tag=tm.v5.rig,tag=tm.bid.luxtructosaurus,distance=..48]"


class LuxV5Rig:
    """Bounded 18-part V5 rig built in memory from luxtructosaurus.bbmodel + 8 V5 clips."""

    def __init__(self) -> None:
        self.name = "luxtructosaurus"
        self.model = build_lux_v5_model()
        self.skill_names = set(V5_LUX_CLIP_LENGTHS)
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

        # Keep animated bones across all 8 V5 clips within the 18-part display budget.
        score: dict[str, float] = defaultdict(float)
        for clip, (_, data) in self.clips.items():
            w = 80.0 if clip in self.skill_names else {"walk": 10.0, "idle": 5.0, "hurt": 1.0}[clip]
            for uid, _ in data:
                score[uid] += w
        for uid in self.nodes:
            score[uid] += min(4.0, len(direct.get(uid, ())) * 0.5)
        score[root["uuid"]] = 2000.0
        chosen = set(sorted(self.nodes, key=score.get, reverse=True)[:18])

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


def _shelter_occlusion_check() -> str:
    """Return a clean guard that skips players standing within 1.8b behind any active UID shelter."""
    return "unless entity @e[type=marker,tag=tm.v5.shelter,distance=..2.6]"


def build_lux_v5(out: Path) -> None:
    dp_root = out / "core/data" / NS
    # Damage macros resolve registry keys only when a hit actually occurs.
    damage = dp_root / "damage_type/boss_lux_fire.json"
    damage.parent.mkdir(parents=True, exist_ok=True)
    damage.write_text(json.dumps({"message_id": "inFire", "scaling": "never",
                                  "effects": "burning", "exhaustion": 0.1}), encoding="utf-8")
    fn_base = dp_root / "function/dp_boss/v5/lux"
    assets = out / "resources/assets" / NS

    def fn(key: str, *lines: str) -> None:
        cleaned = [l for l in lines if l is not None]
        _write(fn_base / f"{key}.mcfunction", cleaned)

    # 1. Build V5 Lux rig + export 7 V5 props.
    rig = LuxV5Rig()
    rig.export(assets)
    (out / "models").mkdir(parents=True, exist_ok=True)
    (out / "models/luxtructosaurus_v5.bbmodel").write_text(
        json.dumps(rig.model, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
    )
    props = compile_all_props()
    emit_prop_functions(props, assets, fn, CALL, UID)

    # 2. Rewrite spawn/luxtructosaurus.mcfunction with V5 tags & 18-part rig.
    dp_boss_dir = dp_root / "function/dp_boss"
    spawn_path = dp_boss_dir / "spawn/luxtructosaurus.mcfunction"
    lines = spawn_path.read_text(encoding="utf-8").splitlines()
    idx = next(i for i, l in enumerate(lines) if l.startswith("summon minecraft:item_display"))
    lines = [
        l.replace('"tm.v4.arena"', '"tm.v4.arena","tm.v5.lux"')
        .replace('"tm.v4.anchor"', '"tm.v4.anchor","tm.v5.anchor"')
        for l in lines
        if not l.startswith("summon minecraft:item_display")
    ]
    lines[0] = f"# V5 pilot luxtructosaurus - {len(rig.parts)} parts + 7 VFX props"
    lines[idx:idx] = [
        'summon minecraft:item_display ~ ~ ~ {Tags:["tm.dp_part","tm.v5.rig","tm.dp_new","tm.bid.luxtructosaurus","tm.v5.p.'
        + part
        + '"],item:{id:"minecraft:flint",count:1,components:{"minecraft:item_model":"'
        + f"{NS}:boss/luxtructosaurus/{part}"
        + '"}},item_display:"fixed",teleport_duration:2,interpolation_duration:2,transformation:'
        + mat
        + "}"
        for part, mat in rig.pose("idle", 0, 48)
    ]
    _write(spawn_path, lines)

    # 3. Emit AI engine & scoreboards.
    emit_lux_ai(fn, CALL, UID, OPEN)
    with (dp_boss_dir / "init.mcfunction").open("a", encoding="utf-8") as init_out:
        init_out.write(f"{CALL}ai/init_obj\n")

    # 4. Patch dispatch hooks cleanly so only Lux uses V5 while 21 other bosses keep V4.
    def patch_file(rel: str, before: str, after: str) -> None:
        p = dp_boss_dir / rel
        text = p.read_text(encoding="utf-8")
        assert text.count(before) == 1, (rel, before)
        p.write_text(text.replace(before, after), encoding="utf-8")

    patch_file(
        "v4/arena/tick.mcfunction",
        "execute if entity @s[tag=tm.bid.luxtructosaurus] run function trip_monogatari:dp_boss/v4/arena/luxtructosaurus/brain",
        f"execute if entity @s[tag=tm.v5.lux] run return run {CALL}tick",
    )
    patch_file(
        "handle_anchor_death.mcfunction",
        "execute if entity @s[tag=tm.v4.anchor] run function trip_monogatari:dp_boss/v4/arena/cleanup",
        f"execute if entity @s[tag=tm.v5.anchor] run {CALL}cleanup_all\nexecute if entity @s[tag=tm.v4.anchor] run function trip_monogatari:dp_boss/v4/arena/cleanup",
    )
    patch_file(
        "tick_2t.mcfunction",
        "# Belt-and-suspenders",
        f"{CALL}global_tick\n# Belt-and-suspenders",
    )

    # 5. Body pose functions for idle, walk, hurt, and all 8 V5 clips.
    pose_defs = [
        ("idle", "idle", 48, 6),
        ("walk", "walk", 24, 4),
        ("hurt", "hurt", 16, 4),
        *[(m.key, m.id, m.total_t, 2) for m in LUX_MOVES],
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
                    f"execute as @e[type=item_display,tag=tm.v5.rig,tag=tm.v5.p.{part},distance=..48] {UID} run data merge entity @s {{start_interpolation:0,interpolation_duration:{step},transformation:{mat}}}"
                )
            if frame_lines:
                fn(f"pose/{state}/{t}", *frame_lines)
                calls.append(_at(t, f"{CALL}pose/{state}/{t}"))
        fn(f"pose/{state}", *calls)

    # 6. Shared hit macro + shelter / lock helpers + cleanup.
    fn(
        "hit_apply",
        "$execute if entity @s[tag=tm.v5.hit.$(uid).$(turn)] run return 0",
        "$tag @s add tm.v5.hit.$(uid).$(turn)",
        f"scoreboard players add @n[type=minecraft:{CARRIER},tag=tm.v5.casting,distance=..48] v5.hits 1",
        f"$damage @s $(dmg) {DMG_TYPE} by @n[type=minecraft:{CARRIER},tag=tm.v5.casting,distance=..48]",
    )

    # Store uid+turn+dmg helper.
    def hit_cmd(dmg: int, extra_tag: str = "", guard: str = "") -> str:
        prefix = f"execute {guard} " if guard else "execute "
        tag_part = f"run tag @s add {extra_tag}" if extra_tag else ""
        return "\n".join(
            [
                f"data modify storage {NS}:v5_hit dmg set value {dmg}",
                f"{prefix}run {CALL}hit_apply with storage {NS}:v5_hit",
                *([] if not tag_part else [f"{prefix}{tag_part}"]),
            ]
        )

    # Safe cleanup scoped strictly to UID (+ optional turn).
    fn(
        "cleanup_turn",
        f"execute as @e[type=item_display,tag=tm.v5.prop,tag=!tm.v5.shelter_prop,distance=..64] {TURN} run kill @s",
        f"execute as @e[type=marker,tag=tm.v5.mark,distance=..64] {TURN} run kill @s",
        f"execute as @e[type=interaction,tag=tm.v5.heart_lock,distance=..64] {TURN} run kill @s",
        f"execute as @e[type=marker,tag=tm.v5.shelter,tag=tm.v5.shelter_hold,scores={{v5.shelter_ttl=..12}},distance=..64] {UID} run scoreboard players set @s v5.shelter_ttl 12",
        f"execute as @e[type=marker,tag=tm.v5.shelter,distance=..64] {UID} run tag @s remove tm.v5.shelter_hold",
        f"execute as @e[type=marker,tag=tm.v5.shelter,distance=..64] {UID} run scoreboard players set @s v5.shelter_hold 0",
    )
    fn(
        "cleanup_all",
        f"execute as @e[type=item_display,tag=tm.v5.prop,distance=..64] {UID} run kill @s",
        f"execute as @e[type=marker,tag=tm.v5.mark,distance=..64] {UID} run kill @s",
        f"execute as @e[type=marker,tag=tm.v5.shelter,distance=..64] {UID} run kill @s",
        f"execute as @e[type=interaction,tag=tm.v5.heart_lock,distance=..64] {UID} run kill @s",
    )
    fn(
        "cleanup_orphans",
        "scoreboard players operation #chk tm.boss_uid = @s tm.boss_uid",
        "scoreboard players set #alive v5.hits 0",
        f"execute as @e[type=minecraft:{CARRIER},tag=tm.v5.lux,distance=..64] if score @s tm.boss_uid = #chk tm.boss_uid run scoreboard players set #alive v5.hits 1",
        "execute if score #alive v5.hits matches 0 run kill @s",
    )

    # Shelter spawn, TTL/hold maintenance, and max-3 cap per boss UID.
    fn(
        "shelter/init_marker",
        "scoreboard players operation @s tm.boss_uid = #v5 tm.boss_uid",
        "scoreboard players operation @s v5.turn = #v5 v5.turn",
        "scoreboard players set @s v5.shelter_ttl 240",
        "scoreboard players set @s v5.shelter_hold 0",
        f"{CALL}prop/lux_shelter/spawn",
        f"execute as @e[type=item_display,tag=tm.v5.prop.lux_shelter,distance=..2] {TURN} run tag @s add tm.v5.shelter_prop",
    )
    fn(
        "shelter/spawn",
        "scoreboard players set #scnt v5.shelters 0",
        f"execute as @e[type=marker,tag=tm.v5.shelter,distance=..64] {UID} run scoreboard players add #scnt v5.shelters 1",
        f"execute if score #scnt v5.shelters matches 3.. as @e[type=marker,tag=tm.v5.shelter,tag=!tm.v5.shelter_hold,distance=..64,limit=1,sort=furthest] {UID} run {CALL}shelter/despawn",
        f'execute summon minecraft:marker run {CALL}shelter/bind',
    )
    fn(
        "shelter/bind",
        "tag @s add tm.v5.shelter",
        "tag @s add tm.dp_part",
        f"{CALL}shelter/init_marker",
    )
    fn(
        "shelter/despawn",
        "scoreboard players operation #dt v5.turn = @s v5.turn",
        f"execute as @e[type=item_display,tag=tm.v5.prop.lux_shelter,distance=..4] {UID} if score @s v5.turn = #dt v5.turn run kill @s",
        "kill @s",
    )
    fn(
        "shelter/tick_one",
        "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
        "scoreboard players operation #v5 v5.turn = @s v5.turn",
        "scoreboard players add @s v5.time 2",
        "execute if score @s v5.time matches 20.. run scoreboard players set @s v5.time 0",
        "scoreboard players operation #pt v5.time = @s v5.time",
        f"{CALL}prop/lux_shelter/animate",
        "particle minecraft:end_rod ~ ~1.2 ~ 0.8 0.5 0.8 0.01 2 normal @a[distance=..32]",
        "execute if score @s v5.shelter_ttl matches 1.. unless entity @s[tag=tm.v5.shelter_hold] run scoreboard players remove @s v5.shelter_ttl 2",
        f"execute if score @s v5.shelter_ttl matches ..0 unless entity @s[tag=tm.v5.shelter_hold] run {CALL}shelter/despawn",
    )

    # Global tick (runs every 2t): shelter animation/TTL, orphan sweep, safe landing & air_lock decay.
    fn(
        "global_tick",
        f"execute as @e[type=marker,tag=tm.v5.shelter] at @s run {CALL}shelter/tick_one",
        f"execute as @e[type=item_display,tag=tm.v5.prop] at @s run {CALL}cleanup_orphans",
        f"execute as @e[type=marker,tag=tm.v5.mark] at @s run {CALL}cleanup_orphans",
        f"execute as @e[type=interaction,tag=tm.v5.heart_lock] at @s run {CALL}cleanup_orphans",
        "execute as @a[scores={v5.air_lock=1..}] run scoreboard players remove @s v5.air_lock 2",
        # Clear Cataclysm fall protection ONLY when the tagged player has safely landed.
        "execute as @a[tag=tm.v5.cat_lifted,nbt={OnGround:1b}] run effect clear @s minecraft:slow_falling",
        "execute as @a[tag=tm.v5.cat_lifted,nbt={OnGround:1b}] run scoreboard players set @s v5.air_lock 40",
        "execute as @a[tag=tm.v5.cat_lifted,nbt={OnGround:1b}] run tag @s remove tm.v5.cat_lifted",
    )

    # Marker bind helper for meteor/vent/cataclysm anchors.
    fn(
        "mark/bind",
        "tag @s add tm.v5.mark",
        "tag @s add tm.dp_part",
        "scoreboard players operation @s tm.boss_uid = #v5 tm.boss_uid",
        "scoreboard players operation @s v5.turn = #v5 v5.turn",
    )

    # Per-move begin / rest / release helpers.
    fn(
        "begin_common",
        "scoreboard players add @s v5.turn 1",
        "scoreboard players set @s v5.time 0",
        "scoreboard players set @s v5.hits 0",
        "tag @s add tm.v4.lock",
        "tag @s add tm.v5.winding",
        "data merge entity @s {NoAI:1b,Motion:[0d,0d,0d]}",
        "tp @s ~ ~ ~ ~ 0",
        f"execute {ANCHOR} run tp @s ~ ~ ~ ~ 0",
        "playsound minecraft:block.note_block.bell hostile @a[distance=..40] ~ ~ ~ 1 0.75",
    )
    fn(
        "rest",
        "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
        "scoreboard players operation #v5 v5.turn = @s v5.turn",
        f"{CALL}cleanup_turn",
        "scoreboard players operation @s v5.wait = @s v5.rec_t",
        "scoreboard players set @s v5.mode 99",
        "scoreboard players set @s v5.time 0",
        "tag @s remove tm.v5.winding",
        "tag @s add tm.v4.open",
        f"{CALL}pose/hurt",
        "execute at @s run function trip_monogatari:vfx/shared/recovery/cue",
    )
    fn(
        "release",
        "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
        "scoreboard players operation #v5 v5.turn = @s v5.turn",
        f"{CALL}cleanup_turn",
        "data merge entity @s {NoAI:0b}",
        "scoreboard players set @s v5.mode 0",
        "scoreboard players set @s v5.time 0",
        "tag @s remove tm.v4.open",
        "tag @s remove tm.v4.lock",
        "tag @s remove tm.v5.winding",
        "tag @s remove tm.v5.cat_wide",
        "tag @s remove tm.v5.dual",
        "tag @s remove tm.v5.lock_broken",
        "tag @a[tag=tm.v5.cat_wave_hit,distance=..48] remove tm.v5.cat_wave_hit",
        "tag @a[tag=tm.v5.in_gap,distance=..48] remove tm.v5.in_gap",
    )

    def write_begin(m: V5Move, extra: list[str] | None = None) -> None:
        fn(
            f"{m.key}/begin",
            f"# {m.id} ({m.title})",
            f"{CALL}begin_common",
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
            f"execute store result storage {NS}:v5_hit uid int 1 run scoreboard players get @s tm.boss_uid",
            f"execute store result storage {NS}:v5_hit turn int 1 run scoreboard players get @s v5.turn",
            *(extra or []),
        )

    # 7. Flagship 1: LuxMeteorStomp (+ dual meteor P3 variant).
    m_meteor = LUX_BY_ID["LuxMeteorStomp"]
    write_begin(
        m_meteor,
        [
            "execute if entity @s[tag=tm.v5.p3] if entity @a[gamemode=survival,distance=9..28] run tag @s add tm.v5.dual",
            f"execute at @a[tag=tm.v5.target,limit=1] run {CALL}ai/measure_ceiling",
            f"execute if entity @a[tag=tm.v5.target,limit=1] run scoreboard players operation #ceil v5.ceil = @s v5.ceil",
            f"execute if score @s v5.ceil matches ..10 run return run {CALL}release",
            f"execute at @a[tag=tm.v5.target,limit=1] positioned ~ ~ ~ summon minecraft:marker run {CALL}{m_meteor.key}/bind_p1",
            f"execute if entity @s[tag=tm.v5.dual] at @a[gamemode=survival,distance=9..28,limit=1,sort=furthest] positioned ~ ~ ~ summon minecraft:marker run {CALL}{m_meteor.key}/bind_p2",
            f"execute unless entity @e[type=marker,tag=tm.v5.mark.m1,distance=..32] {TURN} positioned ^ ^ ^7 summon minecraft:marker run {CALL}{m_meteor.key}/bind_p1",
        ],
    )
    fn(f"{m_meteor.key}/bind_p1", f"{CALL}mark/bind", "tag @s add tm.v5.mark.m1")
    fn(f"{m_meteor.key}/bind_p2", f"{CALL}mark/bind", "tag @s add tm.v5.mark.m2")
    fn(
        f"{m_meteor.key}/spawn_warn",
        f"{CALL}prop/lux_warning/spawn",
        "playsound minecraft:entity.iron_golem.step hostile @a[distance=..40] ~ ~ ~ 1.4 0.5",
    )
    fn(
        f"{m_meteor.key}/spawn_meteor",
        f"{CALL}prop/lux_meteor/spawn",
        "playsound minecraft:entity.blaze.shoot hostile @a[distance=..40] ~ ~ ~ 1.2 0.55",
    )
    # Build parabolic meteor drop frames (t20..42, H=8 low / H=12 mid / H=15 high from ceiling clearance).
    for h_tag, h_val in (("low", 8.0), ("mid", 12.0), ("high", 15.0)):
        for t in range(20, 44, 2):
            u = (t - 20) / 24.0
            y = 1.1 + h_val * (1.0 - u * u)
            fn(
                f"{m_meteor.key}/drop_{h_tag}_{t}",
                f"execute positioned ~ ~{y:.3f} ~ as @e[type=item_display,tag=tm.v5.prop.lux_meteor,distance=..48] {TURN} run tp @s ~ ~ ~",
                f"particle minecraft:campfire_cosy_smoke ~ ~{y + 0.5:.3f} ~ 0.4 0.4 0.4 0.02 3 normal @a[distance=..48]",
            )
    fn(
        f"{m_meteor.key}/impact",
        f"{CALL}prop/lux_meteor/clear",
        f"{CALL}prop/lux_warning/clear",
        "playsound minecraft:entity.generic.explode hostile @a[distance=..48] ~ ~ ~ 1.4 0.7",
        "particle minecraft:flash{color:[1.0,0.84,0.49,1.0]} ~ ~0.8 ~ 0 0 0 0 1 force @a[distance=..48]",
        *[
            f"particle minecraft:lava ~{math.cos(math.radians(a)) * 2.0:.2f} ~0.9 ~{math.sin(math.radians(a)) * 2.0:.2f} 0.2 0.4 0.2 0.08 4 normal @a[distance=..48]"
            for a in range(0, 360, 60)
        ],
        "particle minecraft:campfire_cosy_smoke ~ ~0.4 ~ 1.8 0.3 1.8 0.03 18 normal @a[distance=..48]",
        # Inner core 12 HP (r <= 2.0, un-sheltered)
        hit_cmd(12, guard="as @a[gamemode=survival,distance=..2.0] at @s " + _shelter_occlusion_check()),
        # Outer ring 7 HP (2.0 < r <= 3.5, un-sheltered; hit_apply skips anyone already tagged this turn)
        hit_cmd(7, guard="as @a[gamemode=survival,distance=2.0..3.5] at @s " + _shelter_occlusion_check()),
    )
    fn(
        f"{m_meteor.key}/cast",
        f"{CALL}pose/{m_meteor.key}",
        _at(8, f"execute as @e[type=marker,tag=tm.v5.mark.m1,distance=..48] {TURN} at @s run {CALL}{m_meteor.key}/spawn_warn"),
        _at("8..44", "scoreboard players operation #pt v5.time = @s v5.time"),
        _at("8..44", "scoreboard players remove #pt v5.time 8"),
        _at("8..44", f"{CALL}prop/lux_warning/animate"),
        _at(20, f"execute as @e[type=marker,tag=tm.v5.mark.m1,distance=..48] {TURN} at @s run {CALL}{m_meteor.key}/spawn_meteor"),
        _at("20..42", "scoreboard players operation #pt v5.time = @s v5.time"),
        _at("20..42", "scoreboard players remove #pt v5.time 20"),
        _at("20..42", f"{CALL}prop/lux_meteor/animate"),
        *[
            line
            for t in range(20, 44, 2)
            for line in (
                _at(t, f"execute if score @s v5.ceil matches ..13 as @e[type=marker,tag=tm.v5.mark.m1,distance=..48] {TURN} at @s run {CALL}{m_meteor.key}/drop_low_{t}"),
                _at(t, f"execute if score @s v5.ceil matches 14..15 as @e[type=marker,tag=tm.v5.mark.m1,distance=..48] {TURN} at @s run {CALL}{m_meteor.key}/drop_mid_{t}"),
                _at(t, f"execute if score @s v5.ceil matches 16.. as @e[type=marker,tag=tm.v5.mark.m1,distance=..48] {TURN} at @s run {CALL}{m_meteor.key}/drop_high_{t}"),
            )
        ],
        _at(36, "playsound minecraft:block.note_block.hat hostile @a[distance=..40] ~ ~ ~ 1.2 1.8"),
        _at(38, "playsound minecraft:block.note_block.hat hostile @a[distance=..40] ~ ~ ~ 1.2 2.0"),
        _at(44, f"execute as @e[type=marker,tag=tm.v5.mark.m1,distance=..48] {TURN} at @s run {CALL}{m_meteor.key}/impact"),
        # Optional P3 Dual Meteor (+12t offset, same UID+turn hit tag guarantees <=1 hit/player).
        _at(56, f"execute if entity @s[tag=tm.v5.dual] as @e[type=marker,tag=tm.v5.mark.m2,distance=..48] {TURN} at @s run {CALL}{m_meteor.key}/impact"),
        _at(78, f"{CALL}rest"),
    )

    # 8. Flagship 2: LuxVolcanicEruption (3 vents t12/24/36, erupt t32/44/56, shelters t44/56/68).
    m_erupt = LUX_BY_ID["LuxVolcanicEruption"]
    write_begin(
        m_erupt,
        [
            f"execute at @s positioned ^ ^ ^4 summon minecraft:marker run {CALL}{m_erupt.key}/bind_v1",
            f"execute at @s positioned ^-3.2 ^ ^7 summon minecraft:marker run {CALL}{m_erupt.key}/bind_v2",
            f"execute at @s positioned ^3.2 ^ ^10 summon minecraft:marker run {CALL}{m_erupt.key}/bind_v3",
            "playsound minecraft:entity.ravager.roar hostile @a[distance=..40] ~ ~ ~ 0.9 0.5",
        ],
    )
    for v_idx in (1, 2, 3):
        fn(f"{m_erupt.key}/bind_v{v_idx}", f"{CALL}mark/bind", f"tag @s add tm.v5.mark.v{v_idx}")
        fn(
            f"{m_erupt.key}/vent_{v_idx}_start",
            f"{CALL}prop/lux_vent/spawn",
            f"playsound minecraft:block.lava.extinguish hostile @a[distance=..40] ~ ~ ~ 0.8 {0.7 + 0.2 * v_idx:.2f}",
        )
        fn(
            f"{m_erupt.key}/vent_{v_idx}_erupt",
            "playsound minecraft:block.lava.pop hostile @a[distance=..40] ~ ~ ~ 1.4 0.7",
            "particle minecraft:lava ~ ~1.5 ~ 0.8 1.5 0.8 0.1 14 normal @a[distance=..48]",
            "particle minecraft:flame ~ ~3.2 ~ 0.6 1.2 0.6 0.05 16 normal @a[distance=..48]",
            hit_cmd(10, guard="as @a[gamemode=survival,distance=..2.0]"),
        )
        fn(
            f"{m_erupt.key}/vent_{v_idx}_cool",
            f"execute as @e[type=item_display,tag=tm.v5.prop.lux_vent,distance=..3] {TURN} run kill @s",
            f"{CALL}shelter/spawn",
        )
    vent_anim_lines: list[str] = []
    for v_idx, t_start in ((1, 12), (2, 24), (3, 36)):
        t_end = t_start + 32
        vent_anim_lines.extend(
            [
                _at(f"{t_start}..{t_end}", "scoreboard players operation #pt v5.time = @s v5.time"),
                _at(f"{t_start}..{t_end}", f"scoreboard players remove #pt v5.time {t_start}"),
                _at(
                    f"{t_start}..{t_end}",
                    f"execute as @e[type=marker,tag=tm.v5.mark.v{v_idx},distance=..48] {TURN} at @s run {CALL}prop/lux_vent/animate_local",
                ),
            ]
        )
    fn(
        f"{m_erupt.key}/cast",
        f"{CALL}pose/{m_erupt.key}",
        _at("0..12", "particle minecraft:flame ~ ~2.2 ~ 1.2 0.4 1.2 0.02 6 normal @a[distance=..40]"),
        _at(12, f"execute as @e[type=marker,tag=tm.v5.mark.v1,distance=..48] {TURN} at @s run {CALL}{m_erupt.key}/vent_1_start"),
        _at(24, f"execute as @e[type=marker,tag=tm.v5.mark.v2,distance=..48] {TURN} at @s run {CALL}{m_erupt.key}/vent_2_start"),
        _at(36, f"execute as @e[type=marker,tag=tm.v5.mark.v3,distance=..48] {TURN} at @s run {CALL}{m_erupt.key}/vent_3_start"),
        *vent_anim_lines,
        _at(32, f"execute as @e[type=marker,tag=tm.v5.mark.v1,distance=..48] {TURN} at @s run {CALL}{m_erupt.key}/vent_1_erupt"),
        _at(44, f"execute as @e[type=marker,tag=tm.v5.mark.v2,distance=..48] {TURN} at @s run {CALL}{m_erupt.key}/vent_2_erupt"),
        _at(56, f"execute as @e[type=marker,tag=tm.v5.mark.v3,distance=..48] {TURN} at @s run {CALL}{m_erupt.key}/vent_3_erupt"),
        _at(44, f"execute as @e[type=marker,tag=tm.v5.mark.v1,distance=..48] {TURN} at @s run {CALL}{m_erupt.key}/vent_1_cool"),
        _at(56, f"execute as @e[type=marker,tag=tm.v5.mark.v2,distance=..48] {TURN} at @s run {CALL}{m_erupt.key}/vent_2_cool"),
        _at(68, f"execute as @e[type=marker,tag=tm.v5.mark.v3,distance=..48] {TURN} at @s run {CALL}{m_erupt.key}/vent_3_cool"),
        _at(98, f"{CALL}rest"),
    )

    # 9. Flagship 3: LuxExtinctionCataclysm (50 deg w/ shelter, 70 deg w/o; lift 5 vs heat 9 mutually exclusive).
    m_cat = LUX_BY_ID["LuxExtinctionCataclysm"]
    write_begin(
        m_cat,
        [
            "scoreboard players set #sh v5.shelters 0",
            f"execute as @e[type=marker,tag=tm.v5.shelter,distance=..48] {UID} run scoreboard players add #sh v5.shelters 1",
            f"execute if score #sh v5.shelters matches 1.. as @e[type=marker,tag=tm.v5.shelter,distance=..48] {UID} run tag @s add tm.v5.shelter_hold",
            f"execute if score #sh v5.shelters matches 1.. as @e[type=marker,tag=tm.v5.shelter,distance=..48] {UID} run scoreboard players set @s v5.shelter_hold 1",
            "execute if score #sh v5.shelters matches 0 run tag @s add tm.v5.cat_wide",
            f"execute at @s positioned ^ ^4 ^-3 run {CALL}prop/lux_fractured_sun/spawn",
            "playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..48] ~ ~ ~ 1.4 0.6",
        ],
    )
    # Safe-sector disk markers strictly exclude center r <= 2.0b.
    def _safe_sector_lines(angles_deg: tuple[int, ...], tan_deg: float) -> list[str]:
        out_lines = ["tag @a[tag=tm.v5.in_gap,distance=..48] remove tm.v5.in_gap"]
        for r in (3.5, 5.5, 7.5, 9.5, 11.5, 13.0):
            rad = round(min(r * math.tan(math.radians(tan_deg)), r - 2.05), 3)
            for ang in angles_deg:
                dx = round(r * math.sin(math.radians(ang)), 3)
                dz = round(r * math.cos(math.radians(ang)), 3)
                out_lines.append(
                    f"execute positioned ^{dx} ^ ^{dz} run tag @a[gamemode=survival,distance=..{rad}] add tm.v5.in_gap"
                )
        return out_lines

    fn(f"{m_cat.key}/mark_safe_50", *_safe_sector_lines((-20, 20, 160, 200), 25.0))
    fn(f"{m_cat.key}/mark_safe_70", *_safe_sector_lines((-28, 0, 28, 152, 180, 208), 22.0))
    fn(
        f"{m_cat.key}/check_headroom",
        "tag @s remove tm.v5.headroom_ok",
        f"execute if block ~ ~2 ~ {OPEN} if block ~ ~3 ~ {OPEN} if block ~ ~4 ~ {OPEN} if block ~ ~5 ~ {OPEN} if block ~ ~6 ~ {OPEN} run tag @s add tm.v5.headroom_ok",
    )
    fn(
        f"{m_cat.key}/wave_hit_one",
        "execute if entity @s[tag=tm.v5.cat_wave_hit] run return 0",
        "tag @s add tm.v5.cat_wave_hit",
        hit_cmd(5),
        f"{CALL}{m_cat.key}/check_headroom",
        "execute if entity @s[tag=tm.v5.headroom_ok] run effect give @s minecraft:levitation 1 6 true",
        "execute if entity @s[tag=tm.v5.headroom_ok] run tag @s add tm.v5.cat_lifted",
        "execute unless entity @s[tag=tm.v5.headroom_ok] run effect give @s minecraft:slowness 1 2 true",
    )
    # Continuous annulus sweep from t40..54 (0..14b in 2t steps), skipping safe sectors and shelters.
    for idx_step, t in enumerate(range(40, 55, 2)):
        r_lo = idx_step * 2.0
        r_hi = min(14.0, r_lo + 2.5)
        fn(
            f"{m_cat.key}/sweep_{t}",
            f"execute unless entity @s[tag=tm.v5.cat_wide] run {CALL}{m_cat.key}/mark_safe_50",
            f"execute if entity @s[tag=tm.v5.cat_wide] run {CALL}{m_cat.key}/mark_safe_70",
            f"execute as @a[gamemode=survival,tag=!tm.v5.in_gap,distance={r_lo:.1f}..{r_hi:.1f}] at @s {_shelter_occlusion_check()} run {CALL}{m_cat.key}/wave_hit_one",
            "tag @a[tag=tm.v5.in_gap,distance=..48] remove tm.v5.in_gap",
        )
    fn(
        f"{m_cat.key}/heat_sweep",
        f"execute unless entity @s[tag=tm.v5.cat_wide] run {CALL}{m_cat.key}/mark_safe_50",
        f"execute if entity @s[tag=tm.v5.cat_wide] run {CALL}{m_cat.key}/mark_safe_70",
        "playsound minecraft:entity.blaze.ambient hostile @a[distance=..48] ~ ~ ~ 1.4 0.5",
        "particle minecraft:flame ~ ~2.0 ~ 6 1.5 6 0.04 40 normal @a[distance=..48]",
        hit_cmd(9, guard="as @a[gamemode=survival,distance=..14,tag=!tm.v5.cat_wave_hit,tag=!tm.v5.in_gap] at @s " + _shelter_occlusion_check()),
        "tag @a[tag=tm.v5.in_gap,distance=..48] remove tm.v5.in_gap",
    )
    fn(
        f"{m_cat.key}/cast",
        f"{CALL}pose/{m_cat.key}",
        _at("0..40", "scoreboard players operation #pt v5.time = @s v5.time"),
        _at("0..40", f"{CALL}prop/lux_fractured_sun/animate"),
        _at(4, "playsound minecraft:block.note_block.basedrum hostile @a[distance=..48] ~ ~ ~ 1.4 0.5"),
        _at(10, "playsound minecraft:block.note_block.basedrum hostile @a[distance=..48] ~ ~ ~ 1.4 0.6"),
        _at(16, "playsound minecraft:block.note_block.basedrum hostile @a[distance=..48] ~ ~ ~ 1.4 0.7"),
        _at("0..38", "particle minecraft:end_rod ^ ^0.4 ^6 0.2 0.1 2.0 0.01 3 force @a[distance=..48]"),
        _at("0..38", "particle minecraft:end_rod ^ ^0.4 ^-6 0.2 0.1 2.0 0.01 3 force @a[distance=..48]"),
        _at(40, f"execute unless entity @s[tag=tm.v5.cat_wide] run {CALL}prop/lux_uplift/spawn"),
        _at(40, f"execute if entity @s[tag=tm.v5.cat_wide] run {CALL}prop/lux_uplift_wide/spawn"),
        _at("40..54", "scoreboard players operation #pt v5.time = @s v5.time"),
        _at("40..54", "scoreboard players remove #pt v5.time 40"),
        _at("40..54", f"execute unless entity @s[tag=tm.v5.cat_wide] run {CALL}prop/lux_uplift/animate"),
        _at("40..54", f"execute if entity @s[tag=tm.v5.cat_wide] run {CALL}prop/lux_uplift_wide/animate"),
        *[_at(t, f"{CALL}{m_cat.key}/sweep_{t}") for t in range(40, 55, 2)],
        _at(54, f"{CALL}prop/lux_fractured_sun/clear"),
        _at(54, f"{CALL}prop/lux_uplift/clear"),
        _at(54, f"{CALL}prop/lux_uplift_wide/clear"),
        _at(56, "execute as @a[tag=tm.v5.cat_lifted,distance=..48] run effect give @s minecraft:slow_falling 5 0 true"),
        _at(68, f"{CALL}{m_cat.key}/heat_sweep"),
        _at(76, f"{CALL}rest"),
    )

    # 10. Playable V5 routines for moves 4-8.
    def simple_move(mid: str, extra_begin: list[str], extra_cast: list[str]) -> None:
        m = LUX_BY_ID[mid]
        write_begin(m, extra_begin)
        fn(f"{m.key}/cast", f"{CALL}pose/{m.key}", *extra_cast, _at(m.total_t, f"{CALL}rest"))

    # 4: LuxBasaltJaw (t20 bite + t32 shards, 8 HP)
    simple_move(
        "LuxBasaltJaw",
        ["playsound minecraft:entity.ravager.bite hostile @a[distance=..32] ~ ~ ~ 1.0 0.7"],
        [
            _at("0..18", "particle minecraft:flame ^1.2 ^1.6 ^2.6 0.3 0.2 0.3 0.01 3 normal @a[distance=..32]"),
            _at(20, hit_cmd(8, guard="positioned ^ ^1 ^2.8 as @a[gamemode=survival,distance=..2.8]")),
            _at(20, "playsound minecraft:entity.evoker_fangs.attack hostile @a[distance=..32] ~ ~ ~ 1.2 0.8"),
            _at(32, hit_cmd(8, guard="positioned ^1.6 ^1 ^4.2 as @a[gamemode=survival,distance=..2.6]")),
            _at(32, "particle minecraft:lava ^1.6 ^1.0 ^4.2 0.8 0.3 0.8 0.08 8 normal @a[distance=..32]"),
        ],
    )
    # 5: LuxTailKiln (t24 rear slam + t38 reverse sweep, 9 HP)
    simple_move(
        "LuxTailKiln",
        ["playsound minecraft:block.basalt.break hostile @a[distance=..32] ~ ~ ~ 1.2 0.6"],
        [
            _at("0..22", "particle minecraft:smoke ^ ^0.4 ^-4.5 1.2 0.2 1.2 0.02 4 normal @a[distance=..32]"),
            _at(24, hit_cmd(9, guard="positioned ^ ^1 ^-4.5 as @a[gamemode=survival,distance=..4.5]")),
            _at(24, "playsound minecraft:block.anvil.land hostile @a[distance=..32] ~ ~ ~ 1.0 0.6"),
            _at(38, hit_cmd(9, guard="positioned ^-2.5 ^1 ^-4.5 as @a[gamemode=survival,distance=..4.5]")),
            _at(38, "particle minecraft:sweep_attack ^ ^1.0 ^-4.5 1.5 0.2 1.5 0 2 normal @a[distance=..32]"),
        ],
    )
    # 6: LuxAshLung (t28 ash lane 4x12 with safe pockets, 8 HP)
    simple_move(
        "LuxAshLung",
        ["playsound minecraft:entity.blaze.ambient hostile @a[distance=..32] ~ ~ ~ 1.0 0.5"],
        [
            _at("0..26", "particle minecraft:ash ^ ^1.8 ^4.0 1.2 0.5 3.0 0.02 8 normal @a[distance=..36]"),
            _at(28, hit_cmd(8, guard="positioned ^ ^1 ^6.0 as @a[gamemode=survival,distance=..2.6]")),
            _at(28, hit_cmd(8, guard="positioned ^ ^1 ^10.5 as @a[gamemode=survival,distance=..2.6]")),
            _at(28, "particle minecraft:white_ash ^ ^1.2 ^8.0 1.8 0.8 4.0 0.04 20 normal @a[distance=..40]"),
            _at(28, "playsound minecraft:entity.ender_dragon.flap hostile @a[distance=..40] ~ ~ ~ 1.2 0.6"),
        ],
    )
    # 7: LuxObsidianRain (t30/38/46 three oblique lanes, 10 HP)
    simple_move(
        "LuxObsidianRain",
        ["playsound minecraft:block.amethyst_block.chime hostile @a[distance=..36] ~ ~ ~ 1.1 0.6"],
        [
            _at(30, hit_cmd(10, guard="positioned ^-4 ^1 ^6 as @a[gamemode=survival,distance=..2.6]")),
            _at(30, "particle minecraft:crit ^-4 ^2.0 ^6 0.6 1.2 2.4 0.1 12 normal @a[distance=..40]"),
            _at(38, hit_cmd(10, guard="positioned ^0 ^1 ^8 as @a[gamemode=survival,distance=..2.6]")),
            _at(38, "particle minecraft:crit ^0 ^2.0 ^8 0.6 1.2 2.4 0.1 12 normal @a[distance=..40]"),
            _at(46, hit_cmd(10, guard="positioned ^4 ^1 ^10 as @a[gamemode=survival,distance=..2.6]")),
            _at(46, "particle minecraft:crit ^4 ^2.0 ^10 0.6 1.2 2.4 0.1 12 normal @a[distance=..40]"),
        ],
    )
    # 8: LuxHeartFracture (t32 wave 1 + t48 wave 2; breakable lock node before t32 cancels wave 2)
    m_heart = LUX_BY_ID["LuxHeartFracture"]
    fn(
        f"{m_heart.key}/bind_lock",
        "tag @s add tm.v5.heart_lock",
        "tag @s add tm.dp_part",
        "scoreboard players operation @s tm.boss_uid = #v5 tm.boss_uid",
        "scoreboard players operation @s v5.turn = #v5 v5.turn",
        "data merge entity @s {width:1.4f,height:1.6f,response:1b}",
    )
    fn(
        f"{m_heart.key}/check_lock",
        "execute if data entity @s attack run tag @n[type=iron_golem,tag=tm.v5.lux,distance=..32] add tm.v5.lock_broken",
        "execute if data entity @s attack run playsound minecraft:block.glass.break hostile @a[distance=..32] ~ ~ ~ 1.2 1.2",
        "execute if data entity @s attack run kill @s",
        "particle minecraft:end_rod ~ ~0.9 ~ 0.25 0.3 0.25 0.02 3 normal @a[distance=..32]",
    )
    simple_move(
        "LuxHeartFracture",
        [
            "tag @s remove tm.v5.lock_broken",
            f"execute at @s positioned ^ ^ ^4 summon minecraft:interaction run {CALL}{m_heart.key}/bind_lock",
            "playsound minecraft:block.beacon.activate hostile @a[distance=..40] ~ ~ ~ 1.2 0.5",
        ],
        [
            _at("0..30", f"execute as @e[type=interaction,tag=tm.v5.heart_lock,distance=..32] {UID} at @s run {CALL}{m_heart.key}/check_lock"),
            _at(32, hit_cmd(11, guard="as @a[gamemode=survival,distance=..8.0]")),
            _at(32, "particle minecraft:soul_fire_flame ~ ~1.0 ~ 3.5 0.4 3.5 0.05 24 normal @a[distance=..40]"),
            _at(48, f"execute unless entity @s[tag=tm.v5.lock_broken] run {CALL}{m_heart.key}/wave2"),
        ],
    )
    fn(
        f"{m_heart.key}/wave2",
        hit_cmd(11, guard="as @a[gamemode=survival,distance=..12.0]"),
        "particle minecraft:flame ~ ~1.0 ~ 5.0 0.5 5.0 0.08 32 normal @a[distance=..40]",
    )

    # 11. Main Lux V5 tick & recovery controller.
    fn(
        "tick",
        "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
        "scoreboard players operation #v5 v5.turn = @s v5.turn",
        f"execute unless score @s v5.mode matches 0..99 run {CALL}ai/init_boss",
        f"{CALL}ai/tick_timers",
        f"execute if score @s v5.mode matches 0 run return run {CALL}idle",
        f"execute {ANCHOR} run tag @s add tm.v5.focus",
        f"execute unless entity @n[type=marker,tag=tm.v5.focus,distance=..48] run return run {CALL}release",
        "tag @s add tm.v5.casting",
        f"execute at @n[type=marker,tag=tm.v5.focus,distance=..48] run {CALL}active",
        "tag @s remove tm.v5.casting",
        "tag @e[type=marker,tag=tm.v5.focus,distance=..48] remove tm.v5.focus",
        f"execute at @s rotated ~ 0 as {RIG_SEL} {UID} run tp @s ~ ~ ~ ~ 0",
        "execute at @s run function trip_monogatari:dp_boss/hitbox_sync_dispatch",
    )
    fn(
        "idle",
        "execute if score @s v5.time matches 48.. run scoreboard players set @s v5.time 0",
        "execute if score @s tm.boss_moving matches 1 if score @s v5.time matches 24.. run scoreboard players set @s v5.time 0",
        f"execute if score @s tm.boss_moving matches 1 run {CALL}pose/walk",
        f"execute unless score @s tm.boss_moving matches 1 run {CALL}pose/idle",
        "scoreboard players add @s v5.time 2",
        "execute if score @s v5.wait matches 1.. run return 0",
        "scoreboard players set @s v5.wait 6",
        f"{CALL}ai/choose",
    )
    fn(
        "active",
        "scoreboard players operation #v5_state v5.mode = @s v5.mode",
        *[
            f"execute if score #v5_state v5.mode matches {m.slot} run {CALL}{m.key}/cast"
            for m in LUX_MOVES
        ],
        f"execute if score #v5_state v5.mode matches 99 run {CALL}pose/hurt",
        f"execute if score #v5_state v5.mode matches 99 if score @s v5.wait matches ..0 run {CALL}release",
        "execute if score #v5_state v5.mode = @s v5.mode run scoreboard players add @s v5.time 2",
    )

    # 12. QA force-cast & control functions + native MC 26.3 dialog.
    for m in LUX_MOVES:
        fn(
            f"force/{m.key}",
            f"execute as @n[type=minecraft:{CARRIER},tag=tm.v5.lux,distance=..48] at @s run {CALL}{m.key}/begin",
        )
    fn(
        "force/luxmeteorstomp_dual",
        f"execute as @n[type=minecraft:{CARRIER},tag=tm.v5.lux,distance=..48] at @s run tag @s add tm.v5.dual",
        f"execute as @n[type=minecraft:{CARRIER},tag=tm.v5.lux,distance=..48] at @s run {CALL}luxmeteorstomp/begin",
    )
    fn("mode_auto", f"execute as @n[type=minecraft:{CARRIER},tag=tm.v5.lux,distance=..48] run scoreboard players set @s v5.manual 0")
    fn("mode_manual", f"execute as @n[type=minecraft:{CARRIER},tag=tm.v5.lux,distance=..48] run scoreboard players set @s v5.manual 1")
    fn("debug_on", f"execute as @n[type=minecraft:{CARRIER},tag=tm.v5.lux,distance=..48] run scoreboard players set @s v5.debug 1")
    fn("debug_off", f"execute as @n[type=minecraft:{CARRIER},tag=tm.v5.lux,distance=..48] run scoreboard players set @s v5.debug 0")
    fn("abort", f"execute as @n[type=minecraft:{CARRIER},tag=tm.v5.lux,distance=..48] at @s run {CALL}release")
    fn(
        "spawn_shelter",
        f"execute as @n[type=minecraft:{CARRIER},tag=tm.v5.lux,distance=..48] run scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
        f"execute as @n[type=minecraft:{CARRIER},tag=tm.v5.lux,distance=..48] run scoreboard players operation #v5 v5.turn = @s v5.turn",
        f"{CALL}shelter/spawn",
    )

    dialog_actions = [
        {
            "label": f"{m.slot}. {m.title} ({m.id})",
            "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/lux/force/{m.key}"},
        }
        for m in LUX_MOVES
    ]
    dialog_actions.extend(
        [
            {"label": "Meteor Dual (P3)", "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/lux/force/luxmeteorstomp_dual"}},
            {"label": "AI: Auto", "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/lux/mode_auto"}},
            {"label": "AI: Manual", "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/lux/mode_manual"}},
            {"label": "Debug: On", "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/lux/debug_on"}},
            {"label": "Debug: Off", "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/lux/debug_off"}},
            {"label": "Spawn Test Shelter", "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/lux/spawn_shelter"}},
            {"label": "Abort Cast", "action": {"type": "minecraft:run_command", "command": f"function {NS}:dp_boss/v5/lux/abort"}},
        ]
    )
    dialog = {
        "type": "minecraft:multi_action",
        "title": {"text": "Luxtructosaurus V5 Pilot Control", "color": "gold"},
        "body": [{"type": "minecraft:plain_message", "contents": "Force any of the 8 V5 moves, switch AI Auto/Manual, toggle debug log, or abort."}],
        "columns": 2,
        "actions": dialog_actions,
    }
    dialog_path = dp_root / "dialog/v5_lux_control.json"
    dialog_path.parent.mkdir(parents=True, exist_ok=True)
    dialog_path.write_text(json.dumps(dialog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(
        f"V5 Lux pilot: {len(rig.parts)} body parts, {len(props)} VFX props, "
        f"{len(list(fn_base.rglob('*.mcfunction')))} v5 lux functions"
    )


def package(dest: Path, *, local: bool = False) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        v4.build(out)
        build_lux_v5(out)
        shutil.copytree(out / "models", dest / "models", dirs_exist_ok=True)
        release = v4.trial.release
        release.RP = out / "resources"
        release.zip_dir(out / "core", dest / "zzzz_trip_monogatari_26_3.zip")
        if local:
            release.zip_dir(out / "resources", dest / "boss_v5_lux_local.zip")
            print("Local V5 Lux pilot only:", dest)
            return
        release.EXT_RP = ROOT / "external-packs/resourcepacks-26.3"
        for dep in json.loads((ROOT / "external-packs/MANIFEST_26_3.json").read_bytes())["resourcepacks"]:
            path = ROOT / dep["file"]
            if not path.exists() or hashlib.sha512(path.read_bytes()).hexdigest() != dep["sha512"]:
                raise ValueError(f"Expected pack from manifest: {path}")
        print(release.build_unified_rp(dest / "boss_v5_lux_unified.zip", strip_shaders=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", action="store_true", help="Build offline pilot ZIP with Trip resources only")
    args = parser.parse_args()
    package(ROOT / "out/boss_v5_lux", local=args.local)
