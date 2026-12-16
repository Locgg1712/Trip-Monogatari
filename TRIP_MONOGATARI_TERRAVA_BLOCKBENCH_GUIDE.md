# TRIP MONOGATARI — TERRAVA
## Blockbench Model Production Guide

**Asset:** Terrava — Linh Thể Thổ  
**Version:** 1.0 — First production pass  
**Status:** `CONCEPT + BASE TEXTURE READY / MODEL BUILD GUIDE`  
**Target:** Minecraft Java · Paper 26.3 · Vanilla client + server resource pack · Zero-Shader  
**Residence:** Rootbound Citadel — Thành Trì Rễ Cổ  
**Suggested height:** 2.0–2.2 blocks  
**Texture atlas:** 128×128 PNG  
**Style:** Minecraft Fantasy Voxel, crisp hard-edged pixels

---

# 1. Production order

Follow the same asset pipeline used for Cinderheart and Zephyra:

1. Prepare the base material atlas.
2. Approve the overall Terrava silhouette and proportions.
3. Build the actual geometry in Blockbench.
4. Complete UV mapping against the atlas.
5. Add pivots and animations.
6. Export through the confirmed model-rendering pipeline and test on Paper 26.3.

The supplied PNG is a **base material atlas**, not a final UV unwrap. Final UV placement must be completed after the geometry has been built.

---

# 2. Texture deliverables

## 2.1 Files

- `TERRAVA_TEXTURE_ATLAS_128.png` — 128×128 base material atlas.
- `TERRAVA_TEXTURE_ATLAS_PREVIEW.png` — 512×512 nearest-neighbour preview.
- `TERRAVA_CONCEPT_SHEET.png` — overall concept, turnaround, palette, model breakdown and animation guide.

## 2.2 Atlas layout

The atlas is a 4×4 grid of 32×32 material tiles.

| Tile | UV origin | Material / usage |
|---|---:|---|
| 01 | (0,0) | Deep soil |
| 02 | (32,0) | Sandstone |
| 03 | (64,0) | Slate |
| 04 | (96,0) | Moss |
| 05 | (0,32) | Root bark |
| 06 | (32,32) | Stone face |
| 07 | (64,32) | Mineral gold |
| 08 | (96,32) | Green crystal |
| 09 | (0,64) | Face mask |
| 10 | (32,64) | Chest core |
| 11 | (64,64) | Dark metal |
| 12 | (96,64) | Earth rune |
| 13 | (0,96) | Stone edge |
| 14 | (32,96) | Moss cloth |
| 15 | (64,96) | Root fiber |
| 16 | (96,96) | Bright highlight |

**UV rule:** keep every face's UV rectangle inside its chosen 32×32 tile. Do not let a face cross into a neighbouring tile. Use nearest-neighbour filtering where supported.

## 2.3 Palette

| Material | Hex |
|---|---|
| Deep soil | `#392B22` |
| Brown stone | `#5B4332` |
| Slate grey | `#707563` |
| Sandstone | `#AE9167` |
| Root bark | `#684D2B` |
| Moss green | `#50772D` |
| Mineral green | `#7BAD32` |
| Crystal highlight | `#C4ED5C` |
| Earth gold | `#C59737` |
| Core highlight | `#E5FF7B` |

Keep brown, grey and soil tones dominant. Moss and green crystal should be accents. Do not turn Terrava into a fully green creature.

---

# 3. Character identity and visual direction

## 3.1 Identity

**Name:** Terrava  
**Title:** Ancient Spirit of Earth / Linh Thể Cổ Xưa của Thổ  
**Residence:** Rootbound Citadel — Thành Trì Rễ Cổ  
**Role:** Spirit Keeper who tests the player's patience, stability and resolve before granting the Earth Spirit Soul  
**Personality:** Patient, ancient, protective, slow to anger and difficult to move

### Design principle

Terrava is an ancient root-and-stone titan. It should feel as if a piece of the Rootbound Citadel has awakened and taken a guardian shape.

Unlike Cinderheart's narrow volcanic monarch silhouette or Zephyra's floating ceremonial silhouette, Terrava is broad, grounded and asymmetrical.

Do not build a generic square golem. Its identity comes from layered stone plates, roots wrapping around joints, moss growth, a mineral crown and a bright chest core.

## 3.2 Silhouette

- Broad upper body and heavy shoulders.
- Small stone mask partly recessed beneath a brow plate.
- Three uneven green mineral shards forming a crown.
- Large asymmetrical shoulder plates.
- Layered chest armor with a square mineral heart.
- Thick forearms ending in stone fists.
- Short, heavy legs and wide feet.
- Cuboid roots extending around the back, waist and forearms.
- Moss patches concentrated on upper surfaces and cracks.

