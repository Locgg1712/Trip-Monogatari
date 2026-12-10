---
name: minecraft-rpg-3d-modeling
description: >-
  Design, build, texture, rig, animate, validate and export vanilla-looking Minecraft
  mobs, bosses and weapons in Blockbench (.bbmodel) for MODS (GeckoLib / Bedrock geo.json),
  DATAPACKS (Animated Java, item_display, item_model) and PLUGINS (BetterModel, ModelEngine,
  MythicMobs, Oraxen). Use this whenever the user wants a new custom mob, boss, creature,
  NPC, or weapon model, wants an existing model to look "more Minecraft", wants a mod
  geo.json converted to .bbmodel, or wants to automate model creation with scripts -
  even if they never say "Blockbench" or "skill".
---

# Minecraft Mob & Weapon Modeling (vanilla-feel, automated)

Goal: models that look like they belong next to an Iron Golem or a Warden, produced by a
repeatable pipeline instead of hand-placing hundreds of cubes.

**Core law: detail lives in the texture and the silhouette, not in the cube count.**
(Voxel-clutter models with 100-270 tiny cubes are the #1 failure mode - see the budget table.)

## Pipeline (follow in order)

### 0. Intake - get these 6 answers (infer what you can, ask only what is missing)
1. **Target**: `display` (datapack / Animated Java / BetterModel / ModelEngine / Java item JSON) or `geckolib` (mod). One model may need both - build for `display` rules (stricter), then export.
2. **Tier**: `humanoid` / `dungeon` / `world` / `weapon` (budgets below).
3. **Concept**: name, 1-line fantasy, the ONE signature feature (crown, wings, lava fissures...).
4. **Size** in blocks (use vanilla comparison: player 1.8, iron golem 2.7, warden 2.9).
5. **Palette**: <= 5 ramps from `scripts/bbgen.py: RAMPS` + 1 emissive accent.
6. **Flying?** (adds a `fly` clip and wing rules)

### 1. Reference first
- Named mod boss -> look up wiki/screenshots (web search) and note silhouette, colours, eyes, weapon. **Never copy textures or geometry** from a licensed mod; recreate the look. Check the mod's license before redistributing anything extracted from a JAR (see `references/targets_mod_datapack.md`).
- **AI Visual Kit (recommended for bosses, remasters, OCs & legendary weapons):** Use **Nano Banana 3** at `https://aistudio.google.com/prompts/new_chat?model=gemini-nano-banana-3` (via `browser` subagent; fallbacks: `gemini-api image` CLI or `image-generator`) in ONE chat to produce the **2-Sheet Blockbench Production Kit** (`sheet1_model_sheet.jpg`: 4-view orthographic turnaround on a 1-block voxel grid + detail sidebar; `sheet2_uv_atlas_emissive.jpg`: unfolded 6-face cross-net box UVs + matching black-background emissive glow pass + material specs) saved to `out/<name>/concept/`. Follow `references/ai_concept_to_bbmodel.md`. Inspect both sheets with vision (`read_file`) to derive exact voxel dimensions, bone hierarchy, pivots, and animation plans.
- Pick 2 vanilla mobs as structural reference (table in `references/mc_look_cookbook.md`).
- Write a 5-line blueprint: bone tree, cube budget per bone, texture size, signature feature, animation list.

### 2. Budget (hard limits - these OVERRIDE part counts quoted in the reference files)

| Tier | Cubes | Bones | Texture | Typical height |
|---|---|---|---|---|
| humanoid / elite | 14-45 | 8-16 | 64x64 | 2.2-3.5 blocks |
| dungeon boss | 35-70 | 12-18 | 64-128 | 3-4.5 blocks |
| world boss | 50-100 | 12-20 | 128-256 | 5-10 blocks (worms longer) |
| weapon | 8-35 (legendary <= 65) | 0-6 | 16-64 | 26-42 units |

Rules that follow from the budget:
- Min cube side = 1 unit (1 px). Alpha-cutout planes only for wings, capes, fins, tattered edges (<= 35% of parts).
- 1 px = 1 unit texel density everywhere. Bigger boss = bigger cubes + bigger atlas, not more cubes.
- Taper limbs/tails/necks across 2-4 segments; one row of spines, not clusters. **Winged bosses MUST use 3-stage razor-pointed tapered wings** (inner spar + elbow spike -> mid-outer spar & finger ribs -> **narrowing needle tip spar + diagonally tapered `enforce_pointed_wingtip` alpha membrane — NEVER blunt/chopped rectangular outer wing edges!**).
- **Dark-Fantasy Menace (never cute/chibi/stubby):** Place glowing eyes recessed beneath overhanging 3D brow ridges, sculpt articulated fanged jaws, multi-segment tapered horns/claws, hunched predatory posture, and battle-scarred layered armor.
- Rest pose: face north (-Z), centred X=0, lowest point at Y=0 (unless flying). Bone rest rotation 0; static angles live on elements.

### 3. Build with scripts, not by hand
Use `scripts/bbgen.py` (builder + pixel-art painter). Write ONE generator script per model (`out/<name>/build_<name>.py`) so the model is reproducible and tweakable (change a constant -> rebuild).
- `Atlas.paint_box(u, v, (w,h,d), ramp, kind)` paints vanilla-style box nets with ramp-correct pixels (`solid|steel|stone|cloth|fur|bone`); `Atlas.eye()` for 2x1 / 2x2 emissive eyes.
- `Model.group / cube / plane / animation`; `rot_xyz()` computes child pivots after element rotation (overlap children >= 2 units into the parent so animations never detach).
- Humanoids: use the 2-layer skin layout (head 8x8x8, body 8x12x4, limbs 4x12x4, `inflate` overlays, 1 px cape).
- Do not use `mirror_x` on segments whose centre x != 0 (worms/coils): place `cx +/- offset` explicitly.

### 4. Texture rules (see `references/mc_look_cookbook.md` for recipes)
- 4-tone ramps, 60-30-10 colour split, no noise/checker/dark outlines, simple face (eyes 2x1 or 2x2, emissive), emissive <= ~10% of surface, flat shading (Minecraft already shades by face).
- **AI-to-Pixel Projection (when using Nano Banana 3 sheets):** Never paste a raw AI image as a Blockbench UV atlas (mixel/blur/UV mismatch). Allocate clean 1:1 UVs with `bbgen.py` first, then project unfolded 6-face cross-nets (`paste_cross_net`), flat panels/wing cutouts (`paste_ai_region`), and black-background glow passes (`project_emissive_guide`) via `scripts/img2atlas.py` to snap to exact integer UV pixels, quantize to `RAMPS`, despeckle, and populate `_e.png` / `_emissive.png`.
- **Held weapons (`ri`/`li`):** Always mount the shaft through the clenched fist pointing **forward (`-Z`)** with vertical blade/prong plane (`+Y/-Y`) like a vanilla Minecraft hand grip — never leave a vertical turnaround staff floating beside the hand.

### 5. Rig + animation
- Bone prefixes and engine tags: `references/engine_tags_and_export.md` (`h_` head, `b_/ob_/hit_` hitboxes, `li/ri` held items, `vfx_` locators, `tag_` nametag). Add 1-3 `vfx_` locators on every boss.
- Required clips: `idle walk run attack hurt death spawn phase_enrage skill_1 skill_2` (+ `fly` if winged). Winged bosses beat both wing stages in walk/run/fly.
- Timing: anticipation (40-50%) -> snap (10-15%) -> follow-through (35-45%), stagger tails/capes/wing-outer 0.10-0.20 s behind the torso.
- `death` = prone collapse (root rot Z stays 0; details in `references/boss_archetypes_and_rigs.md`). This is a project preference, not vanilla behaviour - keep unless the user says otherwise.
- Interpolation: Minecraft display entities interpolate linearly between keyframes. Smooth curves (Catmull-Rom/Bezier) are only baked in for Animated Java/BetterModel exports; for GeckoLib use easing in the animation JSON. Do not rely on curves surviving export - preview the exported result.
- Rotation signs: the sign cheat-sheet in `boss_archetypes_and_rigs.md` is a starting point. **Run a calibration render first** (rotate `h_head` +30 X, `l_arm` +30 X, cape -20 X, render once) and fix signs before animating the whole rig.

### 6. Validate (all must pass before delivering)
1. `python3 scripts/mc_lint.py model.bbmodel --tier <tier> --target <display|geckolib> [--flying]` -> 0 ERROR; resolve or justify every WARN. It checks Blockbench 5.0 6-face completeness (all 6 face keys present on every cube/plane — prevents invisible wings/tail crash in Blockbench 5.x), cube/bone budget, sub-pixel cubes, Java rotation rule, -16..32 range, UV pixel alignment, texel-density consistency, palette size/noise, ground contact, required clips, sideways death.
2. If the `bbmodel` MCP is available also run `bbmodel_validate`, `bbmodel_validate_animations` (0 floating, 0 detachment, 0 ground_sink) and `bbmodel_contact_sheet` (front/right/3-4, plus peak `skill_1`, `fly`, end of `death`). Without MCP, render with Blockbench or a headless viewer and inspect.
3. Manual MC-ness score >= 12/16 using the 8 items in `references/mc_look_cookbook.md` (lint covers items 1,2,4,5,8 partly; silhouette, face, vanilla side-by-side are manual).
4. Look at every render. Hunt for: voxel clutter, floating cubes, blunt wingtips, inverted rotations, un-lowered necks in `death`, noisy texture. When built from a Nano Banana 3 kit, compare `bbmodel_contact_sheet` side-by-side against `sheet1_turnaround.png` & `sheet2_details.png` to verify silhouette and face accuracy.
5. Fix -> re-run. Never present a model that was not re-validated after the last edit.

### 7. Export (details + folder layouts in `references/targets_mod_datapack.md`)
- Prefer Blockbench's native export. Fallback: `scripts/export_targets.py --to java-item|geo` (geometry only), then **re-import/re-render and compare** (east/west faces and rotation signs break first).
- Deliver a complete structured folder (`out/<name>/`): `.bbmodel`, `build_<name>.py`, `concept/` (Nano Banana 3 sheets), `textures/` (`.png` + `_emissive.png`/`_e.png`), `renders/` (front/right/back/3-4 + peak `skill_1`/`attack`/`death`), optional `particles/` & `exports/`, lint report, Blockbench Web App link (`bbmodel_web_url`), and a 5-line install note for the chosen target.

## Weapons
Follow `references/weapon_modeling_majestica.md` (blade layering, guard, grip, pommel, display transforms). Same budget/lint pipeline with `--tier weapon`. Always set `gui` vs in-hand display and check first-person crosshair clearance.

## When rules conflict
1. User's explicit request. 2. Budget table above. 3. Target constraints (Java item rotation rule etc.). 4. References. Reference files contain older part counts (95-280) from the V4 experiment - treat them as superseded.

## Reference files
- `references/ai_concept_to_bbmodel.md` - Nano Banana 3 web/CLI split-sheet prompt kit and hybrid AI-to-Blockbench pipeline
- `references/mc_look_cookbook.md` - vanilla look: reference mobs, ramps, pixel recipes, faces, MC-ness score
- `references/boss_archetypes_and_rigs.md` - 5 archetypes, rotation cheat-sheet, death/flight recipes
- `references/weapon_modeling_majestica.md` - weapon anatomy, Java item display presets
- `references/engine_tags_and_export.md` - BetterModel / ModelEngine / Animated Java bone tags, geo.json import
- `references/targets_mod_datapack.md` - per-target export, folder layout, constraints, licensing
- `scripts/bbgen.py`, `scripts/img2atlas.py`, `scripts/mc_lint.py`, `scripts/export_targets.py`
