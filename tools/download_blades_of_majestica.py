#!/usr/bin/env python3
"""Download latest Blades of Majestica resource pack from Modrinth with SHA-512 verification."""
from __future__ import annotations

import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
RP_DIR = ROOT / "external-packs" / "resourcepacks-26.3"
MANIFEST_PATH = ROOT / "external-packs" / "MANIFEST_26_3.json"
HEADERS = {"User-Agent": "TripMonogatari-PackBuilder/1.0 (Paper-26.3)"}


def sha512_file(path: Path) -> str:
    h = hashlib.sha512()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    RP_DIR.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(
        "https://api.modrinth.com/v2/project/blades-of-majestica/version",
        headers=HEADERS,
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        versions = json.loads(resp.read().decode("utf-8"))
    if not versions:
        raise RuntimeError("No versions found for blades-of-majestica")
    latest = versions[0]
    files = [f for f in latest.get("files", []) if f["filename"].lower().endswith(".zip")]
    primary = next((f for f in files if f.get("primary")), files[0])
    dst = RP_DIR / primary["filename"]
    sha = (primary.get("hashes") or {}).get("sha512")

    if not (dst.exists() and sha and sha512_file(dst) == sha):
        req2 = urllib.request.Request(primary["url"], headers=HEADERS)
        with urllib.request.urlopen(req2, timeout=60) as r2:
            data = r2.read()
        dst.write_bytes(data)
        if sha and sha512_file(dst) != sha:
            dst.unlink(missing_ok=True)
            raise RuntimeError("SHA-512 mismatch for Blades of Majestica")
    print(f"[OK] {dst.name} ({dst.stat().st_size:,} bytes) | ver={latest['version_number']} | mc={latest['game_versions']}")

    if MANIFEST_PATH.exists():
        m = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        m["resourcepacks"] = [x for x in m.get("resourcepacks", []) if x.get("slug") != "blades-of-majestica"]
        m["resourcepacks"].append(
            {
                "slug": "blades-of-majestica",
                "category": "weapons_3d",
                "replaces": "90+ 3D Melee Boss Weapons (Simply Swords / Vanity)",
                "version_number": latest["version_number"],
                "game_versions": latest["game_versions"],
                "file": str(dst.relative_to(ROOT)).replace("\\", "/"),
                "sha512": sha or sha512_file(dst),
                "url": primary["url"],
                "source": "https://modrinth.com/resourcepack/blades-of-majestica",
            }
        )
        MANIFEST_PATH.write_text(json.dumps(m, indent=2, ensure_ascii=False), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
