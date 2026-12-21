"""Check all eight articulated models against the actual paired trial archives."""

from collections import Counter
import json
from pathlib import Path
import sys
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import build_four_elements_entities as compiler


def check_solid(part, elements):
    """Reject painted two-sided wings and halos even when the torso has depth."""
    if part.role == "halo":
        assert sum(c["name"].startswith("relief_ring_") for c in part.cubes) >= 11
    assert len(elements) <= 100
    for source, cube in zip(part.cubes, elements):
        assert all(-16 <= v <= 32 for v in cube["from"] + cube["to"])
        assert cube.get("rotation", {}).get("angle", 0) in compiler.ALLOWED_ANGLES
        if part.role in ("wing_l", "wing_r", "tip_l", "tip_r", "halo") or source["name"].startswith(
            (
                "relief_epaulet",
                "relief_swell",
                "relief_breaker",
                "relief_curl",
                "relief_bracer",
                "relief_fluke",
                "relief_frond",
                "relief_bough",
            )
        ):
            assert all(a < b for a, b in zip(cube["from"], cube["to"])), source["name"]
            assert set(cube["faces"]) == {"up", "down", "east", "west", "north", "south"}, source["name"]


def check():
    local = "--local" in sys.argv
    folder = compiler.OUT_DIR / ("boss_v4_local" if local else "boss_v4")
    with ZipFile(folder / "zzzz_trip_monogatari_26_3.zip") as dp, ZipFile(
        folder / ("boss_v4_local.zip" if local else "boss_v4_unified.zip")
    ) as rp:
        base = "data/trip_monogatari/function/"
        assets = "assets/trip_monogatari/"

        def fn(name):
            return dp.read(base + "spirit_realm/entities/" + name + ".mcfunction").decode()

        assert "/entities/track" in fn("nearby") and "/entities/drift" in fn("nearby")
        assert "/entities/nearby" in dp.read(base + "loop/marker/main.mcfunction").decode()
        assert "as @e[tag=tm.se_new" in fn("bind")
        assert fn("orient").count("if score @s tm.se_uid = #se_uid tm.se_uid") == 2
        count = 0
        for meta in compiler.ENTITIES:
            name = meta.entity_id
            bb = json.loads((compiler.ARCHIVE_DIR / f"{name}.bbmodel").read_text())
            assert not compiler.shape(bb, meta), "repeat build would modify the model"
            parts = compiler.consolidate_bones(compiler.build_bone_tree(bb))
            assert not compiler.flight.prepare(bb, meta)
            clip = next(a for a in bb["animations"] if a["name"] == compiler.flight.CLIP)
            for track in clip["animators"].values():
                for channel in ("rotation", "position"):
                    keys = [k for k in track["keyframes"] if k["channel"] == channel]
                    if not keys:
                        continue
                    assert keys[0]["data_points"] == keys[-1]["data_points"]
                    assert keys[-1]["time"] == clip["length"]
            moving = {p.role: p.pivot for p in parts if compiler.flight.moving(p.role)}
            for stance in range(3):
                lines = fn(f"{name}/drift_{stance}").splitlines()
                assert len(lines) == compiler.flight.FRAMES * len(moving)
                for idx, line in enumerate(lines):
                    frame = idx // len(moving)
                    role = list(moving)[idx % len(moving)]
                    assert f"matches {frame} as " in line and f"tag=tm.se_role.{role}," in line
                    assert "if score @s tm.se_uid = #se_uid tm.se_uid" in line
                    q, t = compiler.flight.transform(
                        meta, role, moving, frame / compiler.flight.FRAMES, stance
                    )
                    assert abs(q @ q - 1) < 1e-6
                    assert compiler.flight.vector(q) in line and compiler.flight.vector(t) in line
            keys = [cube["uuid"] for cube in bb["elements"]]
            assert len(keys) == len(set(keys))
            assert Counter(keys) == Counter(c["uuid"] for p in parts for c in p.cubes)
            depth = max(c["to"][2] for c in bb["elements"]) - min(c["from"][2] for c in bb["elements"])
            assert depth > 25, name
            joints = {p.part_name: p.pivot for p in parts}
            assert "lit_halo" in joints
            if name in ("gale_sentinel", "zephyra", "eternal_flame", "nymara"):
                assert {"wing_l", "wing_r", "tip_l", "tip_r"} <= joints.keys()
            assert joints["head"] == joints["lit_head"]
            assert joints["head"][0] == joints["head"][2] == 0
            for p in parts:
                if p.is_glow and p.role != "halo":
                    assert p.pivot == joints[p.role]
            commands = fn(name + "/parts").splitlines()
            assert len(commands) == len(parts) <= compiler.MAX_PARTS
            assert f"/{name}/parts" in fn(name + "/spawn")
            assert "tag=!tm.se_flight_v3,distance=..0.1" in fn(name + "/upgrade")
            assert f"/{name}/upgrade" in fn("tick_one")
            for command, p in zip(commands, parts):
                path = f"entity/spirits/{name}/{p.part_name}"
                assert f'trip_monogatari:{path}"' in command and '"tm.se_new"' in command
                assert 'billboard:"fixed"' in command and "teleport_duration:4" in command
                assert ('"tm.se_drift"' in command) == (p.role in moving)
                assert ("interpolation_duration:4," in command) == (p.role in moving)
                assert ("brightness:" in command) == p.is_glow
                item = json.loads(rp.read(assets + f"items/{path}.json"))
                assert item["model"]["model"] == "trip_monogatari:" + path
                model = json.loads(rp.read(assets + f"models/{path}.json"))
                assert model["textures"]["0"] == f"trip_monogatari:item/spirits/{name}"
                assert model == compiler.build_part_model_json(p, name, 256, 256)
                assert len(model["elements"]) == len(p.cubes)
                check_solid(p, model["elements"])
                assert '"tm.se_flight_v3"' in command
                assert f"scale:[{round(p.part_scale,4)}f," in command
                assert (
                    rp.read(assets + f"textures/item/spirits/{name}.png")
                    == (compiler.TEX_OUT / f"{name}.png").read_bytes()
                )
                count += 1
        print(
            f"OK: {len(compiler.ENTITIES)} models, {count} parts, aligned joints, packaged assets and spawn links"
        )


if __name__ == "__main__":
    check()
