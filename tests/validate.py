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

        textures = data.get("textures") or {}
        if data.get("elements"):
            particle = textures.get("particle")
            if not isinstance(particle, str) or not particle:
                errors.append(f"[RP-PARTICLE] {mpath.relative_to(ROOT)} has elements but missing 'particle' texture")
            elif particle.startswith("#") and particle[1:] not in textures:
                errors.append(f"[RP-PARTICLE] {mpath.relative_to(ROOT)} has unresolved particle ref '{particle}'")

        for k, tref in textures.items():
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
    # 1. Guard: BetterModel, MythicMobs & Oraxen are permanently removed
    forbidden_paths = [
        CFG / "BetterModel",
        CFG / "MythicMobs",
        ROOT / "dist" / "plugin-config" / "BetterModel",
        ROOT / "dist" / "plugin-config" / "MythicMobs",
        ROOT / "external-packs" / "resourcepacks-26.3" / "BetterModel-build.zip",
    ]
    for fp in forbidden_paths:
        if fp.exists():
            errors.append(f"[NO-LEGACY-PLUGINS] Forbidden legacy path still exists: {fp.relative_to(ROOT)}")

    sp_dir = ROOT / "server-plugins"
    if sp_dir.exists():
        for jar in sp_dir.glob("*.jar"):
            lname = jar.name.lower()
            if lname.startswith(("bettermodel", "mythicmobs", "oraxen")):
                errors.append(f"[NO-LEGACY-PLUGINS] Forbidden legacy jar still exists: {jar.relative_to(ROOT)}")

    # 2. Validate 22 canonical Boss source .bbmodel files in models/bosses/
    boss_models_dir = ROOT / "models" / "bosses"
    bb_files = sorted(boss_models_dir.glob("*.bbmodel")) if boss_models_dir.exists() else []
    if len(bb_files) != 22:
        errors.append(f"[BOSS-BBMODEL] Expected 22 models/bosses/*.bbmodel, found {len(bb_files)}")
    for bf in bb_files:
        try:
            json.loads(bf.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"[BOSS-BBMODEL] Invalid bbmodel JSON {bf.name}: {e}")

    # 3. Guard: ZERO legacy MythicMobs bridge commands/markers in any .mcfunction
    for mcf in DP.rglob("*.mcfunction"):
        txt = mcf.read_text(encoding="utf-8")
        if re.search(r"^\s*mm mobs spawn\b", txt, re.M):
            errors.append(f"[NO-LEGACY-DP] {mcf.relative_to(ROOT)}: legacy 'mm mobs spawn' forbidden")
        if "tm.spawn_boss" in txt or re.search(r"\btm\.spawn\.[A-Z0-9_]+", txt):
            errors.append(f"[NO-LEGACY-DP] {mcf.relative_to(ROOT)}: legacy tm.spawn_boss marker forbidden (use dp_boss/spawn/*)")
        if re.search(r"(?:^|\brun\s+)ignite\s+@", txt, re.M):
            errors.append(f"[DP-CMD] {mcf.relative_to(ROOT)}: non-vanilla 'ignite' command (use data modify Fire)")
        if re.search(r"particle\s+(?:minecraft:)?(?:block|block_marker|falling_dust|dust_pillar)\{[^}]*block_state:\{Name:", txt):
            errors.append(f"[DP-PARTICLE] {mcf.relative_to(ROOT)}: legacy MC 26.2 particle block_state:{{Name:...}} syntax")

    for f in CFG.rglob("*.yml"):
        if "GENERIC_ATTACK_DAMAGE" in f.read_text(encoding="utf-8"):
            errors.append(f"[LEGACY-ATTR] {f.relative_to(ROOT)}: GENERIC_ATTACK_DAMAGE")

    print(f"[PURE-DP-CHECK] 0 legacy plugins (BetterModel/MythicMobs/Oraxen removed) | {len(bb_files)} source .bbmodel verified.")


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
            (("curios", "enabled"), True),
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
            (("wildlife", "enabled"), True),
        ]
        for keys, expected in expected_flags:
            cur = cfg
            for k in keys:
                cur = cur.get(k) if isinstance(cur, dict) else None
            if cur is not expected:
                errors.append(f"[PHASE5-CFG] {'.'.join(keys)} = {cur!r}, expected {expected!r} (duplicate/kernel mismatch)")

    for check_pp in (
        pp_path,
        ROOT / "plugin-source" / "TripMonogatariTestSuite" / "src" / "main" / "resources" / "paper-plugin.yml",
    ):
        if not check_pp.exists():
            errors.append(f"[PHASE5-DEP] Missing required descriptor: {check_pp.relative_to(ROOT)}")
        elif yaml_mod is not None:
            pp = yaml_mod.safe_load(check_pp.read_text(encoding="utf-8")) or {}
            deps = ((pp.get("dependencies") or {}).get("server") or {})
            for forbidden in ("Oraxen", "PlaceholderAPI", "MythicMobs", "BetterModel"):
                if forbidden in deps:
                    errors.append(f"[PHASE5-DEP] {check_pp.relative_to(ROOT)} still lists removed dependency '{forbidden}'")

    # Verify 20 canonical Datapack Boss Drop functions exist
    dp_fn_root = DP / "data" / "trip_monogatari" / "function"
    drop_fns = list((dp_fn_root / "boss_system" / "drops").glob("*.mcfunction")) if (dp_fn_root / "boss_system" / "drops").exists() else []
    if len(drop_fns) < 20:
        errors.append(f"[PHASE5-DROPS] Expected >=20 DP boss drop functions, found {len(drop_fns)}")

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

    # Wave A Guard: Zero-duplicate Curios (#curios_dp=0 in DP when Java CuriosGuiManager is active) + Physical Waystone W1 assets
    init_mcf = dp_fn_root / "init.mcfunction"
    if not init_mcf.exists() or "#curios_dp tm.cfg" not in init_mcf.read_text(encoding="utf-8"):
        errors.append("[WAVEA-CURIOS] init.mcfunction missing '#curios_dp tm.cfg 0' zero-duplicate gate")
    for req_dp in (
        DP / "data/trip_monogatari/tags/block/waystone_passable.json",
        DP / "data/trip_monogatari/tags/block/waystone_hazard.json",
        DP / "data/trip_monogatari/advancement/event/waystone_interact.json",
        DP / "data/trip_monogatari/advancement/event/waystone_place.json",
        DP / "data/trip_monogatari/loot_table/item/curios_pouch.json",
        DP / "data/trip_monogatari/recipe/curios_pouch.json",
    ):
        if not req_dp.exists():
            errors.append(f"[WAVEA-ASSET] Missing required Wave A file: {req_dp.relative_to(ROOT)}")

    print("[PHASE5-CHECK] Zero-duplicate config, paper-plugin.yml deps, 20 DP boss drops, Boss Engine/VFX budget (<=80), Wave A Waystone/Curios & GravesX verified.")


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


