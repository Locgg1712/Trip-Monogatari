"""Build V5 combat with the Wave 3/4 cast props and the existing V4 body bridge."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tempfile

import build_boss_v4 as v4
from v5_cast_art import emit_cast_art
from v5_cast_rigs import AUTHORS, cast_rig
from build_boss_v5_world import build_world_v5
from v5_ai import ALL_V5_MOVES, V5Move, WAVE3_BOSS_IDS, WAVE4_BOSS_IDS, emit_boss_ai
from v5_dev_bosses import DEV_BOSS_META, DevBossMeta, OPEN, TURN, UID, at, emit_dev_boss_moves

ROOT = Path(__file__).resolve().parents[1]
NS = "trip_monogatari"


def _write(path: Path, lines: list[str] | tuple[str, ...]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def emit_custom_pose(fn, call, rig, move):
    """Only send changed bones. The client's two-tick blend ends on the authored pose."""
    prefix = "pose/" + move.key
    dispatch = []
    previous = {}
    for t in range(0, move.total_t, 2):
        updates = []
        if rig.name == "warped_mosco":
            from v5_mosco import head_command

            # Current pose is the end of the preceding two-tick blend.
            updates.append(head_command(rig, move, t, UID))
        if move.id == "MimicLeapingChomp":
            from v5_mimic import body_command

            updates.append(body_command(rig, move, t, UID))
        for name, mat in rig.pose(move.id, (t + 2) / move.total_t):
            if previous.get(name) == mat:
                continue
            previous[name] = mat
            updates.append(
                f"execute as @e[type=item_display,tag=tm.v4.rig,tag=tm.p.{name},distance=..48] {UID} "
                "run data merge entity @s {start_interpolation:0,interpolation_duration:2,transformation:"
                + mat
                + "}"
            )
        if updates:
            fn(f"{prefix}/{t}", *updates)
            dispatch.append(f"execute if score @s v5.time matches {t} run {call}{prefix}/{t}")
    fn(prefix, *dispatch)


