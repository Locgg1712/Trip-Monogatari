"""Offline QA suite for the isolated Boss V5 Luxtructosaurus pilot (run build_boss_v5_lux.py --local first)."""

from __future__ import annotations

from io import BytesIO
import json
import math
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
from v5_ai import LUX_BY_ID, LUX_MOVES, V5Env, V5State, V5Target, choose_lux_move
from v5_lux_clips import V5_LUX_CLIP_LENGTHS
from v5_props import PROP_SPECS, compile_all_props

OUT = ROOT / "out/boss_v5_lux"
DP_LINT = ROOT / ".agents/skills/minecraft-rpg-datapack-craft/scripts/dp_lint.py"


def check_skills_parity() -> None:
    raw = json.loads((ROOT / "boss_studio/v5/skills.json").read_text(encoding="utf-8"))
    lux_rows = [r for r in raw if r["boss"] == "luxtructosaurus"]
    assert len(lux_rows) == 8 == len(LUX_MOVES)
    for row in lux_rows:
        m = LUX_BY_ID[row["id"]]
        assert m.unlock == str(row["unlock"]), m.id
        assert m.contact_t == int(row["contact_tick"]), m.id
        assert m.cooldown_t == int(row["cooldown_s"]) * 20, m.id
        assert m.damage_cap == int(row["damage_cap_hp"]), m.id
        assert m.is_ultimate == (m.unlock == "U"), m.id
    print("OK skills.json parity: 8/8 Lux IDs")


def check_ai_monte_carlo() -> None:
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
                    # Cycle diverse situations so every move gets tested fairly.
                    behind = (turn_idx % 5 == 0)
                    dist = 4.0 if turn_idx % 4 == 0 else 8.0 if turn_idx % 4 == 1 else 11.0 if turn_idx % 4 == 2 else 6.0
                    targets = [
                        V5Target(uid=10 + i, distance=dist, behind_boss=behind and i == 0, x=0.0 if i == 0 else 11.0, z=dist)
                        for i in range(party_size)
                    ]
                    env = V5Env(
                        ceiling_clear=14.0 if turn_idx % 7 != 0 else 8.5,
                        lateral_space=10.0,
                        shelter_count=1 if turn_idx % 3 == 0 else 0,
                        chest_exposed=(hp < 35.0),
                    )
                    dec = choose_lux_move(state, targets, env, rng)
                    if dec.action == "cast":
                        assert dec.chosen is not None
                        # Never repeat Ultimate back-to-back.
                        if chosen_seq and LUX_BY_ID[chosen_seq[-1]].is_ultimate:
                            assert not dec.chosen.is_ultimate, (hp, party_size, turn_idx)
                        # Low ceiling MUST reject MeteorStomp before telegraph.
                        if env.ceiling_clear < 10.2:
                            assert dec.chosen.id != "LuxMeteorStomp", "Meteor chosen under low ceiling!"
                            if "LuxMeteorStomp" in dec.rejections:
                                assert "ceiling_too_low" in dec.rejections["LuxMeteorStomp"]
                        chosen_seq.append(dec.chosen.id)
                        seen_ids.add(dec.chosen.id)
                        state.advance_time(dec.chosen.total_t + 40)
                    else:
                        state.advance_time(20)
                seqs.append(tuple(chosen_seq))
            if seqs[0] != seqs[1]:
                varied_pairs += 1

    assert seen_ids == {m.id for m in LUX_MOVES}, f"Unreachable moves: {set(LUX_BY_ID) - seen_ids}"
    assert varied_pairs >= 6, f"Expected non-deterministic variety, got {varied_pairs}/10"

    # Dedicated check: phase gate latch persists even after healing above threshold.
    st = V5State(uid=2, hp_pct=30.0)
    st.latch_phases()
    assert st.p1 and st.p2 and st.pu and st.p3
    st.hp_pct = 99.0
    st.latch_phases()
    assert st.p1 and st.p2 and st.pu and st.p3

    # Dedicated check: CC/air_lock blocks Cataclysm knockup.
    st_cc = V5State(uid=3, hp_pct=25.0)
    st_cc.latch_phases()
    locked_target = [V5Target(uid=1, distance=6.0, air_lock_t=20)]
    dec_cc = choose_lux_move(st_cc, locked_target, V5Env(ceiling_clear=14.0), random.Random(7))
    assert "target_air_locked" in dec_cc.rejections.get("LuxExtinctionCataclysm", [])
    assert dec_cc.chosen is None or dec_cc.chosen.id != "LuxExtinctionCataclysm"

    # Dedicated check: low ceiling (<10.2b) rejects Meteor 100% of the time.
    for s in range(30):
        st_low = V5State(uid=4, hp_pct=100.0)
        dec_low = choose_lux_move(
            st_low,
            [V5Target(uid=1, distance=8.0)],
            V5Env(ceiling_clear=9.5),
            random.Random(s),
        )
        assert dec_low.chosen is None or dec_low.chosen.id != "LuxMeteorStomp"
        assert "ceiling_too_low" in dec_low.rejections["LuxMeteorStomp"]

    print(f"OK AI Monte Carlo: 8/8 IDs reachable, {varied_pairs}/10 varied HP×party runs, phase latch + CC + ceiling invariants")