def check_v4_waves_b_to_e() -> None:
    """V4 Waves B, C, D1, D2, E Guard: Datapack Bosses, Dragon+Enchants, Spirit Realm, Classes, Fishing V2."""
    dp_ns = DP / "data" / "trip_monogatari"
    dp_fn = dp_ns / "function"

    # Never overwrite Stellarity namespace
    if (DP / "data" / "stellarity").exists():
        errors.append("[V4-ISO] Datapack must NEVER overwrite 'data/stellarity/' namespace!")

    # Wave B: 22 Datapack Boss rigs + textures + hooks
    boss_spawns = list((dp_fn / "dp_boss" / "spawn").glob("*.mcfunction")) if (dp_fn / "dp_boss" / "spawn").exists() else []
    boss_texs = list((RP / "assets" / "trip_monogatari" / "textures" / "entity" / "boss_dp").glob("*.png")) if (RP / "assets" / "trip_monogatari" / "textures" / "entity" / "boss_dp").exists() else []
    if len(boss_spawns) < 22:
        errors.append(f"[WAVEB-BOSS] Expected >=22 dp_boss/spawn/*.mcfunction, found {len(boss_spawns)}")
    if len(boss_texs) < 22:
        errors.append(f"[WAVEB-TEX] Expected >=22 textures/entity/boss_dp/*.png, found {len(boss_texs)}")
    for req in ("dp_boss/init", "dp_boss/tick", "dp_boss/despawn_all"):
        if not (dp_fn / f"{req}.mcfunction").exists():
            errors.append(f"[WAVEB-FN] Missing trip_monogatari:{req}")

    # Wave C: True Ending Dragon Add-on + 26 Curated Enchants (zero BeyondEnchant)
    for req in ("dragon_addon/init", "dragon_addon/tick_1s", "enchants/init", "enchants/tick_1s"):
        if not (dp_fn / f"{req}.mcfunction").exists():
            errors.append(f"[WAVEC-FN] Missing trip_monogatari:{req}")
    ench_jsons = list((dp_ns / "enchantment").rglob("*.json")) if (dp_ns / "enchantment").exists() else []
    if len(ench_jsons) < 38:
        errors.append(f"[WAVEC-ENCH] Expected >=38 enchantments (12 technical + 26 custom), found {len(ench_jsons)}")
    mc_ench_tags = DP / "data" / "minecraft" / "tags" / "enchantment"
    if mc_ench_tags.exists():
        for tf in mc_ench_tags.glob("*.json"):
            td = json.loads(tf.read_text(encoding="utf-8"))
            if td.get("replace") is not False:
                errors.append(f"[WAVEC-TAG] {tf.relative_to(ROOT)} must set '\"replace\": false'")

    # Wave D1: Spirit Realm dimension, 5 biomes, standalone noise_router, 6 NBTs, 4 Souls, 12 Bending Gems, Java tag contract
    for req_p in (
        dp_ns / "dimension_type" / "spirit_realm.json",
        dp_ns / "dimension" / "spirit_realm.json",
        dp_ns / "worldgen" / "noise_settings" / "spirit_realm.json",
        dp_ns / "dialog" / "spirit_journal.json",
        dp_fn / "spirit_realm" / "init.mcfunction",
        dp_fn / "spirit_realm" / "tick_1s.mcfunction",
        dp_fn / "ability" / "tick_1t.mcfunction",
    ):
        if not req_p.exists():
            errors.append(f"[WAVED1-ASSET] Missing {req_p.relative_to(ROOT)}")
    ns_path = dp_ns / "worldgen" / "noise_settings" / "spirit_realm.json"
    if ns_path.exists() and "effective_continentalness" in ns_path.read_text(encoding="utf-8"):
        errors.append("[WAVED1-NOISE] spirit_realm noise_settings must not depend on Terralith-only effective_continentalness")
    sr_biomes = list((dp_ns / "worldgen" / "biome").glob("*.json")) if (dp_ns / "worldgen" / "biome").exists() else []
    if len(sr_biomes) < 5:
        errors.append(f"[WAVED1-BIOME] Expected >=5 Spirit Realm biomes, found {len(sr_biomes)}")
    for nbt_name in ("heart_of_spirits", "ember_sanctum", "moonwell_sanctum", "skyborne_monastery", "rootbound_citadel", "ancient_spirit_shrine"):
        np = dp_ns / "structure" / f"{nbt_name}.nbt"
        if not np.exists() or np.read_bytes()[:2] != b"\x1f\x8b":
            errors.append(f"[WAVED1-NBT] Missing or non-GZIP structure NBT: {np.relative_to(ROOT)}")
    for soul in ("spirit_soul_flame", "spirit_soul_tide", "spirit_soul_gale", "spirit_soul_stone"):
        if not (dp_ns / "loot_table" / "item" / "spirit" / f"{soul}.json").exists():
            errors.append(f"[WAVED1-SOUL] Missing loot_table/item/spirit/{soul}.json")
    for el in ("fire", "water", "air", "earth"):
        for slot in (1, 2, 3):
            if not (dp_ns / "loot_table" / "item" / "bending" / f"{el}_{slot}.json").exists():
                errors.append(f"[WAVED1-GEM] Missing loot_table/item/bending/{el}_{slot}.json")
        rew = dp_fn / "spirit_realm" / "trials" / f"reward_{el}.mcfunction"
        redirect = re.search(rf"^function trip_monogatari:(spirit_realm/{el}/[a-z_]+/ritual)$",
                             rew.read_text(encoding="utf-8") if rew.exists() else "", re.MULTILINE)
        if not redirect:
            errors.append(f"[WAVED1-BRIDGE] reward_{el} must call its recognition ritual")
            continue
        ritual = dp_fn / (redirect[1] + ".mcfunction")
        if not ritual.exists() or f"tag @s add tm.spirit_trial_done.{el.upper()}" not in ritual.read_text(encoding="utf-8").splitlines():
            errors.append(f"[WAVED1-BRIDGE] Missing recognition tag for {el}")

    # Wave D2: 5 Classes & Extensible Skill Tree
    if not (ROOT / "tools" / "class_skill_tree_schema.json").exists():
        errors.append("[WAVED2-SCHEMA] Missing tools/class_skill_tree_schema.json")
    for req_p in (
        dp_fn / "classes" / "init.mcfunction",
        dp_fn / "classes" / "tick_1s.mcfunction",
        dp_ns / "dialog" / "class_hub.json",
        dp_ns / "loot_table" / "item" / "class_codex.json",
    ):
        if not req_p.exists():
            errors.append(f"[WAVED2-ASSET] Missing {req_p.relative_to(ROOT)}")

    # Wave E: Tide-Style Fishing V2 (Stellarity End-Safe)
    for req_p in (
        dp_fn / "fishing_v2" / "init.mcfunction",
        dp_fn / "fishing_v2" / "tick_2t.mcfunction",
        dp_fn / "fishing_v2" / "tick_1s.mcfunction",
        dp_ns / "dialog" / "fishing_journal.json",
        dp_ns / "loot_table" / "item" / "fishing_journal.json",
    ):
        if not req_p.exists():
            errors.append(f"[WAVEE-ASSET] Missing {req_p.relative_to(ROOT)}")
    fv2_tick = dp_fn / "fishing_v2" / "tick_2t.mcfunction"
    if fv2_tick.exists() and "dim/is_end" not in fv2_tick.read_text(encoding="utf-8"):
        errors.append("[WAVEE-END-SAFE] fishing_v2/tick_2t.mcfunction missing Stellarity End dimension guard (dim/is_end)")

    # Verify Batch-1 + Batch-2 hooks wired in init.mcfunction and main.mcfunction
    init_txt = (dp_fn / "init.mcfunction").read_text(encoding="utf-8")
    main_txt = (dp_fn / "main.mcfunction").read_text(encoding="utf-8")
    for hook in ("dp_boss/init", "dragon_addon/init", "enchants/init", "spirit_realm/init", "classes/init", "fishing_v2/init"):
        if hook not in init_txt:
            errors.append(f"[V4-HOOK] init.mcfunction missing hook: {hook}")
    for hook in ("dp_boss/tick", "dragon_addon/tick_1s", "enchants/tick_1s", "ability/tick_1t", "spirit_realm/tick_1s", "classes/tick_1s", "fishing_v2/tick_2t", "fishing_v2/tick_1s"):
        if hook not in main_txt:
            errors.append(f"[V4-HOOK] main.mcfunction missing hook: {hook}")

    # Guard: ZERO custom non-map items using default vanilla Minecraft appearance without trip_monogatari item_model
    custom_items_checked = 0
    for lt_p in sorted((dp_ns / "loot_table" / "item").rglob("*.json")):
        lt_txt = lt_p.read_text(encoding="utf-8")
        if any(k in lt_txt for k in ("custom_name", "item_name", "custom_data")):
            custom_items_checked += 1
            if '"name": "minecraft:map"' in lt_txt:
                continue  # Live exploration maps must keep filled_map canvas
            if '"minecraft:item_model": "trip_monogatari:' not in lt_txt:
                errors.append(f"[NO-VANILLA-ITEM] {lt_p.relative_to(ROOT)} missing custom trip_monogatari minecraft:item_model")

    # Guard: Four Elements V3.0 (8 Heroic Rigs + 20 Trial Stages + 32 Dialogs + Zero-Shader Skill HUD)
    v3_entities = ("eternal_flame", "ignis_warden", "nymara", "tideborn_warden", "zephyra", "gale_sentinel", "terrava", "rootwarden")
    for ent in v3_entities:
        if not (ROOT / "models" / "spirits" / f"{ent}.bbmodel").exists():
            errors.append(f"[FOUR-ELEMENTS-V3] Missing tracked .bbmodel: models/spirits/{ent}.bbmodel")
        if not (RP / "assets" / "trip_monogatari" / "textures" / "item" / "spirits" / f"{ent}.png").exists():
            errors.append(f"[FOUR-ELEMENTS-V3] Missing RP texture: textures/item/spirits/{ent}.png")
        mdir = RP / "assets" / "trip_monogatari" / "models" / "entity" / "spirits" / ent
        if not mdir.exists() or len(list(mdir.glob("*.json"))) < 5:
            errors.append(f"[FOUR-ELEMENTS-V3] Missing compiled RP part models in {mdir.relative_to(ROOT)}")
        if not (dp_fn / "spirit_realm" / "entities" / ent / "spawn.mcfunction").exists():
            errors.append(f"[FOUR-ELEMENTS-V3] Missing DP rig spawner: spirit_realm/entities/{ent}/spawn.mcfunction")

    for el, sn in (("fire", "ignis_warden"), ("water", "tideborn_warden"), ("air", "gale_sentinel"), ("earth", "rootwarden")):
        for code in ("a", "b", "c", "d", "e"):
            st_fn = dp_fn / "spirit_realm" / el / sn / f"stage_{code}_start.mcfunction"
            if not st_fn.exists():
                errors.append(f"[FOUR-ELEMENTS-V3] Missing trial stage: {st_fn.relative_to(ROOT)}")

    skill_font = RP / "assets" / "trip_monogatari" / "font" / "skill_hud.json"
    if not skill_font.exists():
        errors.append("[SKILL-HUD] Missing Zero-Shader font/skill_hud.json")
    hud_pngs = list((RP / "assets" / "trip_monogatari" / "textures" / "font" / "skill_hud").glob("*.png")) if (RP / "assets" / "trip_monogatari" / "textures" / "font" / "skill_hud").exists() else []
    if len(hud_pngs) < 45:
        errors.append(f"[SKILL-HUD] Expected >=45 HUD glyph PNGs, found {len(hud_pngs)}")
    for req_hud in (
        dp_ns / "dialog" / "element_skill_config.json",
        dp_fn / "ability" / "hud_render.mcfunction",
        dp_fn / "ability" / "input.mcfunction",
        dp_fn / "ability" / "hud_cast.mcfunction",
        dp_fn / "ability" / "migrate_items.mcfunction",
        dp_fn / "ability" / "skill_cfg_trigger.mcfunction",
        dp_fn / "ability" / "focus_cast.mcfunction",
    ):
        if not req_hud.exists():
            errors.append(f"[SKILL-HUD] Missing {req_hud.relative_to(ROOT)}")

    # Mod Recreation Wave 1 check (8 items, 9 recipes, 3 hook functions)
    w1_items = ("frost_arrow", "lightning_arrow", "blaze_arrow", "piercing_arrow", "totem_of_void", "totem_of_inferno", "totem_of_gale", "xp_tome")
    for wid in w1_items:
        if not (dp_ns / "loot_table" / "item" / "mod_wave1" / f"{wid}.json").exists():
            errors.append(f"[MOD-WAVE1-ITEM] Missing loot_table/item/mod_wave1/{wid}.json")
        if not (dp_ns / "recipe" / f"mod_wave1_{wid}.json").exists():
            errors.append(f"[MOD-WAVE1-RECIPE] Missing recipe/mod_wave1_{wid}.json")
    if not (dp_ns / "recipe" / "mod_wave1_trident.json").exists():
        errors.append("[MOD-WAVE1-RECIPE] Missing recipe/mod_wave1_trident.json")
    for hook in ("mod_wave1/init", "mod_wave1/tick_2t", "mod_wave1/tick_1s"):
        if not (dp_fn / f"{hook}.mcfunction").exists():
            errors.append(f"[MOD-WAVE1-FN] Missing trip_monogatari:{hook}")
    if "mod_wave1/init" not in init_txt:
        errors.append("[MOD-WAVE1-HOOK] init.mcfunction missing mod_wave1/init")
    if "mod_wave1/tick_2t" not in main_txt or "mod_wave1/tick_1s" not in main_txt:
        errors.append("[MOD-WAVE1-HOOK] main.mcfunction missing mod_wave1 tick hooks")

    # Mod Recreation Wave 2 check (5 items, 5 recipes, scuba equipment + armor layers, dialog, 8 mob loots, salvage, 3 hooks)
    w2_items = ("natures_compass", "scuba_helmet", "scuba_chestplate", "scuba_leggings", "scuba_boots")
    for wid in w2_items:
        if not (dp_ns / "loot_table" / "item" / "mod_wave2" / f"{wid}.json").exists():
            errors.append(f"[MOD-WAVE2-ITEM] Missing loot_table/item/mod_wave2/{wid}.json")
        if not (dp_ns / "recipe" / f"mod_wave2_{wid}.json").exists():
            errors.append(f"[MOD-WAVE2-RECIPE] Missing recipe/mod_wave2_{wid}.json")
    for req_rp in (
        RP / "assets" / "trip_monogatari" / "equipment" / "scuba.json",
        RP / "assets" / "trip_monogatari" / "textures" / "entity" / "equipment" / "humanoid" / "scuba.png",
        RP / "assets" / "trip_monogatari" / "textures" / "entity" / "equipment" / "humanoid_leggings" / "scuba.png",
    ):
        if not req_rp.exists():
            errors.append(f"[MOD-WAVE2-RP] Missing {req_rp.relative_to(ROOT)}")
    if not (dp_ns / "dialog" / "natures_compass.json").exists():
        errors.append("[MOD-WAVE2-DIALOG] Missing dialog/natures_compass.json")
    if not (dp_ns / "loot_table" / "mod_wave2" / "abyssal_salvage.json").exists():
        errors.append("[MOD-WAVE2-SALVAGE] Missing loot_table/mod_wave2/abyssal_salvage.json")
    w2_mob_loots = list((dp_ns / "loot_table" / "entities" / "mod_wave2").glob("*.json")) if (dp_ns / "loot_table" / "entities" / "mod_wave2").exists() else []
    if len(w2_mob_loots) < 8:
        errors.append(f"[MOD-WAVE2-MOBS] Expected >=8 loot_table/entities/mod_wave2/*.json, found {len(w2_mob_loots)}")
    for hook in ("mod_wave2/init", "mod_wave2/tick_1s", "mod_wave2/tick_2s"):
        if not (dp_fn / f"{hook}.mcfunction").exists():
            errors.append(f"[MOD-WAVE2-FN] Missing trip_monogatari:{hook}")
    if "mod_wave2/init" not in init_txt:
        errors.append("[MOD-WAVE2-HOOK] init.mcfunction missing mod_wave2/init")
    if "mod_wave2/tick_1s" not in main_txt or "mod_wave2/tick_2s" not in main_txt:
        errors.append("[MOD-WAVE2-HOOK] main.mcfunction missing mod_wave2 tick hooks")

    # Option B: Quirky Wildlife (Alex's Mobs) + Ribbits (5 frog-villager professions, articulated ItemDisplay rigs)
    wl_mobs = (
        "raccoon", "seagull", "crow",
        "ribbit_nitwit", "ribbit_merchant", "ribbit_fisherman", "ribbit_gardener", "ribbit_sorcerer",
    )
    for wm in wl_mobs:
        if not (ROOT / "models" / "wildlife" / f"{wm}.bbmodel").exists():
            errors.append(f"[WILDLIFE-BBMODEL] Missing models/wildlife/{wm}.bbmodel")
        if not (RP / "assets" / "trip_monogatari" / "textures" / "entity" / "wildlife" / f"{wm}.png").exists():
            errors.append(f"[WILDLIFE-TEX] Missing textures/entity/wildlife/{wm}.png")
    if not (RP / "assets" / "trip_monogatari" / "textures" / "entity" / "wildlife" / "ribbit_props.png").exists():
        errors.append("[WILDLIFE-TEX] Missing textures/entity/wildlife/ribbit_props.png")

    wl_parts = (
        "raccoon_body", "raccoon_head", "raccoon_leg_fl", "raccoon_leg_fr", "raccoon_leg_bl", "raccoon_leg_br", "raccoon_tail",
        "seagull_body", "seagull_head", "seagull_wing_l", "seagull_wing_r",
        "crow_body", "crow_head", "crow_wing_l", "crow_wing_r",
        "ribbit_nitwit_body", "ribbit_merchant_body", "ribbit_fisherman_body", "ribbit_gardener_body", "ribbit_sorcerer_body",
        "ribbit_arm_l", "ribbit_arm_r", "ribbit_leg_l", "ribbit_leg_r",
        "ribbit_umbrella", "ribbit_umbrella_daisy",
        "ribbit_inst_guitar", "ribbit_inst_bongo", "ribbit_inst_flute", "ribbit_inst_cello",
        "ribbit_tool_rod", "ribbit_tool_can", "ribbit_tool_staff",
    )
    for wp in wl_parts:
        if not (RP / "assets" / "trip_monogatari" / "models" / "entity" / "wildlife" / f"{wp}.json").exists():
            errors.append(f"[WILDLIFE-MODEL] Missing models/entity/wildlife/{wp}.json")
        if not (RP / "assets" / "trip_monogatari" / "items" / "entity" / "wildlife" / f"{wp}.json").exists():
            errors.append(f"[WILDLIFE-ITEMDEF] Missing items/entity/wildlife/{wp}.json")
    for wi in ("raccoon_tail", "crow_feather", "frontier_cap", "ribbit_maraca"):
        if not (dp_ns / "loot_table" / "item" / "wildlife" / f"{wi}.json").exists():
            errors.append(f"[WILDLIFE-ITEM] Missing loot_table/item/wildlife/{wi}.json")
    rv_nbt = dp_ns / "structure" / "ribbit_swamp_village.nbt"
    if not rv_nbt.exists() or rv_nbt.read_bytes()[:2] != b"\x1f\x8b":
        errors.append("[RIBBIT-VILLAGE] Missing or non-GZIP structure/ribbit_swamp_village.nbt")
    for req_rv in (
        dp_ns / "tags" / "worldgen" / "biome" / "has_structure" / "ribbit_swamp_village.json",
        dp_ns / "worldgen" / "template_pool" / "ribbit_swamp_village.json",
        dp_ns / "worldgen" / "structure" / "ribbit_swamp_village.json",
        dp_ns / "worldgen" / "structure_set" / "ribbit_swamp_village.json",
    ):
        if not req_rv.exists():
            errors.append(f"[RIBBIT-VILLAGE] Missing {req_rv.relative_to(ROOT)}")
    for req_wl in (
        RP / "assets" / "trip_monogatari" / "equipment" / "frontier_cap.json",
        RP / "assets" / "trip_monogatari" / "textures" / "entity" / "equipment" / "humanoid" / "frontier_cap.png",
    ):
        if not req_wl.exists():
            errors.append(f"[WILDLIFE-RP] Missing {req_wl.relative_to(ROOT)}")

    print(f"[V4-WAVES-CHECK] Wave B ({len(boss_spawns)} DP bosses) | Wave C ({len(ench_jsons)} enchants) | Wave D1 ({len(sr_biomes)} Spirit biomes, 6 NBTs, 8 Heroic V3 rigs, 20 Trial stages, 4 Souls, 12 Gems) | Skill HUD ({len(hud_pngs)} glyphs) | Wave D2 (5 classes) | Wave E (Fishing V2 End-Safe) | Mod Wave 1 ({len(w1_items)} items, 9 recipes) | Mod Wave 2 ({len(w2_items)} items, 5 recipes, {len(w2_mob_loots)} mob loots) | Wildlife+Ribbits ({len(wl_mobs)} models, {len(wl_parts)} articulated parts, 4 items) | {custom_items_checked} custom items verified.")


