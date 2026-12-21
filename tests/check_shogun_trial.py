"""Exercise staged assets, timeline, UID isolation and swept lane geometry."""

import json
import math
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import build_shogun_trial as trial
from shogun_motion import LANES, FIRES, STEPS, flight


def test_trial():
    with tempfile.TemporaryDirectory() as folder:
        out = Path(folder)
        trial.build(out)

        def read(key):
            return (trial.base / (key + ".mcfunction")).read_text()

        spawn = read("spawn/master_samurai")
        assert spawn.count("summon minecraft:item_display") == 26
        assert spawn.count("v4_sword_") == 6
        assert "1150.0" in spawn
        assert "damage " not in read("skill/master_samurai_exec")
        assert "tm.v4.lock" in read("sync_anchor")
        assert "tm.v4.falling" in read("watchdog_part")
        assert "tm.v4.hit.$(uid)" in read("v4/hit/storm")
        assert "damage @s 28" in read("v4/hit/storm")
        assert "if score @s v4.time matches 62 run function trip_monogatari:dp_boss/v4/storm_end" in read(
            "v4/storm"
        )
        assets = out / "resources/assets/trip_monogatari"
        for model in (assets / "models/boss/master_samurai").glob("v4_*.json"):
            for element in json.loads(model.read_text())["elements"]:
                assert all(-16 <= x <= 32 for side in ("from", "to") for x in element[side])
                assert all(0 <= x <= 16 for face in element["faces"].values() for x in face["uv"])
        samples = []
        ticks = sorted({t for fire in FIRES for t in range(fire, fire + STEPS)})
        for tick in ticks:
            assert trial.at(tick, trial.CALL + f"sweep/{tick}") in read("v4/storm")
            for sample in re.findall(
                r"execute positioned \^([^ ]+) \^ \^([^ ]+) unless entity @s\[tag=tm\.v4\.stuck\.sword_(\d+)\] as",
                read(f"v4/sweep/{tick}"),
            ):
                samples.append((tick, *sample))
        assert len(samples) == 6 * STEPS * 3
        assert sorted(set(FIRES)) == [28, 31, 33]
        for t, x, z, blade in samples:
            i = LANES.index(float(x))
            assert int(blade) == i + 1
            tag = f"tm.v4.stuck.sword_{blade}"
            assert f"unless block ^{x} ^1.1 ^{z} {trial.OPEN} run tag @s add {tag}" in read(f"v4/sweep/{t}")
            assert f"tag @s remove {tag}" in read("v4/release")
            assert FIRES[i] <= t < FIRES[i] + STEPS
            assert flight(i, t) - 1 <= float(z) <= flight(i, t)
            assert all(abs(float(x) - side * 3) >= 2.25 for side in (-1, 1))
            assert f"^{x} ^0.15 ^1" in read("v4/warn/storm")
            pose = read(f"v4/pose/storm/{t}")
            line = next(l for l in pose.splitlines() if f"tm.v4.sword_{i+1:02}" in l)
            assert trial.UID in line and f"unless entity @s[tag={tag}]" in line
            matrix = [float(v[:-1]) for v in line.split("transformation:[")[1].split("]")[0].split(",")]
            assert len(matrix) == 16 and all(map(math.isfinite, matrix))
            assert (matrix[3], matrix[11]) == (float(x), flight(i, t))
        for path in (trial.base / "v4").rglob("*.mcfunction"):
            for target in re.findall(r"function trip_monogatari:dp_boss/([\w/]+)", path.read_text()):
                assert (trial.base / (target + ".mcfunction")).exists(), target
    print("OK: models, timeline, lane gaps, blade transforms, UID filters and function links")


if __name__ == "__main__":
    test_trial()
