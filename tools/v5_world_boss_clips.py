"""Author 18 V5 World Boss body clips (Void Worm, Tremorzilla, Hullbreaker) in memory."""

from __future__ import annotations

import copy
import json
from math import cos, pi, radians, sin
from pathlib import Path
from typing import Any

from v4_clips import Clip
from v4_world_clips import SPINE, WORM_LINKS, attach_crystals, coil

ROOT = Path(__file__).resolve().parents[1]
BOSSES_DIR = ROOT / "models/bosses"

V5_WORLD_CLIP_LENGTHS: dict[str, dict[str, int]] = {
    "void_worm": {
        "VoidWormBeam": 48,
        "VoidWormCoilCrush": 58,
        "VoidWormRiftCollapse": 84,
        "VoidTwinGate": 62,
        "VoidMolt": 64,
        "VoidStitch": 68,
    },
    "tremorzilla": {
        "TremorAtomicBreath": 56,
        "TremorTailQuake": 52,
        "TremorNuclearMeltdown": 96,
        "TremorSpines": 58,
        "TremorFault": 60,
        "TremorReactor": 64,
    },
    "hullbreaker": {
        "HullbreakerAbyssalLunge": 52,
        "HullbreakerMaelstrom": 68,
        "HullbreakerDepthCrush": 88,
        "HullbreakerHarpoon": 52,
        "HullbreakerBreach": 60,
        "HullbreakerWreck": 68,
    },
}


