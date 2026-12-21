"""Bounded rig compiler. Identify bones by UUID (some names repeat in long tails)."""

import json
from collections import defaultdict
import numpy as np
from build_datapack_boss_rigs import ConsolidatedPart, build_part_model_json
from shogun_motion import ITEM_SPRITES, rotation, sample, tracks
from pathlib import Path
from boss_studio import decode
from v4_ai import ROTATIONS, SUMMON
from v4_clips import attach
from v4_world_clips import WORM_PARTS


def compile_tracks(clip):
    # Keep only transform channels. Particle effect cues belong to the encounter clock.
    filtered = {}
    for key, group in clip["animators"].items():
        frames = [k for k in group["keyframes"] if k["channel"] in ("position", "rotation", "scale")]
        if frames:
            filtered[key] = dict(name=key, keyframes=frames)
    return tracks(dict(animators=filtered))


class BossRig:
    def __init__(self, name):
        self.name = name
        source = Path(__file__).resolve().parents[1] / "models/bosses"
        model = json.loads((source / f"{name}.bbmodel").read_bytes())
        # The checked-in Blockbench files include the playable clips. Refresh
        # those from the timing tables without accumulating duplicate tracks.
        generated = {move.id for move in ROTATIONS[name]}
        if name == "witch_kaidaia":
            generated.add(SUMMON.id)
        model["animations"] = [a for a in model["animations"] if a["name"] not in generated]
        original = len(model["animations"])
        self.model = attach(model, name)
        self.skill_names = {clip["name"] for clip in model["animations"][original:]}
        self.texture = decode(model["textures"][0])
        bones = {g["uuid"]: g for g in model["groups"]}
        cubes = {e["uuid"]: e for e in model["elements"] if e.get("type", "cube") == "cube"}
        self.clips = {
            a["name"]: (a["length"], compile_tracks(a))
            for a in model["animations"]
            if a["name"] in ("idle", "walk", "v4_signature", "hurt") or a["name"] in self.skill_names
        }
        self.nodes = {}
        direct = defaultdict(list)

        def scan(node, parent):
            uid = node["uuid"]
            self.nodes[uid] = (parent, np.array(bones[uid]["origin"], dtype=float))
            for child in node["children"]:
                if isinstance(child, dict):
                    scan(child, uid)
                elif child in cubes:
                    direct[uid].append(cubes[child])

        root = model["outliner"][0]
        scan(root, None)
        # Mandatory tracks survive the budget; use remaining slots for walking,
        # breathing, and moving limbs carrying the greatest volume.
        score = defaultdict(float)
        for clip, (_, data) in self.clips.items():
            if clip in self.skill_names:
                continue
            for uid, channel in data:
                score[uid] += {"v4_signature": 1000, "walk": 10, "idle": 5, "hurt": 1}[clip]
        for uid in self.nodes:
            score[uid] += min(4, len(direct.get(uid, ())) * 0.5)
        score[root["uuid"]] = 2000
        chosen = set(sorted(self.nodes, key=score.get, reverse=True)[:18])
        if name == "void_worm":
            chosen = {uid for uid, b in bones.items() if b["name"] in WORM_PARTS}
            assert len(chosen) == 18
        grouped = defaultdict(list)
        for uid, elements in direct.items():
            owner = uid
            while owner not in chosen:
                owner = self.nodes[owner][0]
            grouped[owner].extend(elements)
        self.parts = {
            k: ConsolidatedPart(f"v4_{i}", "", tuple(self.nodes[k][1]), elements)
            for i, (k, elements) in enumerate(grouped.items())
            if elements
        }
        assert sum(len(p.cubes) for p in self.parts.values()) == len(cubes)
        self.models = {}
        for p in self.parts.values():
            self.models[p.part_name] = build_part_model_json(
                p, name, *self.texture.size, texture_dir=ITEM_SPRITES
            )

    def export(self, assets):
        folder = assets / "textures" / ITEM_SPRITES
        folder.mkdir(parents=True, exist_ok=True)
        self.texture.save(folder / f"{self.name}.png")
        for part, model in self.models.items():
            path = f"boss/{self.name}/{part}"
            item = {"model": {"type": "minecraft:model", "model": "trip_monogatari:" + path}}
            for directory, data in [("items", item), ("models", model)]:
                (assets / directory / (path + ".json")).write_text(json.dumps(data, separators=(",", ":")))

    def pose(self, clip, fraction):
        length, anim = self.clips[clip]
        t = length * fraction
        transforms = {None: (np.eye(3), np.zeros(3))}
        flip = np.diag([-1.0, 1.0, -1.0])
        for uid, (parent, origin) in self.nodes.items():
            basis, shift = transforms[parent]
            pivot = basis @ (origin + sample(anim, uid, "position", t)) + shift
            axes = basis @ rotation(sample(anim, uid, "rotation", t))
            if (uid, "scale") in anim:
                axes = axes @ np.diag(sample(anim, uid, "scale", t))
            transforms[uid] = (axes, pivot - axes @ origin)
            if uid in self.parts:
                part = self.parts[uid]
                m = np.eye(4)
                m[:3, :3] = flip @ axes @ flip * part.part_scale
                m[:3, 3] = flip @ pivot / 16
                assert np.isfinite(m).all()
                yield part.part_name, "[" + ",".join(f"{x:.5f}f" for x in m.flat) + "]"