The silhouette must remain recognizable with particles and VFX disabled.

## 3.3 Suggested dimensions

| Part | Approx. dimensions | Notes |
|---|---:|---|
| Whole model | 2.0–2.2 blocks high | Excluding floating debris |
| Shoulder width | 1.6–2.0 blocks | Broadest silhouette |
| Head | 0.30–0.40 blocks | Recessed mask |
| Torso | 0.65–0.75 blocks | Layered stone chest |
| Arms | 0.60–0.70 blocks | Thick segmented arms |
| Legs | 0.40–0.50 blocks | Short, stable stance |
| Chest core | 0.18–0.22 blocks | Bright green-gold focal point |

**Geometry target:** 46–58 purposeful cubes. Merge adjacent blocks where they do not affect silhouette, UV or animation.

---

# 4. Blockbench build guide

## Step 1 — Create project

1. Open Blockbench.
2. Choose `File → New`.
3. Select the model format supported by the installed BetterModel import pipeline.
4. Set texture resolution to 128×128.
5. Save as `terrava.bbmodel`.
6. Import `TERRAVA_TEXTURE_ATLAS_128.png`.
7. Save a backup before adding geometry.

**Compatibility warning:** verify the exact Blockbench export format supported by the installed BetterModel version. Java Entity, Bedrock Entity and generic model exports are not automatically interchangeable.

## Step 2 — Group hierarchy

```text
root
├── body
│   ├── pelvis
│   ├── torso
│   ├── chest_core
│   └── back_armor
├── head
│   ├── mask
│   ├── brow_plate
│   └── crystal_crown
├── left_arm
│   ├── shoulder_plate
│   ├── upper_arm
│   ├── forearm
│   └── fist
├── right_arm
│   ├── shoulder_plate
│   ├── upper_arm
│   ├── forearm
│   └── fist
├── left_leg
│   ├── thigh
│   └── foot
├── right_leg
│   ├── thigh
│   └── foot
└── roots_and_moss
    ├── root_back_left
    ├── root_back_right
    ├── root_forearm_left
    ├── root_forearm_right
    ├── moss_shoulder
    └── floating_stones
```

Keep the crystal crown, chest core, shoulder plates and root ornaments separate so they can animate independently.

## Step 3 — Greybox silhouette

Build the model with one neutral material first.

1. Create a wide torso volume.
2. Add a small recessed head.
3. Build two oversized shoulder plates. Make one slightly larger or more broken than the other.
4. Add thick upper arms and forearms.
5. Add compact legs with wide feet.
6. Add a broad chest plate with a square central core space.
7. Add three mineral shards on the head.
8. Add 3–5 root branches around the back and forearms.

Check front, side and back views. Terrava must feel heavy and grounded. Avoid a narrow waist or long thin limbs.

## Step 4 — Signature elements

### Layered stone armor
- Use overlapping cuboids with slightly different depths.
- Main torso: sandstone and brown stone.
- Shoulder plates: slate grey and dark stone.
- Add chipped corners using smaller offset cubes.
- Avoid random debris cubes that do not reinforce the silhouette.

### Root branches
- Build each root from 2–4 connected cuboids.
- Wrap roots around the forearms, shoulder edge and lower back.
- Use dark root bark for the base and lighter brown for exposed edges.
- Keep roots as separate groups for subtle movement.

### Moss and crystal crown
- Place moss primarily on top-facing surfaces and in armor seams.
- Crown uses three uneven green crystal shards.
- The center shard is tallest; side shards angle outward.
- Use pale green highlights on only a few crystal faces.

### Chest core
- Outer frame: dark stone.
- Middle frame: mineral green.
- Inner square: bright green-gold.
- Center pixels: pale yellow-green.
- The core should be visible from the front and remain the main focal point.

### Hands and feet
- Hands are heavy stone fists, not articulated human fingers.
- Feet should be wide and flat.
- Use dark soil tones in joints to create separation between stone segments.

## Step 5 — UV mapping

Suggested tile mapping:

- Main torso stone: tiles 02 and 06.
- Dark joints and shadow: tiles 01 and 11.
- Shoulder plates: tiles 03 and 13.
- Roots: tiles 05 and 15.
- Moss: tiles 04 and 14.
- Crystal crown: tile 08.
- Face mask: tile 09.
- Chest core: tile 10.
- Gold trim: tile 07.
- Rune: tile 12.
- Bright stone highlights: tile 16.

For every cube:
1. Select the cube.
2. Open UV Editor.
3. Select the faces that need the same material.
4. Move and scale UVs inside the chosen 32×32 tile.
5. Preview the model with the atlas.
6. Check that no face crosses a tile boundary.
7. Repeat for all major geometry.

