#!/usr/bin/env python3
"""mc_lint.py - objective "MC-ness" gate for a .bbmodel. Works without any MCP server.

    python3 scripts/mc_lint.py model.bbmodel --tier dungeon --target display [--flying] [--json]

tiers   : humanoid | dungeon | world | weapon
targets : display  (datapack/Animated Java, BetterModel, ModelEngine, Java item JSON: strict rotation rules)
          geckolib (mods: free rotation allowed)
Exit code 1 if any ERROR. WARN lines should be fixed or consciously waived.
"""
import argparse, base64, io, json, sys

BUDGET = {  # cubes (min,max), bones (min,max), texture sizes allowed
    "humanoid": ((14, 45), (8, 16), (64,)),
    "dungeon":  ((35, 70), (12, 18), (64, 128)),
    "world":    ((50, 100), (12, 20), (128, 256)),
    "weapon":   ((8, 35), (0, 6), (16, 32, 64)),
}
CLIPS = ["idle", "walk", "run", "attack", "hurt", "death", "spawn", "phase_enrage", "skill_1", "skill_2"]


def face_dims(e, f):
    sx, sy, sz = (e["to"][i] - e["from"][i] for i in range(3))
    return {"north": (sx, sy), "south": (sx, sy), "east": (sz, sy), "west": (sz, sy),
            "up": (sx, sz), "down": (sx, sz)}[f]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--tier", default="dungeon", choices=BUDGET)
    ap.add_argument("--target", default="display", choices=["display", "geckolib"])
    ap.add_argument("--flying", action="store_true", help="boss has wings: require fly clip")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    m = json.load(open(a.file))
    els = [e for e in m.get("elements", []) if e.get("type", "cube") == "cube"]
    groups = []

    def walk(n):
        for c in n:
            if isinstance(c, dict):
                groups.append(c); walk(c.get("children", []))
    walk(m.get("outliner", []))
    issues = []
    E = lambda msg: issues.append(("ERROR", msg))
    W = lambda msg: issues.append(("WARN", msg))
    score = {}

    (cmin, cmax), (bmin, bmax), texs = BUDGET[a.tier]
    n = len(els)
    planes = sum(1 for e in els if min(e["to"][i] - e["from"][i] for i in range(3)) == 0)
    if n > cmax * 1.25: E(f"{n} cubes, budget {cmin}-{cmax} (voxel-art clutter)")
    elif n > cmax: W(f"{n} cubes, budget {cmin}-{cmax}")
    score["cube_budget"] = 2 if n <= cmax else 1 if n <= cmax * 1.25 else 0
    if len(groups) > bmax: W(f"{len(groups)} bones, budget {bmin}-{bmax}")
    if n and planes / n > 0.35: W(f"{planes}/{n} cubes are zero-thickness planes (>35%)")

    # geometry + Blockbench 5.0 6-face completeness check
    tiny = 0; rot_bad = 0; rng_bad = 0; face_bad = 0; dens = []
    ALL_FACES = {"north", "east", "south", "west", "up", "down"}
    for e in els:
        if set(e.get("faces", {}).keys()) != ALL_FACES:
            face_bad += 1
        size = [e["to"][i] - e["from"][i] for i in range(3)]
        nz = [s for s in size if s > 0]
        if nz and min(nz) < 1 - 1e-6: tiny += 1
        if a.target == "display":
            r = e.get("rotation", [0, 0, 0])
            nzr = [x for x in r if abs(x) > 1e-6]
            if len(nzr) > 1 or any(abs(x) > 45 + 1e-6 or abs(x / 22.5 - round(x / 22.5)) > 1e-6 for x in nzr):
                rot_bad += 1
            if any(v < -16 or v > 32 for v in e["from"] + e["to"]): rng_bad += 1
        for f, fd in e.get("faces", {}).items():
            if fd.get("texture") is None: continue
            w, h = face_dims(e, f)
            uv = fd.get("uv")
            if not uv or w == 0 or h == 0: continue
            uw, uh = abs(uv[2] - uv[0]), abs(uv[3] - uv[1])
            if any(abs(x - round(x)) > 1e-6 for x in uv): W(f"{e['name']}.{f}: UV not pixel-aligned"); break
            dens.append(((uw / w) + (uh / h)) / 2)
    if face_bad: E(f"{face_bad} cubes missing required Blockbench 5.0 faces (must include all 6: north/east/south/west/up/down, use texture:null for hidden faces)")
    if tiny: W(f"{tiny} cubes have a side < 1 unit (sub-pixel detail)")
    if rot_bad: E(f"{rot_bad} cubes break Java rule: single axis, multiples of 22.5 deg, within +-45")
    if rng_bad: E(f"{rng_bad} cubes outside -16..32 range")
    if dens:
        dens.sort(); med = dens[len(dens) // 2]
        if med > 0:
            off = sum(1 for d in dens if abs(d - med) / med > 0.25)
            if off / len(dens) > 0.1: W(f"texel density inconsistent: {off}/{len(dens)} faces deviate >25% from median {med:.2f}px/unit")
            score["texel_density"] = 2 if off / len(dens) <= 0.1 else 1 if off / len(dens) <= 0.25 else 0
    res = m.get("resolution", {}).get("width")
    if res and res not in texs: W(f"texture {res}px not in {texs} for tier {a.tier}")

    # texture
    try:
        from PIL import Image
        src = m["textures"][0]["source"].split(",", 1)[1]
        img = Image.open(io.BytesIO(base64.b64decode(src))).convert("RGBA")
        px = img.load(); W_, H_ = img.size
        cols = set(); noisy = tot = 0
        for y in range(H_ - 1):
            for x in range(W_ - 1):
                if px[x, y][3] == 0: continue
                cols.add(px[x, y][:3]); tot += 1
                if px[x, y] != px[x + 1, y] and px[x, y] != px[x, y + 1] and px[x + 1, y] != px[x + 1, y + 1]:
                    noisy += 1
        if len(cols) > 40: W(f"{len(cols)} unique colours (target <= ~28: 5 ramps x 4 tones + emissive)")
        if tot and noisy / tot > 0.45: W(f"texture looks like noise/checker ({noisy/tot:.0%} pixels differ from both neighbours)")
        score["palette_noise"] = 2 if len(cols) <= 40 and (not tot or noisy / tot <= .45) else 1 if len(cols) <= 60 else 0
    except Exception:
        W("no embedded texture readable - palette/noise not checked")

    # rest pose ground contact (only unrotated cubes considered)
    if els and a.tier != "weapon":
        ymin = min(e["from"][1] for e in els)
        if not a.flying and abs(ymin) > 1.0: W(f"lowest point y={ymin:.1f}; non-flying mobs should rest on y=0")

    # animations
    if a.tier != "weapon":
        names = {an["name"].split(".")[-1]: an for an in m.get("animations", [])}
        missing = [c for c in CLIPS + (["fly"] if a.flying else []) if c not in names]
        if missing: W("missing clips: " + ", ".join(missing))
        d = names.get("death")
        if d:
            for an_id, anim in d["animators"].items():
                if anim.get("name") == "root":
                    for k in anim["keyframes"]:
                        if k["channel"] == "rotation" and abs(float(k["data_points"][0].get("z", 0) or 0)) > 5:
                            E("death rolls sideways (root rot z); project rule = prone collapse"); break
        score["clips"] = 2 if not missing else 1 if len(missing) <= 2 else 0

    pts = sum(score.values()); mx = 2 * len(score)
    out = {"cubes": n, "bones": len(groups), "planes": planes, "auto_score": f"{pts}/{mx}",
           "issues": [{"level": l, "msg": s} for l, s in issues]}
    if a.json: print(json.dumps(out, indent=1))
    else:
        print(f"{a.file}: {n} cubes, {len(groups)} bones, {planes} planes | auto score {pts}/{mx}")
        for l, s in issues: print(f"  [{l}] {s}")
        if not issues: print("  clean")
        print("  (manual items still required: silhouette, face, side-by-side with vanilla)")
    sys.exit(1 if any(l == "ERROR" for l, _ in issues) else 0)


if __name__ == "__main__":
    main()
