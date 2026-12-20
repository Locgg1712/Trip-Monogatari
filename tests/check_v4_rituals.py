"""Run the V4 altar functions in an isolated Vanilla 26.3 GameTest world (JDK 25)."""

import json
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from prepare_boss_v4 import classpath, VERSION, CACHE


def fixture(pack, folder):
    # Keep unrelated tick/load functions out of this world. Only the spawn
    # boundary is stubbed, so success and failure can both be forced.
    target = folder / "packs" / "trip.zip"
    target.parent.mkdir()
    base = "data/trip_monogatari/"
    with ZipFile(pack) as dp, ZipFile(target, "w") as z:
        z.writestr("pack.mcmeta", dp.read("pack.mcmeta"))
        z.writestr(
            "data/v4/test_instance/rituals.json",
            json.dumps(
                {
                    "type": "minecraft:function",
                    "environment": "minecraft:default",
                    "function": "v4:rituals",
                    "max_ticks": 600,
                    "structure": "minecraft:empty",
                }
            ),
        )
        for name in dp.namelist():
            if name.startswith(
                (base + "function/summon_altar/place_", base + "function/summon_altar/probe_")
            ):
                continue
            if name.startswith(
                tuple(
                    base + part
                    for part in (
                        "function/summon_altar/",
                        "tags/block/v4_",
                        "structure/sanctuary_",
                        "structure/tremorzilla_arena_",
                    )
                )
            ):
                z.writestr(name, dp.read(name))
        for boss in (
            "witch_kaidaia",
            "hullbreaker",
            "luxtructosaurus",
            "tremorzilla",
            "void_worm",
            "warped_mosco",
        ):
            z.writestr(
                base + f"function/dp_boss/spawn/{boss}.mcfunction",
                "scoreboard players add #attempt tm.misc 1\n"
                "execute unless entity @s[tag=no_spawn] run summon marker ~ ~ ~ "
                f'{{Tags:["tm.dp_boss_core","tm.bid.{boss}"]}}\n',
            )


def run(pack, bundle):
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        fixture(pack, folder)
        cp = classpath(bundle, folder)
        subprocess.run(
            ["java", "-Xmx2g", "-XX:ActiveProcessorCount=4", "-cp", cp, ROOT / "tests/CheckV4Rituals.java"],
            cwd=tmp,
            check=True,
            timeout=150,
        )
        # GameTest can report success even when Vanilla failed to load e.g.
        # a decoration or command function. Treat those errors as failures.
        errors = [
            line
            for line in (folder / "logs/latest.log").read_text(encoding="utf8").splitlines()
            if "/ERROR]" in line
        ]
        assert not errors, errors[:3]
        cases = ET.parse(folder / "report.xml").findall(".//testcase")
        assert len(cases) == 1 and cases[0].get("name") == "v4:rituals" and not list(cases[0])


if __name__ == "__main__":
    folder = "boss_v4_local" if "--local" in sys.argv else "boss_v4"
    run(ROOT / "out" / folder / "zzzz_trip_monogatari_26_3.zip", CACHE / f"server-{VERSION}.jar")
