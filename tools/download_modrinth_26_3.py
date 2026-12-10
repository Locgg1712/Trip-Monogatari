#!/usr/bin/env python3
"""
Download & SHA-512 verify official Minecraft 26.3 Datapacks, Resource Packs,
and BetterModel (Paper 26.3) from the public Modrinth v2 API.

Usage:
  python tools/download_modrinth_26_3.py
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
DP_DIR = ROOT / "external-packs" / "datapacks-26.3"
RP_DIR = ROOT / "external-packs" / "resourcepacks-26.3"
PLUGINS_DIR = ROOT / "server-plugins"
MANIFEST_PATH = ROOT / "external-packs" / "MANIFEST_26_3.json"

LOCAL_STELLARITY_DIR = Path(
    r"C:\Users\Admin\.gemini\antigravity\brain\00015c38-979f-4260-ad66-ad903c299ca5\scratch\stellarity_src"
)

HEADERS = {"User-Agent": "TripMonogatari-PackBuilder/1.0 (Paper-26.3)"}
GAME_VERSION = "26.3"

# Curated conflict-checked 26.3 Modrinth datapacks
DATAPACK_SPECS = [
    # Worldgen
    {"slug": "terralith", "category": "worldgen_overworld", "replaces": "WWOO / Biomes O' Plenty / ReTerraForged"},
    {"slug": "incendium", "category": "worldgen_nether", "replaces": "Better Nether"},
    {"slug": "nullscape", "category": "worldgen_end", "replaces": "Better End terrain (paired with Stellarity + compat)"},
    # Core Structures
    {"slug": "dungeons-and-taverns", "category": "structures", "replaces": "Dungeons & Taverns / IDAS"},
    {"slug": "dungeons-and-taverns-ancient-city-overhaul", "category": "structures_overhaul", "replaces": "YUNG's / D&T Ancient City"},
    {"slug": "dungeons-and-taverns-pillager-outpost-overhaul", "category": "structures_overhaul", "replaces": "D&T Pillager Outpost"},
    {"slug": "dungeons-and-taverns-stronghold-overhaul", "category": "structures_overhaul", "replaces": "YUNG's Better Strongholds"},
    {"slug": "dungeons-and-taverns-nether-fortress-overhaul", "category": "structures_overhaul", "replaces": "YUNG's Better Nether Fortresses"},
    {"slug": "dungeons-and-taverns-desert-temple-overhaul", "category": "structures_overhaul", "replaces": "YUNG's Better Desert Temples"},
    {"slug": "dungeons-and-taverns-jungle-temple-overhaul", "category": "structures_overhaul", "replaces": "YUNG's Better Jungle Temples"},
    {"slug": "dungeons-and-taverns-ocean-monument-overhaul", "category": "structures_overhaul", "replaces": "YUNG's Better Ocean Monuments"},
    {"slug": "dungeons-and-taverns-swamp-hut-overhaul", "category": "structures_overhaul", "replaces": "YUNG's Better Witch Huts"},
    {"slug": "dungeons-and-taverns-woodland-mansion-overhaul", "category": "structures_overhaul", "replaces": "Woodland Mansion Overhaul"},
    # Towns, Towers, Ruins, Mineshafts
    {"slug": "towns-and-towers", "category": "structures", "replaces": "Towns & Towers / TaxVillageArchitect"},
    {"slug": "tidal-towns", "category": "structures", "replaces": "Coastal Towns"},
    {"slug": "hopo-better-ruined-portals", "category": "structures", "replaces": "Hopo Better Ruined Portals"},
    {"slug": "hopo-better-mineshaft", "category": "structures", "replaces": "YUNG's Better Mineshafts"},
    {"slug": "hopo-better-underwater-ruins", "category": "structures", "replaces": "Ocean Ruins Overhaul"},
    {"slug": "structory", "category": "structures", "replaces": "Wabi-Sabi / Ruined World Structures"},
    {"slug": "structory-towers", "category": "structures", "replaces": "Structory Towers"},
    {"slug": "explorify", "category": "structures", "replaces": "Explorify / Dungeon Variety"},
    {"slug": "katters-structures", "category": "structures", "replaces": "Additional World Structures"},
    # Farming & Cooking
    {"slug": "crop-and-kettle", "category": "farming_cooking", "replaces": "Farmer's Delight + Let's Do Vinery/Bakery/Candlelight"},
    # QoL
    {"slug": "timber-datapack", "category": "qol", "replaces": "TreeChop"},
]

SEARCH_DATAPACKS = [
    {
        "query": "Fast Leaf Decay MD22",
        "category": "qol",
        "replaces": "FastLeafDecay",
        "must_contain_slug_or_title": "leaf",
    },
]

PLUGIN_SPECS = [
    {"slug": "bettermodel", "loader": "paper", "category": "boss_model_engine", "replaces": "3D .bbmodel renderer for MythicMobs"},
    {"slug": "gravesx", "loader": "paper", "category": "death_graves", "replaces": "Corpse / Tombstone Mod (Bia Mộ Giữ Đồ 3D khi chết)"},
]


def api_get(url: str) -> dict | list:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def sha512_file(path: Path) -> str:
    h = hashlib.sha512()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download_file(url: str, dest: Path, expected_sha512: str | None = None) -> bool:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and expected_sha512 and sha512_file(dest) == expected_sha512:
        print(f"  [CACHED] {dest.name}")
        return True
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read()
    dest.write_bytes(data)
    if expected_sha512:
        actual = sha512_file(dest)
        if actual != expected_sha512:
            dest.unlink(missing_ok=True)
            raise RuntimeError(f"SHA-512 mismatch for {dest.name}: {actual} != {expected_sha512}")
    print(f"  [OK]     {dest.name} ({len(data):,} bytes)")
    return True


def fetch_latest_version(slug: str, loader: str, game_version: str | None = GAME_VERSION) -> dict | None:
    query: dict[str, str] = {"loaders": json.dumps([loader])}
    if game_version:
        query["game_versions"] = json.dumps([game_version])
    params = urllib.parse.urlencode(query)
    url = f"https://api.modrinth.com/v2/project/{slug}/version?{params}"
    versions = api_get(url)
    if not versions:
        return None
    if not game_version:
        # Prefer versions targeting 26.x or 1.21.11 first, then release > beta > alpha
        for target_prefix in ("26.", "1.21.11"):
            for vtype in ("release", "beta", "alpha"):
                for v in versions:
                    gvs = v.get("game_versions") or []
                    if v.get("version_type") == vtype and any(g.startswith(target_prefix) for g in gvs):
                        return v
    # Prefer release over beta/alpha
    for vtype in ("release", "beta", "alpha"):
        for v in versions:
            if v.get("version_type") == vtype:
                return v
    return versions[0]


def is_resourcepack_file(filename: str) -> bool:
    low = filename.lower()
    return (
        "resourcepack" in low
        or "resource-pack" in low
        or "resource_pack" in low
        or "-rp" in low
        or "_rp" in low
        or " rp" in low
    )


def main() -> int:
    DP_DIR.mkdir(parents=True, exist_ok=True)
    RP_DIR.mkdir(parents=True, exist_ok=True)
    PLUGINS_DIR.mkdir(parents=True, exist_ok=True)

    manifest: dict = {
        "target_minecraft_version": GAME_VERSION,
        "datapacks": [],
        "resourcepacks": [],
        "plugins": [],
        "failures": [],
    }

    # 1. Copy local Stellarity 6.0.1 DP + RP first
    print("=== Copying local Stellarity 6.0.1 ===")
    for fname, target_dir, bucket in [
        ("Stellarity-6.0.1.zip", DP_DIR, "datapacks"),
        ("Stellarity-6.0.1-RP.zip", RP_DIR, "resourcepacks"),
    ]:
        src = LOCAL_STELLARITY_DIR / fname
        dst = target_dir / fname
        if src.exists():
            if not dst.exists() or dst.stat().st_size != src.stat().st_size:
                shutil.copy2(src, dst)
            print(f"  [LOCAL]  {dst.name} ({dst.stat().st_size:,} bytes)")
            manifest[bucket].append(
                {
                    "slug": "stellarity",
                    "category": "worldgen_end",
                    "replaces": "Better End + Tru.e Ending",
                    "version_number": "6.0.1",
                    "file": str(dst.relative_to(ROOT)).replace("\\", "/"),
                    "sha512": sha512_file(dst),
                    "source": "https://modrinth.com/datapack/stellarity",
                }
            )
        else:
            # Fallback to Modrinth download
            DATAPACK_SPECS.insert(
                3, {"slug": "stellarity", "category": "worldgen_end", "replaces": "Better End + Tru.e Ending"}
            )

    # 2. Discover search-based datapacks (e.g. Fast Leaf Decay MD22)
    print("\n=== Resolving Search-Based Datapacks (26.3) ===")
    for item in SEARCH_DATAPACKS:
        q = urllib.parse.urlencode(
            {
                "query": item["query"],
                "facets": json.dumps([["categories:datapack"], [f"versions:{GAME_VERSION}"]]),
                "limit": 5,
            }
        )
        res = api_get(f"https://api.modrinth.com/v2/search?{q}")
        hits = res.get("hits") or []
        picked = None
        for h in hits:
            if item["must_contain_slug_or_title"] in (h.get("slug", "") + h.get("title", "")).lower():
                picked = h
                break
        if picked:
            print(f"  [FOUND]  {picked['title']} (slug={picked['slug']})")
            DATAPACK_SPECS.append(
                {
                    "slug": picked["slug"],
                    "category": item["category"],
                    "replaces": item["replaces"],
                }
            )
        else:
            print(f"  [MISS]   Search '{item['query']}' found no 26.3 datapack")
            manifest["failures"].append({"query": item["query"], "reason": "no 26.3 hit"})

    # 3. Download all curated 26.3 Datapacks (+ companion RPs if attached!)
    print("\n=== Downloading Curated 26.3 Datapacks ===")
    for spec in DATAPACK_SPECS:
        slug = spec["slug"]
        print(f"-> {slug}")
        try:
            ver = fetch_latest_version(slug, "datapack", GAME_VERSION)
            if not ver:
                print(f"  [WARN]   No 26.3 datapack version for {slug}")
                manifest["failures"].append({"slug": slug, "reason": "no 26.3 version"})
                continue
            files = ver.get("files") or []
            for f in files:
                fname = f["filename"]
                url = f["url"]
                sha = (f.get("hashes") or {}).get("sha512")
                if not fname.lower().endswith(".zip"):
                    continue
                if is_resourcepack_file(fname):
                    dst = RP_DIR / fname
                    bucket = "resourcepacks"
                else:
                    dst = DP_DIR / fname
                    bucket = "datapacks"
                download_file(url, dst, sha)
                manifest[bucket].append(
                    {
                        "slug": slug,
                        "category": spec["category"],
                        "replaces": spec["replaces"],
                        "version_number": ver.get("version_number"),
                        "game_versions": ver.get("game_versions"),
                        "file": str(dst.relative_to(ROOT)).replace("\\", "/"),
                        "sha512": sha or sha512_file(dst),
                        "url": url,
                        "source": f"https://modrinth.com/datapack/{slug}",
                    }
                )
        except Exception as exc:
            print(f"  [ERR]    {slug}: {exc}")
            manifest["failures"].append({"slug": slug, "reason": str(exc)})

    # 4. Also check if Crop & Kettle has a separate companion resourcepack project or link
    # (already checked all attached files in ver['files'], plus check dependencies)
    print("\n=== Downloading Paper 26.3 Plugins (BetterModel, GravesX) ===")
    for spec in PLUGIN_SPECS:
        slug = spec["slug"]
        print(f"-> {slug} ({spec['loader']})")
        try:
            ver = fetch_latest_version(slug, spec["loader"], GAME_VERSION)
            if not ver:
                print(f"  [INFO]   No exact {GAME_VERSION} filter match for {slug}; falling back to latest {spec['loader']} release...")
                ver = fetch_latest_version(slug, spec["loader"], None)
            if not ver:
                print(f"  [WARN]   No {spec['loader']} version found for {slug}")
                manifest["failures"].append({"slug": slug, "reason": "no plugin version"})
                continue
            files = [f for f in (ver.get("files") or []) if f["filename"].lower().endswith(".jar")]
            primary = next((f for f in files if f.get("primary")), files[0] if files else None)
            if not primary:
                manifest["failures"].append({"slug": slug, "reason": "no jar file"})
                continue
            dst = PLUGINS_DIR / primary["filename"]
            sha = (primary.get("hashes") or {}).get("sha512")
            download_file(primary["url"], dst, sha)
            manifest["plugins"].append(
                {
                    "slug": slug,
                    "category": spec["category"],
                    "replaces": spec["replaces"],
                    "version_number": ver.get("version_number"),
                    "game_versions": ver.get("game_versions"),
                    "file": str(dst.relative_to(ROOT)).replace("\\", "/"),
                    "sha512": sha or sha512_file(dst),
                    "url": primary["url"],
                    "source": f"https://modrinth.com/plugin/{slug}",
                }
            )
        except Exception as exc:
            print(f"  [ERR]    {slug}: {exc}")
            manifest["failures"].append({"slug": slug, "reason": str(exc)})

    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(
        f"\nDONE: {len(manifest['datapacks'])} datapacks, "
        f"{len(manifest['resourcepacks'])} resourcepacks, "
        f"{len(manifest['plugins'])} plugins, "
        f"{len(manifest['failures'])} failures."
    )
    print(f"Manifest saved: {MANIFEST_PATH}")
    return 0 if not manifest["failures"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
