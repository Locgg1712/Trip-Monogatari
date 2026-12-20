"""Bake linear Blockbench tracks and hierarchy into display transforms."""

import json
from pathlib import Path

import numpy as np

from build_datapack_boss_rigs import ConsolidatedPart, build_part_model_json

SOURCE = Path(__file__).resolve().parents[1] / "boss_studio/shogun_v3"
LANES = (0.75, 5.25, 6.75, -0.75, -5.25, -6.75)
FIRES = (28, 31, 33) * 2
STEPS = 7


def flight(index, tick):
    """Forward distance from the cast origin. The return is cosmetic."""
    return min(STEPS, max(0, tick - FIRES[index] + 1))


def rotation(angles):
    x, y, z = np.radians(angles)
    a, b, c = np.cos([x, y, z])
    i, j, k = np.sin([x, y, z])
    return np.array(
        [
            [c * b, c * j * i - k * a, c * j * a + k * i],
            [k * b, k * j * i + c * a, k * j * a - c * i],
            [-j, b * i, b * a],
        ]
    )


def tracks(clip):
    result = {}
    for bone in clip["animators"].values():
        for key in bone["keyframes"]:
            assert key["interpolation"] == "linear"
            point = key["data_points"][0]
            track = result.setdefault((bone["name"], key["channel"]), [])
            track.append((key["time"], [float(point[d]) for d in "xyz"]))
    return {
        key: (np.array([t for t, _ in sorted(values)]), np.array([v for _, v in sorted(values)]).T)
        for key, values in result.items()
    }


def sample(anim, name, channel, time):
    if (name, channel) not in anim:
        return np.zeros(3)
    times, values = anim[name, channel]
    return np.array([np.interp(time, times, axis) for axis in values])


class Rig:
    def __init__(self):
        bb = json.loads((SOURCE / "shogun_muramasa_v3_1.bbmodel").read_bytes())
        self.clips = {c["name"]: (c["length"], tracks(c)) for c in bb["animations"]}
        bones = {b["uuid"]: b for b in bb["groups"]}
        cubes = {e["uuid"]: e for e in bb["elements"]}
        self.nodes, self.parts = {}, {}

        def visit(node, parent=None):
            bone = bones[node["uuid"]]
            name = bone["name"]
            assert not any(bone.get("rotation", []))
            origin = np.array(bone["origin"], dtype=float)
            self.nodes[name] = parent, origin
            direct = [cubes[c] for c in node["children"] if isinstance(c, str)]
            if direct:
                self.parts[name] = ConsolidatedPart(name, "", tuple(origin), direct)
            for child in node["children"]:
                if isinstance(child, dict):
                    visit(child, name)

        for node in bb["outliner"]:
            visit(node)
        # Rigid children inherit exactly the parent's transform. Keep independent
        # pivots only for tracks the trial actually plays.
        clips = ("idle", "walk", "slash", "skill_1", "blade_storm", "divine_judgment", "hurt", "death")
        moving = {name for clip in clips for name, _ in self.clips[clip][1]}
        for name in reversed(self.nodes):
            parent, _ = self.nodes[name]
            if name in self.parts and name not in moving and parent in self.parts:
                self.parts[parent].cubes.extend(self.parts.pop(name).cubes)
        assert sum(len(p.cubes) for p in self.parts.values()) == len(cubes)

    def export(self, assets):
        (assets / "textures/entity/boss_dp/master_samurai.png").write_bytes(
            (SOURCE / "muramasa.png").read_bytes()
        )
        for name, part in self.parts.items():
            model = build_part_model_json(part, "master_samurai", 256, 256)
            assert model["elements"], name
            key = f"boss/master_samurai/v4_{name}"
            item = {"model": {"type": "minecraft:model", "model": "trip_monogatari:" + key}}
            for folder, data in [("models", model), ("items", item)]:
                (assets / folder / (key + ".json")).write_text(json.dumps(data))

    def pose(self, clip, frame, duration):
        length, anim = self.clips[clip]
        time = length * frame / duration
        # Put the slash contact key on gameplay tick 16 instead of tick 12.
        if clip == "slash":
            time = np.interp(frame, (0, 12, 16, 22), (0, 0.55, 0.75, 1.4))
        transforms = {None: (np.eye(3), np.zeros(3))}
        for name, (parent, origin) in self.nodes.items():
            basis, shift = transforms[parent]
            angles = sample(anim, name, "rotation", time)
            if clip == "divine_judgment":
                # Raise the sword across the chest for the entire parry window.
                guard = {
                    "arm_right": (54, -22, 36),
                    "forearm_right": (38, -26, 10),
                    "holy_blade": (-25, 12, 48),
                    "arm_left": (55, 20, -22),
                }
                if name in guard:
                    angles = np.array(guard[name]) * min(frame / 16, 1)
            elif clip == "skill_1":
                # Draw from the hip, release at the first dash step.
                draw = {
                    "torso": ((12, -38, 0), (24, 32, 0)),
                    "arm_right": ((10, -55, 14), (58, 64, -12)),
                    "holy_blade": ((-12, -30, 60), (0, 48, 74)),
                }
                if name in draw:
                    ready, strike = map(np.array, draw[name])
                    mix = np.clip((frame - 14) / 2, 0, 1)
                    angles = ((1 - mix) * ready + mix * strike) * min(frame / 12, 1)
            offset = sample(anim, name, "position", time)
            if clip == "blade_storm" and name in ("halo_group", "halo_ring"):
                basis, shift = transforms[None]
            pivot = basis @ (origin + offset) + shift
            rot = basis @ rotation(angles)
            transforms[name] = rot, pivot - rot @ origin
            if name not in self.parts:
                continue
            # Blockbench faces -Z, local Minecraft forward is +Z at yaw 0.
            flip = np.diag([-1.0, 1.0, -1.0])
            pos = flip @ pivot / 16
            if clip == "blade_storm" and name.startswith("sword_"):
                index = int(name[-2:]) - 1
                weight = min(1, frame / 20, (48 - frame) / 7)
                target = np.array([LANES[index], 1.1, flight(index, frame)])
                pos = (1 - weight) * pos + weight * target
            matrix = np.eye(4)
            matrix[:3, :3] = flip @ rot @ flip * self.parts[name].part_scale
            matrix[:3, 3] = pos
            yield name, "[" + ",".join(f"{x:.5f}f" for x in matrix.flat) + "]"
