# TRIP MONOGATARI — SPIRIT REALM
# BLOCKBENCH MODEL REDESIGN & PRODUCTION SPEC

**Version:** 1.0  
**Status:** `PROPOSED / ART PRODUCTION BRIEF`  
**Target:** Blockbench 4.x+ · Minecraft Java · Paper 26.3 · Vanilla Client · Zero-Shader  
**Asset set:** 4 Ancient Spirit Keepers + 4 Elemental Trial Guardians  
**Reference:** `02_spirit_realm_8_models_3d.webp`  
**Goal:** Redesign all eight models so they look like finished Minecraft fantasy entities, not simple stacked cubes. Preserve a readable voxel silhouette, practical Blockbench geometry, clean UVs and low-cost animations.

---

## 0. Art direction: what must change from the first draft

The first concept sheet establishes the correct color identities and character names, but the models are too close to simple block mannequins. The redraw should preserve the recognizable elemental palette while improving:

1. **Silhouette:** each character must be recognizable from a distance, even without texture.
2. **Anatomy:** head, torso, arms and legs should feel intentionally proportioned. Avoid a plain rectangular body with cubes attached.
3. **Elemental identity:** each spirit needs a unique physical motif, not only a different color.
4. **Layering:** use large primary forms, medium armor/ornament forms and a few small focal details.
5. **Face and core:** give every spirit a clear face treatment and a strong chest/core focal point.
6. **Asymmetry:** use controlled asymmetry for ancient spirits. Avoid making every model a mirrored humanoid.
7. **Voxel discipline:** all forms remain cube-based or cuboid-based. No smooth organic meshes, no anti-aliased painted edges, no shader-dependent materials.
8. **Production practicality:** do not create hundreds of tiny cubes. Build a model that can be edited, UV-mapped and animated reliably.

### Visual target

- Minecraft fantasy voxel model, crisp hard-edged geometry.
- Strong silhouette with readable negative space between arms, torso and ornaments.
- 3–5 major value groups per model.
- One bright focal point: chest core, mask, crown or crystal.
- Secondary glow represented through bright texture colors and optional emissive support only if the renderer supports it.
- No dependence on bloom, shader lighting, normal maps or transparency tricks.
- Texture should carry material identity: basalt, obsidian, water crystal, ice, cloudstone, moss, roots and mineral veins.

### Shared model quality bar

| Feature | Target |
|---|---|
| Model style | Minecraft voxel fantasy |
| Main geometry | Cubes and cuboids |
| Suggested texture | 128×128 per boss/large spirit; 64×64 for simpler variants |
| UV | Box UV or carefully unfolded per-face UV |
| Cube count | Aim 35–65 per Ancient Spirit; 25–50 per Trial Guardian |
| Detail cubes | Keep small details purposeful; avoid noisy micro-cubes |
| Animation | Idle, Walk/Float, Talk/Alert, Attack, Hurt, Defeat/Reward |
| Texture | Hand-painted pixel texture, hard edges |
| Client requirement | Vanilla client with server resource pack |
| Lighting | Base color must read correctly without shaders |

Cube counts are targets, not hard limits. Merge adjacent geometry when it does not affect silhouette or animation.

---

## 1. Blockbench project setup

### 1.1 Choose the correct project format

Create the model in the format required by the actual runtime renderer.

- If the chosen BetterModel pipeline imports Bedrock-style entity geometry, use **Bedrock Entity**.
- If the pipeline expects a Java entity model or another supported format, use that exact format.
- Do not assume a Blockbench export is automatically compatible with every plugin.
- Keep an editable `.bbmodel` source for every model.
- Export runtime files only after testing one small prototype model on the Paper 26.3 test server.

### 1.2 Recommended canvas and scale

Use a consistent visual scale across all eight entities.

