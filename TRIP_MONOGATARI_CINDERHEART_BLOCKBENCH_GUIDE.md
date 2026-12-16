# TRIP MONOGATARI — CINDERHEART
## Blockbench Model Production Guide

**Asset:** Cinderheart — Linh Thể Hỏa  
**Version:** 1.0 — First production pass  
**Status:** `CONCEPT + BASE TEXTURE READY / MODEL BUILD GUIDE`  
**Target:** Minecraft Java · Paper 26.3 · Vanilla client + server resource pack · Zero-Shader  
**Suggested model scale:** approximately 1.8 blocks tall  
**Texture atlas:** 128×128 PNG  
**Model style:** Minecraft Fantasy Voxel, hard pixel edges

---

# 1. Production order

This asset is designed in the following order:

1. Create the base material texture atlas.
2. Approve the overall character appearance and silhouette.
3. Build the actual geometry in Blockbench.
4. Assign UVs using the texture atlas.
5. Add animations and export through the confirmed model-rendering pipeline.
6. Test in the Paper 26.3 server with a vanilla client and the server resource pack.

The texture image provided in this first pass is a **base material atlas**. It is not yet a final UV unwrap for a finished model. The final UV layout must be adjusted after the Blockbench geometry is built.

---

# 2. Texture deliverables

## 2.1 Files

- `CINDERHEART_TEXTURE_ATLAS_128.png` — 128×128 base material atlas.
- `CINDERHEART_TEXTURE_ATLAS_PREVIEW.png` — enlarged 512×512 nearest-neighbour preview for inspection.
- Overall model concept sheet — use the generated Cinderheart overview image as the visual target for proportions, armor, crown and effects.

## 2.2 Texture atlas layout

The atlas is divided into 16 tiles. Each tile is 32×32 pixels.

| Tile | UV origin (x,y) | Material / usage |
|---|---:|---|
| 01 | (0,0) | Obsidian, dark armor |
| 02 | (32,0) | Basalt, main stone |
| 03 | (64,0) | Volcanic rock, shoulder plates |
| 04 | (96,0) | Molten cracks |
| 05 | (0,32) | Crimson robe |
| 06 | (32,32) | Robe shadow |
| 07 | (64,32) | Gold trim |
| 08 | (96,32) | Ember glow |
| 09 | (0,64) | Face mask |
| 10 | (32,64) | Chest core |
| 11 | (64,64) | Dark metal |
| 12 | (96,64) | Flame crown / flame parts |
| 13 | (0,96) | Ash cloth |
| 14 | (32,96) | Fire rune |
| 15 | (64,96) | Heated armor edge |
| 16 | (96,96) | Bright highlight |

**UV rule:** For a face using a tile, keep its UV rectangle inside that tile's 32×32 boundary. Leave a small pixel margin near tile edges if the renderer uses texture filtering. For pixel-art rendering, use nearest-neighbour filtering where supported.

## 2.3 Color palette

| Material | Hex |
|---|---|
| Obsidian | `#1C151D` |
| Basalt | `#302327` |
| Volcanic red | `#692F2B` |
| Crimson robe | `#851E27` |
| Ember orange | `#EF5C16` |
| Flame gold | `#FFD258` |
| Core highlight | `#FFF0A0` |
| Ash cloth | `#6F453A` |

Do not paint every surface orange. The main body should remain dark, with orange and gold reserved for cracks, the crown and the chest core.

---

# 3. Overall character design

## 3.1 Identity

**Name:** Cinderheart  
**Title:** Ancient Spirit of Fire / Linh Thể Cổ Xưa của Hỏa  
**Residence:** Verdant Ember Sanctum  
**Role:** Spirit Keeper who tests the player's resolve and grants the Flame Spirit Soul  
**Personality:** Proud, disciplined, intense, protective of the ancient flame

### Visual silhouette

- Compact humanoid spirit, approximately 1.8 blocks tall.
- Angular basalt mask with narrow glowing eyes.
- Three-to-five pronged flame crown.
- Broad but asymmetrical volcanic shoulders.
- Square furnace core in the chest.
- Layered split robe made from dark red and black cuboids.
- Small floating embers or flame ornaments around the body.
- No ordinary human fingers; hands are stone gauntlets.