def _worm_spine_clip(c: Clip, model: dict[str, Any], name: str) -> None:
    origins = {b["name"]: b["origin"] for b in model["groups"]}
    joints = [origins[n][2] for n in WORM_LINKS]
    poses: dict[str, list[tuple[int, tuple[float, float, float], float]]] = {
        k: [] for k in ["head", *WORM_LINKS]
    }
    length = c.length
    for t in range(2, length, 2):
        if name == "VoidWormCoilCrush":
            u = max(0.0, min(1.0, t / 18.0, (length - t) / 16.0))
            strength = sin(pi / 2 * u) ** 2
            bend = 16.0 + 10.0 * max(0.0, min(1.0, (t - 18) / 18.0))
            yaw = [(90.0 + (i - 5.5) * bend) * strength for i in range(len(SPINE))]
            x, z = 0.0, 0.0
            path = [(x, z)]
            for i, (a, b) in enumerate(zip(SPINE, SPINE[1:])):
                x -= (b - a) * sin(radians(yaw[i])) / 16.0
                z -= (b - a) * cos(radians(yaw[i])) / 16.0
                path.append((x, z))
            dx, dz = path[6]
            for i, ((px, pz), yv) in enumerate(zip(path, yaw)):
                offset = (-16.0 * (px - dx), 0.0, -16.0 * (pz - dz) - joints[i])
                poses[WORM_LINKS[i]].append((t, offset, yv))
                if i == 0:
                    poses["head"].append((t, offset, yv))
            continue
        if name == "VoidWormBeam":
            strength = sin(pi * t / length) ** 2
            yaw = [strength * (3.0 + i * 0.55) * sin(i * 0.72 - t * 0.34) for i in range(len(joints))]
            yaw[0] = 0.0
        elif name == "VoidWormRiftCollapse":
            strength = sin(pi * t / length)
            bend = 22.0 * strength
            yaw = [(45.0 + (i - 5.5) * bend) * strength for i in range(len(joints))]
        elif name == "VoidTwinGate":
            strength = sin(pi * t / length) ** 2
            yaw = [strength * (48.0 if i < 6 else -42.0) * sin(t * 0.16 + i * 0.30) for i in range(len(joints))]
        elif name == "VoidMolt":
            strength = sin(pi * t / length)
            yaw = [strength * (22.0 * sin(i * 0.55 - t * 0.22)) for i in range(len(joints))]
        else:  # VoidStitch Z-weave
            strength = sin(pi * t / length)
            phase_z = 26.0 * (1 if (t // 14) % 2 == 0 else -1)
            yaw = [strength * (phase_z * sin(i * 0.38)) for i in range(len(joints))]

        x, z = 0.0, joints[0]
        path = [(x, z)]
        for i, (start, end) in enumerate(zip(joints, joints[1:])):
            x += (end - start) * sin(radians(yaw[i]))
            z += (end - start) * cos(radians(yaw[i]))
            path.append((x, z))
        dx, dz = path[6]
        for i, (px, pz) in enumerate(path):
            lift_y = 0.0
            if name == "VoidWormRiftCollapse":
                lift_y = sin(pi * t / length) * max(0.0, (8 - i) * 7.5)
            elif name == "VoidTwinGate":
                lift_y = sin(pi * t / length) ** 2 * max(0.0, (5 - i) * 3.5)
            offset = (px - dx, lift_y, pz - dz + joints[6] - joints[i])
            poses[WORM_LINKS[i]].append((t, offset, yaw[i]))
            if i == 0:
                poses["head"].append((t, offset, yaw[i]))

    for bone, frames in poses.items():
        c.shift(bone, *[v for t, p, _ in frames for v in (t, p)])
        if bone == "head" and name == "VoidWormRiftCollapse":
            c.add(bone, *[v for t, _, y in frames for v in (t, (24.0 * sin(pi * t / length), y, 0.0))])
        elif bone == "head" and name == "VoidTwinGate":
            c.add(bone, *[v for t, _, y in frames for v in (t, (-14.0 * sin(pi * t / length) ** 2, y, 0.0))])
        else:
            c.add(bone, *[v for t, _, y in frames for v in (t, y)], axis="y")

    if name == "VoidWormBeam":
        c.pair("mandible_left", "mandible_right", 10, 22, 18, 38, 22, 8, 32, 14, axis="y")
    elif name == "VoidWormCoilCrush":
        c.pair("mandible_left", "mandible_right", 16, -16, 22, 26, 38, -10, axis="y")
    elif name == "VoidWormRiftCollapse":
        c.pair("mandible_left", "mandible_right", 22, 18, 34, 46, 56, 28, 68, -10, axis="y")
    elif name == "VoidTwinGate":
        c.pair("mandible_left", "mandible_right", 12, 32, 24, 44, 30, -10, 48, 8, axis="y")
    elif name == "VoidMolt":
        c.pair("mandible_left", "mandible_right", 16, -12, 26, 30, 44, -18, 54, 6, axis="y")
    else:
        c.pair("mandible_left", "mandible_right", 16, 18, 28, 32, 44, -12, 54, 8, axis="y")


def _tremor_clip(c: Clip, name: str) -> None:
    a, p, s = c.add, c.pair, c.shift
    # Verified -Z rig signs: +X pitches front UP, -X pitches front DOWN;
    # arm_left (+X) flares outward with +Z, arm_right (-X) flares outward with -Z.
    match name:
        case "TremorAtomicBreath":
            a("torso", 10, 5, 22, 8, 26, -8, 36, -6, 48, 0)
            a("neck", 10, (6, -8, 0), 22, (8, -14, 0), 26, (-2, -16, 0), 30, (2, 0, 0), 36, (-2, 16, 0), 48, (0, 0, 0))
            a("head", 12, 6, 24, (6, -6, 0), 30, (8, 0, 0), 36, (6, 6, 0), 48, 0)
            a("lower_jaw", 14, -16, 24, -40, 36, -38, 48, -4)
            a("arm_left", 14, (24, 0, 18), 26, (-28, 0, 26), 38, (-16, 0, 12), 48, (0, 0, 0))
            a("arm_right", 14, (24, 0, -18), 26, (-28, 0, -26), 38, (-16, 0, -12), 48, (0, 0, 0))
            for i in range(8):
                a(f"tail_segment_{i+1:02}", 8, -3, 18, 4, 28, -3, 38, 2, axis="y", delay=2 * i)
        case "TremorTailQuake":
            a("torso", 10, -24, 20, 28, 32, 10, axis="y")
            a("neck", 12, 20, 22, -22, axis="y")
            a("tail", 10, 42, 20, -64, 30, -52, 44, 10, axis="y")
            for i in range(8):
                a(f"tail_segment_{i+1:02}", 6, 7, 16, -11, 26, -7, 36, 3, axis="y", delay=i * 2)
        case "TremorNuclearMeltdown":
            s("torso", 20, 0.8, 34, 1.8, 46, 1.2, 62, 0.4, 82, 0.0)
            a("torso", 20, 4, 34, 7, 46, 5, 62, -6, 86, 0)
            a("neck", 20, 5, 34, 8, 46, 6, 62, -6, 86, 0)
            a("head", 22, 6, 36, 10, 48, 8, 66, -8, 86, 0)
            a("lower_jaw", 22, -16, 36, -38, 52, -32, 72, -8)
            a("dorsal_plates", 20, 12, 36, 20, 54, 14, 78, 0)
            a("arm_left", 20, (18, 0, 28), 36, (26, 0, 42), 56, (10, 0, 18), 82, (0, 0, 0))
            a("arm_right", 20, (18, 0, -28), 36, (26, 0, -42), 56, (10, 0, -18), 82, (0, 0, 0))
            for i in range(8):
                a(f"tail_segment_{i+1:02}", 8, -2, 20, 2, 34, -2, axis="y", delay=2 * (7 - i))
        case "TremorSpines":
            a("torso", 14, -5, 22, 6, 36, -6, 48, 0)
            a("dorsal_plates", 14, 10, 22, -12, 36, 14, 48, 0)
            a("neck", 14, -6, 22, 7, 36, -6, 48, 0)
            a("lower_jaw", 14, -10, 22, -26, 36, -24, 48, -4)
        case "TremorFault":
            s("torso", 14, 0.6, 26, 0.2, 42, 0.0)
            a("torso", 14, (4, -14, 0), 26, (-6, 16, 0), 38, (2, -8, 0))
            a("arm_left", 14, (24, 0, 16), 26, (-14, 0, 22), 40, (0, 0, 0))
            a("arm_right", 14, (-10, 0, -16), 26, (22, 0, -22), 40, (0, 0, 0))
            a("lower_jaw", 16, -12, 26, -28, 42, -6)
        case "TremorReactor":
            a("torso", 16, 6, 28, -5, 44, -4, 56, 0)
            a("arm_left", 16, (22, 0, 18), 28, (-18, 0, 24), 44, (-6, 0, 10), 56, (0, 0, 0))
            a("arm_right", 16, (22, 0, -18), 28, (-18, 0, -24), 44, (-6, 0, -10), 56, (0, 0, 0))
            a("neck", 16, 6, 28, -5, 44, -4, 56, 0)
            a("lower_jaw", 16, -14, 28, -32, 44, -18, 56, 0)
            a("nuclear_core", 16, -8, 28, 12, 44, 6, 56, 0, axis="y")
        case _:
            raise KeyError(name)


def _hull_clip(c: Clip, name: str) -> None:
    a, p, s = c.add, c.pair, c.shift
    bite_keys = {
        "HullbreakerAbyssalLunge": (12, -14, 24, -42, 32, -2, 42, -8),
        "HullbreakerMaelstrom": (14, -20, 24, -12, 44, -36, 56, -4),
        "HullbreakerDepthCrush": (18, -14, 34, -46, 58, -18, 76, -4),
        "HullbreakerHarpoon": (12, -16, 22, -32, 34, -6),
        "HullbreakerBreach": (14, -20, 26, -44, 38, -12, 50, -4),
        "HullbreakerWreck": (14, -14, 28, -34, 48, -10, 58, -4),
    }[name]
    for b in ("lower_jaw", "teeth_lower"):
        a(b, *bite_keys)

    if name == "HullbreakerAbyssalLunge":
        a("hullbreaker_base", 10, (0, -8, 3), 24, (0, 2, 0), 34, (-3, 0, 0), 44, (0, 0, 0))
    elif name == "HullbreakerMaelstrom":
        a("hullbreaker_base", 12, (0, -22, 6), 24, (0, 48, -8), 36, (0, 118, -10), 48, (0, 180, -4))
    elif name == "HullbreakerDepthCrush":
        s("hullbreaker_base", 18, 8, 34, -6, 58, -8, 76, 0)
        a("hullbreaker_base", 18, 10, 34, -32, 58, -14, 76, 0)
        a("gill_structures", 18, -18, 34, 32, 58, 16, 76, 0)
    elif name == "HullbreakerHarpoon":
        a("hullbreaker_base", 12, 6, 22, -8, 34, 4, 44, 0)
        a("dorsal_fin", 12, -14, 22, 18, 34, -6, 44, 0)
    elif name == "HullbreakerBreach":
        s("hullbreaker_base", 12, 10, 20, 24, 28, 6, 40, -2, 52, 0)
        a("hullbreaker_base", 12, 32, 20, 38, 28, -18, 40, 6, 52, 0)
        p("pectoral_left", "pectoral_right", 14, -28, 26, 22, 42, 0)
    else:  # HullbreakerWreck
        a("hullbreaker_base", 14, -8, 28, (6, 18, -6), 44, (-4, -12, 4), 58, 0)
        p("pectoral_left", "pectoral_right", 14, 18, 28, -22, 44, 10, 58, 0)

    for i, b in enumerate(("tail_base", "caudal_upper", "caudal_lower")):
        a(b, 8, 14, 18, -18, 28, 18, 40, -14, axis="y", delay=i * 2)
    a("dorsal_rear_crest", 14, -14, 26, 14, 40, -6)


def build_world_boss_v5_model(boss_id: str) -> dict[str, Any]:
    """Return a deep copy of models/bosses/<boss_id>.bbmodel with its 6 V5 clips attached."""
    model = copy.deepcopy(json.loads((BOSSES_DIR / f"{boss_id}.bbmodel").read_text(encoding="utf-8")))
    if boss_id == "void_worm":
        attach_crystals(model)
    lengths = V5_WORLD_CLIP_LENGTHS[boss_id]
    model["animations"] = [a for a in model["animations"] if a["name"] not in lengths]
    for clip_name, length_t in lengths.items():
        c = Clip(model, clip_name, length_t)
        if boss_id == "void_worm":
            _worm_spine_clip(c, model, clip_name)
        elif boss_id == "tremorzilla":
            _tremor_clip(c, clip_name)
        elif boss_id == "hullbreaker":
            _hull_clip(c, clip_name)
        else:
            raise KeyError(boss_id)
        model["animations"].append(c.export())
    return model
