"""Offline QA suite for Boss V5 Wave 2 — World Boss Titans (Lux + Void Worm + Tremorzilla + Hullbreaker)."""

from __future__ import annotations

from io import BytesIO
import json
from pathlib import Path
import random
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / ".agents/skills/minecraft-rpg-3d-modeling/scripts")]

from bbmodel_studio import build_group_world_matrices, element_quads, mat_around_pivot
from build_datapack_boss_rigs import ALLOWED_ANGLES
from v5_ai import LUX_MOVES, WORLD_BOSS_MOVES, V5Env, V5State, V5Target, choose_v5_move
from v5_props import WORLD_PROP_SPECS, compile_boss_props
from v5_world_boss_clips import V5_WORLD_CLIP_LENGTHS

OUT = ROOT / "out/boss_v5_world"
WORLD_BOSSES = ("void_worm", "tremorzilla", "hullbreaker")
DP_LINT = ROOT / ".agents/skills/minecraft-rpg-datapack-craft/scripts/dp_lint.py"
BBMODEL_STUDIO = ROOT / ".agents/skills/minecraft-rpg-3d-modeling/scripts/bbmodel_studio.py"
SAFE_PATH_RE = re.compile(r"^[a-z0-9/._-]+$")


def check_skills_parity() -> None:
    raw = json.loads((ROOT / "boss_studio/v5/skills.json").read_text(encoding="utf-8"))
    all_moves = {"luxtructosaurus": LUX_MOVES, **WORLD_BOSS_MOVES}
    total = 0
    for boss_id, moves in all_moves.items():
        rows = [r for r in raw if r["boss"] == boss_id]
        by_id = {m.id: m for m in moves}
        assert len(rows) == len(moves), (boss_id, len(rows), len(moves))
        for row in rows:
            m = by_id[row["id"]]
            assert m.unlock == str(row["unlock"]), m.id
            assert m.contact_t == int(row["contact_tick"]), m.id
            assert m.cooldown_t == int(row["cooldown_s"]) * 20, m.id
            assert m.damage_cap == int(row["damage_cap_hp"]), m.id
            assert m.is_ultimate == (m.unlock == "U"), m.id
            total += 1
    assert total == 26, total
    print(f"OK skills.json parity: {total}/26 moves across 4 bosses")


