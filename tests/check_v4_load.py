"""Load the whole V4 datapack with a local set of active foundation ZIPs in Vanilla GameTest."""

import argparse
import json
from zipfile import ZipFile
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from prepare_boss_v4 import classpath, VERSION, CACHE


def terrain_fixture(core, dependencies, folder):
    from v4_terrain import COURTS, SITES

    def dimension(name):
        if name in ("blazing_devil", "warped_mosco", "luxtructosaurus"):
            return "nether"
        if name in ("void_worm", "farseer"):
            return "end"
        return "overworld"

    sites = [f"{dimension(n)} court_{n}" for n in COURTS]
    sites.extend(f"{dimension(n)} sanctuary_{n}" for n in SITES)
    sites.append("overworld tremorzilla_arena")
    assert len(set(sites)) == 20
    (folder / "sites.txt").write_text("\n".join(sites), encoding="utf8")

    # GameTest selects flat_all_dimensions. Load a separate noise preset for
    # the sampler. Read dimension overrides in order, with the End bridge last.
    dims = {}
    for path in dependencies:
        with ZipFile(path) as pack:
            for name in ("overworld", "the_nether", "the_end"):
                key = f"data/minecraft/dimension/{name}.json"
                if key in pack.namelist():
                    dims["minecraft:" + name] = json.loads(pack.read(key))
    if dims and len(dims) != 3:
        raise ValueError("Use all three dimension overrides or the vanilla baseline")
    with ZipFile(folder / "packs/v4_worldgen.zip", "w") as out, ZipFile(core) as z:
        out.writestr("pack.mcmeta", z.read("pack.mcmeta"))
        if dims:
            out.writestr("data/v4/worldgen/world_preset/foundation.json", json.dumps({"dimensions": dims}))
        if not dependencies:
            # The complete core references loot from external packs. Only the
            # structure definitions and templates belong in the vanilla baseline.
            for key in z.namelist():
                if ("/structure/" in key or "/worldgen/" in key) and any(
                    word in key for word in ("/sanctuary_", "/court_", "/tremorzilla_arena")
                ):
                    out.writestr(key, z.read(key))
        out.writestr(
            "data/v4/test_instance/worldgen.json",
            json.dumps(
                {
                    "type": "minecraft:function",
                    "environment": "minecraft:default",
                    "function": "v4:worldgen",
                    "max_ticks": 300,
                    "structure": "minecraft:empty",
                }
            ),
        )


def load(core, dependencies, bundle, *, worldgen=False):
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        packs = folder / "packs"
        packs.mkdir()
        inputs = [*dependencies, core] if dependencies or not worldgen else []
        if worldgen:
            terrain_fixture(core, dependencies, folder)
        for path in inputs:
            if (packs / path.name).exists():
                raise ValueError(f"Duplicate datapack: {path.name}")
            shutil.copyfile(path, packs / path.name)

        # A successful built-in test alone does not mean functions loaded.
        # Vanilla logs parser errors and can continue without those functions.
        cp = classpath(bundle, folder)
        subprocess.run(
            [
                "java",
                "-Xmx4g",
                "-XX:ActiveProcessorCount=4",
                "-cp",
                cp,
                *(
                    [ROOT / "tests/CheckV4Worldgen.java"]
                    if worldgen
                    else [
                        "net.minecraft.gametest.Main",
                        "--packs",
                        "packs",
                        "--tests",
                        "minecraft:always_pass",
                        "--report",
                        "report.xml",
                    ]
                ),
            ],
            cwd=tmp,
            check=True,
            timeout=180,
        )
        log = (folder / "logs/latest.log").read_text(encoding="utf8")
        errors = [line for line in log.splitlines() if "/ERROR]" in line]
        if errors:
            raise ValueError("\n".join(errors))
        for path in inputs:
            if "Included zip pack " + path.name not in log:
                raise ValueError(f"Skipped pack: {path.name}")
        cases = ET.parse(folder / "report.xml").findall(".//testcase")
        target = "v4:worldgen" if worldgen else "minecraft:always_pass"
        if len(cases) != 1 or cases[0].get("name") != target or list(cases[0]):
            raise ValueError("Vanilla GameTest did not finish its smoke test")
        if worldgen:
            assert log.count("SITE ") == 40
            print(f"OK: 40 starts on 2 seeds with {len(dependencies)} foundation packs")
            return
        print(f"OK: Vanilla {VERSION} loaded the complete core with {len(dependencies)} foundation packs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--worldgen", action="store_true", help="Run climate and Jigsaw checks")
    parser.add_argument(
        "foundation", type=Path, nargs="?", help="Directory of active ZIPs, including the compat pack"
    )
    parser.add_argument("--local", action="store_true", help="Use the local trial build")
    args = parser.parse_args()
    folder = "boss_v4_local" if args.local else "boss_v4"
    core = ROOT / "out" / folder / "zzzz_trip_monogatari_26_3.zip"
    packs = (
        [path for path in sorted(args.foundation.glob("*.zip")) if path.name != core.name]
        if args.foundation
        else []
    )
    if not packs and (args.foundation or not args.worldgen):
        parser.error("Expected a directory containing the foundation datapacks")
    load(core, packs, CACHE / f"server-{VERSION}.jar", worldgen=args.worldgen)