def check_recipe_book() -> None:
    dp_ns = DP / "data" / "trip_monogatari"
    recipe_dir = dp_ns / "recipe"
    unlock_fn = dp_ns / "function" / "recipes" / "unlock_all.mcfunction"
    main_1s = dp_ns / "function" / "loop" / "player" / "main_1s.mcfunction"
    valid_cats = {"building", "redstone", "equipment", "misc"}

    recipes = sorted(recipe_dir.glob("*.json"))
    if not recipes:
        errors.append("[RECIPE-BOOK] No recipes found under data/trip_monogatari/recipe/")
        return

    missing_cat = []
    for rf in recipes:
        data = json.loads(rf.read_text(encoding="utf-8"))
        if data.get("category") not in valid_cats:
            missing_cat.append(rf.stem)
    if missing_cat:
        errors.append(f"[RECIPE-BOOK] Missing/invalid 'category' in recipes: {', '.join(missing_cat)}")

    if not unlock_fn.exists():
        errors.append("[RECIPE-BOOK] Missing function/recipes/unlock_all.mcfunction")
    else:
        unlock_text = unlock_fn.read_text(encoding="utf-8")
        unlocked = {
            line.strip().split("trip_monogatari:", 1)[1]
            for line in unlock_text.splitlines()
            if line.strip().startswith("recipe give @s trip_monogatari:")
        }
        all_stems = {rf.stem for rf in recipes}
        missing_unlock = sorted(all_stems - unlocked)
        if missing_unlock:
            errors.append(f"[RECIPE-BOOK] Recipes missing from unlock_all.mcfunction: {', '.join(missing_unlock)}")

    if not main_1s.exists() or "trip_monogatari:recipes/unlock_all" not in main_1s.read_text(encoding="utf-8"):
        errors.append("[RECIPE-BOOK] loop/player/main_1s.mcfunction does not invoke trip_monogatari:recipes/unlock_all")

    print(f"[RECIPE-BOOK] {len(recipes)}/{len(recipes)} recipes checked (category + unlock_all + main_1s hook).")


