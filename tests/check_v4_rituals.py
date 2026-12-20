"""Run V4 altars, guardian courts and boss spawns in an isolated Vanilla 26.3 GameTest world (JDK 25)."""

import json
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from v4_terrain import COURTS, PEDESTAL
from prepare_boss_v4 import classpath, VERSION, CACHE


def fixture(pack, folder):
    # Keep unrelated tick and load functions out of this world.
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
                    "max_ticks": 700,
                    "structure": "minecraft:empty",
                }
            ),
        )
        include = tuple(
            base + prefix
            for prefix in (
                "function/summon_altar/",
                "tags/block/v4_",
                "structure/sanctuary_",
                "structure/court_",
                "structure/tremorzilla_arena_",
            )
        )
        for name in dp.namelist():
            if name.startswith(
                (base + "function/summon_altar/place_", base + "function/summon_altar/probe_")
            ):
                continue
            if name.startswith(include):
                z.writestr(name, dp.read(name))
        functions = base + "function/"
        for key in (
            "dp_boss/bar_create",
            "dp_boss/v4/arena/witch_kaidaia/witchsummonsisters",
            "structure_boss/approach",
        ):
            path = functions + key + ".mcfunction"
            z.writestr(path, dp.read(path))
        for boss in COURTS:
            for stem in ("fixed_", "claim_", "exec_"):
                path = functions + "structure_boss/" + stem + boss + ".mcfunction"
                z.writestr(path, dp.read(path))
        expected = []
        for boss in (*COURTS, *PEDESTAL, "witch_malificaia", "witch_sylvanaia"):
            boss = "witch_kaidaia" if boss == "witch_sister" else boss
            vfx = functions + f"vfx/{boss}/phase_2.mcfunction"
            z.writestr(vfx, dp.read(vfx))
            path = functions + f"dp_boss/spawn/{boss}.mcfunction"
            spawn = dp.read(path).decode()
            # Count attempts and force just the negative-control failure.
            z.writestr(
                path,
                "scoreboard players add #attempt tm.misc 1\n"
                "execute if entity @s[tag=no_spawn] run return 0\n" + spawn,
            )
            expected.append(
                (
                    boss,
                    spawn.count("summon minecraft:item_display "),
                    spawn.count("summon minecraft:interaction "),
                )
            )
        assert len(expected) == 22 and sum(parts for _, parts, _ in expected) == 375
        assert all(parts and boxes for _, parts, boxes in expected)
        assert sum(boxes for _, _, boxes in expected) == 32
        (folder / "rigs.txt").write_text(
            "".join(f"{boss} {parts} {boxes} {int(boss in COURTS)}\n" for boss, parts, boxes in expected)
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
