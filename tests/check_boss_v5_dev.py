"""Offline QA suite for Boss V5 Dev pack — FULL 20/20 bosses, 100/100 moves, 222 Part 2 hooks.

Check the rendered Part 2 models together with the combat functions.
"""

from __future__ import annotations

import json
from pathlib import Path
import random
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools")]

from v5_ai import ALL_V5_MOVES, WAVE3_BOSS_IDS, WAVE4_BOSS_IDS, V5Env, V5State, V5Target, choose_v5_move

OUT = ROOT / "out/boss_v5_dev"
DEV_BOSSES = (*WAVE3_BOSS_IDS, *WAVE4_BOSS_IDS)
DP_LINT = ROOT / ".agents/skills/minecraft-rpg-datapack-craft/scripts/dp_lint.py"


def check_skills_parity() -> None:
    raw = json.loads((ROOT / "boss_studio/v5/skills.json").read_text(encoding="utf-8"))
    assert len(ALL_V5_MOVES) == 20, len(ALL_V5_MOVES)
    total = 0
    for boss_id, moves in ALL_V5_MOVES.items():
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
    assert total == 100, total
    print(f"OK skills.json parity: {total}/100 moves across 20/20 bosses")


def check_ai_monte_carlo() -> None:
    for boss_id in DEV_BOSSES:
        moves = ALL_V5_MOVES[boss_id]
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
                        dist = (3.5, 5.5, 7.5, 9.5, 4.5)[turn_idx % 5]
                        targets = [
                            V5Target(uid=10 + i, distance=dist, behind_boss=(turn_idx % 6 == 0 and i == 0))
                            for i in range(party_size)
                        ]
                        env = V5Env(
                            ceiling_clear=12.0 if turn_idx % 5 != 0 else 4.0,
                            lateral_space=10.0,
                            solid_floor=True,
                        )
                        dec = choose_v5_move(boss_id, state, targets, env, rng)
                        if dec.action == "cast":
                            assert dec.chosen is not None
                            if boss_id == "witch_kaidaia":
                                if turn_idx == 0:
                                    assert dec.chosen.id == "WitchSummonSisters", dec.chosen.id
                                    assert state.intro_done
                                else:
                                    assert dec.chosen.id != "WitchSummonSisters", (turn_idx, dec.chosen.id)
                            if chosen_seq:
                                prev = by_id[chosen_seq[-1]]
                                if prev.is_ultimate:
                                    assert not dec.chosen.is_ultimate, (boss_id, prev.id, dec.chosen.id)
                                if prev.is_cc:
                                    assert not dec.chosen.is_cc, (boss_id, prev.id, dec.chosen.id)
                            if dec.chosen.requires_ceiling > 0:
                                assert env.ceiling_clear >= dec.chosen.requires_ceiling, (boss_id, dec.chosen.id)
                            chosen_seq.append(dec.chosen.id)
                            seen_ids.add(dec.chosen.id)
                            state.advance_time(dec.chosen.total_t + 40)
                        else:
                            state.advance_time(20)
                    seqs.append(tuple(chosen_seq))
                if seqs[0] != seqs[1]:
                    varied_pairs += 1

        assert seen_ids == set(by_id), f"{boss_id} unreachable: {set(by_id) - seen_ids}"
        min_variety = 2 if len(moves) <= 3 else 5
        assert varied_pairs >= min_variety, f"{boss_id} low variety: {varied_pairs}/10 (min {min_variety})"

        # Phase latch persistence check.
        st = V5State(uid=2, hp_pct=30.0)
        st.latch_phases()
        assert st.p1 and st.p2 and st.pu and st.p3
        st.hp_pct = 99.0
        st.latch_phases()
        assert st.p1 and st.p2 and st.pu and st.p3
        print(f"OK AI Monte Carlo [{boss_id}]: {len(moves)}/{len(moves)} IDs reachable, {varied_pairs}/10 varied")

    # Dedicated low-ceiling checks for ceiling-gated moves.
    ceiling_cases = [
        ("mega_knight", "MegaLeapSlam", 5.5, 5.0, 50.0),
        ("blazing_devil", "DevilInfernoDive", 4.5, 5.0, 50.0),
        ("warped_mosco", "MoscoLarva", 4.5, 7.0, 50.0),
    ]
    for boss_id, move_id, ceil, dist, hp in ceiling_cases:
        for s in range(30):
            st_low = V5State(uid=9, hp_pct=hp)
            dec_low = choose_v5_move(
                boss_id,
                st_low,
                [V5Target(uid=1, distance=dist)],
                V5Env(ceiling_clear=ceil),
                random.Random(s),
            )
            assert dec_low.chosen is None or dec_low.chosen.id != move_id
            assert "ceiling_too_low" in dec_low.rejections[move_id], (boss_id, move_id, dec_low.rejections)
        print(f"OK {move_id} rejected 30/30 when ceiling_clear={ceil}")

    # Dedicated Kaidaia one-shot intro opener verification.
    st_k = V5State(uid=99, hp_pct=100.0)
    d1 = choose_v5_move("witch_kaidaia", st_k, [V5Target(uid=1, distance=6.0)], V5Env(), random.Random(1))
    assert d1.chosen is not None and d1.chosen.id == "WitchSummonSisters" and st_k.intro_done
    st_k.advance_time(200)
    d2 = choose_v5_move("witch_kaidaia", st_k, [V5Target(uid=1, distance=6.0)], V5Env(), random.Random(2))
    assert d2.chosen is None or d2.chosen.id != "WitchSummonSisters"
    assert "phase_0_locked" in d2.rejections["WitchSummonSisters"]
    print("OK WitchSummonSisters opens once on Turn 1 and locks forever after")


