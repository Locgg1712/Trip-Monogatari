"""Add relief to the original eight trial models. Preserve front UVs, rig IDs and animation clips."""

import base64
import io
import math
import uuid

from PIL import Image, ImageDraw

if __package__:
    from . import spirit_wings
else:
    import spirit_wings

# Torso thickness, horizontal offset of the halo from the spine, and forward reach.
PROFILES = {
    "eternal_flame": (1.45, 11, 0),
    "ignis_warden": (1.47, 12, 6),
    "nymara": (1.7, 6, 0),
    "tideborn_warden": (1.65, 11, 5),
    "zephyra": (1.65, 10, 5),
    "gale_sentinel": (1.63, 11, 5),
    "terrava": (1.45, 12, 7),
    "rootwarden": (1.25, 13, 6),
}
PALETTES = {
    "fire": ("380e1a", "712129", "b73a14", "ef7017", "ffb638", "fff0ae"),
    "water": ("071a45", "0d367d", "125bc3", "2196ed", "58ddf5", "dcffff"),
    "air": ("112f48", "166472", "26a3a0", "73dbcc", "d4fff4", "ffffff"),
    "earth": ("221a1c", "49302a", "815031", "748d27", "a9e633", "e1ff92"),
}
# 8px runes for the dorsal armour, scaled independently of the original front atlas.
RUNES = {
    "fire": [16, 24, 44, 106, 203, 153, 90, 60],
    "water": [24, 36, 66, 129, 153, 165, 90, 60],
    "air": [0, 12, 114, 131, 124, 33, 30, 0],
    "earth": [24, 90, 165, 153, 90, 60, 24, 24],
}


def reserve(bb):
    """Reserve an unreferenced 32px square for stone, trim, light and a back crest."""
    texture = bb["textures"][0]
    im = Image.open(io.BytesIO(base64.b64decode(texture["source"].split(",")[1]))).convert("RGBA")
    used = Image.new("L", im.size)
    for obj in bb["elements"]:
        for face in obj["faces"].values():
            if face.get("texture") is None:
                continue
            a, b, c, d = face["uv"]
            used.paste(
                255,
                (math.floor(min(a, c)), math.floor(min(b, d)), math.ceil(max(a, c)), math.ceil(max(b, d))),
            )
    x, y = next(
        (x, y)
        for y in range(224, -1, -4)
        for x in range(224, -1, -4)
        if not used.crop((x, y, x + 32, y + 32)).getbbox()
    )
    return im, x, y


