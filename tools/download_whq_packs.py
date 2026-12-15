#!/usr/bin/env python3
"""Download Warden Pack, Hell Pack, and Quartz Pack resource packs from Modrinth."""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "external-packs" / "resourcepacks-26.3"
OUT.mkdir(parents=True, exist_ok=True)
UA = "TripMonogatari/1.0 (https://github.com/locgg1712/Trip-Monogatari)"


def main() -> int:
    for slug in ("warden-pack", "hell-pack", "quartz-pack"):
        req = urllib.request.Request(
            f"https://api.modrinth.com/v2/project/{slug}/version",
            headers={"User-Agent": UA},
        )
        with urllib.request.urlopen(req, timeout=25) as r:
            vers = json.loads(r.read().decode("utf-8"))
        if not vers:
            raise RuntimeError(f"No versions found for {slug}")
        v = vers[0]
        f = v["files"][0]
        dst = OUT / f"{slug}.zip"
        print(f"[MODRINTH] {slug}: v={v['version_number']} mc={v['game_versions'][:4]} file={f['filename']}")
        req2 = urllib.request.Request(f["url"], headers={"User-Agent": UA})
        with urllib.request.urlopen(req2, timeout=30) as r2:
            dst.write_bytes(r2.read())
        print(f"  -> saved {dst.name} ({dst.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