Do not stretch one tiny moss or crystal motif across a large face. Use a larger UV area or a simpler material region.

## Step 6 — Pivots

- `root`: centered between the feet.
- `body`: around the waist/lower torso.
- `head`: at the neck.
- Arms: at shoulder joints.
- Legs: at hip joints.
- Shoulder plates: attached to upper torso.
- Chest core: centered on the chest.
- Root ornaments: pivot at their attachment point.
- Floating stones: pivot around their own center.

Terrava should have slow, weighty animation. Do not rotate the entire body rapidly.

---

# 5. Animation plan

| Animation | Duration target | Movement |
|---|---:|---|
| `idle` | 3–4 seconds loop | Slow breathing, chest core pulses, small dust fall |
| `talk` | 2 seconds | Head turns slowly, one shoulder shifts |
| `cast` | 1.5–2 seconds | Both arms lower, roots extend, core brightens |
| `summon` | 2–3 seconds | Floating stones rise, roots spread from feet |
| `reward` | 2–3 seconds | Chest mineral rises and becomes the Earth Spirit Soul |
| `hurt` | 0.6 seconds | Heavy short recoil, small stone fragments shake |
| `defeat` | 3 seconds | Shoulder plates settle, roots retract, core dims |

The idle loop should communicate weight and age. Terrava should not bob rapidly like Zephyra.

---

# 6. Datapack VFX and gameplay presentation

Use datapack-controlled particles, sounds and entity states for VFX. Do not bake all particles into the Blockbench model.

| Event | Suggested visual |
|---|---|
| Idle | Occasional falling dust and tiny moss particles |
| Dialogue | Chest mineral emits a slow pulse |
| Trial begins | Ground cracks spread outward in a controlled ring |
| Earth trial | Temporary stone markers rise from approved ground positions |
| Spirit Soul reward | Chest core contracts into a floating green-gold soul |
| Defeat | Stone dust falls; roots sink into the ground |

For temporary walls and stone structures created by Earth skills, follow the project's temporary-block safety rules: prefer display entities when collision is not needed; if real blocks are placed, validate replaceable positions, record original block states and restore them after the effect. Never overwrite player builds or protected blocks.

---

# 7. Export and server integration

1. Save `terrava.bbmodel`.
2. Export using the exact format confirmed by the model renderer.
3. Place the model and texture in the correct BetterModel asset location.
4. Register the entity with MythicMobs if that is the selected runtime route.
5. Spawn one Terrava test entity in a private world.
6. Check model scale, shoulder width, root placement, UV seams and animation pivots.
7. Test with a normal vanilla client using the server resource pack.
8. Confirm the appearance is acceptable without shaders.
9. Connect the entity to the Rootbound Citadel dialogue, Earth Trial and Spirit Soul reward only after the model passes.

**Architecture boundary:** Datapack manages trial triggers, timers, state and particle choreography; TripMonogatariCore manages Spirit Soul ownership and player progression; the compatible model renderer displays custom geometry and animations. The custom animated model is not created by a datapack alone.

---

# 8. Acceptance checklist

### Texture
- [ ] 128×128 PNG loads in Blockbench.
- [ ] All 16 material tiles stay inside their 32×32 regions.
- [ ] Brown, stone and soil remain dominant.
- [ ] Moss and green crystal are accents, not full-body colors.
- [ ] No blur or anti-aliasing.

### Geometry
- [ ] Terrava has a broad, grounded silhouette.
- [ ] Shoulder plates are large and slightly asymmetrical.
- [ ] Head is recessed beneath a brow plate.
- [ ] Chest core is visible from the front.
- [ ] Roots wrap around the body without cluttering the silhouette.
- [ ] Feet are broad and stable.
- [ ] Cube count stays near 46–58 unless justified.

### Animation
- [ ] Idle is slow and weighty.
- [ ] Head and arms rotate around correct pivots.
- [ ] Root ornaments move subtly.
- [ ] Reward animation clearly communicates Spirit Soul transfer.
- [ ] Dust and particles do not obscure the face/core.

### Runtime
- [ ] Export format confirmed for the installed renderer.
- [ ] Model works on Paper 26.3.
- [ ] Vanilla client sees the model through the server resource pack.
- [ ] Zero-shader appearance is acceptable.
- [ ] Hitbox and visual scale are aligned.

---

## 9. Design distinction from Stone Guardian

Terrava is the ancient Spirit Keeper: tall, broad, ceremonial, moss-covered, with a mineral crown and layered root armor.

Stone Guardian is the trial enemy: lower, wider, more fortress-like, with oversized fists, a smaller head and heavier back plates. Do not reuse Terrava's exact geometry and simply darken the texture.