The silhouette must still be recognizable when all particle effects are disabled.

## 3.2 Model proportions

Use 16 pixels per block as the planning reference. Exact runtime scale depends on the selected model renderer and its scaling configuration.

| Part | Approx. dimensions (blocks) | Notes |
|---|---:|---|
| Whole model | 1.8 high | Excluding large optional VFX |
| Head + crown | 0.48 high | Crown is a separate animated group |
| Torso | 0.55 high | Tapered waist, broad shoulders |
| Arms | 0.55 high | Segmented gauntlets |
| Lower robe | 0.55 high | Split into 2–3 panels |
| Chest core | 0.18–0.22 wide | Bright focal point |

**Geometry target:** approximately 35–50 purposeful cubes. Do not chase a high cube count. A clear silhouette is more valuable than decorative micro-cubes.

---

# 4. Blockbench build guide

## Step 1 — Create the project

1. Open Blockbench.
2. Choose `File → New`.
3. Select the entity/model format supported by the actual BetterModel import pipeline.
4. Set texture resolution to 128×128.
5. Save the editable source as `cinderheart.bbmodel`.
6. Import `CINDERHEART_TEXTURE_ATLAS_128.png` as the project texture.
7. Keep a backup of the empty project before adding geometry.

**Important:** Do not assume every Blockbench format can be imported by every BetterModel version. Confirm the supported format with a tiny test entity before building the complete model.

## Step 2 — Create the group hierarchy

Use this hierarchy:

```text
root
├── body
│   ├── torso
│   ├── chest_core
│   ├── back_armor
│   └── waist
├── head
│   ├── mask
│   ├── face
│   └── flame_crown
├── left_arm
│   ├── shoulder
│   ├── upper_arm
│   └── gauntlet
├── right_arm
│   ├── shoulder
│   ├── upper_arm
│   └── gauntlet
├── lower_robe
│   ├── front_panel
│   ├── left_panel
│   └── right_panel
└── ornaments
    ├── back_fins
    ├── ember_01
    ├── ember_02
    └── ember_03
```

Keep the crown, chest core and floating embers in separate groups so they can animate independently.

## Step 3 — Build the greybox

Build the model without detailed texture first.

1. Torso: one tapered main body volume.
2. Head: one angular mask volume.
3. Shoulders: two separate plates, with one slightly larger.
4. Arms: upper arm and forearm groups.
5. Lower robe: three overlapping panels.
6. Feet: small dark stone feet, mostly hidden by the robe.
7. Crown: three large flame prisms plus two smaller side pieces.
8. Chest core: square layered gem in the center of the torso.

Check front, side and back silhouettes before adding small ornaments.

## Step 4 — Add signature details

### Flame crown
- Three main flame prisms rise from the top of the head.
- Two smaller side flames angle outward.
- Use orange as the main color and pale gold for the front-facing highlight.
- Keep the crown attached to `head/flame_crown`.

### Chest furnace
- Outer frame: dark basalt.
- Middle frame: ember orange.
- Inner core: bright gold.
- Center pixel cluster: pale yellow/white.
- Keep it square and readable from the front.

### Volcanic shoulders
- Use overlapping cuboids, not a single large cube.
- Add one broken edge on the left shoulder.
- Add a few thin molten-crack strips.
- Keep cracks sparse so the texture does not become noisy.

### Robe
- Use a dark crimson base.
- Add black shadow panels.
- Add one central gold rune near the bottom.
- Split the robe into separate panels to allow subtle motion.

## Step 5 — UV mapping

Use the 4×4 material tile layout from Section 2.

Suggested mapping:
- Mask: tile 09.
- Crown: tile 12, with tile 08 for hot highlights.
- Chest core: tile 10.
- Main torso armor: tiles 01 and 02.
- Shoulder armor: tiles 03 and 15.
- Robe: tiles 05 and 06.
- Gold trim: tile 07.
- Back ornaments: tiles 04 and 13.
- Rune: tile 14.
- Bright accents: tile 16.

For each cube:
1. Select the cube.
2. Open UV Editor.
3. Select the faces that need the same material.
4. Move/scale the UV rectangle inside the intended 32×32 tile.
5. Check that no face crosses into a neighbouring tile.
6. Preview the model with the texture applied.
7. Repeat for all major geometry.