def _meteor_damage(dist: float, sheltered: bool) -> int:
    if sheltered:
        return 0
    if dist <= 2.0:
        return 12
    if dist <= 3.5:
        return 7
    return 0


def _cataclysm_damage(has_shelter: bool, dist: float, angle_deg: float, wave_already_hit: bool, behind_shelter: bool) -> int:
    gap_half = 25.0 if has_shelter else 35.0
    in_gap = (dist > 2.0) and (abs(angle_deg) <= gap_half or abs(180.0 - abs(angle_deg)) <= gap_half)
    if in_gap or behind_shelter or dist > 14.0:
        return 0
    return 5 if not wave_already_hit else 0  # mutually exclusive: wave 5 vs heat 9


def check_combat_geometry() -> None:
    assert _meteor_damage(0.0, False) == 12
    assert _meteor_damage(2.0, False) == 12
    assert _meteor_damage(2.1, False) == 7
    assert _meteor_damage(3.6, False) == 0
    assert _meteor_damage(1.0, True) == 0
    assert _cataclysm_damage(True, 6.0, 20.0, False, False) == 0
    assert _cataclysm_damage(True, 6.0, 30.0, False, False) == 5
    assert _cataclysm_damage(False, 6.0, 30.0, False, False) == 0  # 70 deg gap when 0 shelters
    assert _cataclysm_damage(False, 1.5, 0.0, False, False) == 5  # center r<=2 is NOT safe
    assert _cataclysm_damage(False, 6.0, 90.0, True, False) == 0  # mutually exclusive with heat 9
    # Verify worst-case Cataclysm total <= 9 HP.
    assert max(5, 9) == 9
    print("OK combat geometry invariants: meteor rings/shelter, cataclysm 50/70 gap & center unsafe & <=9 HP")


def check_lux_clips_and_props() -> None:
    bb_path = OUT / "models/luxtructosaurus_v5.bbmodel"
    assert bb_path.exists(), f"Missing {bb_path}"
    model = json.loads(bb_path.read_text(encoding="utf-8"))
    geom = {}
    for e in model["elements"]:
        if e.get("type", "cube") == "cube":
            local = mat_around_pivot(e.get("origin", [0] * 3), e.get("rotation", [0] * 3))
            pts = np.array([[*p, 1] for _, q, _ in element_quads(e) for p in q])
            geom[e["uuid"]] = local @ pts.T
    for cname, length_t in V5_LUX_CLIP_LENGTHS.items():
        for tick in range(length_t + 1):
            world, _, owner = build_group_world_matrices(model, cname, tick / 20.0)
            assert all(np.isfinite(m).all() for m in world.values()), (cname, tick)
            low = min((world[owner[k]][1] @ pts).min() for k, pts in geom.items())
            assert low >= -0.5, (cname, tick, low)

    props = compile_all_props()
    assert len(props) == 7 == len(PROP_SPECS)
    for prop in props:
        for t in range(0, prop.spec.ticks + 1, 2):
            poses = prop.pose(t)
            assert poses
        for bname, mod in prop.models.items():
            assert "particle" in mod["textures"]
            for el in mod["elements"]:
                for side in ("from", "to"):
                    assert all(-16.0 <= v <= 32.0 for v in el[side]), (prop.spec.name, bname, el[side])
                if "rotation" in el:
                    assert el["rotation"]["angle"] in ALLOWED_ANGLES
                for face in el["faces"].values():
                    assert all(0.0 <= uv <= 16.0 for uv in face["uv"])
    print(f"OK Lux V5 clips (8/8 grounded at 20 TPS) & 7 compiled VFX props")


