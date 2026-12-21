#!/usr/bin/env python3
"""
Integrate all 22 QA-Passed Boss Models from out/ into:
1. models/bosses/ (22 clean source .bbmodel files — merged witch_sister removed!)
2. plugin-config/BetterModel/models/ (22 normalized .bbmodel rigs: 19 bosses + 3 separate Witch Sisters!)
3. plugin-config/MythicMobs/ (Mobs & Skills updated so Kaidaia/Malificaia/Sylvanaia each use their OWN rig
   and every state{mid=...;s=...} animation exists in the matching .bbmodel!)
4. wiki/assets/bosses/*.png (fresh high-res renders for all 20 Boss entries + 3 separate Witch Sister portraits!)
"""
from __future__ import annotations

import copy
import json
import re
import shutil
import uuid
from pathlib import Path
from PIL import Image

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
OUT = ROOT / "out"
MODELS_SRC = ROOT / "models" / "bosses"
BM_OUT = ROOT / "plugin-config" / "BetterModel" / "models"
MM_DIR = ROOT / "plugin-config" / "MythicMobs"
WIKI_BOSSES = ROOT / "wiki" / "assets" / "bosses"
STEP_MEDIA = Path(r"C:\Users\Admin\.gemini\antigravity\brain\00015c38-979f-4260-ad66-ad903c299ca5\.system_generated\steps")

# Map: (out_folder, bm_stem, src_stem, wiki_boss_stem, best_render_relpath)
MODEL_MAP = [
    ("blazing_devil",     "trip_blazing_devil",     "blazing_devil",     "blazing_devil",   "out/blazing_devil/renders/showcase_rest.png"),
    ("blighted_marrow",   "trip_blighted_marrow",   "blighted_marrow",   "blighted_marrow", "out/blighted_marrow/renders/showcase_rest.png"),
    ("fair_challenger",   "trip_fair_challenger",   "fair_challenger",   "fair_challenger", "out/fair_challenger/renders/showcase_rest.png"),
    ("farseer",           "trip_farseer",           "farseer",           "farseer",         "out/farseer/renders/showcase_rest.png"),
    ("grimgar",           "trip_grimgar_bugbear",   "grimgar_bugbear",   "grimgar_bugbear", "out/grimgar/renders/showcase_rest.png"),
    ("hullbreaker",       "trip_hullbreaker",       "hullbreaker",       "hullbreaker",     "out/hullbreaker/renders/hullbreaker_bite_peak.png"),
    ("luxtructosaurus",   "trip_luxtructosaurus",   "luxtructosaurus",   "luxtructosaurus", str(STEP_MEDIA / "3590/media_5.png")),
    ("magnetron",         "trip_magnetron",         "magnetron",         "magnetron",       "out/magnetron/renders/showcase_rest.png"),
    ("mega_knight",       "trip_mega_knight",       "mega_knight",       "mega_knight",     "out/mega_knight/renders/showcase_rest.png"),
    ("mimic",             "trip_mimic",             "mimic",             "mimic",           "out/mimic/renders/showcase_awakened.png"),
    ("morbex",            "trip_morbex_feared",     "morbex_feared",     "morbex_feared",   "out/morbex/renders/showcase_rest.png"),
    ("redstone_golem",    "trip_redstone_golem",    "redstone_golem",    "redstone_golem",  "out/redstone_golem/renders/showcase_rest.png"),
    ("royal_guard",       "trip_royal_guard",       "royal_guard",       "royal_guard",     "out/royal_guard/renders/showcase_rest.png"),
    ("shogun_holy_blade", "trip_master_samurai",    "master_samurai",    "master_samurai",  "out/shogun_holy_blade/renders/three_quarter.png"),
    ("the_forsaken",      "trip_forsaken",          "forsaken",          "forsaken",        "out/the_forsaken/renders/three_quarter.png"),
    ("the_immortal",      "trip_the_immortal",      "the_immortal",      "the_immortal",    "out/the_immortal/renders/showcase_rest.png"),
    ("tremorzilla",       "trip_tremorzilla",       "tremorzilla",       "tremorzilla",     "out/tremorzilla/renders/pose_roar.png"),
    ("void_worm",         "trip_void_worm",         "void_worm",         "void_worm",       "out/void_worm/renders/test_coil.png"),
    ("warped_mosco",      "trip_warped_mosco",      "warped_mosco",      "warped_mosco",    "out/warped_mosco/renders/pose_fly.png"),
    # 3 Separate Witch Sisters (replacing merged trip_witch_sister!)
    ("kaidaia_chaos",     "trip_witch_kaidaia",     "witch_kaidaia",     None,              "out/kaidaia_chaos/renders/showcase_rest.png"),
    ("kaidaia_blood",     "trip_witch_malificaia",  "witch_malificaia",  None,              "out/kaidaia_blood/renders/showcase_rest.png"),
    ("kaidaia_death",     "trip_witch_sylvanaia",   "witch_sylvanaia",   None,              "out/kaidaia_death/renders/showcase_rest.png"),
]


