"""Checks for the portable, single-atlas subset of .bbmodel used by both skills."""
import base64
from io import BytesIO
import math
import re
from PIL import Image

FACES = {"north": (0, 1), "south": (0, 1), "east": (2, 1), "west": (2, 1),
         "up": (0, 2), "down": (0, 2)}
ANGLES = (-45, -22.5, 0, 22.5, 45)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def number(v):
    return type(v) in (int, float) and math.isfinite(v)


def vector(v, n=3):
    return isinstance(v, (list, tuple)) and len(v) == n and all(number(x) for x in v)


def resource_id(ref):
    require(isinstance(ref, str) and re.fullmatch(r"[a-z0-9_.-]+:[a-z0-9_./-]+", ref),
            f"Invalid resource ID {ref!r}, expected namespace:path")
    ns, path = ref.split(":")
    require(all(x not in ("", ".", "..") for x in [ns, *path.split("/")]), f"Invalid path {ref}")
    return ns, path


def atlas_png(m):
    textures = m.get("textures", [])
    require(len(textures) == 1, "This profile requires one embedded PNG atlas. Repack textures or use native export.")
    src = textures[0].get("source", "")
    require(src.startswith("data:image/png;base64,"), "Missing embedded PNG atlas")
    raw = base64.b64decode(src.split(",", 1)[1], validate=True)
    with Image.open(BytesIO(raw)) as im:
        require(im.format == "PNG" and max(im.size) <= 4096, "Expected a PNG up to 4096 px per side")
        im.verify()
    with Image.open(BytesIO(raw)) as im:
        alpha = im.convert("RGBA").getchannel("A")
        require(alpha.getbbox(), "Atlas is completely transparent")
    return raw, alpha


