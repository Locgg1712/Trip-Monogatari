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

    try:
        from PIL import Image as _PilImage
    except ImportError:
        _PilImage = None

    png_count = 0
    for p in RP.rglob("*.png"):
        png_count += 1
        d = p.read_bytes()
        if len(d) < 24 or d[:8] != PNG_MAGIC:
            errors.append(f"[PNG] Invalid PNG header: {p.relative_to(ROOT)}")
        elif _PilImage is not None:
            try:
                with _PilImage.open(p) as _im:
                    _im.load()
            except Exception as e:
                errors.append(f"[PNG-CORRUPT] Protected/corrupt PNG {p.relative_to(ROOT)}: {e}")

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

    for f in (mm_dir / "Skills").rglob("*.yml"):
        txt = f.read_text(encoding="utf-8")
        if "PlayersInCone" in txt:
            errors.append(f"[MM-FREE] {f.relative_to(ROOT)}: unsupported '@PlayersInCone' (use '@EIC{{...;target=players}}')")
        if re.search(r"yRadius=\d+\.\d+", txt):
            errors.append(f"[MM-FREE] {f.relative_to(ROOT)}: decimal yRadius triggers MythicMobs Premium placeholder warning (use integer)")

    for mcf in DP.rglob("*.mcfunction"):
        txt = mcf.read_text(encoding="utf-8")
        if re.search(r"^\s*mm mobs spawn\b", txt, re.M):
            errors.append(f"[DP->MM] {mcf.relative_to(ROOT)}: raw 'mm mobs spawn' fails Paper 26.3 startup parse (use tm.spawn_boss marker)")
        if re.search(r"(?:^|\brun\s+)ignite\s+@", txt, re.M):
            errors.append(f"[DP-CMD] {mcf.relative_to(ROOT)}: non-vanilla 'ignite' command (use data modify Fire)")
        if re.search(r"particle\s+(?:minecraft:)?(?:block|block_marker|falling_dust|dust_pillar)\{[^}]*block_state:\{Name:", txt):
            errors.append(f"[DP-PARTICLE] {mcf.relative_to(ROOT)}: legacy MC 26.2 particle block_state:{{Name:...}} syntax")
        for mob_id in re.findall(r"tm\.spawn\.([A-Z0-9_]+)", txt):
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


