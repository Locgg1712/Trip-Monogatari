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


def include_moves(dp, z, folder, base):
    """Record successful transform writes and wave dispatches in the temporary pack."""
    from v4_ai import ROTATIONS, SHOGUN, SUMMON, slots
    from v4_patterns import aims, pattern

    functions = base + "function/"
    root = functions + "dp_boss/v4/"
    for key in (
        "dp_boss/hitbox_sync_dispatch",
        "boss_system/plague/apply_stack",
        "vfx/shared/recovery/cue",
    ):
        path = functions + key + ".mcfunction"
        z.writestr(path, dp.read(path))
    quiet = base + "predicate/v4_quiet.json"
    z.writestr(quiet, dp.read(quiet))
    for path in dp.namelist():
        if path.startswith(functions + "dp_boss/hitbox_sync/"):
            z.writestr(path, dp.read(path))
        if not path.startswith(root) or not path.endswith(".mcfunction"):
            continue
        source = dp.read(path).decode()
        if "/pose/" in path and "transformation:" in source:
            lines = []
            for line in source.splitlines():
                if "transformation:" in line:
                    line = line.replace(
                        "run data merge", "store success score #write tm.misc run data merge"
                    )
                    lines.extend(
                        [
                            "scoreboard players set #write tm.misc 0",
                            line,
                            "scoreboard players operation #writes tm.misc += #write tm.misc",
                        ]
                    )
                else:
                    lines.append(line)
            source = "\n".join(lines) + "\n"
        if "/wave_" in path:
            source = "scoreboard players add #waves tm.misc 1\n" + source
        z.writestr(path, source)
    moves = [(SUMMON.id, "witch_kaidaia", 0, "intro")]
    contacts = []
    for name in ROTATIONS:
        for mode, m in slots(name).items():
            for aim in aims(m):
                points = pattern(m, aim)
                # Pick the furthest disk on the first wave. Check a wall when
                # there is space between the victim and the locked origin.
                first = min(points, key=lambda p: (p.delay, -p.x**2 - p.z**2))
                contacts.append(
                    f"{name} {m.key} {aim} {m.warning + first.delay} {first.x} {first.z} {m.damage}"
                )
            moves.append((m.id, name, mode, f"arena/{name}/{m.key}/begin"))
    for mode, key in enumerate(("dash", "guard", "storm"), 2):
        moves.append((SHOGUN[key].id, "master_samurai", mode, "begin/" + key))
    assert len(set(contacts)) == len(contacts) == 84
    (folder / "contacts.txt").write_text("\n".join(contacts))
    assert len({m[0] for m in moves}) == len(moves) == 56  # 55 main skills plus Kaidaia’s support cast
    (folder / "moves.txt").write_text("".join("%s %s %s %s\n" % m for m in moves))


def include_journal(dp, z, folder, base):
    """Keep advancement parents and actual reward hooks, skipping only the world search."""
    remaining = {}
    for tab, expected in (("quests", 26), ("boss_hunter", 25), ("arsenal", 23), ("end_remastered", 18)):
        prefix = base + "advancement/" + tab + "/"
        names = [path for path in dp.namelist() if path.startswith(prefix) and path.endswith(".json")]
        assert len(names) == expected, tab
        for name in names:
            node = json.loads(dp.read(name))
            key = tab + "/" + Path(name).stem
            assert node.get("display") and node["criteria"], key
            assert (key == tab + "/root") == ("parent" not in node), key
            remaining[key] = node.get("parent", "").removeprefix("trip_monogatari:")
            z.writestr(name, dp.read(name))
    ordered = []
    while remaining:
        ready = [k for k, parent in remaining.items() if not parent or parent in ordered]
        assert ready, f"Missing parent or cycle: {remaining}"
        for key in ready:
            ordered.append(key)
            del remaining[key]
    assert {key.split("_")[0] for key in ordered if key.startswith("quests/ch")} == {
        "quests/ch1", "quests/ch2", "quests/ch6", "quests/ch7", "quests/ch10"}
    assert {"boss_hunter/b_" + name for name in ("mimic", "shogun", "blazing_devil", "void_worm")} <= set(ordered)
    (folder / "journal.txt").write_text("\n".join(ordered))
    # A flat GameTest world has no Stronghold. Preserve the real item components.
    name = base + "loot_table/item/eye/stronghold_map.json"
    loot = json.loads(dp.read(name))
    entry = loot["pools"][0]["entries"][0]
    entry["modifier"] = [m for m in entry["modifier"] if m["type"] != "minecraft:exploration_map"]
    z.writestr(name, json.dumps(loot))


