"""One 4.8 s loop for the Blockbench editor and the interpolated trial displays."""

import copy
import math
import uuid

from math import sin, cos, pi
import numpy as np

FRAMES = 24
CLIP = "elemental_drift"
# Lift, sweep, trailing edge flex, halo roll, halo heave, phase delay.
PROFILES = {
    "eternal_flame": (9, 9, 11, 16, 1.5, 0.62),
    "ignis_warden": (0, 0, 0, 6, 1, 0.7),
    "nymara": (7, 10, 8, 7, 2.2, 1.35),
    "tideborn_warden": (6, 7, 0, 11, 1.4, 0.85),
    "zephyra": (12, 12, 14, 14, 1.8, 0.83),
    "gale_sentinel": (9, 9, 11, 10, 1.2, 0.95),
    "terrava": (4, 6, 0, 5, 0.9, 0.82),
    "rootwarden": (3, 4, 0, 4, 0.7, 1.0),
}


def uid(key):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "trip/flight/" + key))


def role_for(name, x):
    if name == "glow_halo":
        return "halo"
    if name.startswith(("wing_", "fin_", "arm_")):
        side = "_l" if x < 0 else "_r"
        if name.startswith("arm_"):
            return "arm" + side
        if name.endswith(("_lower", "_tip")) or name.startswith("fin_lower_"):
            return "tip" + side
        return "wing" + side


def moving(role):
    return role == "halo" or role.startswith(("wing_", "tip_"))


def local(meta, role, phase, pose=0):
    """Euler angles and displacement in model coordinates. The return stroke lags the lift."""
    lift, sweep, bend, roll, height, lag = PROFILES[meta.entity_id]
    t = 2 * pi * phase
    wave = t * (2 if meta.element in ("air", "fire") else 1)
    if meta.element == "fire":
        wave += 0.27 * sin(t) + 0.18 * sin(2 * t)
    if meta.element == "air":
        wave += 0.2 * sin(t - 0.45)
    if role == "halo":
        return (
            (
                4 * sin(t + 0.6),
                6 * cos(t + 0.4),
                roll * (sin(t - 0.7) + 0.22 * sin(2 * t)) + (0, 5, 18)[pose],
            ),
            (0, height * sin(t + 0.45) + (0, 0.45, 1.8)[pose], 0.65 * cos(t)),
        )
    side = -1 if role.endswith("_l") else 1
    wave += side * 0.08
    if role.startswith("tip_"):
        # The two sets of water fins have separate attachment points.
        if meta.entity_id == "nymara":
            return (
                (2 * cos(wave), -side * sweep * cos(wave - lag), side * bend * sin(wave - lag)),
                (0, 0, 0),
            )
        return (
            (2 * sin(wave), side * 0.6 * bend * sin(wave - lag), side * bend * sin(wave - lag)),
            (0, 0, 0),
        )
    flare = (0, 0.35, 1.15)[pose] * lift
    return (
        (
            2.5 * sin(wave - 0.5),
            -side * sweep * cos(wave),
            side * (lift * (sin(wave) + 0.14 * sin(2 * wave - 0.4)) + flare),
        ),
        (0, 0, 0),
    )


def quat(angles):
    a, b, c = np.radians(angles) * 0.5
    return np.array(
        [
            sin(a) * cos(b) * cos(c) - cos(a) * sin(b) * sin(c),
            cos(a) * sin(b) * cos(c) + sin(a) * cos(b) * sin(c),
            cos(a) * cos(b) * sin(c) - sin(a) * sin(b) * cos(c),
            cos(a) * cos(b) * cos(c) + sin(a) * sin(b) * sin(c),
        ]
    )


def compose(q, r):
    return np.r_[q[3] * r[:3] + r[3] * q[:3] + np.cross(q[:3], r[:3]), q[3] * r[3] - q[:3] @ r[:3]]


def rotate(q, v):
    return v + 2 * np.cross(q[:3], np.cross(q[:3], v) + q[3] * v)


def transform(meta, role, pivots, phase, pose=0):
    angles, offset = local(meta, role, phase, pose)
    q = quat(angles)
    center = np.array(pivots[role]) + offset
    if role.startswith("tip_") and meta.entity_id != "nymara":
        parent = "wing_" + role[-1]
        base = np.array(pivots[parent])
        outer = quat(local(meta, parent, phase, pose)[0])
        center = base + rotate(outer, center - base)
        q = compose(outer, q)
    return q * [-1, 1, -1, 1], center * [-1, 1, -1] / 16


