# TRIP MONOGATARI — ZEPHYRA
## Blockbench Model Production Guide

**Asset:** Zephyra — Linh Thể Phong  
**Version:** 1.0 — First production pass  
**Status:** `CONCEPT + BASE TEXTURE READY / MODEL BUILD GUIDE`  
**Target:** Minecraft Java · Paper 26.3 · Vanilla client + server resource pack · Zero-Shader  
**Residence:** Skyborne Monastery — Tu Viện Trên Mây  
**Suggested height:** 1.8–2.0 blocks  
**Texture atlas:** 128×128 PNG  
**Style:** Minecraft Fantasy Voxel, crisp hard-edged pixels

---

# 1. Production order

Follow the same asset pipeline established for Cinderheart:

1. Prepare the base material atlas.
2. Approve the character's silhouette and overall appearance.
3. Build the real geometry in Blockbench.
4. Unwrap and assign UVs.
5. Add pivots and animations.
6. Export through the confirmed model-rendering pipeline and test on Paper 26.3.

The provided texture is a **base material atlas**, not a final UV map for a finished model. Final UV placement must be completed after the geometry exists.

---

# 2. Texture deliverables

## 2.1 Files

- `ZEPHYRA_TEXTURE_ATLAS_128.png` — 128×128 base material atlas.
- `ZEPHYRA_TEXTURE_ATLAS_PREVIEW.png` — 512×512 nearest-neighbour preview.
- `ZEPHYRA_CONCEPT_SHEET.png` — overall visual target, turnaround, hierarchy, animation and Blockbench workflow.

## 2.2 Atlas layout

The texture uses 16 material tiles, each 32×32 pixels, arranged in a 4×4 grid.

| Tile | UV origin | Material / usage |
|---|---:|---|
| 01 | (0,0) | Cloud white |
| 02 | (32,0) | Cloud shadow |
| 03 | (64,0) | Sky cyan |
| 04 | (96,0) | Deep teal |
| 05 | (0,32) | Wind ribbon |
| 06 | (32,32) | Ice crystal |
| 07 | (64,32) | Gold trim |
| 08 | (96,32) | Spirit glow |
| 09 | (0,64) | Face mask |
| 10 | (32,64) | Chest core |
| 11 | (64,64) | Dark metal |
| 12 | (96,64) | Halo |
| 13 | (0,96) | Robe |
| 14 | (32,96) | Wind rune |
| 15 | (64,96) | Heated/cyan edge |
| 16 | (96,96) | Bright highlight |

**UV rule:** keep each face's UV rectangle inside its selected 32×32 tile. Do not allow a face to spill into another tile. Use nearest-neighbour texture sampling where supported.

## 2.3 Palette

| Material | Hex |
|---|---|
| Cloud white | `#E6F6F4` |
| Cloud shadow | `#688F9D` |
| Sky cyan | `#34A0B3` |
| Deep teal | `#193A4A` |
| Wind ribbon | `#A4E1E0` |
| Ice crystal | `#80CDD5` |
| Gold trim | `#C39D55` |
| Spirit glow | `#51D9DF` |
| Core highlight | `#DFFFFF` |

Keep the model predominantly white, pale cyan and muted teal. Gold should be used sparingly for the halo, chest ornament and small ceremonial details.

---

# 3. Character identity and visual direction

## 3.1 Identity

**Name:** Zephyra  
**Title:** Ancient Spirit of Air / Linh Thể Cổ Xưa của Phong  
**Residence:** Skyborne Monastery — Tu Viện Trên Mây  
**Role:** Spirit Keeper who tests the player's freedom, balance and control before granting the Wind Spirit Soul  
**Personality:** Calm, observant, elusive and patient

### Design principle

Zephyra is a floating ceremonial spirit, not an angel and not a bird. Its silhouette should communicate air through suspended parts, long wind ribbons, a circular halo and a light, narrow body.

Do not use ordinary feathered wings. Build the flowing shapes from stepped cuboids and separate ribbon-like voxel segments.

## 3.2 Silhouette

- Narrow floating torso.
- Small calm mask with pale cyan eyes.
- Segmented circular halo behind the head and shoulders.
- Three small floating crown crystals.
- Broad shoulder mantle that angles outward.
- Long separated wind sleeves, made from cuboid segments.
- Two or three lower robe ribbons that taper downward.
- No heavy boots; lower body should float.