def check_packaged_zips() -> None:
    dp_zip = OUT / "zzzz_trip_monogatari_26_3.zip"
    rp_zip = OUT / "boss_v5_dev_local.zip"
    assert dp_zip.exists() and rp_zip.exists(), "Run tools/build_boss_v5_dev.py --local first"

    with ZipFile(dp_zip) as dp, ZipFile(rp_zip) as rp:
        dp_names = set(dp.namelist())
        v5_all = [
            n for n in dp_names if n.startswith("data/trip_monogatari/function/dp_boss/v5/") and n.endswith(".mcfunction")
        ]
        assert len(v5_all) >= 3100, len(v5_all)

        # Universal V5 static invariants across ALL 20 bosses.
        for name in v5_all:
            text = dp.read(name).decode("utf-8")
            for ref in re.findall(r"function trip_monogatari:([\w/]+)", text):
                assert f"data/trip_monogatari/function/{ref}.mcfunction" in dp_names, (name, ref)
            for line in text.splitlines():
                assert "  " not in line, (name, line)
                if line.startswith("$"):
                    assert "$(" in line, (name, "macro line without variables", line)
                assert "particle minecraft:gold_ore " not in line, name
                assert "particle minecraft:flash " not in line, name
                if name.endswith("/hit_apply.mcfunction"):
                    for kind in re.findall(r"damage @s .*? trip_monogatari:([a-z_]+) by", line):
                        assert f"data/trip_monogatari/damage_type/{kind}.json" in dp_names, (name, kind)
                for sel in re.findall(r"@e\[([^\]]+)\]", line):
                    assert sel.startswith("type="), (name, sel)
                if name.endswith("/cast.mcfunction") and "hit_apply" in line:
                    assert line.startswith("execute if score @s v5.time matches "), (name, line)

        # Verify all 20 control dialogs exist and parse cleanly.
        for dlg_key in ("lux", "void_worm", "tremorzilla", "hullbreaker", *DEV_BOSSES):
            dialog = json.loads(dp.read(f"data/trip_monogatari/dialog/v5_{dlg_key}_control.json").decode("utf-8"))
            assert dialog["type"] == "minecraft:multi_action"
            expected_min = 8  # 3-move boss + 5 control buttons
            assert len(dialog["actions"]) >= expected_min, (dlg_key, len(dialog["actions"]))

        # Verify Dev-only hooks, isolation, non-Ultimate cd fix, and V4 pose bridge.
        hook_count = 0
        part_count = 0
        rp_names = set(rp.namelist())
        for boss_id in DEV_BOSSES:
            pfx = f"data/trip_monogatari/function/dp_boss/v5/{boss_id}/"
            moves = ALL_V5_MOVES[boss_id]
            for m in moves:
                assert f"{pfx}force/{m.key}.mcfunction" in dp_names, m.id
                begin_t = dp.read(f"{pfx}{m.key}/begin.mcfunction").decode("utf-8")
                assert f"v5.rec_t {m.recovery_t}" in begin_t, m.id
                assert f"hook/{m.key}/begin" in begin_t, m.id
                cast_t = dp.read(f"{pfx}{m.key}/cast.mcfunction").decode("utf-8")
                assert f"hook/{m.key}/tick" in cast_t and f"hook/{m.key}/clear" in cast_t, m.id
                for phase in ("begin", "tick", "clear"):
                    assert f"{pfx}hook/{m.key}/{phase}.mcfunction" in dp_names, (boss_id, m.id, phase)
                    content = dp.read(f"{pfx}hook/{m.key}/{phase}.mcfunction").decode()
                    assert "return 0" not in content, (m.id, phase)
                    if phase == "begin":
                        model = json.loads((ROOT / f"models/vfx/{boss_id}/{m.key}.bbmodel").read_bytes())
                        groups = model["groups"]
                        assert 1 <= len(groups) <= 6
                        assert content.count("summon minecraft:item_display") == len(groups)
                        for g in groups:
                            part_count += 1
                            bone = g["name"]
                            bind = dp.read(f"{pfx}hook/{m.key}/bind_{bone}.mcfunction").decode()
                            assert "@s tm.boss_uid = #v5 tm.boss_uid" in bind and "@s v5.turn = #v5 v5.turn" in bind
                            key = f"vfx/{boss_id}/{m.key}/{bone}"
                            assert f"trip_monogatari:{key}" in bind
                            asset = "assets/trip_monogatari/"
                            item = json.loads(rp.read(f"{asset}items/{key}.json"))
                            assert item["model"]["model"] == f"trip_monogatari:{key}"
                            mesh = json.loads(rp.read(f"{asset}models/{key}.json"))
                            tex = mesh["textures"]["0"].split(":")[1]
                            assert mesh["elements"] and f"{asset}textures/{tex}.png" in rp_names
                    elif phase == "clear":
                        assert "tm.boss_uid" in content and "v5.turn" in content
                    else:
                        assert "#pt v5.time matches" in content and f"hook/{m.key}/clear" in content
                    hook_count += 1
            init_t = dp.read(f"{pfx}ai/init_boss.mcfunction").decode("utf-8")
            if not any(m.is_ultimate for m in moves):
                assert "v5.cd3 200" not in init_t, boss_id
            rest_t = dp.read(f"{pfx}rest.mcfunction").decode("utf-8")
            assert "v5.wait = @s v5.rec_t" in rest_t, boss_id
            cleanup_t = dp.read(f"{pfx}cleanup_turn.mcfunction").decode("utf-8")
            assert "tm.boss_uid" in cleanup_t and "v5.turn" in cleanup_t, boss_id
            hit_t = dp.read(f"{pfx}hit_apply.mcfunction").decode("utf-8")
            assert "tm.v5.hit.$(uid).$(turn)" in hit_t, boss_id

        assert hook_count == 74 * 3, hook_count
        print(f"OK: {part_count} item displays with matching item models and texture atlases")

        # Verify Shogun zero duplicate execution.
        dp_tick = dp.read("data/trip_monogatari/function/dp_boss/tick.mcfunction").decode("utf-8")
        assert "tag=tm.bid.master_samurai,tag=tm.dp_boss_core,tag=!tm.v5.master_samurai]" in dp_tick
        sync_core = dp.read("data/trip_monogatari/function/dp_boss/sync_core.mcfunction").decode("utf-8")
        assert "tag=tm.v5.master_samurai] run return run function trip_monogatari:dp_boss/v5/master_samurai/tick" in sync_core

        # Verify Kaidaia spawn doesn't double-summon sisters and V5 opener guards both spawns.
        wk_spawn = dp.read("data/trip_monogatari/function/dp_boss/spawn/witch_kaidaia.mcfunction").decode("utf-8")
        assert "dp_boss/v4/arena/witch_kaidaia/witchsummonsisters" not in wk_spawn
        wk_select = dp.read("data/trip_monogatari/function/dp_boss/v5/witch_kaidaia/ai/select.mcfunction").decode("utf-8")
        assert "unless entity @s[tag=tm.v5.intro_done] run return run function trip_monogatari:dp_boss/v5/witch_kaidaia/witchsummonsisters/begin" in wk_select
        wk_cast = dp.read("data/trip_monogatari/function/dp_boss/v5/witch_kaidaia/witchsummonsisters/cast.mcfunction").decode("utf-8")
        assert "matches 18" in wk_cast and "witch_malificaia" in wk_cast and "unless entity" in wk_cast
        assert "matches 32" in wk_cast and "witch_sylvanaia" in wk_cast

        # Key Wave 3 + Wave 4 signature mechanic checks.
        mk_charge = dp.read("data/trip_monogatari/function/dp_boss/v5/mega_knight/megaironcharge/cast.mcfunction").decode("utf-8")
        assert "v5.rec_t 30" in mk_charge
        rs_mine = dp.read("data/trip_monogatari/function/dp_boss/v5/redstone_golem/redstoneminefield/cast.mcfunction").decode("utf-8")
        assert "tm.v5.mine" in rs_mine and "redstoneminefield/detonate" in rs_mine
        sg_parry = dp.read("data/trip_monogatari/function/dp_boss/v5/master_samurai/shogunparrycounter/cast.mcfunction").decode("utf-8")
        assert "HurtTime" in sg_parry and "tm.v5.parried" in sg_parry
        im_bite = dp.read("data/trip_monogatari/function/dp_boss/v5/the_immortal/immortalsoulbite/cast.mcfunction").decode("utf-8")
        assert "Health float 1" in im_bite
        mb_harv = dp.read("data/trip_monogatari/function/dp_boss/v5/morbex_feared/morbexsoulharvest/cast.mcfunction").decode("utf-8")
        assert "Health float 1" in mb_harv
        wm_slam = dp.read("data/trip_monogatari/function/dp_boss/v5/warped_mosco/moscopounceslam/cast.mcfunction").decode("utf-8")
        assert "distance=2.0..5.0" in wm_slam
        wm_rot = dp.read("data/trip_monogatari/function/dp_boss/v5/warped_mosco/moscorotor/cast.mcfunction").decode("utf-8")
        assert "distance=3.0..5.2" in wm_rot
        wm_siph = dp.read("data/trip_monogatari/function/dp_boss/v5/warped_mosco/moscosiphon/cast.mcfunction").decode("utf-8")
        assert wm_siph.count("moscosiphon/sip") == 3
        for t in (36,44,52):
            assert f"matches {t} if entity @s[tag=tm.v5.draining] run function trip_monogatari:dp_boss/v5/warped_mosco/moscosiphon/sip" in wm_siph
        siphon_dir = "data/trip_monogatari/function/dp_boss/v5/warped_mosco/moscosiphon/"
        sip = dp.read(siphon_dir + "sip.mcfunction").decode()
        assert "run data get entity @s Health 1000" in sip
        assert "scoreboard players add #heal_hp v5.lock_hp 1000" in sip
        assert sip.count("Health float 0.001") == 1
        check = dp.read(siphon_dir + "check.mcfunction").decode()
        assert "tag=tm.v5.hit.$(uid).$(turn)" in check and "distance=..8," in check
        assert "moscosiphon/break" in check and "moscosiphon/trace" in check
        dv_brim = dp.read("data/trip_monogatari/function/dp_boss/v5/blazing_devil/devilbrimstonenova/cast.mcfunction").decode("utf-8")
        assert "matches 30" in dv_brim and "matches 46" in dv_brim
        fk_bell = dp.read("data/trip_monogatari/function/dp_boss/v5/forsaken/forsakenbell/cast.mcfunction").decode("utf-8")
        assert "tm.v5.bell_live" in fk_bell
        mm_chomp = dp.read("data/trip_monogatari/function/dp_boss/v5/mimic/mimicleapingchomp/cast.mcfunction").decode("utf-8")
        assert "v5.rec_t 24" in mm_chomp
        wk_hex = dp.read("data/trip_monogatari/function/dp_boss/v5/witch_kaidaia/witchhexpotion/cast.mcfunction").decode("utf-8")
        assert "minecraft:poison" in wk_hex
        wk_rit = dp.read("data/trip_monogatari/function/dp_boss/v5/witch_kaidaia/witchcovenritual/cast.mcfunction").decode("utf-8")
        assert "distance=2.0..4.8" in wk_rit
        fc_duel = dp.read("data/trip_monogatari/function/dp_boss/v5/fair_challenger/challengerduel/cast.mcfunction").decode("utf-8")
        assert "tm.v5.in_gap.fair_challenger" in fc_duel
        mg_scrap = dp.read("data/trip_monogatari/function/dp_boss/v5/magnetron/magnetronscrap/cast.mcfunction").decode("utf-8")
        assert "distance=3.0..5.0" in mg_scrap
        mg_rail = dp.read("data/trip_monogatari/function/dp_boss/v5/magnetron/magnetronrail/cast.mcfunction").decode("utf-8")
        assert "matches 28" in mg_rail and "matches 40" in mg_rail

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

    print(f"OK packaged ZIPs & dp_lint 26.3: {len(v5_all)} V5 functions, {hook_count} Part 2 hooks, 0 errors, 0 new warnings")


if __name__ == "__main__":
    check_skills_parity()
    check_ai_monte_carlo()
    check_packaged_zips()
    print("ALL V5 20/20 DEV CHECKS PASSED")