def check_ai_monte_carlo() -> None:
    for boss_id in WORLD_BOSSES:
        moves = WORLD_BOSS_MOVES[boss_id]
        by_id = {m.id: m for m in moves}
        seen_ids: set[str] = set()
        varied_pairs = 0
        for hp in (100.0, 64.0, 44.0, 34.0, 20.0):
            for party_size in (1, 3):
                seqs: list[tuple[str, ...]] = []
                for seed in (101, 202):
                    rng = random.Random(seed + int(hp) * 10 + party_size)
                    state = V5State(uid=1, hp_pct=hp)
                    chosen_seq: list[str] = []
                    for turn_idx in range(30):
                        dist = (4.0, 7.0, 10.0, 13.0, 6.0)[turn_idx % 5]
                        targets = [
                            V5Target(uid=10 + i, distance=dist, behind_boss=(turn_idx % 6 == 0 and i == 0))
                            for i in range(party_size)
                        ]
                        env = V5Env(
                            ceiling_clear=12.0 if turn_idx % 5 != 0 else 4.5,
                            lateral_space=10.0,
                            solid_floor=(boss_id != "hullbreaker") or (turn_idx % 2 == 0),
                        )
                        dec = choose_v5_move(boss_id, state, targets, env, rng)
                        if dec.action == "cast":
                            assert dec.chosen is not None
                            if chosen_seq:
                                prev = by_id[chosen_seq[-1]]
                                if prev.is_ultimate:
                                    assert not dec.chosen.is_ultimate, (boss_id, prev.id, dec.chosen.id)
                                if prev.is_cc:
                                    assert not dec.chosen.is_cc, (boss_id, prev.id, dec.chosen.id)
                            if boss_id == "hullbreaker" and env.ceiling_clear < 6.0:
                                assert dec.chosen.id != "HullbreakerBreach"
                                if "HullbreakerBreach" in dec.rejections:
                                    assert "ceiling_too_low" in dec.rejections["HullbreakerBreach"]
                            chosen_seq.append(dec.chosen.id)
                            seen_ids.add(dec.chosen.id)
                            state.advance_time(dec.chosen.total_t + 40)
                        else:
                            state.advance_time(20)
                    seqs.append(tuple(chosen_seq))
                if seqs[0] != seqs[1]:
                    varied_pairs += 1

        assert seen_ids == set(by_id), f"{boss_id} unreachable: {set(by_id) - seen_ids}"
        assert varied_pairs >= 5, f"{boss_id} low variety: {varied_pairs}/10"

        # Phase latch persistence check.
        st = V5State(uid=2, hp_pct=30.0)
        st.latch_phases()
        assert st.p1 and st.p2 and st.pu and st.p3
        st.hp_pct = 99.0
        st.latch_phases()
        assert st.p1 and st.p2 and st.pu and st.p3
        print(f"OK AI Monte Carlo [{boss_id}]: {len(moves)}/{len(moves)} IDs reachable, {varied_pairs}/10 varied")

    # Explicit HullbreakerBreach low-ceiling rejection check.
    for s in range(30):
        st_low = V5State(uid=9, hp_pct=50.0)
        dec_low = choose_v5_move(
            "hullbreaker",
            st_low,
            [V5Target(uid=1, distance=6.0)],
            V5Env(ceiling_clear=5.0),
            random.Random(s),
        )
        assert dec_low.chosen is None or dec_low.chosen.id != "HullbreakerBreach"
        assert "ceiling_too_low" in dec_low.rejections["HullbreakerBreach"]
    print("OK HullbreakerBreach rejected 30/30 when ceiling_clear < 6.0")


def check_clips_and_props() -> None:
    for boss_id in WORLD_BOSSES:
        bb_path = OUT / f"models/{boss_id}_v5.bbmodel"
        assert bb_path.exists(), f"Missing {bb_path}"
        model = json.loads(bb_path.read_text(encoding="utf-8"))
        geom = {}
        for e in model["elements"]:
            if e.get("type", "cube") == "cube":
                local = mat_around_pivot(e.get("origin", [0] * 3), e.get("rotation", [0] * 3))
                pts = np.array([[*p, 1] for _, q, _ in element_quads(e) for p in q])
                geom[e["uuid"]] = local @ pts.T
        min_y = 999.0
        for cname, length_t in V5_WORLD_CLIP_LENGTHS[boss_id].items():
            for tick in range(length_t + 1):
                world, _, owner = build_group_world_matrices(model, cname, tick / 20.0)
                assert all(np.isfinite(m).all() for m in world.values()), (boss_id, cname, tick)
                low = min((world[owner[k]][1] @ pts).min() for k, pts in geom.items())
                min_y = min(min_y, float(low))
                if boss_id != "hullbreaker":
                    assert low >= -0.5, (boss_id, cname, tick, low)
        print(f"OK body clips [{boss_id}]: 6/6 finite at 20 TPS (min_y={min_y:.3f})")

        props = compile_boss_props(boss_id)
        assert len(props) == 3 == len(WORLD_PROP_SPECS[boss_id])
        for prop in props:
            bb = ROOT / "models/vfx" / boss_id / f"{prop.spec.name}.bbmodel"
            proc = subprocess.run(
                [sys.executable, str(BBMODEL_STUDIO), "validate", str(bb), "--tier", "vfx", "--target", "display", "--vfx"],
                capture_output=True,
                text=True,
                check=False,
            )
            assert proc.returncode == 0, f"{bb}: {proc.stdout}\n{proc.stderr}"
            for t in range(0, prop.spec.ticks + 1, 2):
                assert prop.pose(t)
            for bname, mod in prop.models.items():
                assert "particle" in mod["textures"]
                for el in mod["elements"]:
                    for side in ("from", "to"):
                        assert all(-16.0 <= v <= 32.0 for v in el[side]), (prop.spec.name, bname, el[side])
                    if "rotation" in el:
                        assert el["rotation"]["angle"] in ALLOWED_ANGLES
                    for face in el["faces"].values():
                        assert all(0.0 <= uv <= 16.0 for uv in face["uv"])
        print(f"OK VFX props [{boss_id}]: 3/3 bbmodel valid + compiled bounds/UVs/angles")


