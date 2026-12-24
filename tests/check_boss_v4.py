"""Check the actual paired trial ZIPs. Run tools/build_boss_v4.py first."""

import json
import re
import sys
from io import BytesIO
from math import hypot
from pathlib import Path
from zipfile import ZipFile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from build_boss_v4 import DESIGNS, BOSS_SPECS, NODES, UID
from v4_patterns import aims, pattern
from v4_impact import IMPACTS
import v4_cast as fx
from v4_ai import slots, ROSTER, SUMMON, SHOGUN, TIMERS
from build_datapack_boss_rigs import ALLOWED_ANGLES


def test_pair(local=False):
    folder = ROOT / ("out/boss_v4_local" if local else "out/boss_v4")
    with ZipFile(folder / "zzzz_trip_monogatari_26_3.zip") as dp, ZipFile(
        folder / ("boss_v4_local.zip" if local else "boss_v4_unified.zip")
    ) as rp:
        prefix = "data/trip_monogatari/function/dp_boss/"

        def read(key):
            return dp.read(prefix + key + ".mcfunction").decode()

        def asset(key):
            return json.loads(rp.read("assets/trip_monogatari/" + key + ".json"))

        count = 0
        seen = set()
        geometries = set()
        entries = set(dp.namelist())
        assert set(BOSS_SPECS) == set(DESIGNS) | {"master_samurai"}
        for entry in dp.namelist():
            if not entry.startswith(prefix) or not entry.endswith(".mcfunction"):
                continue
            data = dp.read(entry).decode()
            for ref in re.findall(r"function trip_monogatari:([\w/]+)", data):
                assert "data/trip_monogatari/function/" + ref + ".mcfunction" in entries, (entry, ref)
            if "/v4/arena/" in entry:
                for line in data.splitlines():
                    assert "  " not in line, (entry, line)
                    if "run data merge entity @s {start_interpolation" in line:
                        assert UID in line
        assert "tm.dp_hitbox" not in read("v4/arena/node_hitbox")
        assert "tm.v4.anchor" in read("handle_anchor_death")
        assert "tm.v4.lock" in read("sync_anchor")
        assert "tm.v4.arena" in read("core_1s") and "tm.v4.arena" in read("sync_core")
        assert UID in read("v4/arena/clear_prop")
        for path in ("rest", "release", "cleanup"):
            assert "arena/clear_prop" in read("v4/arena/" + path)
        for n, s in BOSS_SPECS.items():
            spawn = read("spawn/" + n)
            parts = re.findall(r'item_model":"trip_monogatari:(boss/[^"]+)', spawn)
            assert 1 <= len(parts) <= (26 if n == "master_samurai" else 18)
            assert len(parts) == len(set(parts))
            assert spawn.count("summon minecraft:interaction") == len(s.hitboxes)
            assert "damage " not in read("skill/" + n + "_exec")
            # item_display resolves the model through the item atlas. A valid
            # PNG under textures/entity alone does not register an item sprite.
            sprite = f"trip_monogatari:item/boss_dp/{n}"
            png = rp.read(f"assets/trip_monogatari/textures/item/boss_dp/{n}.png")
            with Image.open(BytesIO(png)) as texture:
                texture.load()
                assert texture.format == "PNG" and texture.mode == "RGBA", n
                assert texture.size == (256, 256) and texture.getchannel("A").getbbox(), n
            for key in parts:
                assert asset("items/" + key)["model"]["model"] == "trip_monogatari:" + key
                model = asset("models/" + key)
                assert model["elements"]
                assert model["textures"] == {"0": sprite, "particle": sprite}, key
                assert all(
                    face["texture"] == "#0" for el in model["elements"] for face in el["faces"].values()
                ), key
                for el in model["elements"]:
                    for side in ("from", "to"):
                        assert all(-16 <= v <= 32 for v in el[side]), (n, key, el)
                    assert el.get("rotation", {}).get("angle", 0) in ALLOWED_ANGLES
                    assert all(0 <= uv <= 16 for f in el["faces"].values() for uv in f["uv"]), key
            count += len(parts)
            if n == "master_samurai":
                for action, m in SHOGUN.items():
                    assert m.id in read("v4/begin/" + action)
                    assert "/begin/" + action in read("v4/choose") + read("v4/space")
                    seen.add(m.id)
                continue
            base = "v4/arena/" + n + "/"
            if n == "witch_kaidaia":
                summon = read(base + SUMMON.key)
                assert spawn.count(SUMMON.key) == 1 and "/spawn/witch_" not in spawn
                assert summon.count("/spawn/witch_") == 2 and "damage " not in summon
                seen.add(SUMMON.id)
            if n in NODES:
                assert "count_nodes" in read(base + "brain")
            assert "tm.v4.target" in read(base + "candidate") and UID in read(base + "candidate")
            assert "limit=4" in read(base + "idle")
            for mode, m in slots(n).items():
                key = base + m.key + "/"
                if m.id != "CovenStar":
                    seen.add(m.id)
                select = "select" if any(m.id in fx.FLIGHT for m in slots(n).values()) else "choose"
                assert key + "begin" in read(base + select)
                assert "v4.last" in read(base + "candidate")
                if m.id in fx.FLIGHT:
                    assert "tm.v4.grounded" in read(base + "select") and "preflight" in read(
                        base + "choose"
                    )
                begin = read(key + "begin")
                assert f"v4.mode {mode}" in begin and f"v4.{TIMERS[mode]} {m.cooldown}" in begin
                assert f"matches {mode} run function trip_monogatari:dp_boss/{key}cast" in read(
                    base + "active"
                )
                hit = read(key + "hit")
                assert (
                    hit.index("run return 0") < hit.index("add tm.v4.hit.$(uid)") < hit.index("damage @s")
                )
                assert f"damage @s {m.damage} {s.skill_dmg_type} by " in hit
                assert hit.index("unless block") < hit.index("add tm.v4.hit.$(uid)")
                for z in aims(m):
                    variant = key + f"at_{z}"
                    assert variant in read(key + "cast") and f"v4.aim {z}" in begin
                    points = tuple(pattern(m, z))
                    assert points and points not in geometries, m.id
                    geometries.add(points)
                    cast = read(variant)
                    warn = read(variant + "/warn")
                    assert "arena/rest" in cast
                    assert base + "pose/" + m.key in cast
                    if m.id in fx.FLIGHT:
                        track = list(fx.trajectory(m, z))
                        duration = min(p.delay for p in points)
                        assert track[0] == (0, 0, 0) and track[-1] == (duration, 0, z)
                        assert (
                            "unless block" in cast
                            and "run return run function trip_monogatari:dp_boss/v4/arena/rest" in cast
                        )
                        for t, y, dz in track[1:]:
                            assert f"matches {m.warning+t} run tp @s ^ ^{y} ^{dz}" in cast
                    if m.id in fx.PROPS:
                        assert "tm.v4.prop" in read(variant + "/prop")
                        assert cast.count("summon minecraft:item_display") == 1
                        assert all(UID in line for line in cast.splitlines() if "tm.v4.prop" in line)
                    for t in {m.warning + p.delay for p in points if p.delay >= 4}:
                        assert (
                            f"matches {t-4} run function trip_monogatari:dp_boss/{variant}/next_{t}" in cast
                        )
                        assert 1 <= len(read(variant + f"/next_{t}").splitlines()) <= 12
                    assert IMPACTS[m.id][0] in cast
                    for point in points:
                        t = m.warning + point.delay
                        assert (
                            t % 2 == 0
                            and f"v4.time matches {t} run function trip_monogatari:dp_boss/{variant}/wave_{t}"
                            in cast
                        )
                        wave = read(variant + "/wave_" + str(t))
                        assert "facing entity @s feet" in wave
                        pos = f"positioned ^{point.x} ^ ^{point.z} "
                        assert pos + "run particle" in warn and pos + "as @a" in wave
                        assert (
                            "tm.v4.pending" in wave and key + "hit with storage trip_monogatari:v4" in wave
                        )
                        assert hypot(point.x, point.z) + point.radius < 24
                    if n == "fair_challenger":
                        assert all(hypot(x - q.x, -2 - q.z) > q.radius for q in points for x in (-1, 0, 1))
        assert seen == {m.id for group in ROSTER.values() for m in group}
        assert not any("/shaders/" in name for name in rp.namelist())
        for name in rp.namelist():
            if name.startswith("assets/trip_monogatari/models/") and name.endswith(".json"):
                model = json.loads(rp.read(name))
                if model.get("elements"):
                    textures = model.get("textures") or {}
                    particle = textures.get("particle")
                    assert isinstance(particle, str) and particle, f"Missing particle texture in {name}"
                    if particle.startswith("#"):
                        assert particle[1:] in textures, f"Unresolved particle ref {particle} in {name}"
        print(
            f"OK: 22 rigs, {len(BOSS_SPECS)} item sprites, {count} display models, {len(seen)} skill entries, {len(geometries)} patterns, UID filters, links, geometry and hit timing"
        )


if __name__ == "__main__":
    test_pair(local="--local" in sys.argv)