| Model | Target height | Target width | Target depth |
|---|---:|---:|---:|
| Cinderheart | 2.4 blocks | 1.45 blocks | 1.15 blocks |
| Nymara | 2.3 blocks | 1.65 blocks | 1.15 blocks |
| Zephyra | 2.2 blocks | 2.0 blocks including wind ornaments | 1.0 block |
| Terrava | 2.7 blocks | 1.9 blocks | 1.55 blocks |
| Flame Sentinel | 2.1 blocks | 1.55 blocks | 1.2 blocks |
| Water Warden | 2.1 blocks | 1.6 blocks | 1.2 blocks |
| Gale Spirit | 2.0 blocks | 2.0 blocks including wind fins | 1.0 block |
| Stone Guardian | 2.5 blocks | 1.9 blocks | 1.6 blocks |

These are approximate world-space targets. Set the Blockbench model's unit scale and pivot positions according to the selected export format.

### 1.3 Group hierarchy

Use consistent group naming so animations and future revisions are easier.

```text
root
├── body
│   ├── pelvis
│   ├── torso
│   ├── chest_core
│   └── back_detail
├── head
│   ├── skull
│   ├── face
│   └── crown_or_crest
├── left_arm
│   ├── upper_arm
│   ├── forearm
│   └── hand
├── right_arm
│   ├── upper_arm
│   ├── forearm
│   └── hand
├── left_leg
│   ├── thigh
│   └── foot
├── right_leg
│   ├── thigh
│   └── foot
└── ornaments
    ├── floating_parts
    ├── elemental_rings
    └── particles_anchors
```

For non-humanoid or floating models, retain the same root/body/head naming where practical, but do not force unnecessary legs onto a spirit.

### 1.4 Pivot rules

- Root pivot: at ground level, centered under the model.
- Torso pivot: around the waist or lower chest, depending on body design.
- Head pivot: at the neck.
- Arm pivots: at the shoulder joint, not the center of the arm cube.
- Leg pivots: at the hip.
- Floating ornaments: each ornament gets its own pivot at its rotation center.
- Rings: place pivot at the model's center.
- Do not animate the whole model by rotating every cube independently. Animate parent groups.

### 1.5 Texture and UV

Recommended palette workflow:

1. Block out all geometry using flat material colors.
2. Finish silhouette before detailed texture.
3. Unwrap large parts separately: head, torso, arms, legs, ornaments.
4. Reserve the brightest UV area for the face/core.
5. Use pixel clusters to describe material:
   - Basalt: broad dark planes with a few warm cracks.
   - Water crystal: stepped cyan highlights and dark blue facets.
   - Cloudstone: pale blue-white planes with subtle cyan seams.
   - Rootstone: layered browns, moss and mineral green.
6. Avoid random noise across every face. Texture should reinforce the form.
7. Keep emissive color areas in a separate documented region/layer if the renderer supports emissive textures. If not, use bright base colors.

---

# PART I — FOUR ANCIENT SPIRIT KEEPERS

## 2. Cinderheart — Ancient Spirit of Fire

**Residence:** Verdant Ember Sanctum  
**Target height:** 2.4 blocks  
**Silhouette keyword:** volcanic monarch, flame crown, broad shoulders, narrow waist  
**Primary palette:** obsidian black, basalt red, ember orange, molten gold

### 2.1 Redesign concept

Cinderheart should look like an ancient fire sovereign formed from cooled volcanic rock with a living furnace inside its chest. The silhouette should be imposing but not bulky like a golem.

**Do not** make it a plain humanoid with three orange cubes on its head. Its crown, shoulder shape and chest furnace must identify it immediately.

### 2.2 Geometry plan

| Part | Design | Approx. cube count |
|---|---|---:|
| Head | Angular basalt mask with narrow glowing eye slit | 4–6 |
| Flame crown | 3–5 stepped flame tongues rising from the skull | 5–7 |
| Torso | Tapered chest armor, wider at shoulders | 5–7 |
| Chest furnace | Recessed square core with layered frame | 3–4 |
| Shoulders | Uneven volcanic pauldrons, one slightly larger | 4–6 |
| Arms | Segmented basalt forearms with ember seams | 6–8 |
| Hands | Heavy angular gauntlets | 2–4 |
| Lower body | Split robe/rock plates, not a single trouser cube | 4–6 |
| Back | Two short basalt fins with glowing cracks | 2–4 |