Do not stretch one tiny pixel motif across a large face. Use a larger UV area or repeat a simple material patch.

## Step 6 — Add pivots

- `root`: centered at the feet.
- `body`: around the waist.
- `head`: at the neck.
- Arms: at shoulder joints.
- `lower_robe` panels: at the waist.
- `flame_crown`: parented to head.
- `chest_core`: centered on the chest.
- Ember ornaments: their own rotation pivots.

Correct pivots are essential. A perfectly textured model with incorrect pivots will look broken during animation.

---

# 5. Animation plan

| Animation | Duration target | Movement |
|---|---:|---|
| `idle` | 2–3 seconds loop | Gentle floating, chest pulse, crown flicker |
| `talk` | 1.5–2 seconds | Head tilt, small arm gesture |
| `summon` | 1.5 seconds | Arms open, crown rises, embers gather |
| `cast` | 1–1.5 seconds | One arm thrusts forward, chest core flashes |
| `reward` | 2–3 seconds | Chest core brightens and separates into Spirit Soul |
| `hurt` | 0.5 seconds | Short body recoil, core flicker |
| `defeat` | 2–3 seconds | Crown dims, embers scatter, model fades/dissolves |

Keep idle movement subtle. The model must remain readable while a player is talking to it.

---

# 6. VFX and in-game presentation

Use datapack-controlled particles and sounds for the effects around the model. Do not bake all VFX into the geometry.

| Event | Suggested visual |
|---|---|
| Idle | A few ember particles rising from the crown |
| Dialogue | Chest core pulses once |
| Trial begins | Circular flame ring expands around Cinderheart |
| Spirit Soul reward | Golden core contracts into a floating item |
| Defeat | Ember particles drift upward and disappear |

Avoid continuous high-volume particles. The spirit should remain visually clear even on a busy server.

---

# 7. Export and server integration

1. Save the `.bbmodel` source.
2. Export using the format confirmed by the model-rendering plugin.
3. Place the exported model and texture in the correct BetterModel asset directory.
4. Register the model with the MythicMobs entity configuration if that is the chosen runtime integration.
5. Spawn one test Cinderheart in a private test world.
6. Check model scale, hitbox alignment, texture filtering and animation.
7. Test with a normal vanilla client using the server resource pack.
8. Test at normal gameplay distance and in low-light areas.
9. Only after the test passes, connect the entity to the Spirit Realm quest and dialogue.

**Architecture note:** Datapack handles the Spirit Realm trial triggers, state and VFX; TripMonogatariCore handles Spirit Soul ownership and player progression; the compatible model renderer displays the custom geometry and animations. The model itself is not a datapack texture-only feature.

---

# 8. Acceptance checklist

### Texture
- [ ] 128×128 PNG opens correctly in Blockbench.
- [ ] Material tiles remain inside their 32×32 regions.
- [ ] Dark armor remains dark; orange/gold are accent colors.
- [ ] Chest core and face are readable at gameplay distance.
- [ ] No anti-aliasing or blur.

### Geometry
- [ ] Silhouette is recognizable without VFX.
- [ ] Crown has a clear flame shape.
- [ ] Chest furnace is centered.
- [ ] Robe is split into separate panels.
- [ ] Shoulders are asymmetrical but balanced.
- [ ] Cube count stays near the 35–50 target unless a detail is justified.

### Animation
- [ ] Idle loop has no sudden snapping.
- [ ] Head and arms rotate around correct pivots.
- [ ] Reward animation clearly communicates Spirit Soul transfer.
- [ ] Particles do not obscure the face/core.

### Runtime
- [ ] Export format confirmed with the installed renderer.
- [ ] Model works on Paper 26.3.
- [ ] Vanilla client displays the model with the server resource pack.
- [ ] Zero-shader appearance is acceptable.
- [ ] Hitbox and visual scale are aligned.

---

## 9. Next asset after Cinderheart

Do not start the other seven models until Cinderheart passes the runtime test. Once this first model is confirmed, reuse its project conventions:

- group naming;
- texture resolution;
- pivot conventions;
- animation naming;
- export path;
- server test procedure.

Then build Flame Sentinel as the second Fire model, deliberately making it more aggressive and combat-oriented than Cinderheart rather than recoloring the same geometry.
