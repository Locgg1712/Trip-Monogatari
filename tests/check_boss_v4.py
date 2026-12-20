"""Check the actual paired trial ZIPs. Run tools/build_boss_v4.py first."""

import json
import re
import sys
from math import hypot
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from build_boss_v4 import DESIGNS, BOSS_SPECS, NODES, UID
from v4_patterns import pattern
from build_datapack_boss_rigs import ALLOWED_ANGLES


def test_pair():
    folder = ROOT / "out/boss_v4"
    with ZipFile(folder / "zzzz_trip_monogatari_26_3.zip") as dp, ZipFile(
        folder / "boss_v4_unified.zip"
    ) as rp:
        prefix = "data/trip_monogatari/function/dp_boss/"

        def read(key):
            return dp.read(prefix + key + ".mcfunction").decode()

        def asset(key):
            return json.loads(rp.read("assets/trip_monogatari/" + key + ".json"))

        count = 0
        assert set(BOSS_SPECS) == set(DESIGNS) | {"master_samurai"}
        for entry in dp.namelist():
            if not entry.startswith(prefix) or not entry.endswith(".mcfunction"):
                continue
            data = dp.read(entry).decode()
            for ref in re.findall(r"function trip_monogatari:([\w/]+)", data):
                assert "data/trip_monogatari/function/" + ref + ".mcfunction" in dp.namelist(), (entry, ref)
            if "/v4/arena/" in entry:
                for line in data.splitlines():
                    assert "  " not in line, (entry, line)
                    if "run data merge entity @s {start_interpolation" in line:
                        assert UID in line
        assert "tm.dp_hitbox" not in read("v4/arena/node_hitbox")
        assert "tm.v4.anchor" in read("handle_anchor_death")
        assert "tm.v4.lock" in read("sync_anchor")
        assert "tm.v4.arena" in read("core_1s") and "tm.v4.arena" in read("sync_core")
        for n, s in BOSS_SPECS.items():
            spawn = read("spawn/" + n)
            parts = re.findall(r'item_model":"trip_monogatari:(boss/[^"]+)', spawn)
            assert 1 <= len(parts) <= (26 if n == "master_samurai" else 18)
            assert len(parts) == len(set(parts))
            assert spawn.count("summon minecraft:interaction") == len(s.hitboxes)
            assert "damage " not in read("skill/" + n + "_exec")
            for key in parts:
                assert asset("items/" + key)["model"]["model"] == "trip_monogatari:" + key
                model = asset("models/" + key)
                assert model["elements"]
                for el in model["elements"]:
                    for side in ("from", "to"):
                        assert all(-16 <= v <= 32 for v in el[side]), (n, key, el)
                    assert el.get("rotation", {}).get("angle", 0) in ALLOWED_ANGLES
                    assert all(0 <= uv <= 16 for f in el["faces"].values() for uv in f["uv"]), key
            count += len(parts)
            if n == "master_samurai":
                continue
            base = "v4/arena/" + n + "/"
            hit = read(base + "hit")
            assert hit.index("run return 0") < hit.index("add tm.v4.hit.$(uid)") < hit.index("damage @s")
            assert f"damage @s {s.skill_dmg} {s.skill_dmg_type} by " in hit
            if n in NODES:
                assert "count_nodes" in read(base + "brain")
            for ult, state, start in [(False, "normal", 16), (True, "ultimate", 28)]:
                p = pattern(n, s.skill_r_out, ult)
                cast = read(base + state)
                warn = read(base + state + "/warn")
                for point in p:
                    t = start + point.delay
                    assert (
                        t % 2 == 0
                        and f"v4.time matches {t} run function trip_monogatari:dp_boss/{base}{state}/wave_{t}"
                        in cast
                    )
                    wave = read(base + state + "/wave_" + str(t))
                    pos = f"positioned ^{point.x} ^ ^{point.z} "
                    assert pos + "run particle" in warn and pos + "as @a" in wave
                    assert "tm.v4.pending" in wave and "with storage trip_monogatari:v4" in wave
                if n == "fair_challenger":
                    assert all(hypot(x - q.x, -2 - q.z) > q.radius for q in p for x in (-1, 0, 1))
        assert not any("/shaders/" in name for name in rp.namelist())
        print(
            f"OK: 22 rigs, {count} display models, 42 arena patterns, UID filters, links, geometry and hit timing"
        )


if __name__ == "__main__":
    test_pair()