**Total target:** 35–50 cubes.

### 2.3 Signature details

- Crown rises in a three-pronged flame silhouette.
- Chest core is square, bright gold at the center, orange around it, dark basalt frame outside.
- One shoulder has a broken volcanic plate.
- Add 2–3 bright crack lines on forearms and lower torso.
- Hands should look like compact stone gauntlets, not human fingers.

### 2.4 Texture palette

| Material | Color |
|---|---|
| Obsidian shadow | `#211D27` |
| Basalt | `#3B2930` |
| Heated basalt | `#71362D` |
| Ember orange | `#E66A24` |
| Flame gold | `#FFC34D` |
| Core highlight | `#FFF0A0` |

### 2.5 Animation plan

- **Idle:** chest core pulses; crown flames rise/fall by a few pixels; shoulders shift subtly.
- **Talk:** head tilts; core brightens on dialogue beats.
- **Summon:** arms spread; crown expands; ember particles rise.
- **Reward:** chest core detaches visually and contracts into the Flame Spirit Soul.
- **Defeat:** crown dims from gold to orange, then dark red.

---

## 3. Nymara — Ancient Spirit of Water

**Residence:** Moonwell Sanctuary  
**Target height:** 2.3 blocks  
**Silhouette keyword:** graceful water oracle, floating droplets, crescent crest, flowing mantle  
**Primary palette:** deep ocean blue, teal, cyan, moonlit white

### 3.1 Redesign concept

Nymara should look fluid and ceremonial. Avoid a rigid blue robot. Its shape should suggest flowing water even though every part is made from cuboids.

Use a slim central body, a floating crescent/water crest and separated water ribbons that create negative space around the torso.

### 3.2 Geometry plan

| Part | Design | Approx. cube count |
|---|---|---:|
| Head | Smooth stepped water-mask with calm glowing eyes | 3–5 |
| Crest | Two crescent-like stepped fins, not simple antennae | 4–6 |
| Torso | Layered aquatic robe/armor | 5–7 |
| Chest pearl | Pale cyan square gem in a dark frame | 3 |
| Shoulder fins | Back-swept water fins | 4–6 |
| Arms | Slim segmented arms with cuff shapes | 4–6 |
| Lower body | Split flowing robe panels | 4–6 |
| Floating droplets | 3–5 small crystal cubes | 3–5 |
| Water ring | Segmented cuboid ring around waist | 4–6 |

**Total target:** 34–50 cubes.

### 3.3 Signature details

- Crescent crest should be wider than the head.
- Water ring floats around the waist with a visible gap at the front.
- Chest pearl is pale cyan, not bright white.
- Use layered robe panels to create a downward-flowing silhouette.
- Floating droplets must be separate groups for animation.

### 3.4 Texture palette

| Material | Color |
|---|---|
| Abyss blue | `#10334D` |
| Ocean blue | `#155A78` |
| Deep teal | `#167E91` |
| Water cyan | `#51C9D8` |
| Moonlit ice | `#B9F4F2` |
| Pearl highlight | `#E8FFFF` |

### 3.5 Animation plan

- **Idle:** water ring rotates slowly; droplets orbit at different heights.
- **Talk:** crest tilts; chest pearl ripples with alternating cyan shades.
- **Summon:** ring expands into a wider spiral; droplets converge toward the hands.
- **Reward:** droplets merge into a single Tide Spirit Soul.
- **Defeat:** ring falls and breaks into fading water particles.

---

## 4. Zephyra — Ancient Spirit of Air

**Residence:** Skyborne Monastery  
**Target height:** 2.2 blocks  
**Silhouette keyword:** floating monk, wing-like sleeves, halo of wind, feathered crown  
**Primary palette:** ivory, pale cyan, cloud white, muted gold

### 4.1 Redesign concept

Zephyra should be the most elegant and least grounded of the four. It should float rather than stand like a normal humanoid. Its broad wing-like sleeves and circular wind halo create a distinctive silhouette.

