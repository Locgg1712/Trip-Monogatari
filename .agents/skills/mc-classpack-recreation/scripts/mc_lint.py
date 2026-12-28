#!/usr/bin/env python3
"""mc_lint.py - objective MC-ness, rig-continuity, grip & animation gate for a .bbmodel.

    python3 mc_lint.py model.bbmodel --tier dungeon --target display [--flying] [--strict-rig] [--json]

tiers   : humanoid | dungeon | world | weapon | weapon_hd | vfx
targets : display      (datapack item_display / vanilla Java item JSON: 1-axis +/-22.5/45, -16..32)
          bettermodel  (BetterModel / ModelEngine VFX & bosses: free bone rotations, 20 TPS anim grid)
          geckolib     (mods: free rotations allowed)
Exit code 1 if any ERROR. WARN lines should be fixed or consciously waived.
"""
from pathlib import Path
import argparse, base64, io, json, math, sys

BUDGET = {  # cubes (min,max), bones (min,max), texture sizes allowed
    "humanoid":  ((14, 45), (8, 16), (64,)),
    "dungeon":   ((35, 70), (12, 18), (64, 128)),
    "world":     ((50, 100), (12, 20), (128, 256)),
    "weapon":    ((8, 35), (0, 6), (16, 32, 64)),
    "weapon_hd": ((12, 75), (0, 10), (16, 32, 64, 128, 256)),
    "vfx":       ((4, 80), (1, 24), (64, 128, 256, 512)),
}
CLIPS = ["idle", "walk", "run", "attack", "hurt", "death", "spawn", "phase_enrage", "skill_1", "skill_2"]
ALL_FACES = {"north", "east", "south", "west", "up", "down"}
EXEMPT_PREFIXES = ("float_", "orbit_", "halo_", "vfx_", "glow_")
EXEMPT_SUBSTRINGS = ("floating", "orbit")
GRIP_KEYWORDS = ("grip", "handle", "wrap")


def _is_exempt_name(name):
    low = (name or "").lower()
    if any(low.startswith(p) for p in EXEMPT_PREFIXES):
        return True
    if any(s in low for s in EXEMPT_SUBSTRINGS):
        return True
    return False


def _mat_rot_euler_xyz(rx_d, ry_d, rz_d):
    rx, ry, rz = math.radians(rx_d), math.radians(ry_d), math.radians(rz_d)
    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)
    # Rz @ Ry @ Rx
    r00 = cz * cy
    r01 = cz * sy * sx - sz * cx
    r02 = cz * sy * cx + sz * sx
    r10 = sz * cy
    r11 = sz * sy * sx + cz * cx
    r12 = sz * sy * cx - cz * sx
    r20 = -sy
    r21 = cy * sx
    r22 = cy * cx
    return [
        [r00, r01, r02, 0.0],
        [r10, r11, r12, 0.0],
        [r20, r21, r22, 0.0],
        [0.0, 0.0, 0.0, 1.0],
    ]


def _mat_mul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)]
        for i in range(4)
    ]


def _mat_translate(x, y, z):
    return [
        [1.0, 0.0, 0.0, float(x)],
        [0.0, 1.0, 0.0, float(y)],
        [0.0, 0.0, 1.0, float(z)],
        [0.0, 0.0, 0.0, 1.0],
    ]


def _mat_around_pivot(pivot, rot_deg):
    px, py, pz = pivot
    return _mat_mul(
        _mat_translate(px, py, pz),
        _mat_mul(_mat_rot_euler_xyz(rot_deg[0], rot_deg[1], rot_deg[2]), _mat_translate(-px, -py, -pz)),
    )


def _apply_mat(m, p):
    x, y, z = p
    return (
        m[0][0] * x + m[0][1] * y + m[0][2] * z + m[0][3],
        m[1][0] * x + m[1][1] * y + m[1][2] * z + m[1][3],
        m[2][0] * x + m[2][1] * y + m[2][2] * z + m[2][3],
    )