The silhouette must remain recognizable with particles and wind trails turned off.

## 3.3 Suggested dimensions

| Part | Approx. dimensions | Notes |
|---|---:|---|
| Whole model | 1.8–2.0 blocks high | Excluding VFX |
| Halo | 0.9–1.1 blocks wide | Separate rotating group |
| Head | 0.30–0.35 blocks | Small mask |
| Torso | 0.45–0.55 blocks | Narrow ceremonial body |
| Wind sleeves | 0.55–0.75 blocks long | Segmented cuboids |
| Lower ribbons | 0.45–0.65 blocks | Floating robe panels |
| Chest core | 0.16–0.20 blocks | Bright cyan focal point |

**Geometry target:** 38–52 purposeful cubes. Avoid excessive micro-cubes.

---

# 4. Blockbench build guide

## Step 1 — Create project

1. Open Blockbench.
2. Choose `File → New`.
3. Select the model format supported by the installed BetterModel import pipeline.
4. Set texture resolution to 128×128.
5. Save as `zephyra.bbmodel`.
6. Import `ZEPHYRA_TEXTURE_ATLAS_128.png`.
7. Save a backup before adding geometry.

**Compatibility warning:** verify the exact Blockbench export format supported by the installed BetterModel version. Do not assume Java Entity, Bedrock Entity and generic model exports are interchangeable.

## Step 2 — Group hierarchy

```text
root
├── body
│   ├── torso
│   ├── chest_core
│   └── back_plate
├── head
│   ├── mask
│   └── crown_crystals
├── halo
│   ├── halo_left
│   ├── halo_top
│   ├── halo_right
│   └── halo_bottom
├── left_arm
│   ├── shoulder
│   └── wind_sleeve
├── right_arm
│   ├── shoulder
│   └── wind_sleeve
├── lower_ribbons
│   ├── ribbon_left
│   ├── ribbon_center
│   └── ribbon_right
└── ornaments
    ├── crystal_left
    ├── crystal_right
    └── crystal_top
```

Keep the halo, sleeves, lower ribbons and floating crystals in separate groups. These are the parts that give Zephyra its motion.

## Step 3 — Greybox silhouette

Build the main silhouette in one neutral material before texturing.

1. Make a narrow torso.
2. Add a small head and neck.
3. Add a broad shoulder mantle.
4. Build two long wind sleeves from 2–3 cuboids each.
5. Add three lower robe ribbons with visible gaps.
6. Build the halo from 6–8 separate cuboid segments.
7. Add the chest core as a small square focal point.
8. Add floating crystals around the halo.

Check the front, side and back views. The halo should not disappear behind the head in the front view, and the wind sleeves should not merge into one solid wing shape.

## Step 4 — Signature elements

### Wind halo
- Build a segmented ring behind the head.
- Use 6–8 cuboid sections rather than one solid ring.
- Add 2–3 small gold/cyan crystals around the ring.
- Keep the halo as a separate animated group.

### Wind sleeves
- Each sleeve uses 2–3 stepped cuboids.
- Angle the segments outward and slightly downward.
- Leave small gaps between segments to create a flowing silhouette.
- Avoid feather shapes; the visual language is air ribbons and cloudstone.

### Chest core
- Square cyan gem with a pale highlight.
- Dark teal frame around the gem.
- Place at the center of the torso.
- Animate its brightness subtly during idle and dialogue.

### Lower ribbons
- Use three separate cuboid strips.
- Make the center strip longest.
- Use pale cyan at the edges and cloud white on the broad faces.
- Keep the lower ribbons separate for gentle swaying animation.

## Step 5 — UV mapping

Suggested tile mapping:

- Mask: tile 09.
- Cloudstone body: tiles 01 and 02.
- Cyan armor: tiles 03 and 04.
- Wind sleeves/ribbons: tile 05.
- Crystal ornaments: tile 06.
- Gold halo details: tile 07.
- Chest core: tile 10.
- Dark joints and metal: tile 11.
- Halo segments: tile 12.
- Robe panels: tile 13.
- Wind rune: tile 14.
- Edge highlights: tiles 15 and 16.

For every cube:
1. Select the cube.
2. Open UV Editor.
3. Select the intended faces.
4. Move and scale UVs inside the correct 32×32 tile.
5. Preview all faces in the viewport.
6. Confirm no face crosses a tile boundary.
7. Repeat for all geometry.