Do not use ordinary angel wings. The design is an air spirit, not a bird or angel.

### 4.2 Geometry plan

| Part | Design | Approx. cube count |
|---|---|---:|
| Head | Small calm mask with narrow eye line | 3–4 |
| Crown | Three floating feather/crystal pieces | 3–5 |
| Torso | Narrow ceremonial robe | 4–6 |
| Chest sigil | Square wind glyph with pale gold center | 2–3 |
| Shoulder mantle | Broad stepped panels angled outward | 4–6 |
| Wind sleeves | Long segmented cuboid ribbons | 6–8 |
| Lower robe | Two separated floating cloth panels | 3–5 |
| Halo | Segmented ring behind upper body | 6–8 |
| Floating ornaments | Small feather-like prisms | 2–4 |

**Total target:** 33–49 cubes.

### 4.3 Signature details

- Body should be narrow, with broad side silhouette.
- Shoulder mantle forms a shallow V shape.
- Halo sits behind the head and shoulders, not around the waist.
- Floating ornaments should have independent pivots.
- Lower body should taper into a floating robe, with no heavy boots.

### 4.4 Texture palette

| Material | Color |
|---|---|
| Cloud shadow | `#829DA2` |
| Pale slate | `#A9C8C8` |
| Cloud white | `#E6F4ED` |
| Wind cyan | `#A8E9E2` |
| Spirit gold | `#DCCF91` |
| Highlight | `#F8FFFF` |

### 4.5 Animation plan

- **Idle:** body floats; halo rotates slowly; sleeves sway in opposite directions.
- **Talk:** head inclines; halo pauses briefly then resumes.
- **Summon:** sleeves spread; halo separates into rotating segments.
- **Reward:** halo collapses into a small Gale Spirit Soul.
- **Defeat:** model rises slightly and dissolves into pale wind particles.

---

## 5. Terrava — Ancient Spirit of Earth

**Residence:** Rootbound Citadel  
**Target height:** 2.7 blocks  
**Silhouette keyword:** ancient root guardian, broad shoulders, stone mantle, crystal crown  
**Primary palette:** dark soil, brown stone, grey slate, moss green, mineral gold

### 5.1 Redesign concept

Terrava should be the largest and most grounded spirit. Its silhouette should be wide and stable, with a heavy stone torso and roots that connect it visually to the ground.

Avoid a simple square golem. Use overlapping rock plates, root-like cuboid branches and a mineral crown.

### 5.2 Geometry plan

| Part | Design | Approx. cube count |
|---|---|---:|
| Head | Stone mask partly hidden by mineral brow | 4–6 |
| Crystal crown | Three uneven green mineral shards | 3–5 |
| Torso | Layered stone chest with root seams | 6–8 |
| Chest core | Square mineral heart in a thick stone frame | 3–4 |
| Shoulders | Oversized asymmetrical boulder plates | 4–6 |
| Arms | Thick segmented stone arms | 6–8 |
| Hands | Blocky stone fists with root joints | 2–4 |
| Lower body | Wide stone legs and heavy feet | 4–6 |
| Roots | 3–5 cuboid roots extending from back/waist | 3–5 |

**Total target:** 35–52 cubes.

### 5.3 Signature details

- Shoulder plates must be visibly larger than the head.
- Chest core is green-gold, not neon green.
- Root details should wrap around the forearms and lower legs.
- One shoulder can carry a moss-covered rock plate.
- Feet must be broad and flat to communicate weight.

### 5.4 Texture palette

| Material | Color |
|---|---|
| Deep soil | `#3E352D` |
| Brown stone | `#665342` |
| Slate grey | `#77786E` |
| Moss | `#4E7042` |
| Mineral green | `#8BAE54` |
| Earth gold | `#C5A45F` |

### 5.5 Animation plan

