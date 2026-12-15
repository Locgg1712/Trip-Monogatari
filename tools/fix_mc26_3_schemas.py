#!/usr/bin/env python3
"""
Fixes all 5 MC 26.3 JSON schema issues verified directly against Paper 26.3-277
and loaded 26.3 packs (Stellarity 6.0.1 & Crop & Kettle v1.4):
  1. player_generates_container_loot: conditions.loot_table -> conditions.loot_tables
  2. Advancement entity predicates: entity.type (non-loot-condition) -> entity.entity_type
  3. damage.type.tags[].id: prefix '#' on tag IDs missing '#'
  4. minecraft:exploration_map destination: prefix '#' on structure tags missing '#'
  5. predicate/*.json & loot conditions: 'condition' -> 'type'
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DP_DATA = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"


def fix_node(node: Any, file_kind: str, stats: dict[str, int]) -> Any:
    if isinstance(node, list):
        return [fix_node(item, file_kind, stats) for item in node]
    if not isinstance(node, dict):
        return node

    out = {k: fix_node(v, file_kind, stats) for k, v in node.items()}

    # 1. player_generates_container_loot: loot_table -> loot_tables
    if out.get("trigger") == "minecraft:player_generates_container_loot":
        conds = out.get("conditions")
        if isinstance(conds, dict) and "loot_table" in conds:
            conds = dict(conds)
            conds["loot_tables"] = conds.pop("loot_table")
            out["conditions"] = conds
            stats["loot_tables"] += 1

    # 2. Advancement ContextAwarePredicate (entity/player): must be a LootItemCondition in MC 26.3
    _LOOT_COND_TYPES = (
        "minecraft:entity_properties",
        "entity_properties",
        "minecraft:inverted",
        "inverted",
        "minecraft:all_of",
        "all_of",
        "minecraft:any_of",
        "any_of",
        "minecraft:location_check",
        "location_check",
        "minecraft:reference",
        "reference",
        "minecraft:damage_source_properties",
        "damage_source_properties",
    )
    if file_kind == "advancement" and "trigger" in out and isinstance(out.get("conditions"), dict):
        conds = dict(out["conditions"])
        for ent_key in ("entity", "player"):
            val = conds.get(ent_key)
            if isinstance(val, dict):
                vtype = str(val.get("type", ""))
                if vtype not in _LOOT_COND_TYPES:
                    pred = dict(val)
                    if "type" in pred:
                        pred["entity_type"] = pred.pop("type")
                    conds[ent_key] = {
                        "type": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": pred,
                    }
                    stats["entity_type"] += 1
        # Also check damage.source_entity / damage.direct_entity / damage.type.tags
        dmg = conds.get("damage")
        if isinstance(dmg, dict):
            dmg = dict(dmg)
            for dk in ("source_entity", "direct_entity"):
                dv = dmg.get(dk)
                if isinstance(dv, dict) and "type" in dv and not str(dv["type"]).startswith("minecraft:entity_properties"):
                    dv = dict(dv)
                    dv["entity_type"] = dv.pop("type")
                    dmg[dk] = dv
                    stats["entity_type"] += 1
            dtype = dmg.get("type")
            if isinstance(dtype, dict) and isinstance(dtype.get("tags"), list):
                new_tags = []
                for t in dtype["tags"]:
                    if isinstance(t, dict) and isinstance(t.get("id"), str) and not t["id"].startswith("#"):
                        t = dict(t)
                        t["id"] = "#" + t["id"]
                        stats["damage_tags"] += 1
                    new_tags.append(t)
                dtype = dict(dtype)
                dtype["tags"] = new_tags
                dmg["type"] = dtype
            conds["damage"] = dmg
        out["conditions"] = conds

    # 3. exploration_map destination structure tag needs '#'
    fn_type = out.get("type") or out.get("function")
    if fn_type == "minecraft:exploration_map" and isinstance(out.get("destination"), str):
        dest = out["destination"]
        if not dest.startswith("#"):
            out["destination"] = "#" + dest
            stats["exploration_map"] += 1

    # 4. predicate JSONs: top-level or nested "condition": "minecraft:..." -> "type": "minecraft:..."
    if file_kind == "predicate" and "condition" in out and "type" not in out:
        out["type"] = out.pop("condition")
        stats["predicate_type"] += 1

    return out


def main() -> None:
    stats = {"loot_tables": 0, "entity_type": 0, "damage_tags": 0, "exploration_map": 0, "predicate_type": 0}
    changed_files: list[str] = []

    for sub, kind in (("advancement", "advancement"), ("loot_table", "loot_table"), ("predicate", "predicate")):
        base = DP_DATA / sub
        if not base.exists():
            continue
        for jf in sorted(base.rglob("*.json")):
            raw = jf.read_text(encoding="utf-8")
            data = json.loads(raw)
            fixed = fix_node(data, kind, stats)
            if fixed != data:
                jf.write_text(json.dumps(fixed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
                changed_files.append(str(jf.relative_to(ROOT)))

    print("MC 26.3 Schema Fix Summary:", stats)
    print(f"Updated {len(changed_files)} files:")
    for cf in changed_files:
        print(" ", cf)


if __name__ == "__main__":
    main()