def check_phase5_plugin_shrink() -> None:
    """Phase 5 Guard: Enforce zero duplicate gameplay execution, clean dependencies, and synced configs."""
    yaml_mod = None
    try:
        import yaml  # type: ignore
        yaml_mod = yaml
    except ImportError:
        warnings.append("[PHASE5-YAML] PyYAML not installed; skipping YAML parse assertions in Phase 5 check")

    core_res = ROOT / "plugin-source" / "TripMonogatariCore" / "src" / "main" / "resources"
    cfg_path = core_res / "config.yml"
    pp_path = core_res / "paper-plugin.yml"

    if not cfg_path.exists():
        errors.append(f"[PHASE5-CFG] Missing required config: {cfg_path.relative_to(ROOT)}")
    elif yaml_mod is not None:
        cfg = yaml_mod.safe_load(cfg_path.read_text(encoding="utf-8")) or {}
        expected_flags = [
            (("guards", "block-vanilla-ender-eye-portal"), False),
            (("guards", "block-custom-item-vanilla-craft"), True),
            (("curios", "enabled"), False),
            (("race-element", "enabled"), False),
            (("survival", "waystones", "enabled"), False),
            (("survival", "thirst-temp", "enabled"), False),
            (("survival", "corpse-graves", "enabled"), False),
            (("survival", "backpacks", "enabled"), True),
            (("equipment", "smithing-enabled"), False),
            (("equipment", "datapack-owned"), True),
            (("boss-system", "enabled"), True),
            (("boss-system", "altar-rank", "enabled"), False),
            (("boss-system", "datapack-owned", "scaling"), True),
            (("boss-system", "datapack-owned", "companion"), True),
        ]
        for keys, expected in expected_flags:
            cur = cfg
            for k in keys:
                cur = cur.get(k) if isinstance(cur, dict) else None
            if cur is not expected:
                errors.append(f"[PHASE5-CFG] {'.'.join(keys)} = {cur!r}, expected {expected!r} (duplicate/kernel mismatch)")

    if not pp_path.exists():
        errors.append(f"[PHASE5-DEP] Missing required descriptor: {pp_path.relative_to(ROOT)}")
    elif yaml_mod is not None:
        pp = yaml_mod.safe_load(pp_path.read_text(encoding="utf-8")) or {}
        deps = ((pp.get("dependencies") or {}).get("server") or {})
        for forbidden in ("Oraxen", "PlaceholderAPI"):
            if forbidden in deps:
                errors.append(f"[PHASE5-DEP] paper-plugin.yml still lists unused dependency '{forbidden}'")

    # Verify MythicMobs DropTables delegate to Datapack (strip # comment lines before scanning)
    mm_drops = CFG / "MythicMobs" / "DropTables" / "trip_boss_drops.yml"
    if mm_drops.exists():
        active_lines = [l for l in mm_drops.read_text(encoding="utf-8").splitlines() if not l.lstrip().startswith("#")]
        active_txt = "\n".join(active_lines)
        if "<trigger.name>" in active_txt:
            errors.append("[PHASE5-DROPS] trip_boss_drops.yml still contains legacy '<trigger.name>' drop lines")
        if len(re.findall(r"function trip_monogatari:boss_system/drops/[a-z0-9_]+", active_txt)) < 20:
            errors.append("[PHASE5-DROPS] Expected all 20 Boss DropTables to delegate to trip_monogatari:boss_system/drops/*")

    # Verify all boss_vfx / boss_engine / vfx commands include entity dimension anchor and target existing DP functions, and <=80 particle ring budget
    mm_skills = CFG / "MythicMobs" / "Skills"
    dp_fn_root = DP / "data" / "trip_monogatari" / "function"
    if mm_skills.exists():
        for sf in sorted(mm_skills.glob("*.yml")):
            for i, line in enumerate(sf.read_text(encoding="utf-8").splitlines(), 1):
                if line.lstrip().startswith("#"):
                    continue
                if any(tok in line for tok in ("boss_vfx/", "boss_engine/", "trip_monogatari:vfx/")):
                    if "execute at <caster.uuid>" not in line and "execute as <caster.uuid> at @s" not in line:
                        errors.append(f"[PHASE5-VFX] {sf.name}:{i}: DP boss VFX/engine call missing caster dimension anchor")
                for m_fn in re.finditer(r"function\s+trip_monogatari:([a-z0-9_/\-]+)", line):
                    fn_path = dp_fn_root / f"{m_fn.group(1)}.mcfunction"
                    if not fn_path.exists():
                        errors.append(f"[PHASE5-REF] {sf.name}:{i}: missing DP function trip_monogatari:{m_fn.group(1)}")
                for m_ph in re.finditer(r"boss_engine/phase_enter\s+\{boss:'([a-z0-9_]+)',phase:(\d+)\}", line):
                    ph_fn = dp_fn_root / "vfx" / m_ph.group(1) / f"phase_{m_ph.group(2)}.mcfunction"
                    if not ph_fn.exists():
                        errors.append(f"[PHASE5-MACRO] {sf.name}:{i}: phase_enter target missing {ph_fn.name} for boss '{m_ph.group(1)}'")
                for m_pe in re.finditer(r"effect:particle[a-z]*\{([^}]*)\}", line, re.I):
                    for m_cnt in re.finditer(r"\b(?:points|a)=(\d+)", m_pe.group(1)):
                        if int(m_cnt.group(1)) > 80:
                            errors.append(f"[PHASE5-BUDGET] {sf.name}:{i}: particle count {m_cnt.group(0)} exceeds 80 budget cap")

    # Verify Boss Engine core cleanup + orphan watchdog
    tick_ctrl = dp_fn_root / "boss_vfx" / "tick_ctrl.mcfunction"
    if not tick_ctrl.exists() or "unless entity @e[tag=trip_boss" not in tick_ctrl.read_text(encoding="utf-8"):
        errors.append("[PHASE5-CLEANUP] boss_vfx/tick_ctrl.mcfunction missing orphan-boss cleanup watchdog")
    for req_fn in (
        "boss_engine/init",
        "boss_engine/phase_enter",
        "boss_engine/phase_commit",
        "boss_engine/tick_1s",
        "boss_engine/recovery_cue",
        "boss_engine/cleanup_boss",
        "boss_engine/debug_toggle",
        "vfx/shared/ring/telegraph",
        "vfx/shared/donut/safe_core",
        "vfx/shared/recovery/cue",
    ):
        if not (dp_fn_root / f"{req_fn}.mcfunction").exists():
            errors.append(f"[PHASE5-ENGINE] Missing required Boss Engine function: trip_monogatari:{req_fn}")

    # Verify GravesX PvE/environmental death graves remain enabled via structured YAML check
    gx_grave = CFG / "GravesX" / "config" / "grave.yml"
    if gx_grave.exists() and yaml_mod is not None:
        gx_doc = yaml_mod.safe_load(gx_grave.read_text(encoding="utf-8")) or {}
        death_cfg = ((((gx_doc.get("settings") or {}).get("default") or {}).get("default") or {}).get("death") or {})
        if death_cfg.get("entity") is not True or death_cfg.get("environmental") is not True:
            errors.append(f"[PHASE5-GRAVESX] GravesX grave.yml death.entity={death_cfg.get('entity')!r}, environmental={death_cfg.get('environmental')!r} (expected True)")

    print("[PHASE5-CHECK] Zero-duplicate config, paper-plugin.yml deps, 20 DP boss drops, Boss Engine/VFX budget (<=80), refs & GravesX verified.")