Use large enough UV regions to preserve the pixel clusters. Avoid stretching a small highlight over an entire large face.

## Step 6 — Pivots

- `root`: centered beneath the floating body.
- `body`: around the torso center.
- `head`: at the neck.
- `halo`: at its geometric center.
- Arms: at shoulder joints.
- Lower ribbons: at their upper attachment points.
- Floating crystals: each has its own pivot.

Zephyra's halo and floating parts must rotate around their own centers, not around the model root.

---

# 5. Animation plan

| Animation | Duration target | Movement |
|---|---:|---|
| `idle` | 2–3 seconds loop | Body floats, halo rotates slowly, ribbons sway |
| `talk` | 1.5–2 seconds | Head tilts, chest core pulses once |
| `cast` | 1–1.5 seconds | Sleeves spread, halo segments rotate outward |
| `summon` | 2 seconds | Floating crystals gather, wind ring expands |
| `reward` | 2–3 seconds | Halo contracts into the Wind Spirit Soul |
| `hurt` | 0.5 seconds | Body recoils, halo briefly destabilizes |
| `defeat` | 2–3 seconds | Ribbons separate and fade into wind particles |

Keep idle movement restrained. The model must remain readable while a player is speaking to the Spirit Keeper.

---

# 6. Datapack VFX and gameplay presentation

Use datapack-controlled particles, sounds and entity states for the visual effects around the model. Do not build every particle effect into the Blockbench geometry.

| Event | Suggested visual |
|---|---|
| Idle | Sparse cyan-white particles rise around the halo |
| Dialogue | Chest core emits a short pulse |
| Trial begins | A circular wind ring expands from the floor |
| Wind trial | Spiral particles mark safe and unsafe movement zones |
| Spirit Soul reward | Halo contracts into a small glowing soul |
| Defeat | Model dissolves into pale wind particles |

Avoid a permanent dense particle cloud. Keep the face, chest core and silhouette visible.

---

# 7. Export and server integration

1. Save `zephyra.bbmodel`.
2. Export using the exact format confirmed by the model renderer.
3. Place the model and texture in the correct BetterModel asset location.
4. Register the entity with MythicMobs if that is the selected runtime route.
5. Spawn Zephyra in a private test world.
6. Check scale, halo orientation, UV seams and animation pivots.
7. Test using a normal vanilla client with the server resource pack.
8. Confirm the appearance is acceptable without shaders.
9. Connect the entity to the Spirit Realm dialogue, trial and Spirit Soul reward only after the model passes.

**Architecture boundary:** Datapack manages the trial, timers, state and particle choreography; TripMonogatariCore manages Spirit Soul ownership and player progression; the compatible model renderer displays custom geometry and animations. The custom animated model is not created by a datapack alone.

---

# 8. Acceptance checklist

### Texture
- [ ] 128×128 PNG loads in Blockbench.
- [ ] 16 material tiles remain within their 32×32 regions.
- [ ] White/cyan/teal remain the dominant colors.
- [ ] Gold is limited to ceremonial accents.
- [ ] No blur or anti-aliasing.

### Geometry
- [ ] Halo is segmented and independently animated.
- [ ] Sleeves are made from separated cuboids, not ordinary wings.
- [ ] Body remains narrow and floating.
- [ ] Lower ribbons have visible gaps.
- [ ] Chest core is readable from the front.
- [ ] Cube count stays near 38–52 unless justified.

### Animation
- [ ] Idle float is smooth.
- [ ] Halo rotates around its own center.
- [ ] Ribbons sway independently.
- [ ] Reward animation clearly communicates Spirit Soul transfer.
- [ ] VFX do not obscure the model.

### Runtime
- [ ] Export format is confirmed for the installed renderer.
- [ ] Model works on Paper 26.3.
- [ ] Vanilla client sees the model through the server resource pack.
- [ ] Zero-shader appearance is acceptable.
- [ ] Hitbox and visual scale are aligned.

---

## 9. Design distinction from Gale Spirit

Zephyra is the ancient Spirit Keeper: ceremonial, calm, symmetrical at first glance, with a large halo and long flowing sleeves.

The Gale Spirit trial guardian must be different: compact, sharp, diagonal, faster-looking and built around wind blades or floating shards. Do not reuse Zephyra's halo-and-sleeve silhouette for the trial guardian.