def check_packaged_zips() -> None:
    dp_zip = OUT / "zzzz_trip_monogatari_26_3.zip"
    rp_zip = OUT / "boss_v5_world_local.zip"
    assert dp_zip.exists() and rp_zip.exists(), "Run tools/build_boss_v5_world.py --local first"

    with ZipFile(dp_zip) as dp, ZipFile(rp_zip) as rp:
        dp_names = set(dp.namelist())
        rp_names = set(rp.namelist())

        v5_all = [n for n in dp_names if n.startswith("data/trip_monogatari/function/dp_boss/v5/") and n.endswith(".mcfunction")]
        assert len(v5_all) >= 1800, len(v5_all)

        # Universal V5 static invariants across ALL 4 bosses (Lux + 3 World Bosses).
        for name in v5_all:
            text = dp.read(name).decode("utf-8")
            for ref in re.findall(r"function trip_monogatari:([\w/]+)", text):
                assert f"data/trip_monogatari/function/{ref}.mcfunction" in dp_names, (name, ref)
            for line in text.splitlines():
                assert "  " not in line, (name, line)
                for sel in re.findall(r"@e\[([^\]]+)\]", line):
                    assert sel.startswith("type="), (name, sel)
                # Regression guard: every hit_apply in */cast.mcfunction must be tick-gated!
                if name.endswith("/cast.mcfunction") and "hit_apply" in line:
                    assert line.startswith("execute if score @s v5.time matches "), (name, line)

        # Verify all 4 control dialogs.
        for dlg_key in ("lux", *WORLD_BOSSES):
            dialog = json.loads(dp.read(f"data/trip_monogatari/dialog/v5_{dlg_key}_control.json").decode("utf-8"))
            assert dialog["type"] == "minecraft:multi_action"
            expected_min = 14 if dlg_key == "lux" else 11
            assert len(dialog["actions"]) >= expected_min, (dlg_key, len(dialog["actions"]))

        # Per-boss mechanic & isolation assertions.
        for boss_id in WORLD_BOSSES:
            pfx = f"data/trip_monogatari/function/dp_boss/v5/{boss_id}/"
            for m in WORLD_BOSS_MOVES[boss_id]:
                assert f"{pfx}force/{m.key}.mcfunction" in dp_names, m.id
                begin_t = dp.read(f"{pfx}{m.key}/begin.mcfunction").decode("utf-8")
                assert f"v5.rec_t {m.recovery_t}" in begin_t, m.id

            cleanup_turn = dp.read(f"{pfx}cleanup_turn.mcfunction").decode("utf-8")
            assert f"tm.v5.wprop.{boss_id}" in cleanup_turn
            assert "tm.boss_uid" in cleanup_turn and "v5.turn" in cleanup_turn
            rest_t = dp.read(f"{pfx}rest.mcfunction").decode("utf-8")
            assert "v5.wait = @s v5.rec_t" in rest_t
            hit_apply = dp.read(f"{pfx}hit_apply.mcfunction").decode("utf-8")
            assert "tm.v5.hit.$(uid).$(turn)" in hit_apply

            # Verify 64x64 RGBA atlas & lowercase MC 26.3 safe asset paths.
            assert not any("shaders/" in n for n in rp_names), "Shader found in V5 RP!"
            atlas_bytes = rp.read(f"assets/trip_monogatari/textures/item/boss_dp/v5_{boss_id}_atlas.png")
            with Image.open(BytesIO(atlas_bytes)) as im:
                im.load()
                assert im.format == "PNG" and im.mode == "RGBA" and im.size == (64, 64)
            for spec in WORLD_PROP_SPECS[boss_id]:
                p_models = [n for n in rp_names if n.startswith(f"assets/trip_monogatari/models/vfx/{boss_id}/{spec.name}/")]
                p_items = [n for n in rp_names if n.startswith(f"assets/trip_monogatari/items/vfx/{boss_id}/{spec.name}/")]
                assert p_models and p_items, (boss_id, spec.name)
                for n in (*p_models, *p_items):
                    assert SAFE_PATH_RE.match(n), n

        # Specific signature mechanic checks.
        vw_coil = dp.read("data/trip_monogatari/function/dp_boss/v5/void_worm/voidwormcoilcrush/cast.mcfunction").decode("utf-8")
        assert "mark_tail_gap" in vw_coil and "tag=!tm.v5.in_gap.void_worm" in vw_coil
        vw_gate = dp.read("data/trip_monogatari/function/dp_boss/v5/void_worm/voidtwingate/cast.mcfunction").decode("utf-8")
        assert "v5.hits matches 0" in vw_gate and "v5.rec_t 48" in vw_gate
        tr_melt = dp.read("data/trip_monogatari/function/dp_boss/v5/tremorzilla/tremornuclearmeltdown/cast.mcfunction").decode("utf-8")
        assert "distance=6.0.." in tr_melt
        tr_orb = dp.read("data/trip_monogatari/function/dp_boss/v5/tremorzilla/tremorreactor/cast.mcfunction").decode("utf-8")
        assert "positioned ^ ^1.5 ^" in tr_orb and "tp @s ^ ^ ^1.2" not in tr_orb
        hb_dc = dp.read("data/trip_monogatari/function/dp_boss/v5/hullbreaker/hullbreakerdepthcrush/cast.mcfunction").decode("utf-8")
        assert "tm.v5.bubble_safe" in hb_dc and "tag=!tm.v5.in_gap.hullbreaker" in hb_dc
        hb_br = dp.read("data/trip_monogatari/function/dp_boss/v5/hullbreaker/hullbreakerbreach/begin.mcfunction").decode("utf-8")
        assert "execute at @s run function trip_monogatari:dp_boss/v5/hullbreaker/ai/measure_ceiling" in hb_br
        hb_wk = dp.read("data/trip_monogatari/function/dp_boss/v5/hullbreaker/hullbreakerwreck/cast.mcfunction").decode("utf-8")
        assert "tm.v5.wreck_gap" in hb_wk and "tag=!tm.v5.in_gap.hullbreaker" in hb_wk

        # Verify dp_lint.py --target 26.3 returns 0 errors and 0 new warnings in dp_boss/v5/.
        with tempfile.TemporaryDirectory() as tmp:
            t_dp = Path(tmp) / "dp"
            t_rp = Path(tmp) / "rp"
            dp.extractall(t_dp)
            rp.extractall(t_rp)
            proc = subprocess.run(
                [sys.executable, str(DP_LINT), "--dp", str(t_dp), "--rp", str(t_rp), "--target", "26.3"],
                capture_output=True,
                text=True,
                check=False,
            )
            assert proc.returncode == 0, proc.stdout + "\n" + proc.stderr
            assert "ERRORS: 0" in proc.stdout, proc.stdout
            for line in proc.stdout.splitlines():
                if "[WARN]" in line:
                    assert "dp_boss/v5/" not in line, f"New warning in dp_boss/v5/: {line}"

    print(f"OK packaged ZIPs & dp_lint 26.3: {len(v5_all)} V5 functions, 0 errors, 0 new warnings")


if __name__ == "__main__":
    check_skills_parity()
    check_ai_monte_carlo()
    check_clips_and_props()
    check_packaged_zips()
    print("ALL V5 WORLD BOSS CHECKS PASSED")
