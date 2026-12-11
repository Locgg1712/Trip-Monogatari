#!/usr/bin/env python3
"""
Trip Monogatari (Paper 26.3) Static QA Validator.
Run from project root:
  python tests/validate.py

Validates:
1. Datapack + Resource Pack via dp_lint.py --target 26.3
2. Every model JSON in resourcepack/trip_monogatari/ (JSON syntax, parent & texture refs)
3. Every items/*.json definition points to an existing model
4. Zero legacy OpenGL shaders in resourcepack/trip_monogatari/
5. PNG header integrity
6. Cross-layer BetterModel (.bbmodel + animations) <-> MythicMobs (Mobs, Skills, DropTables) <-> Datapack (loot tables & summon IDs)
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DP = ROOT / "datapack" / "trip_monogatari"
RP = ROOT / "resourcepack" / "trip_monogatari"
CFG = ROOT / "plugin-config"
DP_LINT = ROOT / ".agents/skills/minecraft-rpg-datapack-craft/scripts/dp_lint.py"

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

errors: list[str] = []
warnings: list[str] = []


def check_dp_lint() -> None:
    if not DP_LINT.exists():
        errors.append(f"[LINT] Missing dp_lint.py at {DP_LINT}")
        return
    r = subprocess.run(
        [sys.executable, str(DP_LINT), "--dp", str(DP), "--rp", str(RP), "--target", "26.3"],
        capture_output=True,
        text=True,
    )
    print(r.stdout.strip())
    if r.stderr.strip():
        print(r.stderr.strip())
    if r.returncode != 0:
        errors.append("[DP_LINT] dp_lint.py reported errors (see output above)")


def walk_model_refs(node) -> list[str]:
    found: list[str] = []
    if isinstance(node, dict):
        if node.get("type") == "minecraft:model" and isinstance(node.get("model"), str):
            found.append(node["model"])
        for v in node.values():
            found.extend(walk_model_refs(v))
    elif isinstance(node, list):
        for v in node:
            found.extend(walk_model_refs(v))
    return found


def resolve_asset_model(ref: str) -> Path | None:
    ns, sep, path = ref.partition(":")
    if not sep:
        ns, path = "minecraft", ref
    return RP / "assets" / ns / "models" / f"{path}.json"


def resolve_asset_texture(ref: str) -> Path | None:
    ns, sep, path = ref.partition(":")
    if not sep:
        ns, path = "minecraft", ref
    return RP / "assets" / ns / "textures" / f"{path}.png"


def check_resourcepack() -> None:
    if not RP.exists():
        errors.append(f"[RP] Missing resourcepack dir: {RP}")
        return

    for sh in RP.rglob("shaders/*"):
        if sh.is_file():
            errors.append(f"[RP-SHADER] Unexpected shader in trip_monogatari RP: {sh.relative_to(ROOT)}")

    png_count = 0
    for p in RP.rglob("*.png"):
        png_count += 1
        d = p.read_bytes()
        if len(d) < 24 or d[:8] != PNG_MAGIC:
            errors.append(f"[PNG] Invalid PNG header: {p.relative_to(ROOT)}")

    model_count = 0
    for mpath in RP.rglob("models/**/*.json"):
        model_count += 1
        try:
            data = json.loads(mpath.read_text(encoding="utf-8-sig"))
        except Exception as e:
            errors.append(f"[RP-MODEL] Invalid JSON {mpath.relative_to(ROOT)}: {e}")
            continue

        parent = data.get("parent")
        if isinstance(parent, str) and parent.startswith("trip_monogatari:"):
            target = resolve_asset_model(parent)
            if not target or not target.exists():
                errors.append(f"[RP-PARENT] {mpath.relative_to(ROOT)} missing parent '{parent}'")

        for k, tref in (data.get("textures") or {}).items():
            if not isinstance(tref, str) or tref.startswith("#"):
                continue
            ns, sep, path = tref.partition(":")
            if not sep:
                ns, path = "minecraft", tref
            if ns == "trip_monogatari":
                tp = resolve_asset_texture(tref)
                if not tp or not tp.exists():
                    errors.append(f"[RP-TEX] {mpath.relative_to(ROOT)} missing texture '{tref}'")
            elif path.startswith(("item/enchanted_books/", "item/custom/", "font/")):
                tp = resolve_asset_texture(tref)
                if not tp or not tp.exists():
                    errors.append(f"[RP-TEX] {mpath.relative_to(ROOT)} missing texture '{tref}'")

    item_def_count = 0
    for ipath in RP.rglob("items/**/*.json"):
        item_def_count += 1
        try:
            data = json.loads(ipath.read_text(encoding="utf-8-sig"))
        except Exception as e:
            errors.append(f"[RP-ITEM] Invalid JSON {ipath.relative_to(ROOT)}: {e}")
            continue
        for mref in walk_model_refs(data):
            if mref.startswith("trip_monogatari:"):
                mp = resolve_asset_model(mref)
                if not mp or not mp.exists():
                    errors.append(f"[RP-ITEM] {ipath.relative_to(ROOT)} missing model '{mref}'")

    print(f"[RP-CHECK] {item_def_count} item defs | {model_count} models | {png_count} PNGs checked.")


def check_plugin_configs() -> None:
    if not CFG.exists():
        return
    try:
        import yaml  # type: ignore
    except ImportError:
        warnings.append("[YAML] PyYAML not installed; skipping YAML parse check")
        return

    mm_mobs, mm_skills, mm_drops = set(), set(), set()
    bm_models: dict[str, set[str]] = {}
    bm_dir = CFG / "BetterModel" / "models"
    if bm_dir.exists():
        for bf in bm_dir.glob("*.bbmodel"):
            try:
                bd = json.loads(bf.read_text(encoding="utf-8"))
                bm_models[bf.stem] = {a.get("name", "") for a in (bd.get("animations") or [])}
            except Exception as e:
                errors.append(f"[BM] Invalid bbmodel JSON {bf.name}: {e}")

    mm_dir = CFG / "MythicMobs"
    if mm_dir.exists():
        for f in (mm_dir / "Mobs").rglob("*.yml"):
            doc = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
            if isinstance(doc, dict):
                mm_mobs |= set(doc.keys())
        for f in (mm_dir / "Skills").rglob("*.yml"):
            doc = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
            if isinstance(doc, dict):
                mm_skills |= set(doc.keys())
        for f in (mm_dir / "DropTables").rglob("*.yml"):
            doc = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
            if isinstance(doc, dict):
                mm_drops |= set(doc.keys())

        for f in list((mm_dir / "Mobs").rglob("*.yml")) + list((mm_dir / "Skills").rglob("*.yml")):
            txt = f.read_text(encoding="utf-8")
            for i, line in enumerate(txt.splitlines(), 1):
                if re.search(r"(Type|Disguise)\s*:\s*PLAYER\b", line, re.I):
                    errors.append(f"[MM-FORBIDDEN] {f.relative_to(ROOT)}:{i}: {line.strip()}")
            for s in set(re.findall(r"skill\{s=([A-Za-z0-9_]+)", txt)):
                if s not in mm_skills:
                    errors.append(f"[MM-SKILL] {f.relative_to(ROOT)}: unknown skill '{s}'")
            for mid in set(re.findall(r"model\{mid=([A-Za-z0-9_]+)", txt)):
                if mid not in bm_models:
                    errors.append(f"[BM-MODEL] {f.relative_to(ROOT)}: missing BetterModel '{mid}.bbmodel'")
            for mid, anim in set(re.findall(r"state\{mid=([A-Za-z0-9_]+);s=([A-Za-z0-9_.\-]+)", txt)):
                if mid not in bm_models:
                    errors.append(f"[BM-STATE] {f.relative_to(ROOT)}: missing BetterModel '{mid}.bbmodel'")
                elif anim not in bm_models[mid]:
                    errors.append(f"[BM-ANIM] {f.relative_to(ROOT)}: model '{mid}' missing anim '{anim}'")

        for f in (mm_dir / "Mobs").rglob("*.yml"):
            doc = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
            for mob_id, mcfg in doc.items():
                for drop_ref in (mcfg.get("Drops") or []):
                    if isinstance(drop_ref, str) and drop_ref.startswith("TRIP_DROP_") and drop_ref not in mm_drops:
                        errors.append(f"[MM-DROP-REF] {f.name} ({mob_id}): missing drop table '{drop_ref}'")

        for f in (mm_dir / "DropTables").rglob("*.yml"):
            txt = f.read_text(encoding="utf-8")
            if re.search(r"cmd\{c=", txt):
                errors.append(f"[MM-DROP] {f}: use 'cmd=' instead of 'c='")
            for lt in set(re.findall(r"loot\s+trip_monogatari:([a-z0-9_/]+)", txt)):
                lt_path = DP / "data/trip_monogatari/loot_table" / f"{lt}.json"
                if not lt_path.exists():
                    errors.append(f"[MM-LOOT] {f.name}: missing DP loot table 'trip_monogatari:{lt}'")

    for mcf in DP.rglob("*.mcfunction"):
        for mob_id in re.findall(r"\bmm mobs spawn ([A-Za-z0-9_]+)", mcf.read_text(encoding="utf-8")):
            if mob_id not in mm_mobs:
                errors.append(f"[DP->MM] {mcf.relative_to(ROOT)}: unknown MythicMob '{mob_id}'")

    for f in CFG.rglob("*.yml"):
        if "GENERIC_ATTACK_DAMAGE" in f.read_text(encoding="utf-8"):
            errors.append(f"[LEGACY-ATTR] {f.relative_to(ROOT)}: GENERIC_ATTACK_DAMAGE")

    print(
        f"[PLUGIN-CHECK] BetterModel: {len(bm_models)} .bbmodel | "
        f"MythicMobs: {len(mm_mobs)} mobs, {len(mm_skills)} skills, {len(mm_drops)} drop tables checked."
    )


def check_dist_rp_zero_shaders() -> None:
    dist_rp = ROOT / "dist" / "resourcepacks"
    if not dist_rp.exists():
        return
    legacy = list(dist_rp.glob("*_noshaders.zip"))
    if legacy:
        errors.append(f"[DIST-RP] Duplicate *_noshaders.zip found (scope locked to single Zero-Shader RP): {[p.name for p in legacy]}")
    rp_zip = dist_rp / "trip_monogatari_unified_rp_26_3.zip"
    if not rp_zip.exists():
        errors.append(f"[DIST-RP] Missing unified RP zip: {rp_zip.relative_to(ROOT)}")
        return
    with zipfile.ZipFile(rp_zip) as z:
        shader_entries = [n for n in z.namelist() if "/shaders/" in n or n.startswith("shaders/") or n.endswith((".fsh", ".vsh", ".glsl"))]
        if shader_entries:
            errors.append(f"[DIST-RP-SHADER] Dist RP contains {len(shader_entries)} shader file(s) (sample: {shader_entries[:3]})")
        else:
            print(f"[DIST-RP-CHECK] {rp_zip.name}: {len(z.namelist())} files verified ZERO shaders.")


def main() -> int:
    check_dp_lint()
    check_resourcepack()
    check_plugin_configs()
    check_dist_rp_zero_shaders()

    if warnings:
        print("\nWARNINGS:")
        for w in warnings:
            print(" ", w)
    if errors:
        print("\nERRORS:")
        for e in errors:
            print(" ", e)
        print(f"\nFAILED: {len(errors)} error(s), {len(warnings)} warning(s).")
        return 1
    print(f"\nALL CHECKS PASSED: 0 errors, {len(warnings)} warnings.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
