#!/usr/bin/env python3
"""
Phase 5 Boss Engine Audit Tool (M1 — Skill Deduplication, Call Graph, & Model Measurement)
Reads actual YAML files from plugin-config/MythicMobs/ and .bbmodel files from
plugin-config/BetterModel/models/ to extract 100% ground-truth evidence.
"""
from __future__ import annotations

import argparse
import base64
import glob
import io
import json
import os
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MOBS_DIR = ROOT / "plugin-config" / "MythicMobs" / "Mobs"
SKILLS_DIR = ROOT / "plugin-config" / "MythicMobs" / "Skills"
BB_DIR = ROOT / "plugin-config" / "BetterModel" / "models"
DP_BOSS_VFX_DIR = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari" / "function" / "boss_vfx"


def extract_skill_refs(line: str) -> list[str]:
    refs: list[str] = []
    for m in re.finditer(r"\bskill\{[^}]*?\bs=([A-Za-z0-9_]+)", line):
        refs.append(m.group(1))
    for m in re.finditer(r"\bskill:([A-Za-z0-9_]+)", line):
        refs.append(m.group(1))
    for m in re.finditer(r"\b(?:onTick|onHit|onEnd|onStart|onBounce|onBlock)=([A-Za-z0-9_]+)", line):
        refs.append(m.group(1))
    return refs


def extract_mechanics(lines: list[str]) -> dict:
    mechs: list[str] = []
    particles: list[str] = []
    sounds: list[str] = []
    states: list[str] = []
    dp_funcs: list[str] = []
    trip_cmds: list[str] = []
    damages: list[str] = []
    delays: list[int] = []
    targeters: list[str] = []
    summons: list[str] = []
    has_projectile = False

    for raw in lines:
        s = str(raw).strip()
        m = re.match(r"([A-Za-z0-9_:]+)", s)
        if m:
            mechs.append(m.group(1).lower())
        if re.search(r"\b(?:projectile|missile|orbital|shootfireball)\b", s, re.I):
            has_projectile = True
        for pm in re.finditer(r"\bparticle[a-z]*\{[^}]*\}", s, re.I):
            particles.append(pm.group(0))
        for sm in re.finditer(r"\bsound\{[^}]*\}", s, re.I):
            sounds.append(sm.group(0))
        for st in re.finditer(r"\bstate\{[^}]*s=([A-Za-z0-9_]+)", s, re.I):
            states.append(st.group(1))
        for fn in re.finditer(r"function\s+(trip_monogatari:[A-Za-z0-9_/\-]+)", s):
            dp_funcs.append(fn.group(1))
        for tc in re.finditer(r"trip\s+admin\s+([A-Za-z0-9_\s\-]+?)(?:\"|'|$)", s):
            trip_cmds.append(tc.group(1).strip())
        for dm in re.finditer(r"\bdamage\{[^}]*a=([0-9.]+)", s, re.I):
            damages.append(dm.group(1))
        for dl in re.finditer(r"^delay\s+(\d+)", s, re.I):
            delays.append(int(dl.group(1)))
        for tg in re.finditer(r"@([A-Za-z]+(?:\{[^}]*\})?)", s):
            targeters.append("@" + tg.group(1))
        for su in re.finditer(r"\bsummon\{[^}]*type=([A-Za-z0-9_]+)", s, re.I):
            summons.append(su.group(1))

    return {
        "mechanics": sorted(set(mechs)),
        "particles": particles,
        "sounds": sounds,
        "states": sorted(set(states)),
        "dp_funcs": sorted(set(dp_funcs)),
        "trip_cmds": sorted(set(trip_cmds)),
        "damages": damages,
        "total_delay_ticks": sum(delays),
        "delays": delays,
        "targeters": sorted(set(targeters)),
        "summons": sorted(set(summons)),
        "has_projectile": has_projectile,
    }


