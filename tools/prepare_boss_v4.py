"""Fetch verified V4 dependencies and run independent pack/command checks on Java 25.

No server is started and no world, EULA or dependency manifest is changed.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "out" / "v4_dependencies"
VERSION = "26.3"
AGENT = "TripMonogatari/1.0 (https://github.com/Locgg1712/Trip-Monogatari)"
MANIFEST = ROOT / "external-packs/MANIFEST_26_3.json"


def fetch(url, *hosts):
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.hostname not in hosts:
        raise ValueError("Unexpected download host for V4 dependency")
    with urlopen(Request(url, headers={"User-Agent": AGENT}), timeout=60) as response:
        return response.read()


def verified(data, algorithm, expected, label):
    if hashlib.new(algorithm, data).hexdigest() != expected:
        raise ValueError(f"{label}: {algorithm} mismatch")
    return data


def install(path, algorithm, expected, download):
    if path.exists():
        verified(path.read_bytes(), algorithm, expected, path.name)
        return path
    data = verified(download(), algorithm, expected, path.name)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as dest:
        dest.write(data)
    return path


def resources():
    manifest = json.loads(MANIFEST.read_bytes())
    if manifest["target_minecraft_version"] != VERSION:
        raise ValueError("Check Minecraft version in manifest")
    missing = []
    for pack in manifest["resourcepacks"]:
        target = ROOT / pack["file"]
        if target.parent.resolve() != ROOT / "external-packs" / f"resourcepacks-{VERSION}":
            raise ValueError("Expected a resource pack under external-packs")
        try:
            install(target, "sha512", pack["sha512"], lambda: modrinth(pack))
        except (OSError, ValueError, KeyError) as exc:
            missing.append(f"{target.name}: {exc}")
    if missing:
        raise ValueError(" | ".join(missing))


def check_pack(local):
    flags = ["--local"] if local else []
    subprocess.run([sys.executable, "tools/build_boss_v4.py", *flags], cwd=ROOT, check=True)
    for check in ("boss_v4", "v4_sanctuaries", "v4_distribution", "skill_clips", "v4_ai"):
        args = [] if check == "v4_ai" else flags
        subprocess.run([sys.executable, f"tests/check_{check}.py", *args], cwd=ROOT, check=True)


def modrinth(pack):
    url = pack.get("url")
    if not url:
        # The Stellarity manifest records a local copy. Match only its exact bytes.
        digest = pack["sha512"]
        version = json.loads(
            fetch(f"https://api.modrinth.com/v2/version_file/{digest}?algorithm=sha512", "api.modrinth.com")
        )
        urls = [f["url"] for f in version["files"] if f["hashes"]["sha512"] == digest]
        if not urls:
            raise ValueError("No matching file on Modrinth")
        url = urls[0]
    return fetch(url, "cdn.modrinth.com")


def paper():
    build = 220
    url = f"https://fill.papermc.io/v3/projects/paper/versions/{VERSION}/builds/{build}"
    info = json.loads(fetch(url, "fill.papermc.io"))
    file = info["downloads"]["server:default"]
    jar = install(
        CACHE / f"paper-{VERSION}-{build}.jar",
        "sha256",
        file["checksums"]["sha256"],
        lambda: fetch(file["url"], "fill-data.papermc.io", "fill.papermc.io"),
    )
    print("Verified Paper jar:", jar)


def server_bundle():
    manifest = json.loads(
        fetch("https://piston-meta.mojang.com/mc/game/version_manifest_v2.json", "piston-meta.mojang.com")
    )
    version = next((v for v in manifest["versions"] if v["id"] == VERSION), None)
    if not version:
        raise ValueError(f"Mojang has no manifest for {VERSION}")
    meta = verified(fetch(version["url"], "piston-meta.mojang.com"), "sha1", version["sha1"], VERSION)
    entry = json.loads(meta)["downloads"]["server"]
    return install(
        CACHE / f"server-{VERSION}.jar",
        "sha1",
        entry["sha1"],
        lambda: fetch(entry["url"], "piston-data.mojang.com"),
    )


def classpath(bundle, folder):
    # Use fresh, flat names. Archive entries never control output paths.
    jars = []
    with ZipFile(bundle) as archive:
        for group in ("versions", "libraries"):
            records = archive.read(f"META-INF/{group}.list").decode().splitlines()
            if not records or (group == "versions" and len(records) != 1):
                raise ValueError(f"Invalid Vanilla bundle group: {group}")
            for record in records:
                digest, _, path = record.split("\t")
                member = f"META-INF/{group}/{path}"
                jars.append(
                    install(folder / f"{len(jars)}.jar", "sha256", digest, lambda: archive.read(member))
                )
    return os.pathsep.join(map(str, jars))


def commands(local):
    bundle = server_bundle()
    folder = ROOT / "out" / ("boss_v4_local" if local else "boss_v4")
    pack = folder / "zzzz_trip_monogatari_26_3.zip"
    if not pack.is_file():
        raise FileNotFoundError(pack)
    with tempfile.TemporaryDirectory() as tmp:
        cp = classpath(bundle, Path(tmp))
        for check in ("CheckBossCommands.java", "CheckV4Bubbles.java"):
            subprocess.run(["java", "-cp", cp, ROOT / "tests" / check, pack], cwd=tmp, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--local", action="store_true", help="Check the local V4 datapack without external RP"
    )
    args = parser.parse_args()
    failures = []
    local = args.local
    errors = (OSError, ValueError, KeyError, BadZipFile, subprocess.CalledProcessError)
    if not local:
        try:
            resources()
        except errors as exc:
            failures.append(f"Resource packs: {exc}")
            local = True
            print("External resources unavailable. Running local checks.", flush=True)
    jobs = [("Paper", paper)]
    try:
        check_pack(local)
    except errors as exc:
        failures.append(f"Pack checks failed, skipping command validation: {exc}")
    else:
        jobs.append(("Vanilla", lambda: commands(local)))
    for name, job in jobs:
        try:
            job()
        except errors as exc:
            failures.append(f"{name}: {exc}")
    if failures:
        raise SystemExit("\n".join(failures))


if __name__ == "__main__":
    main()
