"""Build 9 original V5 World Boss VFX prop studies (Void Worm, Tremorzilla, Hullbreaker) as Blockbench 5 projects."""

from __future__ import annotations

import base64
import io
import json
import math
from pathlib import Path
import random
import uuid

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
MODELS_VFX = ROOT / "models/vfx"

PALETTES: dict[str, list[str]] = {
    "void_worm": [
        "120c24", "241642", "3c2368", "593191",
        "7a3fb5", "b44ee6", "f28cff", "fff0ff",
        "2bc4d9", "82f7ff", "1d1930", "4e4268",
    ],
    "tremorzilla": [
        "171c22", "29313a", "404b54", "5a6770",
        "0f5c6e", "14a3b8", "4bf0d8", "bafff4",
        "74e639", "d7ff99", "2b2421", "69584a",
    ],
    "hullbreaker": [
        "0c1a26", "123142", "195366", "237a8c",
        "35b5bf", "7cf2eb", "d8fffd", "4d3a2b",
        "73563f", "9e7957", "2f7d47", "79e083",
    ],
}


def uid(path: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "trip/v5/world/" + path))


def make_atlas(boss: str, palette: list[str] | None = None) -> str:
    rng = random.Random(boss)
    atlas = Image.new("RGB", (64, 64))
    for i, color in enumerate(PALETTES[boss] if palette is None else palette):
        rgb = bytes.fromhex(color)
        for x in range(16):
            for y in range(16):
                d = rng.choice((-10, -5, 0, 0, 0, 5, 10)) + (8 if y == 0 else -7 if y == 15 else 0)
                atlas.putpixel(
                    (16 * (i % 4) + x, 16 * (i // 4) + y),
                    tuple(max(0, min(255, c + d)) for c in rgb),
                )
    buf = io.BytesIO()
    atlas.save(buf, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


class Prop:
    def __init__(self, boss: str, name: str):
        self.boss = boss
        self.name = name
        self.parts: list[dict] = []
        self.bones: dict[str, list[str]] = {}
        self.keys: dict[str, list[dict]] = {}

    def box(self, bone: str, xyz: tuple[float, float, float], size: tuple[float, float, float], color: int, angle: float = 0) -> None:
        self.bones.setdefault(bone, [])
        key = uid(f"{self.boss}/{self.name}/{bone}/{len(self.parts)}")
        self.bones[bone].append(key)
        u, v = 16 * (color % 4), 16 * (color // 4)
        w, h, d = size
        faces = {}
        for side in ("north", "south", "east", "west", "up", "down"):
            a, b = (w, h) if side in ("north", "south") else (d, h) if side in ("east", "west") else (w, d)
            faces[side] = {"uv": [u, v, u + max(1, min(round(a), 16)), v + max(1, min(round(b), 16))], "texture": 0}
        self.parts.append(
            {
                "name": f"{bone}_{len(self.parts)}",
                "type": "cube",
                "uuid": key,
                "origin": list(xyz),
                "rotation": [0, angle, 0],
                "box_uv": False,
                "faces": faces,
                "visibility": True,
                "export": True,
                "autouv": 0,
                **{k: [a + s * b / 2 for a, b in zip(xyz, size)] for k, s in (("from", -1), ("to", 1))},
            }
        )

    def track(self, bone: str, channel: str, samples: list[tuple[int, tuple[float, float, float]]], interpolation: str = "linear") -> None:
        keys = self.keys.setdefault(bone, [])
        for tick, values in samples:
            keys.append(
                {
                    "channel": channel,
                    "time": tick / 20,
                    "interpolation": interpolation,
                    "uuid": uid(f"{self.boss}/{self.name}/{bone}/key/{len(keys)}"),
                    "data_points": [{a: str(v) for a, v in zip("xyz", values)}],
                }
            )

    def save(self, length: int, loop: bool = False, *, palette: list[str] | None = None) -> None:
        groups, outline, animators = [], [], {}
        for name, children in self.bones.items():
            key = uid(f"{self.boss}/{self.name}/{name}")
            groups.append(
                {"uuid": key, "name": name, "origin": [0, 0, 0], "rotation": [0, 0, 0], "visibility": True, "export": True, "isOpen": True}
            )
            outline.append({"uuid": key, "children": children})
            if name in self.keys:
                animators[key] = {"name": name, "type": "bone", "keyframes": self.keys[name]}
        assert self.keys.keys() <= self.bones.keys()
        model = {
            "meta": {"format_version": "5.0", "model_format": "free", "box_uv": False},
            "name": self.name,
            "model_identifier": self.name,
            "resolution": {"width": 64, "height": 64},
            "elements": self.parts,
            "groups": groups,
            "outliner": outline,
            "animations": [
                {
                    "name": self.name,
                    "uuid": uid(f"{self.boss}/{self.name}/anim"),
                    "loop": "loop" if loop else "once",
                    "length": length / 20,
                    "snapping": 20,
                    "animators": animators,
                }
            ],
            "textures": [
                {
                    "name": f"{self.boss}_atlas.png",
                    "uuid": uid(f"{self.boss}/{self.name}/atlas"),
                    "id": "0",
                    "width": 64,
                    "height": 64,
                    "uv_width": 64,
                    "uv_height": 64,
                    "internal": True,
                    "saved": False,
                    "source": make_atlas(self.boss, palette),
                }
            ],
        }
        dest = MODELS_VFX / self.boss
        dest.mkdir(parents=True, exist_ok=True)
        (dest / f"{self.name}.bbmodel").write_text(json.dumps(model, separators=(",", ":")) + "\n", encoding="utf-8")


def radial(p: Prop, bone: str, radius: float, a: float, y: float, size: tuple[float, float, float], color: int, offset: float = 0) -> None:
    theta = math.radians(a)
    x = radius * math.sin(theta) + offset * math.cos(theta)
    z = radius * math.cos(theta) - offset * math.sin(theta)
    turns = round(a / 90)
    if turns % 2:
        size = (size[2], size[1], size[0])
    p.box(bone, (round(x, 5), y, round(z, 5)), size, color, a - 90 * turns)


def ring(p: Prop, bone: str, radius: float, y: float, depth: float, height: float, colors: list[int], count: int = 16) -> None:
    step = 360 / count
    for i in range(count):
        radial(p, bone, radius, i * step, y, (2 * radius * math.tan(math.pi / count), height, depth), colors[i % len(colors)])


def build_void_worm() -> None:
    # 1. void_rift_ring (40t): contracting rift corona with 4 converging shards.
    p = Prop("void_worm", "void_rift_ring")
    ring(p, "outer_ring", 13.0, 1.0, 2.0, 1.5, [1, 3, 5, 3])
    ring(p, "outer_ring", 11.5, 2.5, 1.0, 1.0, [6, 9, 5, 9])
    p.track("outer_ring", "rotation", [(0, (0, 0, 0)), (20, (0, 90, 0)), (40, (0, 240, 0))])
    p.track("outer_ring", "scale", [(0, (1.1, 1.0, 1.1)), (28, (0.52, 1.4, 0.52)), (40, (0.28, 2.2, 0.28))])
    for i in range(4):
        bone = f"shard_{i}"
        ang = i * 90 + 45
        radial(p, bone, 12.0, ang, 4.0, (2.5, 5.0, 2.0), 5 if i % 2 else 9)
        tx, tz = -6.0 * math.sin(math.radians(ang)), -6.0 * math.cos(math.radians(ang))
        p.track(bone, "position", [(0, (0, 0, 0)), (24, (tx * 0.4, 2.0, tz * 0.4)), (40, (tx, -2.0, tz))], "catmullrom")
    p.save(40)

    # 2. void_portal_gate (36t): vertical warped portal ring with inner fangs.
    p = Prop("void_worm", "void_portal_gate")
    for side in (-1, 1):
        p.box("frame", (side * 10, 12, 0), (3.0, 20.0, 4.0), 1)
        p.box("frame", (side * 8.5, 12, 0), (1.5, 16.0, 5.0), 5)
        for fy in (6, 12, 18):
            p.box("fangs", (side * 6.5, fy, 0), (3.0, 1.5, 2.0), 7)
    p.box("frame", (0, 22, 0), (20.0, 3.0, 4.0), 2)
    p.box("frame", (0, 1.5, 0), (20.0, 3.0, 4.0), 0)
    p.box("core", (0, 12, 0), (13.0, 17.0, 1.0), 4)
    p.box("core", (0, 12, 0), (8.0, 12.0, 1.5), 9)
    p.track("core", "scale", [(0, (0.05, 0.05, 1.0)), (10, (1.0, 1.0, 1.0)), (26, (1.05, 1.05, 1.0)), (36, (0.05, 0.05, 1.0))])
    p.track("fangs", "position", [(0, (0, 0, 0)), (18, (0, 0.5, 0)), (24, (0, -0.5, 0)), (36, (0, 0, 0))])
    p.save(36)

    # 3. void_stitch_anchor (32t): hovering needle pylon & glowing thread.
    p = Prop("void_worm", "void_stitch_anchor")
    p.box("needle", (0, 8, 0), (2.5, 14.0, 2.5), 10)
    p.box("needle", (0, 16, 0), (4.0, 3.0, 4.0), 6)
    p.box("needle", (0, 1, 0), (6.0, 2.0, 6.0), 1)
    p.box("thread", (0, 14, 0), (1.2, 1.2, 18.0), 9)
    p.box("thread", (0, 14, 0), (18.0, 1.2, 1.2), 6)
    p.track("needle", "position", [(0, (0, -6, 0)), (10, (0, 1, 0)), (26, (0, 1.5, 0)), (32, (0, -4, 0))])
    p.track("thread", "rotation", [(0, (0, 0, 0)), (16, (0, 90, 0)), (32, (0, 180, 0))])
    p.save(32)


def build_tremorzilla() -> None:
    # 4. tremor_spine_pillar (36t): basalt base + erupting fission crystal spire.
    p = Prop("tremorzilla", "tremor_spine_pillar")
    p.box("base", (0, 2, 0), (10.0, 4.0, 10.0), 1)
    p.box("base", (0, 4.5, 0), (7.0, 2.5, 7.0), 2)
    p.box("crystal", (0, 11, 0), (4.0, 14.0, 4.0), 6)
    p.box("crystal", (0, 18.5, 0), (2.0, 4.0, 2.0), 7)
    p.box("crystal", (3.2, 8.5, 0), (2.0, 6.0, 2.0), 5, 22.5)
    p.box("crystal", (-3.2, 8.5, 0), (2.0, 6.0, 2.0), 9, -22.5)
    p.track("crystal", "scale", [(0, (1.0, 0.05, 1.0)), (10, (1.0, 1.0, 1.0)), (22, (1.2, 1.35, 1.2)), (36, (1.0, 0.1, 1.0))])
    p.track("base", "scale", [(0, (0.3, 0.1, 0.3)), (10, (1.0, 1.0, 1.0)), (36, (0.4, 0.2, 0.4))])
    p.save(36)

    # 5. tremor_fault_slab (32t): upturned basalt plates framing a glowing fissure seam.
    p = Prop("tremorzilla", "tremor_fault_slab")
    for side in (-1, 1):
        p.box("slab", (side * 5.0, 5.0, 0), (4.0, 10.0, 14.0), 1 if side < 0 else 2, side * 22.5)
    p.box("fissure", (0, 1.5, 0), (2.8, 2.0, 16.0), 6)
    p.box("fissure", (0, 3.0, 0), (1.4, 3.0, 14.0), 7)
    p.track("slab", "position", [(0, (0, -6, 0)), (8, (0, 0, 0)), (24, (0, 1.0, 0)), (32, (0, -5, 0))])
    p.track("fissure", "scale", [(0, (0.2, 0.1, 1.0)), (8, (1.0, 1.2, 1.0)), (18, (1.4, 2.2, 1.0)), (32, (0.1, 0.1, 1.0))])
    p.save(32)

    # 6. tremor_reactor_orb (36t): nuclear core with two counter-rotating gyro rings.
    p = Prop("tremorzilla", "tremor_reactor_orb")
    p.box("core", (0, 0, 0), (8.0, 8.0, 8.0), 6)
    p.box("core", (0, 0, 0), (6.0, 10.0, 6.0), 7)
    p.box("core", (0, 0, 0), (10.0, 5.0, 5.0), 9)
    ring(p, "ring_a", 10.5, 0.0, 1.5, 1.5, [2, 5, 6, 5], count=8)
    ring(p, "ring_b", 13.0, 0.0, 1.5, 2.0, [1, 8, 9, 8], count=16)
    p.track("core", "scale", [(0, (0.85, 0.85, 0.85)), (18, (1.25, 1.25, 1.25)), (36, (0.85, 0.85, 0.85))])
    p.track("ring_a", "rotation", [(0, (0, 0, 0)), (18, (90, 180, 0)), (36, (180, 360, 0))])
    p.track("ring_b", "rotation", [(0, (0, 0, 0)), (18, (-90, -180, 0)), (36, (-180, -360, 0))])
    p.save(36)


def build_hullbreaker() -> None:
    # 7. hull_maelstrom_funnel (44t): tiered spinning abyssal vortex funnel.
    p = Prop("hullbreaker", "hull_maelstrom_funnel")
    ring(p, "funnel_low", 5.5, 2.0, 2.0, 2.0, [1, 3, 4, 2], count=8)
    ring(p, "funnel_mid", 9.0, 7.0, 2.5, 2.5, [2, 4, 5, 3], count=16)
    ring(p, "funnel_top", 12.5, 12.0, 3.0, 2.5, [3, 5, 6, 4], count=16)
    p.track("funnel_low", "rotation", [(0, (0, 0, 0)), (22, (0, 270, 0)), (44, (0, 540, 0))])
    p.track("funnel_mid", "rotation", [(0, (0, 0, 0)), (22, (0, 180, 0)), (44, (0, 360, 0))])
    p.track("funnel_top", "rotation", [(0, (0, 0, 0)), (22, (0, 120, 0)), (44, (0, 240, 0))])
    p.track("funnel_low", "scale", [(0, (0.3, 0.2, 0.3)), (12, (1.0, 1.0, 1.0)), (36, (1.0, 1.0, 1.0)), (44, (0.2, 0.2, 0.2))])
    p.save(44)

    # 8. hull_bubble_bell (36t loop): bioluminescent safe air-bubble bell dome.
    p = Prop("hullbreaker", "hull_bubble_bell")
    ring(p, "dome", 12.0, 1.0, 1.5, 2.0, [4, 5, 6, 5], count=16)
    ring(p, "dome", 10.5, 8.0, 1.2, 1.5, [5, 6, 4, 6], count=16)
    ring(p, "dome", 7.0, 14.0, 1.5, 1.5, [6, 5], count=8)
    for i in range(4):
        ang = i * 90 + 45
        radial(p, "bubbles", 8.5, ang, 4.0 + (i % 2) * 3.0, (2.0, 2.0, 2.0), 6 if i % 2 else 5)
    p.track("bubbles", "position", [(0, (0, 0, 0)), (18, (0, 3.0, 0)), (36, (0, 0, 0))], "catmullrom")
    p.track("dome", "rotation", [(0, (0, 0, 0)), (36, (0, 360, 0))])
    p.save(36, loop=True)

    # 9. hull_wreck_beam (30t): splintered shipwreck keel archway + glowing kelp.
    p = Prop("hullbreaker", "hull_wreck_beam")
    for side in (-1, 1):
        p.box("keel", (side * 8.0, 8.0, 0), (3.0, 16.0, 4.0), 7)
        p.box("keel", (side * 6.5, 14.0, 0), (3.0, 4.0, 3.0), 8, side * 22.5)
        p.box("kelp_glow", (side * 5.2, 6.0, 0), (1.2, 10.0, 1.2), 11)
        p.box("kelp_glow", (side * 5.2, 12.0, 0), (1.5, 2.0, 1.5), 10)
    p.box("keel", (0, 16.0, 0), (16.0, 3.0, 4.0), 9)
    p.box("keel", (0, 1.0, 0), (18.0, 2.0, 6.0), 7)
    p.track("keel", "position", [(0, (0, -8, 0)), (10, (0, 0, 0)), (24, (0, 0, 0)), (30, (0, -6, 0))])
    p.track("kelp_glow", "position", [(0, (0, 0, 0)), (15, (0, 1.2, 0)), (30, (0, 0, 0))], "catmullrom")
    p.save(30)


if __name__ == "__main__":
    build_void_worm()
    build_tremorzilla()
    build_hullbreaker()
    print("Built 9 editable V5 World Boss VFX props under models/vfx/{void_worm,tremorzilla,hullbreaker}/")