- **Idle:** very slow torso movement; small particles fall from shoulders; chest mineral pulses.
- **Talk:** head turns slowly; one shoulder shifts.
- **Summon:** both arms lower; roots spread from feet; stone dust rises.
- **Reward:** chest mineral rises and becomes the Stone Spirit Soul.
- **Defeat:** shoulder plates settle downward; roots retract into the ground.

---

# PART II — FOUR ELEMENTAL TRIAL GUARDIANS

## 6. Flame Sentinel — Trial Guardian of Fire

**Trial:** Stage 3 — Controlled Inferno  
**Target height:** 2.1 blocks  
**Silhouette keyword:** aggressive furnace knight, split flame horns, heavy gauntlets  
**Palette:** dark crimson, black basalt, hot orange, molten gold

### 6.1 Redesign concept

Flame Sentinel is not a smaller copy of Cinderheart. It is a combat construct built to test the player's ability to control pressure and timing.

Its silhouette should be more angular and aggressive: forward-leaning torso, heavy fists, narrow head and two upright furnace horns.

### 6.2 Geometry plan

- Narrow mask head with bright eye slit.
- Two separated furnace horns.
- Heavy asymmetrical shoulder armor.
- Chest plate with a square orange furnace window.
- Oversized forearms designed for readable attack poses.
- Split lower armor, with visible gaps for leg movement.
- Back-mounted ember vents.

**Target cube count:** 30–45.

### 6.3 Combat animation hooks

- **Idle:** furnace window flickers.
- **Wind-up:** shoulders draw back and fists rise.
- **Slam:** torso leans forward; arms strike down.
- **Recovery:** horns dim briefly.
- **Defeat:** chest furnace extinguishes.

---

## 7. Water Warden — Trial Guardian of Water

**Trial:** Stage 3 — Still Water  
**Target height:** 2.1 blocks  
**Silhouette keyword:** aquatic sentinel, layered armor, fin shoulders, deep-sea mask  
**Palette:** navy, deep teal, cyan, pale aqua

### 7.1 Redesign concept

Water Warden should feel like an underwater temple protector. Make it heavier than Nymara, with a broad chest, fin-like shoulders and a mask resembling a deep-sea helmet.

Avoid making it look like a blue recolor of Flame Sentinel.

### 7.2 Geometry plan

- Rounded-by-steps deep-sea helmet.
- Narrow cyan eye slit.
- Broad layered torso armor.
- Shoulder fins angled backward.
- Forearms with water-channel grooves.
- Waist ring or side fins.
- Short sturdy legs for a grounded combat stance.

**Target cube count:** 30–45.

### 7.3 Combat animation hooks

- **Idle:** shoulder fins pulse outward.
- **Wind-up:** arms draw inward; water core brightens.
- **Water sweep:** one arm rotates across the body.
- **Wave cast:** both arms extend; water-channel ornaments move forward.
- **Defeat:** cyan core fades and drops into water particles.

---

## 8. Gale Spirit — Trial Guardian of Air

**Trial:** Stage 3 — The Unbound  
**Target height:** 2.0 blocks  
**Silhouette keyword:** floating agile duelist, split body, wind blades, rotating halo  
**Palette:** pale cyan, cloud white, blue-grey, pale gold

### 8.1 Redesign concept

Gale Spirit should be fast and elusive. It must have a very different silhouette from Zephyra: Zephyra is ceremonial and calm; Gale Spirit is sharp, compact and combat-oriented.

Use diagonal fins, separated floating parts and a forward-leaning posture.

### 8.2 Geometry plan

- Small angular mask.
- Two swept-back head fins.
- Compact chest core.
- Asymmetrical arm blades made from cuboids.
- Narrow lower body or floating waist block.
- Three separated wind shards around the back.
- Small segmented halo tilted diagonally.

**Target cube count:** 28–42.

### 8.3 Combat animation hooks

- **Idle:** model hovers with a slight diagonal tilt.
- **Wind-up:** floating shards align behind the body.
- **Dash:** torso leans forward; wind shards trail behind.
- **Gust attack:** arms spread; halo expands.
- **Defeat:** shards scatter outward and fade.

---

