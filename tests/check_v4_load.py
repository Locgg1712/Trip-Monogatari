"""Load the whole V4 datapack with a local set of active foundation ZIPs in Vanilla GameTest."""

import argparse
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from prepare_boss_v4 import classpath, VERSION, CACHE


def load(core, dependencies, bundle):
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        packs = folder / "packs"
        packs.mkdir()
        for path in [*dependencies, core]:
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
                "net.minecraft.gametest.Main",
                "--packs",
                "packs",
                "--tests",
                "minecraft:always_pass",
                "--report",
                "report.xml",
            ],
            cwd=tmp,
            check=True,
            timeout=180,
        )
        log = (folder / "logs/latest.log").read_text(encoding="utf8")
        errors = [line for line in log.splitlines() if "/ERROR]" in line]
        if errors:
            raise ValueError("\n".join(errors))
        for path in [*dependencies, core]:
            if "Included zip pack " + path.name not in log:
                raise ValueError(f"Skipped pack: {path.name}")
        cases = ET.parse(folder / "report.xml").findall(".//testcase")
        if len(cases) != 1 or cases[0].get("name") != "minecraft:always_pass" or list(cases[0]):
            raise ValueError("Vanilla GameTest did not finish its smoke test")
        print(f"OK: Vanilla {VERSION} loaded the complete core with {len(dependencies)} foundation packs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("foundation", type=Path, help="Directory of active ZIPs, including the compat pack")
    parser.add_argument("--local", action="store_true", help="Use the local trial build")
    args = parser.parse_args()
    folder = "boss_v4_local" if args.local else "boss_v4"
    core = ROOT / "out" / folder / "zzzz_trip_monogatari_26_3.zip"
    packs = [path for path in sorted(args.foundation.glob("*.zip")) if path.name != core.name]
    if not packs:
        parser.error("Expected a directory containing the foundation datapacks")
    load(core, packs, CACHE / f"server-{VERSION}.jar")