def classify_skill(sid: str, callers: list[str], calls: list[str], info: dict, lines: list[str]) -> str:
    lower = sid.lower()
    joined = "\n".join(str(x) for x in lines).lower()
    mob_callers = [c for c in callers if c.startswith("MOB:")]
    skill_callers = [c for c in callers if c.startswith("SKILL:")]

    # Phase control entries
    if any(k in lower for k in ("phaseshift", "phase2", "phase3", "enrage", "bossphase", "phase_")):
        return "PHASE_CONTROL"
    if "trip_boss_common" in info["file"].lower():
        return "PHASE_CONTROL"

    # Pure VFX/Sound helper (no damage, no summon, no potion/velocity/command gameplay)
    gameplay_tokens = ("damage{", "summon{", "potion{", "velocity{", "pull{", "throw{", "leap{", "ignite{", "lightning{", "trip admin", "boss_system/")
    has_gameplay = any(t in joined for t in gameplay_tokens) or bool(calls)
    if lower.startswith("vfx") or (skill_callers and not mob_callers and not has_gameplay and (info["particles"] or info["sounds"] or info["dp_funcs"])):
        return "VFX_HELPER"

    # Projectile callback helpers (_Hit, _Tick, _End, _OnHit, etc.)
    if skill_callers and not mob_callers:
        if any(suf in lower for suf in ("_hit", "_tick", "_end", "onhit", "ontick", "proj", "missile", "bolt", "orb_hit", "lance_hit")):
            return "PROJECTILE_HELPER"
        if info["summons"] and not info["damages"]:
            return "ADD_SUMMON"
        return "HELPER"

    # Directly called by mobs
    if mob_callers:
        # Sub-mob (ADD) utility skill
        if all(c.startswith("MOB:TRIP_ADD_") for c in mob_callers):
            return "HELPER"
        # Add summon triggers (spawn pylons/lanterns/orbs/decoys/sacs/beacons/illusions)
        if info["summons"] and not info["damages"] and any(k in lower for k in ("summon", "spawn", "add")):
            return "ADD_SUMMON"
        # Check if passive / aura / death hook / parry / vengeance signature
        if any(k in lower for k in ("onspawn", "ondeath", "death_", "passive", "aura", "init", "cleanup", "sync", "tag", "shieldblock", "covenlink", "vengeance")):
            return "SIGNATURE_MECHANIC"
        return "VISIBLE_MOVE"

    return "UNKNOWN"