def _identity():
    return [
        [1.0, 0.0, 0.0, 0.0],
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0, 0.0],
        [0.0, 0.0, 0.0, 1.0],
    ]


def parse_groups(model):
    """Support both Blockbench 5.0 (top-level groups[] + uuid outliner) and 4.x nested outliner."""
    group_defs = {}
    for g in model.get("groups", []):
        if isinstance(g, dict) and "uuid" in g:
            group_defs[g["uuid"]] = g

    parent_of_group = {}
    group_of_elem = {}
    ordered_groups = []

    def walk(nodes, parent_uuid=None):
        for n in nodes:
            if isinstance(n, dict):
                uid = n.get("uuid")
                if uid and uid not in group_defs:
                    group_defs[uid] = n
                if uid:
                    parent_of_group[uid] = parent_uuid
                    if uid not in ordered_groups:
                        ordered_groups.append(uid)
                walk(n.get("children", []), uid)
            elif isinstance(n, str):
                group_of_elem[n] = parent_uuid

    walk(model.get("outliner", []), None)
    return group_defs, parent_of_group, group_of_elem, ordered_groups


def build_rest_world_matrices(group_defs, parent_of_group, ordered_groups):
    world = {}
    for uid in ordered_groups:
        g = group_defs[uid]
        origin = g.get("origin", [0, 0, 0])
        rot = g.get("rotation", [0, 0, 0])
        local = _mat_around_pivot(origin, rot)
        puid = parent_of_group.get(uid)
        world[uid] = _mat_mul(world[puid], local) if (puid and puid in world) else local
    return world


def _elem_world_aabb(e, g_mat):
    fx, fy, fz = e["from"]
    tx, ty, tz = e["to"]
    inf = float(e.get("inflate", 0.0) or 0.0)
    fx, fy, fz = fx - inf, fy - inf, fz - inf
    tx, ty, tz = tx + inf, ty + inf, tz + inf
    e_mat = _mat_around_pivot(e.get("origin", [0, 0, 0]), e.get("rotation", [0, 0, 0]))
    m = _mat_mul(g_mat, e_mat)
    corners = [
        _apply_mat(m, (x, y, z))
        for x in (fx, tx) for y in (fy, ty) for z in (fz, tz)
    ]
    lo = (min(p[0] for p in corners), min(p[1] for p in corners), min(p[2] for p in corners))
    hi = (max(p[0] for p in corners), max(p[1] for p in corners), max(p[2] for p in corners))
    return lo, hi


def _point_aabb_dist(p, lo, hi):
    dx = max(lo[0] - p[0], 0.0, p[0] - hi[0])
    dy = max(lo[1] - p[1], 0.0, p[1] - hi[1])
    dz = max(lo[2] - p[2], 0.0, p[2] - hi[2])
    return math.sqrt(dx * dx + dy * dy + dz * dz)


def _connected_components(aabbs, tol=0.1):
    n = len(aabbs)
    adj = [[] for _ in range(n)]
    for i in range(n):
        a0, a1 = aabbs[i]
        for j in range(i + 1, n):
            b0, b1 = aabbs[j]
            if (
                a0[0] <= b1[0] + tol and b0[0] <= a1[0] + tol
                and a0[1] <= b1[1] + tol and b0[1] <= a1[1] + tol
                and a0[2] <= b1[2] + tol and b0[2] <= a1[2] + tol
            ):
                adj[i].append(j)
                adj[j].append(i)
    seen = [False] * n
    comps = []
    for s in range(n):
        if seen[s]:
            continue
        stack, comp = [s], []
        while stack:
            k = stack.pop()
            if seen[k]:
                continue
            seen[k] = True
            comp.append(k)
            stack.extend(adj[k])
        comps.append(comp)
    comps.sort(key=len, reverse=True)
    return comps