def inspect_model(m, *, java=False, static=False):
    """Check structural invariants before any lossy conversion. Return element-to-group chains."""
    require(isinstance(m, dict) and m.get("elements"), "No geometry in .bbmodel")
    raw, alpha = atlas_png(m)
    res = m.get("resolution", {})
    w, h = res.get("width"), res.get("height")
    require(all(type(v) is int and v > 0 for v in (w, h)), "Invalid UV resolution")
    tex = m["textures"][0]
    require(tex.get("uv_width", w) == w and tex.get("uv_height", h) == h,
            "Per-texture UV resolution differs from project. Normalize UV or use Blockbench.")
    elements = {}
    for e in m["elements"]:
        uid = e.get("uuid")
        require(uid and uid not in elements, f"Missing or duplicate element uuid {uid}")
        elements[uid] = e
    groups = {g["uuid"]: g for g in m.get("groups", [])}
    require(len(groups) == len(m.get("groups", [])), "Duplicate group uuid")
    seen = set()
    chain = {}
    names = set()

    def visit(nodes, parents):
        for node in nodes:
            if isinstance(node, str):
                require(node in elements and node not in chain, f"Unknown or repeated outliner element {node}")
                chain[node] = parents
                continue
            uid = node.get("uuid")
            require(uid and uid not in seen and uid not in elements, f"Invalid or repeated group {uid}")
            seen.add(uid)
            g = groups.get(uid, node)
            name = g.get("name")
            require(name, f"Missing group definition for {uid}")
            if not static:
                require(name not in names, f"Ambiguous bone name: {name}")
            names.add(name)
            r = g.get("rotation", [0, 0, 0])
            require(vector(r) and vector(g.get("origin", [0]*3)), f"Invalid transform on {name}")
            require(g.get("export", True), f"{name}: excluded group. Remove from export copy.")
            if static:
                require(not any(r), f"{name}: group rotation would be lost. Bake it before static Java export.")
            visit(node.get("children", []), parents + [g])
    visit(m.get("outliner", []), [])
    require(set(groups) <= seen, "Orphan group definition")
    require(set(elements) == set(chain), "Orphan element missing from outliner")
    require(not (static and m.get("animations")), "Static item cannot preserve animation. Export a posed copy or use a rig.")
    for uid, e in elements.items():
        name = e.get("name") or uid
        if e.get("type", "cube") == "locator" and not static:
            continue
        require(e.get("type", "cube") == "cube" and e.get("export", True),
                f"{name}: unsupported or excluded element. Prepare an export copy.")
        require(not e.get("box_uv", m.get("meta", {}).get("box_uv", False)),
                f"{name}: convert box UV to per-face UV before using this exporter")
        r = e.get("rotation", [0, 0, 0])
        require(vector(r) and vector(e.get("origin", [0, 0, 0])) and (not any(r) or "origin" in e),
                f"{name}: rotation or pivot invalid")
        require(vector(e.get("from")) and vector(e.get("to")), f"{name}: invalid coordinates")
        require(number(e.get("inflate", 0)), f"{name}: invalid inflate")
        size = [b-a for a, b in zip(e["from"], e["to"])]
        require(min(size) >= 0 and size.count(0) <= 1 and min(size)+2*e.get("inflate", 0) >= 0,
                f"{name}: inverted or degenerate cube")
        if java:
            require(all(a in ANGLES for a in r) and sum(a != 0 for a in r) <= 1,
                    f"{name}: outside portable Java rotation subset")
            require(all(-16 <= c <= 32 for c in e["from"] + e["to"]), f"{name}: outside [-16,32]")
        if static:
            require(not e.get("inflate") and not e.get("rescale"), f"{name}: bake inflate/rescale first")
        light = e.get("light_emission", 0)
        require(type(light) is int and 0 <= light <= 15, f"{name}: invalid light_emission")
        require(set(e.get("faces", {})) == FACES.keys(), f"{name}: expected six face keys")
        visible = False
        for f, fd in e["faces"].items():
            key = f"{name}.{f}"
            if fd.get("texture") is None:
                continue
            require(type(fd["texture"]) is not bool and fd["texture"] in (0, "0", tex.get("uuid")), f"{key}: unknown texture index")
            require(fd.get("rotation", 0) in (0, 90, 180, 270), f"{key}: invalid UV rotation")
            uv = fd.get("uv")
            require(vector(uv, 4) and all(0 <= x <= (w,h)[i%2] for i,x in enumerate(uv)),
                    f"{key}: UV missing or out of bounds")
            if not all(size[i] > 0 for i in FACES[f]):
                continue
            require(uv[0] != uv[2] and uv[1] != uv[3], f"{key}: zero-area UV")
            x1,x2 = sorted(x * alpha.width / w for x in uv[::2])
            y1,y2 = sorted(y * alpha.height / h for y in uv[1::2])
            if alpha.crop((math.floor(x1),math.floor(y1),math.ceil(x2),math.ceil(y2))).getbbox():
                visible = True
        require(visible, f"{name}: no textured face with visible area")
    require(any(e.get("type", "cube") == "cube" for e in elements.values()), "No cubes")
    return chain


def grip_bounds(m, chain):
    import mc_lint as lint
    defs, parents, owner, ordered = lint.parse_groups(m)
    world = lint.build_rest_world_matrices(defs, parents, ordered)
    boxes = []
    for e in m["elements"]:
        if e.get("type","cube") != "cube":
            continue
        labels = [e.get("name", "")] + [g["name"] for g in chain[e["uuid"]]]
        if any(re.search(r"(^|[ _.-])(grip|handle|wrap)($|[ _.-])", s.lower()) for s in labels):
            boxes.append(lint._elem_world_aabb(e, world.get(owner[e["uuid"]], lint._identity())))
    require(boxes, "Missing grip/handle/wrap geometry")
    lo = [min(b[0][i] for b in boxes) for i in range(3)]
    hi = [max(b[1][i] for b in boxes) for i in range(3)]
    require(hi[1] - lo[1] >= 4, "Grip span along Y < 4u. Use a vertical export pose.")
    return lo, hi
