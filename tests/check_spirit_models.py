"""Check all eight articulated models against the actual paired trial archives."""

from collections import Counter
import json
from pathlib import Path
import sys
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import build_four_elements_entities as compiler


def check():
    folder = compiler.OUT_DIR / "boss_v4"
    with ZipFile(folder / "zzzz_trip_monogatari_26_3.zip") as dp, ZipFile(
        folder / "boss_v4_unified.zip"
    ) as rp:
        base = "data/trip_monogatari/function/"
        assets = "assets/trip_monogatari/"

        def fn(name):
            return dp.read(base + "spirit_realm/entities/" + name + ".mcfunction").decode()

        assert "/entities/track" in dp.read(base + "loop/marker/main.mcfunction").decode()
        assert "as @e[tag=tm.se_new" in fn("bind")
        assert fn("orient").count("if score @s tm.se_uid = #se_uid tm.se_uid") == 2
        count = 0
        for meta in compiler.ENTITIES:
            name = meta.entity_id
            bb = json.loads((compiler.ARCHIVE_DIR / f"{name}.bbmodel").read_text())
            assert not compiler.shape(bb, meta), "repeat build would modify the model"
            parts = compiler.consolidate_bones(compiler.build_bone_tree(bb))
            keys = [cube["uuid"] for cube in bb["elements"]]
            assert len(keys) == len(set(keys))
            assert Counter(keys) == Counter(c["uuid"] for p in parts for c in p.cubes)
            depth = max(c["to"][2] for c in bb["elements"]) - min(c["from"][2] for c in bb["elements"])
            assert depth > 25, name
            joints = {p.part_name: p.pivot for p in parts}
            assert joints["head"] == joints["lit_head"]
            assert joints["head"][0] == joints["head"][2] == 0
            for p in parts:
                if p.is_glow and p.role != "halo":
                    assert p.pivot == joints[p.role]
            commands = fn(name + "/parts").splitlines()
            assert len(commands) == len(parts) <= compiler.MAX_PARTS
            assert f"/{name}/parts" in fn(name + "/spawn")
            assert "tag=!tm.se_3d,distance=..0.1" in fn(name + "/upgrade")
            assert f"/{name}/upgrade" in fn("tick_one")
            for command, p in zip(commands, parts):
                path = f"entity/spirits/{name}/{p.part_name}"
                assert f'trip_monogatari:{path}"' in command and '"tm.se_new"' in command
                assert 'billboard:"fixed"' in command and "teleport_duration:4" in command
                assert ("brightness:" in command) == p.is_glow
                item = json.loads(rp.read(assets + f"items/{path}.json"))
                assert item["model"]["model"] == "trip_monogatari:" + path
                model = json.loads(rp.read(assets + f"models/{path}.json"))
                assert model == compiler.build_part_model_json(p, name, 256, 256)
                assert len(model["elements"]) == len(p.cubes)
                assert (
                    rp.read(assets + f"textures/entity/spirits/{name}.png")
                    == (compiler.TEX_OUT / f"{name}.png").read_bytes()
                )
                count += 1
        print(
            f"OK: {len(compiler.ENTITIES)} models, {count} parts, aligned joints, packaged assets and spawn links"
        )


if __name__ == "__main__":
    check()