def _build_one_dev_boss(out: Path, boss_id: str) -> None:
    meta: DevBossMeta = DEV_BOSS_META[boss_id]
    carrier = meta.carrier
    dmg_type = meta.dmg_type
    moves = ALL_V5_MOVES[boss_id]
    by_id = {m.id: m for m in moves}
    dp_root = out / "core/data" / NS
    dp_boss_dir = dp_root / "function/dp_boss"
    fn_base = dp_boss_dir / f"v5/{boss_id}"
    call = f"function {NS}:dp_boss/v5/{boss_id}/"
    boss_tag = f"tm.v5.{boss_id}"
    mark_tag = f"tm.v5.wmark.{boss_id}"
    gap_tag = f"tm.v5.in_gap.{boss_id}"
    cast_tag = f"tm.v5.casting.{boss_id}"
    anchor_tag = f"tm.v5.wanchor.{boss_id}"
    store_hit = f"{NS}:v5_hit_{boss_id}"
    anchor_sel = f"as @e[type=marker,tag=tm.dp_anchor,tag=tm.bid.{boss_id},distance=..48] {UID}"

    def fn(key: str, *lines: str) -> None:
        _write(fn_base / f"{key}.mcfunction", [l for l in lines if l is not None])

    # 1. Tag V4 spawn core & anchor only — NEVER touch item_display model summons!
    spawn_path = dp_boss_dir / f"spawn/{boss_id}.mcfunction"
    lines = spawn_path.read_text(encoding="utf-8").splitlines()
    if meta.is_shogun:
        updated: list[str] = []
        for l in lines:
            if '"tm.dp_boss_core"' in l and f'"{boss_tag}"' not in l:
                l = l.replace('"tm.dp_boss_core"', f'"tm.dp_boss_core","{boss_tag}"', 1)
            if '"tm.dp_anchor"' in l and f'"{anchor_tag}"' not in l:
                l = l.replace('"tm.dp_anchor"', f'"tm.dp_anchor","{anchor_tag}"', 1)
            updated.append(l)
        lines = updated
    else:
        lines = [
            l.replace('"tm.v4.arena"', f'"tm.v4.arena","{boss_tag}"')
            .replace('"tm.v4.anchor"', f'"tm.v4.anchor","{anchor_tag}"')
            for l in lines
            if not (boss_id == "witch_kaidaia" and l.strip() == "function trip_monogatari:dp_boss/v4/arena/witch_kaidaia/witchsummonsisters")
        ]
    _write(spawn_path, lines)

    # 2. Adaptive AI emitter (shared V5 engine).
    emit_boss_ai(boss_id, carrier, moves, fn, call, UID, OPEN)

    # 3. Dispatch hooks (zero duplicate V4 execution).
    def patch_file(rel: str, before: str, after: str) -> None:
        p = dp_boss_dir / rel
        text = p.read_text(encoding="utf-8")
        assert text.count(before) == 1, (rel, before)
        p.write_text(text.replace(before, after), encoding="utf-8")

    if meta.is_shogun:
        patch_file(
            "tick.mcfunction",
            "execute as @e[type=vindicator,tag=tm.bid.master_samurai,tag=tm.dp_boss_core] at @s run function trip_monogatari:dp_boss/v4/tick",
            f"execute as @e[type=vindicator,tag=tm.bid.master_samurai,tag=tm.dp_boss_core,tag=!{boss_tag}] at @s run function trip_monogatari:dp_boss/v4/tick",
        )
        patch_file(
            "sync_core.mcfunction",
            "execute if entity @s[tag=tm.bid.master_samurai] run return run function trip_monogatari:dp_boss/hitbox_sync_dispatch",
            f"execute if entity @s[tag={boss_tag}] run return run {call}tick\nexecute if entity @s[tag=tm.bid.master_samurai] run return run function trip_monogatari:dp_boss/hitbox_sync_dispatch",
        )
        patch_file(
            "handle_anchor_death.mcfunction",
            "execute if entity @s[tag=tm.bid.master_samurai] run function trip_monogatari:dp_boss/v4/clear with storage trip_monogatari:dp_boss",
            f"execute if entity @s[tag={anchor_tag}] run {call}cleanup_all\nexecute if entity @s[tag=tm.bid.master_samurai] run function trip_monogatari:dp_boss/v4/clear with storage trip_monogatari:dp_boss",
        )
    else:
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

    # 4. V4 pose bridge (syncs #v4 tm.boss_uid and @s v4.time -> calls existing V4 pose functions).
    for state, v4_key in (("idle", "idle"), ("walk", "walk"), ("hurt", "rest")):
        fn(
            f"pose/{state}",
            "scoreboard players operation #v4 tm.boss_uid = @s tm.boss_uid",
            "scoreboard players operation @s v4.time = @s v5.time",
            f"{meta.pose_base}{v4_key}",
        )
    sync_hitbox = "execute at @s run function trip_monogatari:dp_boss/hitbox_sync_dispatch"
    restore = []
    refresh = []
    if any(m.id in AUTHORS for m in moves):
        rig = cast_rig(boss_id)
        (out / f"models/{boss_id}_v5.bbmodel").write_text(
            json.dumps(rig.model, separators=(",", ":")), encoding="utf-8"
        )
    if boss_id == "forsaken":
        from v5_pounce import MOVE, emit_hitbox

        emit_hitbox(fn, UID)
        sync_hitbox = f"execute unless score @s v5.mode matches {MOVE.slot} at @s run function trip_monogatari:dp_boss/hitbox_sync_dispatch"
        restore = [f"execute if score @s v5.mode matches {MOVE.slot} at @s run {call}pounce_reset"]
    if boss_id == "warped_mosco":
        # The ravager remains on its anchor. Only the head interaction moves.
        custom = [m.slot for m in moves if m.id in AUTHORS]
        assert custom == list(range(1, len(custom) + 1))
        directed = f"score @s v5.mode matches 1..{len(custom)}"
        sync_hitbox = (
            f"execute unless {directed} at @s run function " "trip_monogatari:dp_boss/hitbox_sync_dispatch"
        )
        fn(
            "head_reset",
            "scoreboard players operation #c_uid tm.boss_uid = @s tm.boss_uid",
            "execute at @s run function trip_monogatari:dp_boss/hitbox_sync/warped_mosco",
        )
        restore = [f"execute if {directed} run {call}head_reset"]
    if boss_id == "mimic":
        sync_hitbox = "execute unless score @s v5.mode matches 2 at @s run function trip_monogatari:dp_boss/hitbox_sync_dispatch"
        fn(
            "body_reset",
            "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
            f"execute at @s as @e[type=interaction,tag=tm.hitbox_body,tag=tm.bid.mimic,distance=..24] {UID} run tp @s ~ ~ ~",
        )
        restore = [f"execute if score @s v5.mode matches 2 run {call}body_reset"]
    if boss_id in ("warped_mosco", "mimic", "royal_guard", "witch_kaidaia", "fair_challenger"):
        # Two simultaneous casters share the macro storage but never a
        # target. Rebind the UID and turn on every active callback.
        refresh = [
            f"execute store result storage {store_hit} uid int 1 run scoreboard players get @s tm.boss_uid",
            f"execute store result storage {store_hit} turn int 1 run scoreboard players get @s v5.turn",
        ]
        fn("forget", "$tag @a[tag=tm.v5.hit.$(uid).$(turn)] remove tm.v5.hit.$(uid).$(turn)")
        fn("end_link", *refresh, f"{call}forget with storage {store_hit}", *(["tag @s remove tm.v5.draining"] if boss_id == "warped_mosco" else []))
        restore.append(f"execute if score @s v5.mode matches 1..{len(moves)} run {call}end_link")
    for m in moves:
        if m.id in AUTHORS:
            emit_custom_pose(fn, call, rig, m)
            continue
        v4_key = meta.pose_map[m.id]
        fn(
            f"pose/{m.key}",
            "scoreboard players operation #v4 tm.boss_uid = @s tm.boss_uid",
            "scoreboard players operation @s v4.time = @s v5.time",
            f"{meta.pose_base}{v4_key}",
        )

    # 5. Shared hit, cleanup, orphan sweep, begin/rest/release.
    fn(
        "hit_apply",
        "$execute if entity @s[tag=tm.v5.hit.$(uid).$(turn)] run return 0",
        "$tag @s add tm.v5.hit.$(uid).$(turn)",
        f"scoreboard players add @n[type=minecraft:{carrier},tag={cast_tag},distance=..48] v5.hits 1",
        f"$damage @s $(dmg) {dmg_type} by @n[type=minecraft:{carrier},tag={cast_tag},distance=..48]",
    )
    fn(
        "cleanup_turn",
        f"execute as @e[type=marker,tag={mark_tag},distance=..64] {TURN} run kill @s",
        f"execute as @e[type=item_display,tag=tm.v5.art.{boss_id},distance=..64] {TURN} run kill @s",
    )
    fn(
        "cleanup_all",
        "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
        f"{call}art/reset",
        f"execute as @e[type=marker,tag={mark_tag},distance=..64] {UID} run kill @s",
    )
    fn(
        "cleanup_orphans",
        "scoreboard players operation #chk tm.boss_uid = @s tm.boss_uid",
        "scoreboard players operation #chk v5.turn = @s v5.turn",
        "scoreboard players set #alive v5.hits 0",
        f"execute as @e[type=minecraft:{carrier},tag={boss_tag},distance=..64] if score @s tm.boss_uid = #chk tm.boss_uid if score @s v5.turn = #chk v5.turn run scoreboard players set #alive v5.hits 1",
        "execute if score #alive v5.hits matches 0 run kill @s",
    )
    fn(
        "global_tick",
        f"execute as @e[type=item_display,tag=tm.v5.art.{boss_id}] at @s run {call}cleanup_orphans",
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
        # Manual casts can run after another boss has used the scratch UID.
        "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
        *restore,
        # A forced switch can bypass rest, including while both bells are up.
        *([f"execute as @e[type=marker,tag={mark_tag},distance=..64] {UID} run kill @s"]
          if boss_id in ("forsaken", "mimic", "royal_guard") else []),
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
        *([call+"end_link"] if refresh else []),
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
        *restore,
        "scoreboard players operation #v5 tm.boss_uid = @s tm.boss_uid",
        "scoreboard players operation #v5 v5.turn = @s v5.turn",
        f"{call}cleanup_turn",
        "data merge entity @s {NoAI:0b}",
        "scoreboard players set @s v5.mode 0",
        "scoreboard players set @s v5.time 0",
        "tag @s remove tm.v4.open",
        "tag @s remove tm.v4.lock",
        "tag @s remove tm.v5.winding",
        f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}",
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
            f"{call}hook/{m.key}/begin",
            *(extra or []),
        )

    def write_move(mid: str, begin_extra: list[str], cast_lines: list[str]) -> None:
        m = by_id[mid]
        write_begin(m, begin_extra)
        fn(
            f"{m.key}/cast",
            f"{call}pose/{m.key}",
            "scoreboard players operation #pt v5.time = @s v5.time",
            f"{call}hook/{m.key}/tick",
            *cast_lines,
            at(m.total_t, f"{call}hook/{m.key}/clear"),
            at(m.total_t, f"{call}rest"),
        )

    # 6. Emit all CHIEU.md moves & Part 2 modeling hooks.
    emit_dev_boss_moves(meta, moves, fn, call, store_hit, write_move)
    emit_cast_art(boss_id, moves, out / "resources/assets" / NS, fn, call)

    # 7. Main tick, idle, active controllers.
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
        f"execute at @s rotated ~ 0 as @e[type=item_display,tag={meta.rig_tag},distance=..48] {UID} run tp @s ~ ~ ~ ~ 0",
        sync_hitbox,
    )
    idle_lines = [
        f"execute if score @s v5.time matches {meta.idle_wrap}.. run scoreboard players set @s v5.time 0",
        f"execute if score @s tm.boss_moving matches 1 if score @s v5.time matches {meta.walk_wrap}.. run scoreboard players set @s v5.time 0",
        f"execute if score @s tm.boss_moving matches 1 run {call}pose/walk",
        f"execute unless score @s tm.boss_moving matches 1 run {call}pose/idle",
    ]
    if meta.is_shogun:
        idle_lines.insert(
            0,
            f"execute at @s rotated ~ 0 as @e[type=item_display,tag={meta.rig_tag},distance=..48] {UID} run tp @s ~ ~ ~ ~ 0",
        )
    fn(
        "idle",
        *idle_lines,
        "scoreboard players add @s v5.time 2",
        "execute if score @s v5.wait matches 1.. run return 0",
        "scoreboard players set @s v5.wait 6",
        f"{call}ai/choose",
    )
    fn(
        "active",
        *refresh,
        "scoreboard players operation #v5_state v5.mode = @s v5.mode",
        *[f"execute if score #v5_state v5.mode matches {m.slot} run {call}{m.key}/cast" for m in moves],
        f"execute if score #v5_state v5.mode matches 99 run {call}pose/hurt",
        f"execute if score #v5_state v5.mode matches 99 if score @s v5.wait matches ..0 run {call}release",
        "execute if score #v5_state v5.mode = @s v5.mode run scoreboard players add @s v5.time 2",
    )

    # 8. QA force-cast controls + native MC 26.3 dialog.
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
        "title": {"text": f"{meta.label} V5 Control", "color": "gold"},
        "body": [{"type": "minecraft:plain_message", "contents": f"Force any of the {len(moves)} V5 moves for {meta.label} (Dev-only + V4 pose bridge), toggle Auto/Manual/Debug, or abort."}],
        "columns": 2,
        "actions": dialog_actions,
    }
    dialog_path = dp_root / f"dialog/v5_{boss_id}_control.json"
    dialog_path.parent.mkdir(parents=True, exist_ok=True)
    dialog_path.write_text(json.dumps(dialog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(
        f"V5 dev {boss_id}: {len(moves)} moves, {len(moves) * 3} model hooks, "
        f"{len(list(fn_base.rglob('*.mcfunction')))} functions"
    )


def build_dev_v5(out: Path) -> None:
    build_world_v5(out)
    for boss_id in (*WAVE3_BOSS_IDS, *WAVE4_BOSS_IDS):
        _build_one_dev_boss(out, boss_id)


def package(dest: Path, *, local: bool = False) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        build_dev_v5(out)
        if (out / "models").exists():
            shutil.copytree(out / "models", dest / "models", dirs_exist_ok=True)
        release = v4.trial.release
        release.RP = out / "resources"
        release.zip_dir(out / "core", dest / "zzzz_trip_monogatari_26_3.zip")
        # The ZIP validator needs a local pack from this exact build.
        release.zip_dir(out / "resources", dest / "boss_v5_dev_local.zip")
        if local:
            print("Local V5 Dev pack only:", dest)
            return
        release.EXT_RP = ROOT / "external-packs/resourcepacks-26.3"
        for dep in json.loads((ROOT / "external-packs/MANIFEST_26_3.json").read_bytes())["resourcepacks"]:
            path = ROOT / dep["file"]
            if not path.exists() or hashlib.sha512(path.read_bytes()).hexdigest() != dep["sha512"]:
                raise ValueError(f"Expected pack from manifest: {path}")
        print(release.build_unified_rp(dest / "boss_v5_dev_unified.zip", strip_shaders=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", action="store_true", help="Build offline pack with Trip resources only")
    args = parser.parse_args()
    package(ROOT / "out/boss_v5_dev", local=args.local)