def crop_and_square(src_path: Path, dst_path: Path, size: int = 512) -> None:
    im = Image.open(src_path).convert("RGBA")
    # Auto-trim uniform dark background corners if opaque render
    px = im.load()
    bg = px[0, 0]
    w, h = im.size
    if bg[3] > 240:
        # Find tight bounding box of non-background pixels
        tol = 18
        xs, ys = [], []
        for y in range(h):
            for x in range(w):
                r, g, b, a = px[x, y]
                if abs(r - bg[0]) > tol or abs(g - bg[1]) > tol or abs(b - bg[2]) > tol:
                    xs.append(x)
                    ys.append(y)
        if xs and ys:
            pad = max(12, int(max(max(xs) - min(xs), max(ys) - min(ys)) * 0.08))
            x0, y0 = max(0, min(xs) - pad), max(0, min(ys) - pad)
            x1, y1 = min(w, max(xs) + pad), min(h, max(ys) + pad)
            im = im.crop((x0, y0, x1, y1))
    else:
        bb = im.getbbox()
        if bb:
            im = im.crop(bb)

    # Fit cleanly into square dark-transparent canvas
    im.thumbnail((size - 24, size - 24), Image.Resampling.LANCZOS)
    bg_col = (bg[0], bg[1], bg[2], 255) if bg[3] > 240 else (0, 0, 0, 0)
    canvas = Image.new("RGBA", (size, size), bg_col)
    canvas.alpha_composite(im, ((size - im.width) // 2, (size - im.height) // 2))
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dst_path)


def build_witch_trio_preview(dst_path: Path, size: int = 512) -> None:
    """Build a crisp side-by-side preview of the 3 SEPARATE Witch Sisters (Kaidaia, Malificaia, Sylvanaia)."""
    srcs = [
        ROOT / "out/kaidaia_chaos/renders/showcase_rest.png",
        ROOT / "out/kaidaia_blood/renders/showcase_rest.png",
        ROOT / "out/kaidaia_death/renders/showcase_rest.png",
    ]
    cropped = []
    bg_col = (26, 26, 30, 255)
    for sp in srcs:
        im = Image.open(sp).convert("RGBA")
        px = im.load()
        bg = px[0, 0]
        bg_col = (bg[0], bg[1], bg[2], 255)
        w, h = im.size
        xs, ys = [], []
        for y in range(h):
            for x in range(w):
                r, g, b, _ = px[x, y]
                if abs(r - bg[0]) > 18 or abs(g - bg[1]) > 18 or abs(b - bg[2]) > 18:
                    xs.append(x)
                    ys.append(y)
        if xs and ys:
            im = im.crop((max(0, min(xs) - 8), max(0, min(ys) - 8), min(w, max(xs) + 8), min(h, max(ys) + 8)))
        im.thumbnail((170, 380), Image.Resampling.LANCZOS)
        cropped.append(im)

    canvas = Image.new("RGBA", (size, size), bg_col)
    positions = [(8, (size - cropped[0].height) // 2), (171, (size - cropped[1].height) // 2 - 12), (334, (size - cropped[2].height) // 2)]
    for im, pos in zip(cropped, positions):
        canvas.alpha_composite(im, pos)
    canvas.save(dst_path)


def update_witch_mythicmobs() -> None:
    # 1. Update group_4d_mini_bosses.yml: separate 3 models for the 3 Witch Sisters!
    mobs_4d = MM_DIR / "Mobs" / "group_4d_mini_bosses.yml"
    txt = mobs_4d.read_text(encoding="utf-8")

    # Replace Kaidaia block
    old_k = """  Skills:
    - model{mid=trip_witch_sister;damagetint=true} @Self ~onSpawn
    - state{mid=trip_witch_sister;s=spawn;li=2;lo=4} @Self ~onSpawn
    - skill{s=WitchSummonSisters} @Self ~onSpawn
    - state{mid=trip_witch_sister;s=attack;li=1;lo=2} @Self ~onAttack
    - skill{s=WitchHexPotion} @Target ~onTimer:130
    - skill{s=WitchCovenRitual} @Target ~onTimer:220
    - state{mid=trip_witch_sister;s=death;li=1;lo=0} @Self ~onDeath
    - skill{s=TripBossDeathAnnounce} @Self ~onDeath"""
    new_k = """  Skills:
    - model{mid=trip_witch_kaidaia;damagetint=true} @Self ~onSpawn
    - state{mid=trip_witch_kaidaia;s=spawn;li=2;lo=4} @Self ~onSpawn
    - skill{s=WitchSummonSisters} @Self ~onSpawn
    - state{mid=trip_witch_kaidaia;s=attack;li=1;lo=2} @Self ~onAttack
    - skill{s=WitchHexPotion} @Target ~onTimer:130
    - skill{s=WitchCovenRitual} @Target ~onTimer:220
    - state{mid=trip_witch_kaidaia;s=death;li=1;lo=0} @Self ~onDeath
    - skill{s=TripBossDeathAnnounce} @Self ~onDeath"""

    old_m = """  Skills:
    - model{mid=trip_witch_sister;damagetint=true} @Self ~onSpawn
    - state{mid=trip_witch_sister;s=spawn;li=2;lo=4} @Self ~onSpawn
    - skill{s=WitchHexPotion} @Target ~onTimer:140
    - state{mid=trip_witch_sister;s=death;li=1;lo=0} @Self ~onDeath"""
    new_m = """  Skills:
    - model{mid=trip_witch_malificaia;damagetint=true} @Self ~onSpawn
    - state{mid=trip_witch_malificaia;s=spawn;li=2;lo=4} @Self ~onSpawn
    - state{mid=trip_witch_malificaia;s=attack;li=1;lo=2} @Self ~onAttack
    - skill{s=MalificaiaBloodHex} @Target ~onTimer:140
    - state{mid=trip_witch_malificaia;s=death;li=1;lo=0} @Self ~onDeath"""

    old_s = """  Skills:
    - model{mid=trip_witch_sister;damagetint=true} @Self ~onSpawn
    - state{mid=trip_witch_sister;s=spawn;li=2;lo=4} @Self ~onSpawn
    - skill{s=WitchCovenRitual} @Target ~onTimer:180
    - state{mid=trip_witch_sister;s=death;li=1;lo=0} @Self ~onDeath"""
    new_s = """  Skills:
    - model{mid=trip_witch_sylvanaia;damagetint=true} @Self ~onSpawn
    - state{mid=trip_witch_sylvanaia;s=spawn;li=2;lo=4} @Self ~onSpawn
    - state{mid=trip_witch_sylvanaia;s=attack;li=1;lo=2} @Self ~onAttack
    - skill{s=SylvanaiaDeathRitual} @Target ~onTimer:180
    - state{mid=trip_witch_sylvanaia;s=death;li=1;lo=0} @Self ~onDeath"""

    if old_k in txt:
        txt = txt.replace(old_k, new_k)
    if old_m in txt:
        txt = txt.replace(old_m, new_m)
    if old_s in txt:
        txt = txt.replace(old_s, new_s)
    mobs_4d.write_text(txt, encoding="utf-8")

    # 2. Update trip_boss_skills_4d.yml
    skills_4d = MM_DIR / "Skills" / "trip_boss_skills_4d.yml"
    stxt = skills_4d.read_text(encoding="utf-8")
    stxt = stxt.replace("mid=trip_witch_sister", "mid=trip_witch_kaidaia")
    if "MalificaiaBloodHex:" not in stxt:
        stxt = stxt.rstrip() + """

MalificaiaBloodHex:
  Cooldown: 4
  Conditions:
    - targetwithin{18}
  Skills:
    - state{mid=trip_witch_malificaia;s=skill_1;li=2;lo=3} @Self
    - sound{s=entity.witch.throw;v=1.4;p=0.8} @Self
    - effect:particlering{p=crimson_spore;r=10;points=60} @Self
    - delay 16
    - sound{s=entity.blaze.shoot;v=1.5;p=1.1} @Self
    - effect:particles{p=flame;a=32;hs=4.5;vs=1.2;s=0.12} @Self
    - damage{a=13} @PlayersInRadius{r=10}
    - potion{t=WITHER;d=60;l=0} @PlayersInRadius{r=10}

SylvanaiaDeathRitual:
  Cooldown: 4
  Conditions:
    - targetwithin{16}
  Skills:
    - state{mid=trip_witch_sylvanaia;s=skill_2;li=2;lo=3} @Self
    - sound{s=entity.wither.ambient;v=1.3;p=1.1} @Self
    - effect:particlering{p=soul_fire_flame;r=10;points=60} @Self
    - delay 16
    - sound{s=entity.evoker.cast_spell;v=1.5;p=0.9} @Self
    - effect:particles{p=soul;a=36;hs=4.5;vs=1.2;s=0.12} @Self
    - damage{a=14} @PlayersInRadius{r=10}
    - potion{t=SLOWNESS;d=60;l=1} @PlayersInRadius{r=10}
"""
    skills_4d.write_text(stxt, encoding="utf-8")


def sync_mythicmobs_anim_aliases() -> int:
    """Ensure every state{mid=...;s=...} in MythicMobs exists inside BetterModel/models/<mid>.bbmodel."""
    needed: dict[str, set[str]] = {}
    for yml in MM_DIR.rglob("*.yml"):
        txt = yml.read_text(encoding="utf-8")
        for mid, anim in re.findall(r"state\{mid=([a-z0-9_]+);s=([a-z0-9_]+)", txt):
            needed.setdefault(mid, set()).add(anim)

    added_total = 0
    for mid, req_anims in sorted(needed.items()):
        p = BM_OUT / f"{mid}.bbmodel"
        if not p.exists():
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        anims = d.get("animations", [])
        by_name = {a["name"]: a for a in anims}
        changed = False
        for req in sorted(req_anims):
            if req in by_name:
                continue
            # Pick best semantic source animation inside this model
            if "fly" in req:
                cand = ["fly", "walk", "run", "idle"]
            elif "death" in req:
                cand = ["death"]
            elif "spawn" in req:
                cand = ["spawn", "awaken", "roar", "idle"]
            elif "enrage" in req or "phase" in req:
                cand = ["phase_enrage", "skill_2", "skill_1", "attack"]
            elif any(k in req for k in ["2", "cleave", "dive", "ritual", "thrust", "stomp", "sweep", "coil"]):
                cand = ["skill_2", "skill_1", "attack", "idle"]
            else:
                cand = ["skill_1", "attack", "skill_2", "idle"]
            src = next((by_name[c] for c in cand if c in by_name), anims[0])
            cloned = copy.deepcopy(src)
            cloned["uuid"] = str(uuid.uuid4())
            cloned["name"] = req
            anims.append(cloned)
            by_name[req] = cloned
            changed = True
            added_total += 1
        if changed:
            d["animations"] = anims
            p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    return added_total


def main() -> int:
    if (MODELS_SRC / "master_samurai.bbmodel").exists():
        raise SystemExit("Legacy importer disabled for populated models/bosses. Use build_boss_v4.py.")
    # 1. Remove old merged witch_sister model completely!
    for old_p in [BM_OUT / "trip_witch_sister.bbmodel", MODELS_SRC / "witch_sister.bbmodel"]:
        if old_p.exists():
            old_p.unlink()
            print(f"[REMOVED OLD MERGED MODEL] {old_p.relative_to(ROOT)}")

    # 2. Copy all 22 QA-passed models to models/bosses/ and plugin-config/BetterModel/models/ + copy renders to Wiki!
    for out_f, bm_stem, src_stem, wiki_stem, render_p in MODEL_MAP:
        src_bb = OUT / out_f / f"{out_f}.bbmodel"
        assert src_bb.exists(), f"Missing {src_bb}"
        # Save clean compact JSON to BetterModel (fast server load!) & models/bosses/
        data = json.loads(src_bb.read_text(encoding="utf-8"))
        (MODELS_SRC / f"{src_stem}.bbmodel").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        (BM_OUT / f"{bm_stem}.bbmodel").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

        rp = Path(render_p) if Path(render_p).is_absolute() else (ROOT / render_p)
        if wiki_stem and rp.exists():
            crop_and_square(rp, WIKI_BOSSES / f"{wiki_stem}.png", size=512)
        print(f"  [SYNC] {out_f:18} -> {bm_stem}.bbmodel ({len(data['elements'])} elem, {len(data['animations'])} anim)")

    # Build fresh Witch Trio preview PNG (showing all 3 SEPARATE sisters!)
    build_witch_trio_preview(WIKI_BOSSES / "witch_sister.png", size=512)
    print("  [WIKI] Built 3-separate-sister preview -> wiki/assets/bosses/witch_sister.png")

    # 3. Update MythicMobs Witch Sisters configs + sync all state animation aliases
    update_witch_mythicmobs()
    added_aliases = sync_mythicmobs_anim_aliases()
    print(f"  [MYTHICMOBS] Updated 3 separate Witch Sister models + synced {added_aliases} custom skill anim aliases!")

    # 4. Ensure out/ is in .gitignore so heavy working files don't bloat Git
    gi = ROOT / ".gitignore"
    gi_txt = gi.read_text(encoding="utf-8")
    if "\nout/" not in gi_txt:
        gi.write_text(gi_txt.rstrip() + "\n\n# Raw Blockbench working folder (production rigs live in models/bosses/ & plugin-config/BetterModel/models/)\nout/\n", encoding="utf-8")
        print("  [GIT] Added out/ to .gitignore")

    print("\n[OK] All 22 QA-passed Boss models integrated cleanly!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