def save_tiles(bb, im):
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    bb["textures"][0]["source"] = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def tiles(bb, element):
    im, x, y = reserve(bb)
    pen = ImageDraw.Draw(im)
    colors = ["#" + c for c in PALETTES[element]]
    uv = {}
    for i, key in enumerate(("bark", "trim", "gem", "crest")):
        u = x + 16 * (i % 2)
        v = y + 16 * (i // 2)
        uv[key] = [u, v, u + 16, v + 16]
        start = [0, 1, 2, 0][i]
        for j in range(16):
            for k in range(16):
                edge = min(k, j, 15 - k, 15 - j)
                tone = 0 if edge == 0 else 1 if edge == 1 else 2
                if edge >= 2 and j < 5:
                    tone = 3
                if edge >= 3 and k in (4, 10) and (j + k) % 9 < 5:
                    tone = 1
                if key == "crest":
                    tone = 3 if edge == 1 else 1 if edge >= 2 else 0
                    if 4 <= j < 12 and 4 <= k < 12 and RUNES[element][j - 4] & (1 << (11 - k)):
                        tone = 5 if j < 8 else 4
                pen.point((u + k, v + j), fill=colors[tone + start])
    save_tiles(bb, im)
    return uv


def shape(bb, meta):
    if any(e["name"].startswith("relief_ring_") for e in bb["elements"]):
        return False
    n = meta.entity_id
    uv = {}
    bones = {g["uuid"]: g for g in bb["groups"]}
    nodes = {}
    owner = {}

    def index(node):
        group = bones[node["uuid"]]["name"]
        nodes[group] = node
        for sub in node["children"]:
            if isinstance(sub, str):
                owner[sub] = group
            else:
                index(sub)

    index(bb["outliner"][0])

    def add(label, center, size, material, angle=0, axis="x", joint="body"):
        key = str(uuid.uuid5(uuid.NAMESPACE_URL, "trip/spirits/" + n + "/" + label))
        rot = [0, 0, 0]
        rot["xyz".index(axis)] = angle
        e = dict(
            name="relief_" + label,
            type="cube",
            uuid=key,
            origin=center,
            rotation=rot,
            inflate=0,
            box_uv=False,
            rescale=False,
            autouv=0,
            locked=False,
            color=0,
        )
        e["from"] = [v - w / 2 for v, w in zip(center, size)]
        e["to"] = [v + w / 2 for v, w in zip(center, size)]
        e["faces"] = {
            side: {"uv": uv[material if side == "south" or material != "crest" else "trim"], "texture": 0}
            for side in ("north", "east", "south", "west", "up", "down")
        }
        bb["elements"].append(e)
        nodes[joint]["children"].append(key)

    if not any(e["name"] == "relief_mantle" for e in bb["elements"]):
        uv.update(tiles(bb, meta.element))
        body_relief(bb, meta, bones, owner, add)
    spirit_wings.prepare(bb, owner, nodes)
    atlas, x, y = reserve(bb)
    uv.update(spirit_wings.strips(atlas, x, y, meta.element))
    save_tiles(bb, atlas)
    spirit_wings.sculpt(bb, meta, add)
    return True


def body_relief(bb, meta, bones, owner, add):
    n = meta.entity_id
    depth, halo, reach = PROFILES[n]
    old_halo = next(g["origin"] for g in bones.values() if g["name"] == "glow_halo")

    # Deform connected pieces together. Angled planes are pivoted at the wing root,
    # while separate layers have distinct sweeps instead of being coplanar.
    def offsets(group, label, x, y):
        scale = 1.0
        shift = 0.0
        if group in (
            "body",
            "neck",
            "glow_core",
            "glow_heart",
            "lower_body",
            "lower_skirt",
            "lower_flame_upper",
            "lower_flame_mid",
        ):
            scale = depth
        if group in ("h_head", "glow_eyes", "glow_horns", "horns", "hair_flow", "crown_antlers", "glow_mane"):
            scale = 1.15
            shift = -1.25
        if group == "glow_halo":
            shift = halo - old_halo[2]
        if group.startswith(
            ("arm_", "forearm_", "hand_", "weapon_", "trident_", "glow_spear", "glow_trident")
        ):
            scale = 1.12
            if group.startswith(("arm_",)):
                shift = -reach * min(1, max(0, (46 - y) / 16))
            elif group.startswith("forearm_") and "hand" not in label:
                shift = -reach * 0.78
            else:
                shift = -reach
        if group.startswith(("shoulder_", "pauldron_")):
            scale = 1.6
            shift = max(0, abs(x) - 12) * 0.35
        if group.startswith(("rock_orbit", "boulder", "shard_", "glow_embers", "glow_droplet")):
            shift = (6 if x > 0 else -6) * (-1 if y < 29 else 1)
        if group.startswith(("glow_ribbon", "glow_wave", "ribbon_")):
            shift = -6 if "wave" in group or n == "nymara" else 6
        if group.startswith(("tail_", "vortex_", "lower_vortex", "glow_vortex", "glow_flame_spire")):
            if n == "nymara":
                shift = max(0, min(8, (29 - y) * 0.54))
                scale = 1.6
            elif n in ("zephyra", "gale_sentinel", "tideborn_warden"):
                shift = 3 * math.sin((y - 3) / 6)
            else:
                scale = 1.6
        return scale, shift

    for e in bb["elements"]:
        group = owner[e["uuid"]]
        label = e["name"]
        x, y, z = [(a + b) * 0.5 for a, b in zip(e["from"], e["to"])]
        scale, shift = offsets(group, label, x, y)
        if group == "glow_halo" and 0 < e["to"][2] - e["from"][2] < 2:
            # Edge-on, the tracery is transparent. Its gemstone settings should remain solid.
            half = 1.8 if "tablet" in label or "emerald" in label else 1.25
            e["from"][2], e["to"][2] = z - half, z + half
        if label.startswith(
            ("paul_fin_", "paul_gold_wing_", "mantle_leaves_", "shoulder_frond_", "skirt_leaf_")
        ) and not any(e["rotation"]):
            shift += max(0, abs(x) - 8) * 0.4
            e["origin"] = [x, y, z]
            e["rotation"][1] = -22.5 if x > 0 else 22.5
        if group.startswith(("wing_", "fin_")):
            # Plane normals fan towards the back. Fins use a wider second sweep.
            swept = abs(x) - 4
            sweep = 0.38 if n != "nymara" else 0.46
            shift = max(0, swept) * sweep
            if "back" in label or "layer2" in label:
                shift += 1.65
            if "front" in label:
                shift -= 0.65
            if not e["rotation"][0] and not e["rotation"][2]:
                e["origin"] = [x, y, z]
                e["rotation"][1] = (-1 if x > 0 else 1) * 22.5
                for field in ("from", "to"):
                    e[field][0] = round(x + (e[field][0] - x) / math.cos(math.pi / 8), 4)
        if group == "glow_halo":
            # Incline the whole ring. Keep each satellite in its local orbit.
            dy = y - old_halo[1]
            dz = z - old_halo[2]
            shift += dy * math.sin(math.pi / 8) + dz * (math.cos(math.pi / 8) - 1)
            delta = dy * (math.cos(math.pi / 8) - 1) - dz * math.sin(math.pi / 8)
            if not any(e["rotation"]):
                e["origin"] = [x, y, z]
                e["rotation"][0] = 22.5
            for field in ("from", "to", "origin"):
                e[field][1] = round(e[field][1] + delta, 4)
        for field in ("from", "to", "origin"):
            e[field][2] = round(scale * e[field][2] + shift, 4)
    for g in bones.values():
        x, y, z = g["origin"]
        scale, shift = offsets(g["name"], "", x, y)
        if g["name"].startswith(("wing_", "fin_")):
            shift = max(0, abs(x) - 4) * 0.38
        g["origin"][2] = round(scale * z + shift, 4)

    # Give the decorated weapon planes central ribs and a faceted cross-section.
    if n == "tideborn_warden":
        add("tine", [-16.2, 58, -7.8], [1.25, 21, 2.25], "trim", joint="glow_trident_head")
        add("tine_tip", [-16.2, 70, -7.8], [0.9, 6, 1.6], "gem", joint="glow_trident_head")
        add("pearl", [-16.2, 59.6, -7.8], [1.7, 3.7, 3.7], "gem", 45, joint="glow_trident_head")
    if n == "ignis_warden":
        add("blade_ridge", [-24.26, 58.06, -10.48], [0.9, 17, 3.2], "trim", 22.5, "z", "weapon_halberd")
        add("blade_jewel", [-20.05, 47.9, -10.48], [2, 3.6, 4], "gem", 45, "x", "weapon_halberd")
    if n == "rootwarden":
        for side in (-1, 1):
            add(
                "crown_leaf" + str(side),
                [side * 11.5, 71.2, 16.8],
                [2.2, 4.5, 3.5],
                "trim",
                -side * 45,
                "z",
                "glow_halo",
            )
            add("crown_bud" + str(side), [side * 16, 62.5, 13.2], [2, 3, 3], "gem", 45, "x", "glow_halo")

    # A tapered, articulated dorsal mantle ties the shoulders to the pelvis.
    bulky = n in ("rootwarden", "ignis_warden", "tideborn_warden")
    width = 13 if bulky else 9
    mid = 40 if n != "rootwarden" else 39
    back = 7 if n == "rootwarden" else 4
    add("mantle", [0, mid, back], [width, 13, 5], "bark")
    add("crest", [0, mid + 1, back + 3], [width - 1, width - 1, 2], "crest")
    add("keel", [0, mid - 7, back + 2], [width - 4, 7, 3], "trim", -22.5)
    for s in (-1, 1):

        def pair(label, x, y, z, w, h, d, mat, angle=0, axis="x"):
            add(label + str(s), [s * x, y, z], [w, h, d], mat, angle if axis == "x" else s * angle, axis)

        if meta.element == "fire":
            pair("sunblade", 5, 44, 7, 3, 11, 4, "trim", 22.5, "z")
            pair("plume", 4, 37, 10, 3, 13, 3, "gem" if n == "eternal_flame" else "trim", -22.5)
            pair("ember", 3, 29, 13, 2, 7, 2, "gem", -22.5)
        elif meta.element == "water":
            pair("gill", 5, 42, 6, 3, 9, 6, "trim", -22.5, "y")
            pair("fin", 5, 35, 10, 2, 13, 4, "trim", -45)
            pair("foam", 6, 29, 15, 1.5, 7, 3, "gem", -22.5)
        elif meta.element == "air":
            pair("pinion", 6, 42, 7, 4, 4, 10, "trim", 22.5)
            pair("quill", 8, 39, 13, 3, 3, 11, "gem", 22.5)
            pair("tip", 8, 36, 20, 1.5, 1.5, 6, "trim", 22.5)
        else:
            pair("ridge", width / 2, 41, back + 2, 4, 13, 6, "bark", -22.5, "z")
            pair("sprig", width / 2 + 1, 46, back + 6, 3, 8, 4, "trim", 45)
            pair("bud", width / 2 + 1, 49, back + 9, 2, 5, 2, "gem", 45)
            pair("buttress", 3, 29, back + 2, 4, 12, 4, "bark", -22.5)
