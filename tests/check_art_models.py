"""Offline art regression checks on the editable sources, sampled at 20 TPS."""

import base64
import io
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / ".agents/skills/minecraft-rpg-3d-modeling/scripts")]

from bbmodel_studio import build_group_world_matrices, element_quads, mat_around_pivot, validate_bbmodel
from model_checks import inspect_model
from motion_qa import scan
from v4_ai import ROSTER
from v5_ai import ALL_V5_MOVES, WAVE3_BOSS_IDS, WAVE4_BOSS_IDS

MODELS = ROOT / "models"
# These moves deliberately cross y=0. Still verify their matrices are finite.
SUBMERGED = {"HullbreakerAbyssalLunge", "HullbreakerMaelstrom", "HullbreakerDepthCrush", "ImmortalBurrowAmbush"}
# Tick lengths and the central pivot of each hollow or split object.
PROPS = {
    "lux_warning": (36, "clock"),
    "lux_meteor": (24, None),
    "lux_vent": (32, "rim"),
    "lux_shelter": (20, "rune"),
    "lux_fractured_sun": (40, "corona"),
    "lux_uplift": (14, "wave"),
    "lux_uplift_wide": (14, "wave"),
}


def read_model(path):
    model = json.loads(path.read_bytes())
    for tex in model["textures"]:
        data = base64.b64decode(tex["source"].split(",", 1)[1], validate=True)
        with Image.open(io.BytesIO(data)) as im:
            im.verify()
    if len(model["textures"]) == 2:
        # The studio expects one atlas. The second is an auxiliary mask.
        assert all(f.get("texture") in (0, None) for e in model["elements"] for f in e.get("faces", {}).values())
        model["textures"] = model["textures"][:1]
    inspect_model(model, java=False, static=False)
    return model


def check_motion(model, ids):
    # Test every cube, including detached VFX. A single dot product per cube
    # suffices for the vertical extrema of its rotated corners.
    geometry = {}
    for e in model["elements"]:
        if e.get("type", "cube") == "cube":
            local = mat_around_pivot(e.get("origin", [0]*3), e.get("rotation", [0]*3))
            points = np.array([[*p, 1] for _, quad, _ in element_quads(e) for p in quad])
            geometry[e["uuid"]] = local @ points.T
    for clip in model["animations"]:
        name = clip["name"]
        if name not in ids:
            continue
        for tick in range(round(clip["length"] * 20) + 1):
            world, _, owner = build_group_world_matrices(model, name, tick / 20)
            assert all(np.isfinite(m).all() for m in world.values()), (name, tick)
            if name not in SUBMERGED:
                low = min((world[owner[k]][1] @ pts).min() for k, pts in geometry.items())
                assert low >= -0.5, (name, tick, low)
        yield name


def check_props():
    paths = {p.stem: p for p in (MODELS / "vfx/lux").glob("*.bbmodel")}
    assert paths.keys() == PROPS.keys()
    for name, (ticks, pivot) in PROPS.items():
        path = paths[name]
        model = read_model(path)
        result = validate_bbmodel(str(path), "vfx", "display", True)
        assert not result["errors"], (name, result["errors"])
        for warning in result["warnings"]:
            assert pivot and warning.startswith("bad_joints (1 bones") and f": {pivot}(" in warning, (name, warning)
        ground = name not in ("lux_meteor", "lux_fractured_sun")
        motion = scan(model, name, ground=ground)
        assert motion["samples"] == ticks + 1
        assert not ground or motion["lowest_y"] >= 0, name


if __name__ == "__main__":
    expected = {move.id for moves in ROSTER.values() for move in moves}
    seen = []
    for folder, count in (("bosses", 22), ("spirits", 8), ("wildlife", 8)):
        paths = sorted((MODELS / folder).glob("*.bbmodel"))
        assert len(paths) == count, folder
        for path in paths:
            model = read_model(path)
            if folder == "bosses":
                seen.extend(check_motion(model, expected))
    assert set(seen) == expected and len(seen) == len(expected)
    check_props()
    for boss in (*WAVE3_BOSS_IDS, *WAVE4_BOSS_IDS):
        for move in ALL_V5_MOVES[boss]:
            path = MODELS / "vfx" / boss / (move.key + ".bbmodel")
            result = validate_bbmodel(str(path), "vfx", "display", True)
            assert not result["errors"], (move.id, result["errors"])
            qa = scan(read_model(path), move.key, ground=True)
            assert qa["lowest_y"] >= -0.5, (move.id, qa["lowest_y"])
            assert move.contact_t < qa["samples"] <= move.total_t + 1, move.id
    print("OK: Wave 3/4 cast geometry, animation lengths and ground clearance")
    print(f"OK: 38 rigs, {len(seen)} boss clips ({len(seen)-len(SUBMERGED)} ground checks), {len(PROPS)} Lux props")