def face_dims(e, f):
    sx, sy, sz = (e["to"][i] - e["from"][i] for i in range(3))
    return {
        "north": (sx, sy), "south": (sx, sy),
        "east": (sz, sy), "west": (sz, sy),
        "up": (sx, sz), "down": (sx, sz),
    }[f]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--tier", default="dungeon", choices=list(BUDGET.keys()))
    ap.add_argument("--target", default="display", choices=["display", "bettermodel", "geckolib"])
    ap.add_argument("--flying", action="store_true", help="boss has wings: require fly clip")
    ap.add_argument("--strict-rig", action="store_true", help="treat detached parts & bad joints as ERROR")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    m = json.loads(Path(a.file).read_text(encoding="utf-8-sig"))
    els = [e for e in m.get("elements", []) if e.get("type", "cube") == "cube"]
    group_defs, parent_of_group, group_of_elem, ordered_groups = parse_groups(m)
    world_mats = build_rest_world_matrices(group_defs, parent_of_group, ordered_groups)
    n_bones = len(ordered_groups)

    issues = []
    E = lambda msg: issues.append(("ERROR", msg))
    W = lambda msg: issues.append(("WARN", msg))
    R = E if a.strict_rig else W
    score = {}

    is_weapon = a.tier in ("weapon", "weapon_hd")
    is_vfx = a.tier == "vfx"
    allow_thin = a.tier in ("weapon_hd", "vfx")

    (cmin, cmax), (bmin, bmax), texs = BUDGET[a.tier]
    n = len(els)
    planes = sum(1 for e in els if min(e["to"][i] - e["from"][i] for i in range(3)) == 0)
    if not n:
        E("No cubes in model")
    if n > cmax * 1.25:
        E(f"{n} cubes, budget {cmin}-{cmax} (voxel-art clutter)")
    elif n > cmax:
        W(f"{n} cubes, budget {cmin}-{cmax}")
    score["cube_budget"] = 2 if n <= cmax else 1 if n <= cmax * 1.25 else 0
    if n_bones > bmax:
        W(f"{n_bones} bones, budget {bmin}-{bmax}")
    if (not allow_thin) and n and planes / n > 0.35:
        W(f"{planes}/{n} cubes are zero-thickness planes (>35%)")

    # geometry + Blockbench 5.0 6-face completeness check
    tiny = 0
    rot_bad = 0
    rng_bad = 0
    face_bad = 0
    dens = []
    for e in els:
        if set(e.get("faces", {}).keys()) != ALL_FACES:
            face_bad += 1
        size = [e["to"][i] - e["from"][i] for i in range(3)]
        nz = [s for s in size if s > 0]
        if (not allow_thin) and nz and min(nz) < 1 - 1e-6:
            tiny += 1
        if a.target == "display":
            r = e.get("rotation", [0, 0, 0])
            nzr = [x for x in r if abs(x) > 1e-6]
            if len(nzr) > 1 or any(abs(x) > 45 + 1e-6 or abs(x / 22.5 - round(x / 22.5)) > 1e-6 for x in nzr):
                rot_bad += 1
            if any(v < -16 or v > 32 for v in e["from"] + e["to"]):
                rng_bad += 1
        for f, fd in e.get("faces", {}).items():
            if fd.get("texture") is None:
                continue
            w, h = face_dims(e, f)
            uv = fd.get("uv")
            if not uv or w == 0 or h == 0:
                continue
            uw, uh = abs(uv[2] - uv[0]), abs(uv[3] - uv[1])
            if fd.get("rotation", 0) in (90,270):
                uw, uh = uh, uw
            if any(abs(x - round(x)) > 1e-6 for x in uv):
                W(f"{e['name']}.{f}: UV not pixel-aligned")
            dens.append(((uw / w) + (uh / h)) / 2)

    if face_bad:
        E(f"{face_bad} cubes missing required Blockbench 5.0 faces (must include all 6: north/east/south/west/up/down, use texture:null for hidden faces)")
    if tiny:
        W(f"{tiny} cubes have a side < 1 unit (sub-pixel detail)")
    if rot_bad:
        E(f"{rot_bad} cubes break Java rule: single axis, multiples of 22.5 deg, within +-45")
    if rng_bad:
        E(f"{rng_bad} cubes outside -16..32 range")

    if dens and not is_vfx:
        dens.sort()
        med = dens[len(dens) // 2]
        if med > 0:
            off = sum(1 for d in dens if abs(d - med) / med > 0.25)
            if off / len(dens) > 0.1:
                W(f"texel density inconsistent: {off}/{len(dens)} faces deviate >25% from median {med:.2f}px/unit")
            score["texel_density"] = 2 if off / len(dens) <= 0.1 else 1 if off / len(dens) <= 0.25 else 0
    res = m.get("resolution", {}).get("width")
    if res and res not in texs:
        W(f"texture {res}px not in {texs} for tier {a.tier}")

    # Rig connectivity & joint pivot proximity checks
    rig_aabbs = []
    rig_names = []
    bone_boxes = {}
    for e in els:
        g_uid = group_of_elem.get(e.get("uuid"))
        g_name = group_defs[g_uid].get("name", "") if g_uid in group_defs else ""
        g_mat = world_mats.get(g_uid, _identity())
        lo, hi = _elem_world_aabb(e, g_mat)
        if g_uid:
            bone_boxes.setdefault(g_uid, []).append((lo, hi))
        ancestor = g_uid
        exempt = _is_exempt_name(e.get("name", ""))
        visited = set()
        while ancestor and ancestor not in visited:
            visited.add(ancestor)
            exempt |= _is_exempt_name(group_defs[ancestor].get("name",""))
            ancestor = parent_of_group.get(ancestor)
        if exempt:
            continue
        rig_aabbs.append((lo, hi))
        rig_names.append(e.get("name", "<unnamed>"))

    if (not is_vfx) and len(rig_aabbs) >= 2:
        comps = _connected_components(rig_aabbs, tol=0.1)
        if len(comps) > 1:
            detached = []
            for comp in comps[1:]:
                sample = ", ".join(rig_names[i] for i in comp[:3])
                if len(comp) > 3:
                    sample += ", ..."
                detached.append(f"{len(comp)}x[{sample}]")
            R(f"detached parts ({len(comps)} disconnected components): {', '.join(detached[:4])} (prefix intentional floaters with float_/orbit_/halo_/vfx_/glow_)")

    bad_joints = []
    for uid, boxes in bone_boxes.items():
        g = group_defs.get(uid)
        if not g:
            continue
        bname = g.get("name", "")
        if bname.lower() == "root" or _is_exempt_name(bname):
            continue
        piv = _apply_mat(world_mats.get(uid, _identity()), g.get("origin", [0, 0, 0]))
        dist = min(_point_aabb_dist(piv, lo, hi) for lo, hi in boxes)
        if dist > 2.5:
            bad_joints.append((bname, round(dist, 2)))
    if bad_joints:
        shown = ", ".join(f"{bn}({d}u)" for bn, d in bad_joints[:6])
        if len(bad_joints) > 6:
            shown += ", ..."
        R(f"bad_joints ({len(bad_joints)} bones with pivot >2.5u from own cubes): {shown}")

    # Weapon grip check
    if is_weapon:
        all_names = [e.get("name", "") for e in els] + [g.get("name", "") for g in group_defs.values()]
        has_grip = any(any(kw in nm.lower() for kw in GRIP_KEYWORDS) for nm in all_names)
        if not has_grip:
            R("missing explicit grip/handle/wrap group or element for hand alignment")

    if a.strict_rig and is_weapon:
        from model_checks import grip_bounds, inspect_model
        try:
            grip_bounds(m, inspect_model(m))
        except (KeyError, TypeError, ValueError, OSError) as exc:
            E(str(exc))

    # Texture checks (skip strict palette/noise on translucent VFX gradients)
    try:
        from PIL import Image
        src = m["textures"][0]["source"].split(",", 1)[1]
        img = Image.open(io.BytesIO(base64.b64decode(src))).convert("RGBA")
        px = img.load()
        W_, H_ = img.size
        cols = set()
        noisy = tot = 0
        for y in range(H_ - 1):
            for x in range(W_ - 1):
                if px[x, y][3] == 0:
                    continue
                cols.add(px[x, y][:3])
                tot += 1
                if px[x, y] != px[x + 1, y] and px[x, y] != px[x, y + 1] and px[x + 1, y] != px[x + 1, y + 1]:
                    noisy += 1
        if not is_vfx:
            max_cols = 48 if a.tier == "weapon_hd" else 40
            if len(cols) > max_cols:
                W(f"{len(cols)} unique colours (target <= ~28: 5 ramps x 4 tones + emissive)")
            if tot and noisy / tot > 0.45:
                W(f"texture looks like noise/checker ({noisy/tot:.0%} pixels differ from both neighbours)")
            score["palette_noise"] = 2 if len(cols) <= max_cols and (not tot or noisy / tot <= 0.45) else 1 if len(cols) <= 60 else 0
    except Exception:
        W("no embedded texture readable - palette/noise not checked")

    # Rest pose ground contact (non-weapon, non-vfx mobs only)
    if els and (not is_weapon) and (not is_vfx):
        ymin = min(_elem_world_aabb(e, world_mats.get(group_of_elem.get(e.get("uuid")), _identity()))[0][1] for e in els)
        if not a.flying and abs(ymin) > 1.0:
            W(f"lowest point y={ymin:.1f}; non-flying mobs should rest on y=0")

    # Animation quality checks (any model with animations)
    anims = m.get("animations", [])
    if anims:
        total_kf = 0
        offgrid_kf = 0
        linear_kf = 0
        for an in anims:
            for _, animator in an.get("animators", {}).items():
                for kf in animator.get("keyframes", []):
                    total_kf += 1
                    t = float(kf.get("time", 0.0) or 0.0)
                    if abs(t * 20.0 - round(t * 20.0)) > 1e-3:
                        offgrid_kf += 1
                    interp = (kf.get("interpolation") or "linear").lower()
                    if interp == "linear":
                        linear_kf += 1
        if offgrid_kf:
            (E if a.strict_rig and a.target != "geckolib" else W)(f"{offgrid_kf}/{total_kf} keyframes are off the 20 TPS (0.05s) grid")
        if total_kf >= 12 and linear_kf == total_kf:
            W(f"100% linear keyframes ({total_kf}/{total_kf}) — use catmullrom/bezier or snap-hold-fade easing")

    # Mob required clips & death roll check
    if (not is_weapon) and (not is_vfx):
        names = {an["name"].split(".")[-1]: an for an in anims}
        missing = [c for c in CLIPS + (["fly"] if a.flying else []) if c not in names]
        if missing:
            W("missing clips: " + ", ".join(missing))
        d = names.get("death")
        if d:
            for _, anim in d.get("animators", {}).items():
                if anim.get("name") == "root":
                    for k in anim["keyframes"]:
                        if k["channel"] == "rotation" and abs(float(k["data_points"][0].get("z", 0) or 0)) > 5:
                            W("death rolls sideways (root rot z); project rule = prone collapse")
                            break
        score["clips"] = 2 if not missing else 1 if len(missing) <= 2 else 0

    pts = sum(score.values())
    mx = 2 * len(score)
    out = {
        "cubes": n,
        "bones": n_bones,
        "planes": planes,
        "auto_score": f"{pts}/{mx}",
        "issues": [{"level": l, "msg": s} for l, s in issues],
    }
    if a.json:
        print(json.dumps(out, indent=1))
    else:
        print(f"{a.file}: {n} cubes, {n_bones} bones, {planes} planes | auto score {pts}/{mx}")
        for l, s in issues:
            print(f"  [{l}] {s}")
        if not issues:
            print("  clean")
        print("  (manual items still required: silhouette, face, display-sheet, side-by-side with reference)")
    sys.exit(1 if any(l == "ERROR" for l, _ in issues) else 0)


if __name__ == "__main__":
    main()