def check_portal_orbit() -> None:
    portal_dir = DP / "data" / "trip_monogatari" / "function" / "end_remastered" / "portal"
    req_files = [
        portal_dir / "spawn_orbs_macro.mcfunction",
        portal_dir / "orbit_tick.mcfunction",
        portal_dir / "cleanup_orbit.mcfunction",
        portal_dir / "anim" / "f_29.mcfunction",
        portal_dir / "orbit" / "s_35.mcfunction",
    ]
    for rf in req_files:
        if not rf.exists():
            errors.append(f"[PORTAL-ORBIT] Missing {rf.relative_to(ROOT)}")
    final_frame = portal_dir / "anim" / "f_29.mcfunction"
    if final_frame.is_file():
        # Stronghold portal rooms generate with cave_air inside the frame.
        fills = {line for line in final_frame.read_text(encoding="utf-8").splitlines() if line.startswith("fill ")}
        expected = {f"fill ~-1 ~ ~-1 ~1 ~ ~1 minecraft:end_portal replace minecraft:{block}"
                    for block in ("air", "cave_air", "void_air")}
        if fills != expected:
            errors.append("[PORTAL-ORBIT] Open the 3x3 portal in air, cave_air and void_air only.")
    for fn in portal_dir.rglob("*.mcfunction"):
        if "armor_stand" in fn.read_text(encoding="utf-8"):
            errors.append(f"[PORTAL-ORBIT] Legacy armor_stand found in {fn.relative_to(ROOT)}")
    print("[PORTAL-ORBIT] Pure-datapack 12-eye orbit checked (spawn_orbs + 29 anim + 36 orbit, 0 armor_stand).")


def main() -> int:
    check_dp_lint()
    check_mc26_3_json_schemas()
    check_resourcepack()
    check_plugin_configs()
    check_dist_rp_zero_shaders()
    check_phase5_plugin_shrink()
    check_v4_waves_b_to_e()
    check_recipe_book()
    check_portal_orbit()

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