## 9. Stone Guardian — Trial Guardian of Earth

**Trial:** Stage 3 — The Unmoving Mountain  
**Target height:** 2.5 blocks  
**Silhouette keyword:** fortress golem, massive fists, layered rock plates, moss crystal  
**Palette:** dark grey, brown stone, moss, mineral green

### 9.1 Redesign concept

Stone Guardian should be the most physically imposing Trial Guardian. It should look like a moving section of the Rootbound Citadel.

Its proportions are wide and low, with a small head buried between enormous shoulders. Do not give it the same body proportions as Terrava.

### 9.2 Geometry plan

- Small recessed stone head.
- Thick brow plate and narrow glowing eyes.
- Very broad shoulders made from overlapping rock blocks.
- Large torso with a recessed green core.
- Massive forearms and fists.
- Short thick legs.
- Back plates resembling broken fortress masonry.
- Moss and root details at joints.

**Target cube count:** 35–50.

### 9.3 Combat animation hooks

- **Idle:** shoulders settle; dust falls from the back.
- **Wind-up:** one arm lifts slowly; chest core brightens.
- **Ground slam:** arm moves down; torso compresses.
- **Stagger:** upper body tilts and one shoulder drops.
- **Defeat:** rock plates fall inward and core dims.

---

# PART III — MODEL SHEET AND TEXTURE DELIVERABLES

## 10. Required Blockbench deliverable for each of the eight models

Every model must have the following files and previews:

### 10.1 Editable source

- `model_name.bbmodel`
- Clear group hierarchy.
- Correct pivots.
- No duplicate or unused cubes.
- Consistent naming.
- Texture embedded or linked with a stable relative path.

### 10.2 Model turnaround sheet

Create one orthographic sheet for each model containing:

1. Front view.
2. Back view.
3. Left view.
4. Right view.
5. Front 3/4 view.
6. Detail close-up of face/core.
7. Detail close-up of elemental ornament.
8. Optional animation pose callouts.

All views must use the same scale and camera angle. Do not use perspective distortion for the orthographic views.

### 10.3 Texture and UV sheet

For every model, include:

- Full texture atlas.
- UV layout overlay.
- Material palette swatches.
- Core/face region clearly marked.
- Optional emissive mask separated from base color if supported.
- Texture dimensions and export format.

### 10.4 Animation preview

At minimum:
- Idle.
- Talk/Alert.
- One signature action.
- Hurt or stagger.
- Defeat/reward.

The four Ancient Spirits also require a reward animation. The four Trial Guardians require an attack/wind-up animation.

---

## 11. Naming convention and folder structure

```text
spirit_realm_models/
├── ancient_spirits/
│   ├── cinderheart/
│   │   ├── cinderheart.bbmodel
│   │   ├── cinderheart.png
│   │   ├── cinderheart_uv.png
│   │   ├── cinderheart_turnaround.png
│   │   └── animations/
│   ├── nymara/
│   ├── zephyra/
│   └── terrava/
├── trial_guardians/
│   ├── flame_sentinel/
│   ├── water_warden/
│   ├── gale_spirit/
│   └── stone_guardian/
└── production_sheets/
    ├── palette_reference.png
    ├── scale_comparison.png
    └── animation_reference.png
```

Use lowercase snake_case for filenames and group names. Display names remain title case.

---

## 12. Production workflow in Blockbench

### Step 1 — Greybox silhouette

- Build only head, torso, limbs and major ornaments.
- Use one flat grey material.
- Export front, side and 3/4 previews.
- Check that all eight silhouettes are distinguishable at a small on-screen size.
- Do not begin detailed texturing yet.

### Step 2 — Refine proportions

- Compare each model against the target height/width table.
- Improve shoulder/head/torso ratios.
- Add asymmetry where it strengthens the design.
- Keep gaps between floating ornaments and body parts.

### Step 3 — Add elemental forms

- Fire: flame crown, basalt cracks, furnace core.
- Water: crescent crest, fins, floating droplets, water ring.
- Air: halo, wind sleeves, floating shards, feather-like prisms.
- Earth: rock plates, roots, moss, mineral crown.