def taper(bb, groups, meta):
    """Replace blunt caps with a faceted wedge. The last diamond has a vertex along the shaft."""
    elems = {e["uuid"]: e for e in bb["elements"]}
    options = {
        "terrava": (("relief_bough",), [6, 45, 4]),
        "rootwarden": (("relief_frond",), [16, 49, 3]),
        "tideborn_warden": (("relief_swell", "relief_curl", "relief_breaker"), [10, 47, 4]),
    }

    def visit(node):
        bone = groups[node["uuid"]]
        for c in node["children"].copy():
            if isinstance(c, dict):
                visit(c)
                continue
            e = elems[c]
            name = e["name"]
            if not (name.startswith("relief_") and ("_tip_" in name or "_barb_" in name)):
                continue
            if not name.startswith(
                (
                    "relief_primary",
                    "relief_surf",
                    "relief_tide",
                    "relief_phoenix",
                    "relief_fluke",
                    "relief_flame",
                    "relief_flare",
                    "relief_flight",
                    "relief_underwing",
                    "relief_sleeve",
                    "relief_bough",
                    "relief_swell",
                    "relief_curl",
                    "relief_breaker",
                    "relief_bracer",
                    "relief_epaulet",
                )
            ):
                continue
            center = np.array(e["origin"])
            direction = np.sign(center[0])
            angle = e["rotation"][2]
            axis = direction * np.array([cos(math.radians(angle)), sin(math.radians(angle)), 0.0])
            length, h, d = np.subtract(e["to"], e["from"])
            # Narrow in two solid stages, ending in an oblique cut rather than a flat face.
            start = center - axis * length / 2
            for i, (at, w, thick, depth, tilt) in enumerate(
                (
                    (0.34, 0.68 * length, h, d, angle),
                    (0.79, 0.42 * length, 0.67 * h, 0.79 * d, angle),
                    (1.02, h * 0.49, h * 0.49, 0.5 * d, (angle + 90) % 90 - 45),
                )
            ):
                part = copy.deepcopy(e) if i else e
                origin = start + at * length * axis
                # The diagonal end overlaps the stem along its centreline.
                size = np.array([w, thick, depth])
                part.update(origin=origin.round(4).tolist(), rotation=[0, 0, float(tilt)])
                part["from"] = (origin - size / 2).round(4).tolist()
                part["to"] = (origin + size / 2).round(4).tolist()
                if i:
                    part["name"] = name + f"_point{i}"
                    part["uuid"] = uid(meta.entity_id + "/" + part["name"])
                    bb["elements"].append(part)
                    node["children"].append(part["uuid"])
        if meta.entity_id in options:
            prefixes, pivot = options[meta.entity_id]
            for side in (-1, 1):
                chosen = [
                    c
                    for c in node["children"]
                    if isinstance(c, str)
                    and c in elems
                    and elems[c]["name"].startswith(prefixes)
                    and elems[c]["origin"][0] * side > 0
                ]
                if not chosen:
                    continue
                names = [elems[c]["name"] + "_point" for c in chosen]
                chosen += [e["uuid"] for e in bb["elements"] if e["name"].startswith(tuple(names))]
                label = "wing_leaf_" + ("l" if side < 0 else "r")
                key = uid(meta.entity_id + "/" + label)
                new = dict(
                    bone, name=label, uuid=key, origin=[side * pivot[0], *pivot[1:]], rotation=[0, 0, 0]
                )
                bb["groups"].append(new)
                groups[key] = new
                node["children"] = [c for c in node["children"] if c not in chosen]
                node["children"].append(dict(uuid=key, children=chosen))

    visit(bb["outliner"][0])


def prepare(bb, meta):
    groups = {g["uuid"]: g for g in bb["groups"]}
    old = next((a for a in bb["animations"] if a["name"] == CLIP), None)
    if old is None:
        taper(bb, groups, meta)
    tracks = {}
    for key, g in groups.items():
        role = role_for(g["name"], g["origin"][0])
        if not role or not moving(role) or g["name"].endswith("_mid"):
            continue
        frames = []
        for i in range(FRAMES + 1):
            for channel, values in zip(("rotation", "position"), local(meta, role, (i % FRAMES) / FRAMES)):
                if channel == "position" and role != "halo":
                    continue
                frames.append(
                    dict(
                        uuid=uid(f"{key}/{channel}/{i}"),
                        time=i / 5,
                        channel=channel,
                        interpolation="linear",
                        color=-1,
                        data_points=[dict(zip("xyz", [f"{v:.5f}" for v in values]))],
                    )
                )
        tracks[key] = dict(name=g["name"], type="bone", keyframes=frames)
    clip = dict(
        name=CLIP,
        uuid=uid(meta.entity_id),
        loop="loop",
        override=False,
        length=FRAMES / 5,
        snapping=20,
        animators=tracks,
    )
    if old == clip:
        return False
    if old:
        bb["animations"].remove(old)
    bb["animations"].append(clip)
    return True


def vector(arr):
    return "[" + ",".join(f"{v:.6f}f" for v in arr) + "]"


def bake(entities, parts, emit, base, owner):
    lines = [
        "scoreboard players operation #se_uid tm.se_uid = @s tm.se_uid",
        "scoreboard players add @s tm.se_frame 1",
        f"execute if score @s tm.se_frame matches {FRAMES}.. run scoreboard players set @s tm.se_frame 0",
    ]
    for m in entities:
        name = m.entity_id
        pivots = {p.role: p.pivot for p in parts[name] if moving(p.role)}
        for pose in range(3):
            dest = f"{name}/drift_{pose}"
            lines.append(
                f"execute if entity @s[tag=tm.se_id.{name}] if score @s tm.se_pose matches {pose} run function {base}/{dest}"
            )
            commands = []
            for i in range(FRAMES):
                for role in pivots:
                    q, t = transform(m, role, pivots, i / FRAMES, pose)
                    commands.append(
                        f"execute if score @s tm.se_frame matches {i} as @e[type=minecraft:item_display,tag=tm.se_role.{role},distance=..0.1] {owner} run data merge entity @s {{start_interpolation:0,transformation:{{left_rotation:{vector(q)},translation:{vector(t)}}}}}"
                    )
            emit(dest, commands)
    emit("drift", lines)