def inspect_bbmodels() -> dict:
    bb_info: dict = {}
    for bf in sorted(BB_DIR.glob("*.bbmodel")):
        d = json.loads(bf.read_text(encoding="utf-8"))
        name = bf.stem
        bones: list[dict] = []
        # Handle both Blockbench v5 `groups` and legacy `outliner` dicts
        for g in d.get("groups", []):
            if isinstance(g, dict):
                org = g.get("origin", [0, 0, 0])
                bones.append({
                    "name": g.get("name", "?"),
                    "origin_blocks": [round(c / 16.0, 2) for c in org],
                })
        if not bones:
            def walk(nodes):
                for n in nodes:
                    if isinstance(n, dict) and "name" in n:
                        org = n.get("origin", [0, 0, 0])
                        bones.append({
                            "name": n["name"],
                            "origin_blocks": [round(c / 16.0, 2) for c in org],
                        })
                        walk(n.get("children", []))
            walk(d.get("outliner", []))

        xs, ys, zs = [], [], []
        for el in d.get("elements", []):
            if "from" in el and "to" in el:
                xs.extend([el["from"][0] / 16.0, el["to"][0] / 16.0])
                ys.extend([el["from"][1] / 16.0, el["to"][1] / 16.0])
                zs.extend([el["from"][2] / 16.0, el["to"][2] / 16.0])
        bbox = {
            "w": round(max(xs) - min(xs), 2) if xs else 0.0,
            "h": round(max(ys) - min(ys), 2) if ys else 0.0,
            "d": round(max(zs) - min(zs), 2) if zs else 0.0,
            "min_y": round(min(ys), 2) if ys else 0.0,
            "max_y": round(max(ys), 2) if ys else 0.0,
        }

        palette = {"dominant": [], "accents": []}
        for tex in d.get("textures", []):
            src = tex.get("source", "")
            if src.startswith("data:image/png;base64,"):
                img = Image.open(io.BytesIO(base64.b64decode(src.split(",", 1)[1]))).convert("RGBA")
                raw_pixels = img.get_flattened_data() if hasattr(img, "get_flattened_data") else img.getdata()
                pixels = [p[:3] for p in raw_pixels if p[3] > 200]
                bins = Counter((r // 16 * 16, g // 16 * 16, b // 16 * 16) for r, g, b in pixels)
                bright = Counter(
                    (r // 16 * 16, g // 16 * 16, b // 16 * 16)
                    for r, g, b in pixels
                    if (max(r, g, b) - min(r, g, b) >= 48 and max(r, g, b) >= 96)
                )
                palette = {
                    "dominant": [f"#{r:02X}{g:02X}{b:02X}" for (r, g, b), _ in bins.most_common(4)],
                    "accents": [f"#{r:02X}{g:02X}{b:02X}" for (r, g, b), _ in bright.most_common(5)],
                }
                break

        anims = [a.get("name", "") for a in d.get("animations", [])]
        bb_info[name] = {
            "bones": bones,
            "bbox": bbox,
            "anims": anims,
            "palette": palette,
            "cube_count": len(d.get("elements", [])),
        }
    return bb_info


def run_audit() -> dict:
    mobs: dict = {}
    for f in sorted(MOBS_DIR.glob("*.yml")):
        data = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        for mid, mdef in data.items():
            # extract BetterModel mid
            model_id = None
            for line in (mdef.get("Skills") or []):
                mm = re.search(r"model\{[^}]*mid=([A-Za-z0-9_]+)", str(line))
                if mm:
                    model_id = mm.group(1)
                    break
            mobs[mid] = {
                "file": f.name,
                "type": mdef.get("Type"),
                "display": mdef.get("Display"),
                "hp": mdef.get("Health"),
                "dmg": mdef.get("Damage"),
                "model_id": model_id,
                "skills": [str(s) for s in (mdef.get("Skills") or [])],
            }

    skills: dict = {}
    for f in sorted(SKILLS_DIR.glob("*.yml")):
        data = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        for sid, sdef in data.items():
            lines = [str(x) for x in (sdef.get("Skills") or [])]
            ext = extract_mechanics(lines)
            skills[sid] = {
                "file": f.name,
                "cooldown": sdef.get("Cooldown"),
                "conditions": [str(c) for c in (sdef.get("Conditions") or [])],
                "lines": lines,
                **ext,
            }

    callers: dict[str, list[str]] = defaultdict(list)
    skill_calls: dict[str, list[str]] = defaultdict(list)
    mob_skill_triggers: dict[str, list[dict]] = defaultdict(list)

    for mid, minfo in mobs.items():
        for sline in minfo["skills"]:
            refs = extract_skill_refs(sline)
            for r in refs:
                if r in skills:
                    callers[r].append(f"MOB:{mid}")
                    # extract trigger (~onTimer:..., ~onCombat, ~onDamaged, etc.) & HP condition (<65%, etc.)
                    trig = re.search(r"(~on[A-Za-z0-9:]+)", sline)
                    hp_cond = re.search(r"(=?[<>]=?\d+%?(?:-\d+%?)?)", sline)
                    mob_skill_triggers[r].append({
                        "mob": mid,
                        "trigger": trig.group(1) if trig else "inline",
                        "raw": sline,
                    })

    for sid, sinfo in skills.items():
        for sline in sinfo["lines"]:
            refs = extract_skill_refs(sline)
            for r in refs:
                if r in skills:
                    callers[r].append(f"SKILL:{sid}")
                    skill_calls[sid].append(r)

    # Classify & detect exact/structural duplicates
    norm_sigs: dict[str, list[str]] = defaultdict(list)
    struct_sigs: dict[str, list[str]] = defaultdict(list)
    for sid, sinfo in skills.items():
        sinfo["callers"] = sorted(set(callers[sid]))
        sinfo["calls"] = sorted(set(skill_calls[sid]))
        sinfo["mob_triggers"] = mob_skill_triggers[sid]
        sinfo["classification"] = classify_skill(sid, sinfo["callers"], sinfo["calls"], sinfo, sinfo["lines"])

        # Exact normalized body signature
        exact_body = "\n".join(re.sub(r"\s+", " ", ln.strip()) for ln in sinfo["lines"])
        norm_sigs[exact_body].append(sid)

        # Structural signature (strip numeric parameters & specific colors/sound names)
        struct_lines = []
        for ln in sinfo["lines"]:
            t = re.sub(r"\b[0-9]+(?:\.[0-9]+)?\b", "#", ln.strip())
            t = re.sub(r"color=#[0-9A-Fa-f]{6}", "color=#HEX", t)
            t = re.sub(r"s=[A-Za-z0-9_.\-:]+", "s=SYM", t)
            t = re.sub(r"p=[A-Za-z0-9_]+", "p=PART", t)
            struct_lines.append(t)
        struct_sigs["\n".join(struct_lines)].append(sid)

    exact_dups = {k: v for k, v in norm_sigs.items() if len(v) > 1}
    struct_dups = {k: v for k, v in struct_sigs.items() if len(v) > 1}

    bb_info = inspect_bbmodels()
    return {
        "mobs": mobs,
        "skills": skills,
        "exact_duplicates": list(exact_dups.values()),
        "structural_duplicates": list(struct_dups.values()),
        "bbmodels": bb_info,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit MythicMobs Mobs/Skills and BetterModel .bbmodel files")
    parser.add_argument("--dump", type=Path, default=None, help="Optional path to write full JSON audit dump")
    args = parser.parse_args()

    res = run_audit()
    skills = res["skills"]
    counts = Counter(v["classification"] for v in skills.values())
    print(f"Total Mobs: {len(res['mobs'])} | Total Skills: {len(skills)} | Total BBModels: {len(res['bbmodels'])}")
    print("Skill classifications:", dict(counts))
    unreferenced = [s for s, v in skills.items() if not v["callers"]]
    print(f"Unreferenced skills ({len(unreferenced)}):", unreferenced)
    print(f"Exact duplicate groups ({len(res['exact_duplicates'])}):", res["exact_duplicates"])
    print(f"Structural duplicate groups ({len(res['structural_duplicates'])}):", res["structural_duplicates"])

    print("\n=== BBMODEL BONES & PALETTES ===")
    for name, b in sorted(res["bbmodels"].items()):
        key_bones = [(x["name"], x["origin_blocks"]) for x in b["bones"] if any(k in x["name"].lower() for k in ("head", "mouth", "jaw", "hand", "arm", "weapon", "sword", "staff", "core", "chest", "body", "tail", "eye", "wing", "shield", "trident", "hammer", "axe", "scythe", "horn", "glow", "tongue"))][:6]
        if not key_bones:
            key_bones = [(x["name"], x["origin_blocks"]) for x in b["bones"][:5]]
        print(f"{name:24s} H={b['bbox']['h']:4.1f}b W={b['bbox']['w']:4.1f}b cubes={b['cube_count']:3d} bones={len(b['bones']):2d} anims={len(b['anims']):2d} acc={b['palette']['accents'][:3]} key_bones={key_bones[:4]}")

    print("\n=== 22 BOSS MOBS & DIRECT SKILLS ===")
    for mid, m in res["mobs"].items():
        if not mid.startswith("TRIP_BOSS_"):
            continue
        direct = [sid for sid, s in skills.items() if f"MOB:{mid}" in s["callers"]]
        vis = [sid for sid in direct if skills[sid]["classification"] == "VISIBLE_MOVE"]
        ph = [sid for sid in direct if skills[sid]["classification"] == "PHASE_CONTROL"]
        oth = [sid for sid in direct if sid not in vis and sid not in ph]
        print(f"{mid:28s} HP={str(m['hp']):6s} model={str(m['model_id']):22s} vis={len(vis):2d} {vis} | ph={ph} | oth={oth}")

    print("\n=== STRUCTURAL DUPLICATE SAMPLES ===")
    for grp in res["structural_duplicates"]:
        print("GROUP:", grp)
        for sid in grp[:2]:
            print(" ", sid, "->", skills[sid]["lines"])

    if args.dump is not None:
        args.dump.parent.mkdir(parents=True, exist_ok=True)
        args.dump.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"\nFull audit dumped to: {args.dump}")


if __name__ == "__main__":
    main()