def fixture(pack, folder, fluids=False):
    # Keep unrelated tick and load functions out of this world.
    target = folder / "packs" / "trip.zip"
    target.parent.mkdir()
    base = "data/trip_monogatari/"
    with ZipFile(pack) as dp, ZipFile(target, "w") as z:
        if not fluids:
            # The first component supplies the default font to all siblings.
            for hud in ("ability/hud_draw_ready", "ability/hud_draw_cd", "survival/hud/render_actionbar"):
                for line in dp.read(base + "function/" + hud + ".mcfunction").decode().splitlines():
                    if "trip_monogatari:skill_hud" in line:
                        parts = json.loads(line.split(" actionbar ", 1)[1])
                        assert parts[0].get("font", "minecraft:default") == "minecraft:default", hud
        z.writestr("pack.mcmeta", dp.read("pack.mcmeta"))
        if fluids:
            z.writestr(
                "data/v4/test_instance/fluids.json",
                json.dumps(
                    {
                        "type": "minecraft:function",
                        "environment": "minecraft:default",
                        "function": "v4:fluids",
                        "max_ticks": 300,
                        "structure": "minecraft:empty",
                    }
                ),
            )
            for name in (
                "court_magnetron",
                "court_forsaken",
                "court_blazing_devil",
                "sanctuary_hullbreaker",
                "sanctuary_warped_mosco",
                "sanctuary_luxtructosaurus",
            ):
                path = base + f"structure/{name}.nbt"
                z.writestr(path, dp.read(path))
            return
        z.writestr(
            "data/v4/test_instance/rituals.json",
            json.dumps(
                {
                    "type": "minecraft:function",
                    "environment": "minecraft:default",
                    "function": "v4:rituals",
                    "max_ticks": 3100,
                    "structure": "minecraft:empty",
                }
            ),
        )
        include = tuple(
            base + prefix
            for prefix in (
                "function/classes/",
                "advancement/profession/",
                "function/guide/lineage.mcfunction",
                "dialog/lineage.json",
                "function/spirit_realm/cartographer/body.mcfunction",
                "function/spirit_realm/cartographer/spawn.mcfunction",
                "function/boss_system/party/",
                "tags/worldgen/biome/has_structure/tremorzilla_arena.json",
                "tags/worldgen/structure/boss_loc/tremorzilla.json",
                "worldgen/structure/tremorzilla_arena.json",
                "worldgen/template_pool/tremorzilla_arena",
                "function/end_remastered/on_collect/",
                "function/end_remastered/recount_eyes.mcfunction",
                "function/end_remastered/grant_stronghold_map.mcfunction",
                "function/end_remastered/claim_map_cmd.mcfunction",
                "predicate/ability/",
                "dialog/element_skill_config.json",
                "tags/block/water_sources.json",
                "function/ability/",
                "function/survival/hud/render_actionbar.mcfunction",
                "function/survival/hud/calc_elem_cd.mcfunction",
                "tags/block/bending_",
                "function/spirit_realm/ritual/",
                "loot_table/item/bending/",
                "loot_table/item/element_focus.json",
                "function/spirit_realm/trials/",
                "function/spirit_realm/init.mcfunction",
                "function/spirit_realm/on_interact_dispatch.mcfunction",
                "function/survival/assign_pid.mcfunction",
                "advancement/event/spirit_interact_npc.json",
                "advancement/event/root.json",
                "loot_table/item/spirit/",
                "dialog/class_",
                "dialog/spirit_",
                "dialog/sentinel_",
                *(f"function/spirit_realm/{element}/" for element in ("air", "earth", "fire", "water")),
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
            if name == base + "function/survival/hud/render_actionbar.mcfunction":
                # A mock player has no screen. Trace the real conditions selecting
                # the preview while leaving the original title commands intact.
                lines = []
                for line in dp.read(name).decode().splitlines():
                    if "\ue400" in line:
                        assert line.count("\ue400") == 3
                        prefix, _ = line.split(" run return run title @s actionbar ")
                        state = 5 if prefix.endswith("matches 5..6") else 7
                        lines.append(f"{prefix} run scoreboard players set #hud tm.misc {state}")
                    lines.append(line)
                z.writestr(name, "\n".join(lines) + "\n")
            elif name.startswith(include):
                z.writestr(name, dp.read(name))
        functions = base + "function/"
        for key in (
            "dp_boss/bar_create",
            "dp_boss/consume_kill",
            "dp_boss/death_dispatch",
            "structure_boss/approach",
            "structure_boss/ready",
            "structure_boss/rearm",
        ):
            path = functions + key + ".mcfunction"
            z.writestr(path, dp.read(path))
        for boss in COURTS:
            for stem in ("fixed_", "claim_", "exec_"):
                path = functions + "structure_boss/" + stem + boss + ".mcfunction"
                z.writestr(path, dp.read(path))
        z.writestr(functions + "boss_engine/cleanup_boss.mcfunction", "return 1\n")
        z.writestr(functions + "dp_boss/death/mimic.mcfunction", "scoreboard players add #loot tm.misc 1\n")
        include_journal(dp, z, folder, base)
        include_moves(dp, z, folder, base)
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


def run(pack, bundle, *, fluids=False):
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        fixture(pack, folder, fluids)
        check = "CheckV4Fluids.java" if fluids else "CheckV4Rituals.java"
        cp = classpath(bundle, folder)
        subprocess.run(
            ["java", "-Xmx2g", "-XX:ActiveProcessorCount=4", "-cp", cp, ROOT / "tests" / check],
            cwd=tmp,
            check=True,
            timeout=150,
        )
        # GameTest can report success even when Vanilla failed to load e.g.
        # a decoration or command function. Treat those errors as failures.
        errors = [
            line
            for line in (folder / "logs/latest.log").read_text(encoding="utf8").splitlines()
            if "/ERROR]" in line or "Failed to decode value" in line
        ]
        assert not errors, errors[:3]
        cases = ET.parse(folder / "report.xml").findall(".//testcase")
        target = "v4:fluids" if fluids else "v4:rituals"
        assert len(cases) == 1 and cases[0].get("name") == target and not list(cases[0])


if __name__ == "__main__":
    folder = "boss_v4_local" if "--local" in sys.argv else "boss_v4"
    run(
        ROOT / "out" / folder / "zzzz_trip_monogatari_26_3.zip",
        CACHE / f"server-{VERSION}.jar",
        fluids="--fluids" in sys.argv,
    )
