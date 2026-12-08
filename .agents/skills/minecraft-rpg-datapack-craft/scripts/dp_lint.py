#!/usr/bin/env python3
"""
dp_lint.py — Automated Vanilla RPG Datapack & Resource Pack Validator (MC 1.21.11 – 26.3)
Checks:
  1. JSON syntax & pack.mcmeta format / overlay declarations
  2. MC 26.2 / 26.3 breaking schema rules (entity_type, type_specific/*, modifier, fall_distance, text.vsh)
  3. TPS performance hazards (unbounded @e, missing type=, armor_stand markers, unguarded cross-dim execute,
     legacy @e[limit=1,sort=nearest], heavy nbt={} inside tick/main loops)
  4. Cross-pack reference integrity (load/tick functions, item_model -> RP items/*.json,
     equippable asset_id -> RP equipment/*.json, event advancement self-revoke)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

LEGACY_FALL_RE = re.compile(r"\bFallDistance\s*:")
OLD_NEAREST_RE = re.compile(r"@e\[[^\]]*(?:limit=1[^\]]*sort=nearest|sort=nearest[^\]]*limit=1)[^\]]*\]")
SELECTOR_E_RE = re.compile(r"@e\[([^\]]+)\]")
EXEC_IN_DIM_RE = re.compile(r"\bexecute\b[^\n]*\bin\s+(?:minecraft:)?([a-z0-9_]+:[a-z0-9_]+|the_end|the_nether|overworld)\b")
NBT_CHECK_RE = re.compile(r"\bnbt\s*=\s*\{")


class LintReport:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.infos: list[str] = []

    def err(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def info(self, msg: str) -> None:
        self.infos.append(msg)


def _walk_json(obj: Any, path: str, cb) -> None:
    cb(obj, path)
    if isinstance(obj, dict):
        for k, v in obj.items():
            _walk_json(v, f"{path}.{k}", cb)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _walk_json(v, f"{path}[{i}]", cb)


def _parse_version_tuple(v: str) -> tuple[int, ...]:
    parts = re.findall(r"\d+", v)
    return tuple(int(x) for x in parts) if parts else (26, 3)


def check_json_tree(root: Path, vtuple: tuple[int, ...], report: LintReport, is_dp: bool) -> dict[Path, Any]:
    parsed: dict[Path, Any] = {}
    is_26_2_plus = vtuple >= (26, 2)
    is_26_3_plus = vtuple >= (26, 3)
    for jf in sorted(root.rglob("*.json")):
        rel = jf.relative_to(root).as_posix()
        in_pre_26_2_overlay = any(tag in rel for tag in ("overlay_data_1_21", "overlay_data_26_1", "overlay_assets_1_21", "overlay_assets_26_1"))
        in_pre_26_3_overlay = in_pre_26_2_overlay or ("overlay_data_26_2" in rel) or ("overlay_assets_26_2" in rel)
        try:
            data = json.loads(jf.read_text(encoding="utf-8"))
            parsed[jf] = data
        except Exception as exc:
            report.err(f"JSON parse error in {rel}: {exc}")
            continue

        if not (is_dp and is_26_2_plus and not in_pre_26_2_overlay):
            continue

        is_loot = "/loot_table/" in f"/{rel}"
        is_adv_or_pred = any(seg in f"/{rel}" for seg in ("/advancement/", "/predicate/", "/enchantment/", "/item_modifier/"))

        def inspect(node: Any, jpath: str) -> None:
            if not isinstance(node, dict):
                return
            # 1. 26.2+ Legacy type_specific wrapper
            if "type_specific" in node and isinstance(node["type_specific"], dict):
                report.warn(f"[26.2+] {rel} ({jpath}): legacy 'type_specific' -> use 'minecraft:type_specific/<kind>'")
            # 2. 26.2+ Legacy entity predicate "type" inside "predicate": {...}
            if is_adv_or_pred and "predicate" in node and isinstance(node["predicate"], dict):
                pred = node["predicate"]
                if "type" in pred and isinstance(pred["type"], str) and (":" in pred["type"] or pred["type"].startswith("#")):
                    report.warn(f"[26.2+] {rel} ({jpath}.predicate): legacy 'type': '{pred['type']}' -> use 'entity_type'")
                if "nbt" in pred and isinstance(pred["nbt"], str) and LEGACY_FALL_RE.search(pred["nbt"]):
                    report.warn(f"[26.2+] {rel} ({jpath}.predicate.nbt): legacy 'FallDistance:' -> use 'fall_distance:' (double)")
            # 3. 26.3+ Legacy loot entry "functions" instead of "modifier" (only on root / 26.3+ files!)
            if is_26_3_plus and not in_pre_26_3_overlay and is_loot:
                if node.get("type") in ("minecraft:item", "item", "minecraft:loot_table", "loot_table") and "functions" in node:
                    report.warn(f"[26.3+] {rel} ({jpath}): loot entry uses legacy 'functions' -> 26.3+ root uses 'modifier' with 'type'")
                if "function" in node and isinstance(node["function"], str) and ":" in node["function"]:
                    report.warn(f"[26.3+] {rel} ({jpath}): loot modifier uses legacy key 'function' -> 26.3+ root uses 'type'")

        _walk_json(data, "$", inspect)
    return parsed


def check_mcfunctions(dp: Path, is_26_2_plus: bool, report: LintReport) -> set[str]:
    existing_fns: set[str] = set()
    all_fn_files = sorted(dp.rglob("*.mcfunction"))

    # Collect canonical function IDs across root data/ and overlays
    for fn in all_fn_files:
        parts = fn.relative_to(dp).parts
        if "data" in parts:
            di = parts.index("data")
            if len(parts) >= di + 4 and parts[di + 2] == "function":
                ns = parts[di + 1]
                sub = "/".join(parts[di + 3:])[:-len(".mcfunction")]
                existing_fns.add(f"{ns}:{sub}")

    for fn in all_fn_files:
        rel = fn.relative_to(dp).as_posix()
        in_old_overlay = any(tag in rel for tag in ("overlay_data_1_21", "overlay_data_26_1"))
        is_hot_loop = any(k in rel for k in ("/main.mcfunction", "/tick.mcfunction", "/loop/", "_loop.mcfunction"))
        lines = fn.read_text(encoding="utf-8", errors="replace").splitlines()
        for lineno, raw in enumerate(lines, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue

            if is_26_2_plus and not in_old_overlay and LEGACY_FALL_RE.search(line):
                report.warn(f"[26.2+] {rel}:{lineno}: legacy 'FallDistance:' -> use 'fall_distance:'")

            if OLD_NEAREST_RE.search(line):
                report.warn(f"[TPS] {rel}:{lineno}: '@e[...limit=1,sort=nearest...]' -> use modern '@n[...]'")

            if "armor_stand" in line and ("summon" in line or "@e[" in line):
                report.warn(f"[TPS] {rel}:{lineno}: 'armor_stand' detected -> prefer 'marker' (logic) or 'item_display' (visual)")

            for m in SELECTOR_E_RE.finditer(line):
                args = m.group(1)
                has_type = re.search(r"(?:^|,)\s*type\s*=", args) is not None
                has_dist = re.search(r"(?:^|,)\s*(?:distance|dx|dy|dz)\s*=", args) is not None
                if not has_type and not has_dist:
                    report.warn(f"[TPS] {rel}:{lineno}: unbounded '@e[{args}]' without 'type=' or 'distance='")

            if EXEC_IN_DIM_RE.search(line):
                if "if entity @p" not in line and "if loaded" not in line and "if entity @a" not in line:
                    report.warn(f"[TPS] {rel}:{lineno}: cross-dimension 'execute in ...' without 'if entity @p' or 'if loaded' guard")

            if is_hot_loop and NBT_CHECK_RE.search(line):
                report.warn(f"[TPS] {rel}:{lineno}: raw 'nbt={{...}}' check inside hot tick loop -> prefer predicate= or 'if items'")

    return existing_fns


def check_dp_integrity(dp: Path, parsed_dp: dict[Path, Any], existing_fns: set[str], report: LintReport) -> tuple[set[str], set[str]]:
    mcmeta = dp / "pack.mcmeta"
    if not mcmeta.exists():
        report.err("Datapack missing pack.mcmeta")
    else:
        try:
            meta = json.loads(mcmeta.read_text(encoding="utf-8"))
            pack = meta.get("pack", {})
            if "pack_format" not in pack and "min_format" not in pack:
                report.err("Datapack pack.mcmeta missing pack_format / min_format")
            for entry in meta.get("overlays", {}).get("entries", []):
                ov_dir = entry.get("directory")
                if ov_dir and not (dp / ov_dir).is_dir():
                    report.err(f"Datapack pack.mcmeta declares missing overlay directory: {ov_dir}")
        except Exception as exc:
            report.err(f"Datapack pack.mcmeta invalid JSON: {exc}")

    # Verify load.json and tick.json target functions exist
    for tag_name in ("load.json", "tick.json"):
        tf = dp / "data" / "minecraft" / "tags" / "function" / tag_name
        if tf.exists() and tf in parsed_dp:
            for val in parsed_dp[tf].get("values", []):
                fid = val["id"] if isinstance(val, dict) else val
                req = val.get("required", True) if isinstance(val, dict) else True
                if isinstance(fid, str) and not fid.startswith("#") and req and fid not in existing_fns:
                    report.err(f"minecraft/tags/function/{tag_name} references missing function: {fid}")

    # Collect item_model & equippable asset_id references + check event advancement self-revoke
    referenced_item_models: set[str] = set()
    referenced_equipments: set[str] = set()

    for jf, data in parsed_dp.items():
        rel = jf.relative_to(dp).as_posix()

        def harvest(node: Any, _jpath: str) -> None:
            if not isinstance(node, dict):
                return
            im = node.get("minecraft:item_model") or node.get("item_model")
            if isinstance(im, str) and ":" in im and not im.startswith("minecraft:"):
                referenced_item_models.add(im)
            eq = node.get("minecraft:equippable") or node.get("equippable")
            if isinstance(eq, dict):
                aid = eq.get("asset_id")
                if isinstance(aid, str) and ":" in aid and not aid.startswith("minecraft:"):
                    referenced_equipments.add(aid)

        _walk_json(data, "$", harvest)

        # Check event advancements revoke themselves in their reward function
        if "/advancement/event/" in f"/{rel}" and not rel.endswith("/root.json"):
            rew_fn = data.get("rewards", {}).get("function") if isinstance(data, dict) else None
            if isinstance(rew_fn, str) and ":" in rew_fn:
                if rew_fn not in existing_fns:
                    report.err(f"Event advancement {rel} reward function missing: {rew_fn}")
                else:
                    ns, path = rew_fn.split(":", 1)
                    fn_path = dp / "data" / ns / "function" / f"{path}.mcfunction"
                    if fn_path.exists():
                        txt = fn_path.read_text(encoding="utf-8", errors="replace")
                        if "advancement revoke" not in txt:
                            report.warn(f"Event advancement reward {rew_fn} does not contain 'advancement revoke' (will only fire once!)")

    return referenced_item_models, referenced_equipments


def check_rp(rp: Path, is_26_2_plus: bool, ref_items: set[str], ref_equips: set[str], report: LintReport) -> None:
    mcmeta = rp / "pack.mcmeta"
    if not mcmeta.exists():
        report.err("Resource Pack missing pack.mcmeta")
    else:
        try:
            meta = json.loads(mcmeta.read_text(encoding="utf-8"))
            for entry in meta.get("overlays", {}).get("entries", []):
                ov_dir = entry.get("directory")
                if ov_dir and not (rp / ov_dir).is_dir():
                    report.err(f"Resource Pack pack.mcmeta declares missing overlay directory: {ov_dir}")
        except Exception as exc:
            report.err(f"Resource Pack pack.mcmeta invalid JSON: {exc}")

    check_json_tree(rp, (0, 0), report, is_dp=False)

    # Check 26.2 / 26.3 shader rename (rendertype_text.vsh -> text.vsh)
    if is_26_2_plus:
        root_old = rp / "assets/minecraft/shaders/core/rendertype_text.vsh"
        has_new = any(rp.rglob("assets/minecraft/shaders/core/text.vsh"))
        if root_old.exists() and not has_new:
            report.warn("[26.2+] RP overrides 'rendertype_text.vsh' without a 26.2/26.3 'text.vsh' shader overlay")

    # Cross-check DP item_model & equipment asset_id references against RP
    for im in sorted(ref_items):
        ns, name = im.split(":", 1)
        if not (rp / "assets" / ns / "items" / f"{name}.json").exists():
            report.err(f"DP references item_model '{im}' but RP is missing assets/{ns}/items/{name}.json")

    for eq in sorted(ref_equips):
        ns, name = eq.split(":", 1)
        if not (rp / "assets" / ns / "equipment" / f"{name}.json").exists():
            report.err(f"DP references equippable asset_id '{eq}' but RP is missing assets/{ns}/equipment/{name}.json")


def main() -> int:
    ap = argparse.ArgumentParser(description="Lint Vanilla RPG Datapack & Resource Pack (1.21.11 – 26.3)")
    ap.add_argument("--dp", type=Path, help="Path to datapack root folder")
    ap.add_argument("--rp", type=Path, help="Path to resource pack root folder")
    ap.add_argument("--target", default="26.3", help="Target MC version (default: 26.3)")
    ap.add_argument("--max-warns-shown", type=int, default=40, help="Max warnings to print")
    args = ap.parse_args()

    if not args.dp and not args.rp:
        ap.error("Provide at least --dp or --rp")

    vtuple = _parse_version_tuple(args.target)
    is_26_2_plus = vtuple >= (26, 2)
    report = LintReport()

    ref_items: set[str] = set()
    ref_equips: set[str] = set()

    if args.dp:
        dp = args.dp.resolve()
        if not dp.is_dir():
            print(f"ERROR: Datapack directory not found: {dp}", file=sys.stderr)
            return 1
        parsed_dp = check_json_tree(dp, vtuple, report, is_dp=True)
        existing_fns = check_mcfunctions(dp, is_26_2_plus, report)
        ref_items, ref_equips = check_dp_integrity(dp, parsed_dp, existing_fns, report)
        report.info(f"DP scanned: {len(parsed_dp)} JSON files, {len(existing_fns)} mcfunctions")

    if args.rp:
        rp = args.rp.resolve()
        if not rp.is_dir():
            print(f"ERROR: Resource pack directory not found: {rp}", file=sys.stderr)
            return 1
        check_rp(rp, is_26_2_plus, ref_items, ref_equips, report)
        report.info(f"RP scanned: {sum(1 for _ in rp.rglob('*.json'))} JSON files")

    print(f"=== dp_lint report (target={args.target}) ===")
    for info in report.infos:
        print(f"  INFO : {info}")
    print(f"  ERRORS: {len(report.errors)} | WARNINGS: {len(report.warnings)}")

    for e in report.errors[:args.max_warns_shown]:
        print(f"  [ERROR] {e}")
    if len(report.errors) > args.max_warns_shown:
        print(f"  ... and {len(report.errors) - args.max_warns_shown} more errors")

    for w in report.warnings[:args.max_warns_shown]:
        print(f"  [WARN]  {w}")
    if len(report.warnings) > args.max_warns_shown:
        print(f"  ... and {len(report.warnings) - args.max_warns_shown} more warnings")

    return 1 if report.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
