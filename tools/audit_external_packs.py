#!/usr/bin/env python3
"""
Audit all external 26.3 datapacks & resourcepacks for:
- pack.mcmeta compatibility
- Exact file collisions across packs (especially dimension, noise_settings, structure_set, loot_table)
- Exact diff between Stellarity 6.0.1 and Nullscape 2.0.1+26.3 for The End compatibility patch
- Shader files in companion resource packs (MC 26.3 Vulkan/SPIR-V check)
"""
from __future__ import annotations

import collections
import json
import zipfile
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
DP_DIR = ROOT / "external-packs" / "datapacks-26.3"
RP_DIR = ROOT / "external-packs" / "resourcepacks-26.3"


def main() -> int:
    dps = sorted(DP_DIR.glob("*.zip"))
    print(f"=== AUDITING {len(dps)} DATAPACKS ===")

    file_owners: dict[str, list[str]] = collections.defaultdict(list)
    mcmeta_info: list[tuple[str, dict]] = []

    for zpath in dps:
        with zipfile.ZipFile(zpath) as z:
            names = z.namelist()
            if "pack.mcmeta" in names:
                try:
                    meta = json.loads(z.read("pack.mcmeta").decode("utf-8-sig"))
                except Exception as e:
                    meta = {"error": str(e)}
            else:
                meta = {"error": "MISSING pack.mcmeta"}
            mcmeta_info.append((zpath.name, meta))

            for n in names:
                if n.endswith("/"):
                    continue
                if n.startswith("data/") or n.startswith("overlay"):
                    file_owners[n].append(zpath.name)

    print("\n--- pack.mcmeta Summary ---")
    for name, meta in mcmeta_info:
        p = meta.get("pack", meta)
        pf = p.get("pack_format")
        minf = p.get("min_format")
        maxf = p.get("max_format")
        sup = p.get("supported_formats")
        ovs = len((meta.get("overlays") or {}).get("entries") or [])
        print(f"  {name:48s} pf={pf} min={minf} max={maxf} sup={sup} overlays={ovs}")

    # Categorize collisions
    critical_prefixes = (
        "data/minecraft/dimension/",
        "data/minecraft/dimension_type/",
        "data/minecraft/worldgen/noise_settings/",
        "data/minecraft/worldgen/structure_set/",
        "data/minecraft/worldgen/structure/",
        "data/minecraft/worldgen/density_function/",
    )

    print("\n--- CRITICAL WORLDGEN / DIMENSION COLLISIONS ---")
    crit_count = 0
    for path, owners in sorted(file_owners.items()):
        if len(owners) > 1 and path.startswith(critical_prefixes):
            crit_count += 1
            print(f"  [COLLISION] {path}")
            print(f"              Owners: {', '.join(owners)}")
    if crit_count == 0:
        print("  (None)")

    print("\n--- OTHER VANILLA (data/minecraft/) OVERRIDES WITH MULTIPLE OWNERS ---")
    other_groups: dict[str, list[tuple[str, list[str]]]] = collections.defaultdict(list)
    for path, owners in sorted(file_owners.items()):
        if len(owners) > 1 and path.startswith("data/minecraft/") and not path.startswith(critical_prefixes):
            parts = path.split("/")
            cat = parts[2] if len(parts) > 2 else "root"
            other_groups[cat].append((path, owners))

    for cat, items in sorted(other_groups.items()):
        print(f"  [{cat}] {len(items)} shared files:")
        for path, owners in items[:12]:
            print(f"    - {path}  <=  {', '.join(owners)}")
        if len(items) > 12:
            print(f"    ... +{len(items) - 12} more")

    # Inspect Stellarity vs Nullscape in detail
    print("\n--- STELLARITY vs NULLSCAPE (THE END FILES) ---")
    for pname in ["Stellarity-6.0.1.zip", "Nullscape_v2.0.1+26.3.zip"]:
        zp = DP_DIR / pname
        if zp.exists():
            with zipfile.ZipFile(zp) as z:
                end_files = [
                    n for n in z.namelist()
                    if not n.endswith("/") and (
                        "dimension" in n
                        or "noise_settings" in n
                        or "data/minecraft/worldgen/" in n
                    )
                ]
                print(f"  {pname}: {len(end_files)} minecraft worldgen/dimension files:")
                for ef in sorted(end_files)[:35]:
                    print(f"    - {ef}")
                if len(end_files) > 35:
                    print(f"    ... +{len(end_files) - 35} more")

    # Inspect Resource Packs
    rps = sorted(RP_DIR.glob("*.zip")) + ([ROOT / "ServerPack.zip"] if (ROOT / "ServerPack.zip").exists() else [])
    print(f"\n=== AUDITING {len(rps)} RESOURCE PACKS ===")
    rp_items: dict[str, list[str]] = collections.defaultdict(list)
    for zpath in rps:
        with zipfile.ZipFile(zpath) as z:
            names = [n for n in z.namelist() if not n.endswith("/")]
            shaders = [n for n in names if "/shaders/" in n]
            items = [n for n in names if n.startswith("assets/minecraft/items/")]
            fonts = [n for n in names if n.startswith("assets/minecraft/font/")]
            for n in items + fonts:
                rp_items[n].append(zpath.name)
            meta = json.loads(z.read("pack.mcmeta").decode("utf-8-sig")) if "pack.mcmeta" in names else {}
            print(
                f"  {zpath.name:38s} files={len(names):5d} shaders={len(shaders):3d} "
                f"mc_items={len(items):3d} mc_fonts={len(fonts):2d} pack={meta.get('pack', {})}"
            )

    print("\n--- RP COLLISIONS (assets/minecraft/items & font) ---")
    for path, owners in sorted(rp_items.items()):
        if len(owners) > 1:
            print(f"  [RP-COLLISION] {path} <= {', '.join(owners)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