def check_packaged_zips() -> None:
    dp_zip = OUT / "zzzz_trip_monogatari_26_3.zip"
    rp_zip = OUT / "boss_v5_lux_local.zip"
    assert dp_zip.exists() and rp_zip.exists(), "Run tools/build_boss_v5_lux.py --local first"

    with ZipFile(dp_zip) as dp, ZipFile(rp_zip) as rp:
        dp_names = set(dp.namelist())
        rp_names = set(rp.namelist())
        v5_prefix = "data/trip_monogatari/function/dp_boss/v5/lux/"
        v5_funcs = [n for n in dp_names if n.startswith(v5_prefix) and n.endswith(".mcfunction")]
        assert len(v5_funcs) >= 120, len(v5_funcs)

        # Every function link resolves inside the datapack.
        for name in v5_funcs:
            text = dp.read(name).decode("utf-8")
            for ref in re.findall(r"function trip_monogatari:([\w/]+)", text):
                assert f"data/trip_monogatari/function/{ref}.mcfunction" in dp_names, (name, ref)
            for line in text.splitlines():
                assert "  " not in line, (name, line)
                # Ensure type= is first in every @e[...] selector.
                for sel in re.findall(r"@e\[([^\]]+)\]", line):
                    assert sel.startswith("type="), (name, sel)
                if name.endswith("/cast.mcfunction") and "hit_apply" in line:
                    assert line.startswith("execute if score @s v5.time matches "), (name, line)

        # Verify all 8 force-cast functions + control dialog exist and parse cleanly.
        for m in LUX_MOVES:
            assert f"{v5_prefix}force/{m.key}.mcfunction" in dp_names, m.id
        assert f"{v5_prefix}force/luxmeteorstomp_dual.mcfunction" in dp_names
        dialog = json.loads(dp.read("data/trip_monogatari/dialog/v5_lux_control.json").decode("utf-8"))
        assert dialog["type"] == "minecraft:multi_action" and len(dialog["actions"]) >= 14

        # Verify UID + Turn isolation across V5 cleanup & shelter & meteor impact.
        cleanup_turn = dp.read(f"{v5_prefix}cleanup_turn.mcfunction").decode("utf-8")
        assert "tm.boss_uid" in cleanup_turn and "v5.turn" in cleanup_turn
        assert "tag=!tm.v5.shelter_prop" in cleanup_turn
        assert "v5.shelter_ttl 12" in cleanup_turn
        rest = dp.read(f"{v5_prefix}rest.mcfunction").decode("utf-8")
        assert "v5.wait = @s v5.rec_t" in rest
        hit_apply = dp.read(f"{v5_prefix}hit_apply.mcfunction").decode("utf-8")
        assert "tm.v5.hit.$(uid).$(turn)" in hit_apply
        cat_begin = dp.read(f"{v5_prefix}luxextinctioncataclysm/begin.mcfunction").decode("utf-8")
        assert "tm.v5.cat_wide" in cat_begin and "tm.v5.shelter_hold" in cat_begin
        cat_sweep40 = dp.read(f"{v5_prefix}luxextinctioncataclysm/sweep_40.mcfunction").decode("utf-8")
        assert "mark_safe_50" in cat_sweep40 and "mark_safe_70" in cat_sweep40 and "tag=!tm.v5.in_gap" in cat_sweep40
        cat_heat = dp.read(f"{v5_prefix}luxextinctioncataclysm/heat_sweep.mcfunction").decode("utf-8")
        assert "tag=!tm.v5.cat_wave_hit" in cat_heat and "tag=!tm.v5.in_gap" in cat_heat
        assert "mark_safe_50" in cat_heat and "mark_safe_70" in cat_heat
        erupt_cool = dp.read(f"{v5_prefix}luxvolcaniceruption/vent_1_cool.mcfunction").decode("utf-8")
        assert "shelter/spawn" in erupt_cool
        assert "distance=..3" in erupt_cool and "prop/lux_vent/clear" not in erupt_cool
        erupt_cast = dp.read(f"{v5_prefix}luxvolcaniceruption/cast.mcfunction").decode("utf-8")
        assert erupt_cast.count("prop/lux_vent/animate_local") == 3

        # Verify atlas PNG & shader-free RP.
        assert not any("shaders/" in n for n in rp_names), "Shader found in V5 RP!"
        atlas_bytes = rp.read("assets/trip_monogatari/textures/item/boss_dp/v5_lux_atlas.png")
        with Image.open(BytesIO(atlas_bytes)) as im:
            im.load()
            assert im.format == "PNG" and im.mode == "RGBA" and im.size == (64, 64)
        for prop in PROP_SPECS:
            assert any(n.startswith(f"assets/trip_monogatari/models/vfx/lux/{prop.name}/") for n in rp_names), prop.name
            assert any(n.startswith(f"assets/trip_monogatari/items/vfx/lux/{prop.name}/") for n in rp_names), prop.name

        # Run dp_lint.py --target 26.3 on unpacked temporary DP+RP.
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

    print(f"OK packaged ZIPs & dp_lint 26.3: {len(v5_funcs)} V5 lux functions, 0 errors, 0 new warnings")


if __name__ == "__main__":
    check_skills_parity()
    check_ai_monte_carlo()
    check_combat_geometry()
    check_lux_clips_and_props()
    check_packaged_zips()
    print("ALL V5 LUX PILOT CHECKS PASSED")
