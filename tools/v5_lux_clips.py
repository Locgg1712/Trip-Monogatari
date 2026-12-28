"""Author the 8 grounded Luxtructosaurus V5 body clips in memory (never mutates source .bbmodel)."""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

from v4_clips import Clip

ROOT = Path(__file__).resolve().parents[1]
LUX_SOURCE = ROOT / "models/bosses/luxtructosaurus.bbmodel"


def _author_clip(model: dict[str, Any], name: str, length_t: int) -> dict[str, Any]:
    c = Clip(model, name, length_t)
    a, p, s = c.add, c.pair, c.shift
    match name:
        case "LuxVolcanicEruption":
            # Weight forward, jaw lowered toward the floor t0-12 (-X pitches front down on -Z rig),
            # 3 eruption recoil pulses t32/44/56, sustained head-low flank window until t98.
            s("front_right_leg", 12, 1.2, 32, 0.4, 44, 0.4, 56, 0.4, 86, 0.0)
            s("front_left_leg", 12, 1.2, 32, 0.4, 44, 0.4, 56, 0.4, 86, 0.0)
            a("body", 12, -6, 30, -7, 32, 2, 42, -7, 44, 2, 54, -7, 56, 2, 78, -6)
            a("neck_base", 12, -9, 30, -10, 32, 4, 42, -9, 44, 4, 54, -9, 56, 4, 84, -8)
            a("neck_lower", 12, -6, 32, 5, 44, 5, 56, 5, 84, -5)
            a("neck_middle", 12, -5, 32, 4, 44, 4, 56, 4, 84, -4)
            a("neck_upper", 14, -4, 32, 4, 44, 4, 56, 4, 84, -4)
            a("lower_jaw", 12, -16, 30, -22, 36, -34, 44, -30, 56, -34, 70, -16, 88, -6)
            for i, bone in enumerate(("tail_base", "tail_upper", "tail_middle", "tail_lower")):
                a(bone, 12, -3, 32, 4, 44, -4, 56, 4, 82, -2, axis="y", delay=i * 2)

        case "LuxMeteorStomp":
            # Left shoulder dips, right foreleg lifts high (t0-8), stomps (t8-16),
            # head cranes skyward tracking falling meteor (t20-44, +X up), brace & recovery (t44-78).
            s("front_right_leg", 8, 4.5, 14, 0.9, 18, 0.2, 44, 0.9, 62, 0.0)
            s("front_left_leg", 8, 1.4, 16, 0.8, 34, 0.8, 44, 0.6, 64, 0.0)
            s("body", 8, 1.6, 16, 0.2, 28, 1.0, 44, 0.4, 64, 0.0)
            a("body", 8, 5, 16, -4, 28, 6, 44, -5, 64, -1)
            a("front_right_leg", 8, 34, 14, 10, 16, -4, 44, 6, 64, 0)
            a("front_right_lower", 8, -28, 16, 6, 44, -6, 64, 0)
            a("front_left_leg", 8, -4, 16, 4, 34, -3, 44, 4, 64, 0)
            a("neck_base", 10, 8, 22, 16, 40, 14, 46, -8, 66, -2)
            a("neck_middle", 12, 6, 24, 12, 40, 10, 46, -7, 66, -1)
            a("head", 14, 10, 26, 20, 40, 16, 46, -12, 66, -3)
            a("lower_jaw", 22, -16, 38, -26, 46, -32, 64, -6)
            for i, bone in enumerate(("tail_base", "tail_middle", "tail_tip")):
                a(bone, 8, 10, 18, -12, 32, 9, 46, -8, 64, 2, axis="y", delay=i * 2)

        case "LuxExtinctionCataclysm":
            # Tall upright rear (t0-38, +X pitches torso UP with tail braced flat at Y>=0),
            # twin foreleg slam (t40), heat-roar sweep (t56-74), collapsed head-droop recovery (t76-136).
            s("body", 16, 4.5, 34, 7.2, 40, 0.8, 56, 2.2, 74, 1.0, 96, 1.6, 124, 0.0)
            s("front_left_leg", 16, 5.2, 34, 8.6, 40, 1.0, 58, 2.4, 82, 1.0, 124, 0.0)
            s("front_right_leg", 16, 5.2, 34, 8.6, 40, 1.0, 58, 2.4, 82, 1.0, 124, 0.0)
            a("body", 16, 8, 34, 11, 40, -6, 56, 6, 68, 4, 78, -8, 112, -7, 128, 0)
            p("front_left_leg", "front_right_leg", 16, 26, 34, 42, 40, -6, 58, 6, 82, 4, 124, 0, axis="x")
            p("front_left_lower", "front_right_lower", 16, -24, 34, -36, 40, 6, 82, -2, 124, 0, axis="x")
            a("lower_jaw", 18, -16, 36, -32, 42, -22, 58, -36, 68, -42, 86, -14, 126, 0)
            for i, bone in enumerate(("neck_base", "neck_lower", "neck_middle", "neck_upper")):
                a(bone, 16, 7, 34, 10, 40, -6, 58, 5, 68, 3, 86, -8, 112, -6, delay=i * 2)
            a("head", 20, 10, 36, 14, 42, -10, 60, 12, 68, 6, 90, -14, 118, -8)
            a("tail_base", 16, (-7, 7, 0), 36, (-11, -9, 0), 44, (0, 10, 0), 64, (-4, -10, 0), 88, (4, 6, 0), 118, (0, -3, 0))
            for i, bone in enumerate(("tail_upper", "tail_middle", "tail_lower", "tail_tip")):
                a(bone, 16, 7, 36, -9, 44, 10, 64, -10, 88, 6, 118, -3, axis="y", delay=(i + 1) * 2)

        case "LuxBasaltJaw":
            # Angled head windup (t0-18), asymmetric jaw snap (t20), shard toss (t32).
            a("neck_base", 10, (0, -14, 0), 18, (2, -20, 0), 20, (-4, 18, 0), 32, (-2, 26, 0))
            a("neck_middle", 12, (0, -12, 0), 20, (-3, 18, 0), 32, (2, 20, 0))
            a("head", 12, (0, -18, 8), 20, (-4, 22, -10), 32, (6, 16, -6))
            a("lower_jaw", 12, -20, 18, -34, 20, -4, 32, -28)
            a("body", 14, -5, 22, 7, 34, -3, axis="y")

        case "LuxTailKiln":
            # Rear-weighted coil (t0-22), one-side tail slam (t24), reverse sweeping whip (t38).
            a("body", 14, 14, 24, -12, 38, 18, 52, -4, axis="y")
            for i, bone in enumerate(("tail_base", "tail_upper", "tail_middle", "tail_lower", "tail_tip")):
                a(bone, 14, 14, 24, -16, 38, 22, 52, -6, axis="y", delay=i * 2)
            a("neck_base", 14, -10, 24, 10, 38, -12, axis="y")
            a("lower_jaw", 20, -14, 36, -24)

        case "LuxAshLung":
            # Deep inhale drawing neck up/back (t0-26, +X), prolonged ash breath sway forward (t28-48, -X).
            a("body", 16, 5, 26, 7, 30, -5, 48, -4)
            s("body", 16, 0.8, 26, 1.0, 30, 0.6, 48, 0.5)
            for i, bone in enumerate(("neck_base", "neck_lower", "neck_middle", "neck_upper")):
                a(bone, 18, 6, 28, -7, 36, -6, 48, -5, delay=i * 2)
            a("head", 18, (0, 0, 0), 28, (-4, -14, 0), 38, (-4, 14, 0), 48, (-2, 0, 0))
            a("lower_jaw", 16, -6, 26, -20, 30, -36, 48, -28)

        case "LuxObsidianRain":
            # Dorsal hunch & spine flare across 3 oblique volleys (t30, t38, t46).
            a("body", 14, -4, 28, -5, 30, 3, 36, -4, 38, 3, 44, -4, 46, 3, 58, 0)
            s("body", 14, 0.5, 28, 0.6, 46, 0.4, 58, 0.0)
            a("dorsal_spikes", 18, 12, 30, -8, 38, -8, 46, -8, 58, 0)
            a("neck_base", 16, -6, 30, 5, 38, 5, 46, 5, 58, 0)
            a("lower_jaw", 18, -14, 30, -24, 38, -24, 46, -24, 58, -4)

        case "LuxHeartFracture":
            # Chest open stance (+X rear), twin heart pulses (t32, t48), exposed recovery (t50-80, -X droop).
            s("body", 18, 1.2, 30, 1.8, 32, 0.6, 46, 1.5, 48, 0.6, 68, 0.4)
            s("front_left_leg", 18, 2.0, 30, 2.6, 32, 0.8, 48, 0.8, 68, 0.0)
            s("front_right_leg", 18, 2.0, 30, 2.6, 32, 0.8, 48, 0.8, 68, 0.0)
            a("body", 18, 6, 30, 8, 32, -4, 46, 7, 48, -4, 68, -5)
            p("front_left_leg", "front_right_leg", 18, 10, 30, 14, 32, -4, 48, -4, 68, 0, axis="x")
            a("dorsal_spikes", 18, -10, 32, 8, 48, 8, 68, 0)
            a("lower_jaw", 20, -18, 32, -32, 48, -34, 68, -10)
            for i, bone in enumerate(("neck_base", "neck_middle")):
                a(bone, 18, 6, 32, -6, 48, -6, 68, -6, delay=i * 2)
        case _:
            raise KeyError(name)
    return c.export()


V5_LUX_CLIP_LENGTHS: dict[str, int] = {
    "LuxVolcanicEruption": 98,
    "LuxMeteorStomp": 78,
    "LuxExtinctionCataclysm": 136,
    "LuxBasaltJaw": 46,
    "LuxTailKiln": 62,
    "LuxAshLung": 64,
    "LuxObsidianRain": 66,
    "LuxHeartFracture": 80,
}


def build_lux_v5_model(source_path: Path = LUX_SOURCE) -> dict[str, Any]:
    """Return a deep copy of luxtructosaurus.bbmodel with all 8 V5 clips attached."""
    model = json.loads(source_path.read_text(encoding="utf-8"))
    model = copy.deepcopy(model)
    model["animations"] = [a for a in model["animations"] if a["name"] not in V5_LUX_CLIP_LENGTHS]
    for clip_name, length_t in V5_LUX_CLIP_LENGTHS.items():
        model["animations"].append(_author_clip(model, clip_name, length_t))
    return model