### Step 4 — UV and texture

- Unwrap each body part.
- Paint material layers with controlled pixel clusters.
- Make face and core readable.
- Check texture under neutral lighting and without shaders.
- Avoid relying on emissive bloom.

### Step 5 — Rig and animate

- Set pivots before creating animations.
- Animate parent groups rather than individual cubes wherever possible.
- Keep idle loops subtle.
- Make attacks readable with a wind-up and recovery.
- Do not animate decorative parts so aggressively that the silhouette becomes noisy.

### Step 6 — Export and runtime test

- Export using the actual supported model format.
- Load the model on a Paper 26.3 test server with the production resource pack.
- Test at close, medium and far viewing distances.
- Check animation sync, hitbox alignment and model scale.
- Confirm no shader is required.
- Keep the `.bbmodel` as the source of truth.

---

## 13. Important implementation boundary: datapack, resource pack and model renderer

The phrase **Datapack-first / Zero-Shader** describes the gameplay and visual target, but it does not mean a vanilla datapack alone can create arbitrary animated 3D entity geometry.

Use this separation:

| Layer | Responsibility |
|---|---|
| Datapack | Trial logic, entity tags, timers, event triggers, particle choreography and gameplay state |
| Resource Pack | Textures, item models, sounds and client-side visual assets |
| Model renderer | Displays custom entity geometry and plays Blockbench animations |
| TripMonogatariCore | Player data, Spirit Soul ownership, quest validation and persistent state |
| MythicMobs | Trial Guardian AI and combat encounter logic, if retained in the chosen architecture |

Before producing all eight final models, build one small proof of concept (Cinderheart head + torso + idle animation) and verify the complete Blockbench → export → server → vanilla client pipeline. This avoids creating eight polished models in an unsupported format.

Do not describe a custom animated entity model as “datapack-only” unless the selected runtime has actually demonstrated that capability. The server can remain zero-shader and vanilla-client-friendly while using a server resource pack and a compatible model-rendering layer.

---

## 14. Final acceptance checklist

### Visual quality
- [ ] All eight silhouettes are distinct.
- [ ] Ancient Spirits look ceremonial/ancient, not like recolored mobs.
- [ ] Trial Guardians look combat-oriented and distinct from their corresponding Spirit.
- [ ] Face and chest/core are readable at normal gameplay distance.
- [ ] No model relies on smooth meshes or shader effects.
- [ ] Cube detail is controlled and does not create visual noise.

### Blockbench quality
- [ ] Each model has an editable `.bbmodel`.
- [ ] Group hierarchy is consistent.
- [ ] Pivots are placed at joints and rotation centers.
- [ ] UVs do not overlap unintentionally.
- [ ] Texture atlas is complete and correctly sized.
- [ ] Front/back/left/right/3-4 views are included.

### Runtime
- [ ] Export format is confirmed against the actual renderer.
- [ ] Model appears correctly on Paper 26.3.
- [ ] Vanilla client can view it with the server resource pack.
- [ ] Zero-shader appearance is acceptable.
- [ ] Animations play without desync.
- [ ] Model hitbox and visible body align well enough for combat.

---

## 15. Final art direction

The eight models must read as one coherent Spirit Realm collection, but each must have a different silhouette and material language:

- **Cinderheart:** volcanic monarch, living furnace, flame crown.
- **Nymara:** water oracle, crescent crest, orbiting droplets.
- **Zephyra:** floating air monk, wind halo, flowing cuboid sleeves.
- **Terrava:** ancient root titan, layered stone, mineral heart.
- **Flame Sentinel:** aggressive furnace knight.
- **Water Warden:** deep-sea temple protector.
- **Gale Spirit:** fast floating duelist.
- **Stone Guardian:** fortress golem.

The target is not simply “more cubes”. The target is **better shape design, better proportions, better material separation and animation-ready construction**. A model with 40 purposeful cubes is better than a model with 100 decorative cubes that has no readable silhouette.