def check_mc26_3_json_schemas() -> None:
    """Enforce MC 26.3 JSON schemas verified directly against Paper 26.3-277."""
    dp_ns = DP / "data" / "trip_monogatari"
    valid_cond_types = {
        "minecraft:entity_properties", "entity_properties",
        "minecraft:location_check", "location_check",
        "minecraft:inverted", "inverted",
        "minecraft:all_of", "all_of",
        "minecraft:any_of", "any_of",
        "minecraft:reference", "reference",
        "minecraft:damage_source_properties", "damage_source_properties",
    }
    checked = 0

    def walk(node, rel: str, kind: str) -> None:
        if isinstance(node, list):
            for it in node:
                walk(it, rel, kind)
            return
        if not isinstance(node, dict):
            return
        if kind == "predicate" and "condition" in node and "type" not in node:
            errors.append(f"[MC26.3-PRED] {rel}: uses legacy 'condition' instead of 'type'")
        if kind == "advancement" and "trigger" in node and isinstance(node.get("conditions"), dict):
            conds = node["conditions"]
            if node.get("trigger") == "minecraft:player_generates_container_loot" and "loot_table" in conds:
                errors.append(f"[MC26.3-LOOT] {rel}: player_generates_container_loot must use 'loot_tables' not 'loot_table'")
            for ek in ("entity", "player"):
                ev = conds.get(ek)
                if isinstance(ev, dict) and str(ev.get("type", "")) not in valid_cond_types:
                    errors.append(f"[MC26.3-ENTITY] {rel}: conditions.{ek} must be a LootItemCondition (type=minecraft:entity_properties)")
            dmg = conds.get("damage")
            if isinstance(dmg, dict) and isinstance(dmg.get("type"), dict):
                for t in dmg["type"].get("tags") or []:
                    if isinstance(t, dict) and isinstance(t.get("id"), str) and not t["id"].startswith("#"):
                        errors.append(f"[MC26.3-DMGTAG] {rel}: damage.type.tags[].id '{t['id']}' missing '#' prefix")
        if (node.get("type") == "minecraft:exploration_map" or node.get("function") == "minecraft:exploration_map"):
            dest = node.get("destination")
            if isinstance(dest, str) and not dest.startswith("#"):
                errors.append(f"[MC26.3-EXPMAP] {rel}: exploration_map destination '{dest}' missing '#' tag prefix")
        for v in node.values():
            walk(v, rel, kind)

    for sub, kind in (("advancement", "advancement"), ("loot_table", "loot_table"), ("predicate", "predicate")):
        base = dp_ns / sub
        if not base.exists():
            continue
        for jf in sorted(base.rglob("*.json")):
            checked += 1
            try:
                data = json.loads(jf.read_text(encoding="utf-8"))
            except Exception as e:
                errors.append(f"[MC26.3-JSON] {jf.relative_to(ROOT)}: {e}")
                continue
            walk(data, jf.relative_to(ROOT).as_posix(), kind)
    print(f"[MC26.3-SCHEMA] {checked} datapack JSONs checked for Paper 26.3 schema compliance.")


def main() -> int:
    check_dp_lint()
    check_mc26_3_json_schemas()
    check_resourcepack()
    check_plugin_configs()
    check_dist_rp_zero_shaders()
    check_phase5_plugin_shrink()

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
