# KAIDAIA — THE THREE WITCH SISTERS
## Complete 3D Asset & Engine Integration Production Guide

> **Project:** *Trip Monogatari* — PaperMC **26.3** (100% Vanilla Client, `pack_format: 97`)  
> **Primary Runtime Stack:** `BetterModel 3.8` + `MythicMobs 5.14` + `Oraxen 1.221` + `TripMonogatariCore`  
> **Secondary Export Targets:** Vanilla Datapack (`Animated Java` / `item_display`), Modded (`GeckoLib 4/5` `.geo.json`), Shaderpacks (`Iris` / `LabPBR 1.3`)  
> **Encounter Tier:** `MINI_BOSS` / `DUNGEON_BOSS` Trio Encounter (`plugin-config/MythicMobs/Mobs/group_4d_mini_bosses.yml` remaster)  
> **Authoring Standard:** Blockbench **5.0** (`model_format: "free"`, `box_uv: false`, 6-face completeness, `16 px/block`)  
> **Concept Reference Kit:** `out/kaidaia_witch_sisters/concept/sheet1_model_sheet.jpg` · `out/kaidaia_witch_sisters/concept/sheet2_uv_atlas_emissive.jpg`

---

## 1. Visual Reference Breakdown & Canonical Spec Lock

### 1.1. Trio Roster & Canonical Mapping to *Trip Monogatari*

Previously, `group_4d_mini_bosses.yml` assigned all three coven sisters to one legacy 16-cube placeholder (`trip_witch_sister.bbmodel`). This production guide upgrades the trio into **three visually distinct, shared-skeleton Blockbench assets** with dedicated staffs, silhouettes, and emissive signatures:

| Concept Archetype | *Trip Monogatari* Entity ID | Production Model ID | Target Height | World Voxels (`16 px/b`) | Posture & Silhouette Signature | Emissive Polarity |
|---|---|---|---|---|---|---|
| **Eldest Sister — Death** | `TRIP_BOSS_WITCH_KAIDAIA` | `trip_witch_death.bbmodel` | **4.8 blocks** | **77 px** (`76.8`) | Tall, gaunt necromancer; slight forward stoop (`-8° X`), exposed ribcage, skull/bone belt, long ragged ash hair, crooked charcoal hat | **Death Violet** (`#A855F7` → `#E9D5FF`) |
| **Middle Sister — Chaos** | `TRIP_BOSS_WITCH_MALIFICAIA` | `trip_witch_chaos.bbmodel` | **4.1 blocks** | **66 px** (`65.6`) | Compact, heavily hunched alchemist (`-18° X`), wide purple mantle, twin hip potion flasks, wispy ginger hair, amber-buckled purple hat | **Chaos Orange** (`#F97316` → `#FEF08A`) + Cyan flask accent (`#38BDF8`) |
| **Youngest Sister — Blood** | `TRIP_BOSS_WITCH_SYLVANAIA` | `trip_witch_blood.bbmodel` | **4.2 blocks** | **67 px** (`67.2`) | Upright aristocratic vampire-witch (`0° X`), twin curved devil horns piercing crimson hat, sleek black hair, trailing twin back ribbons | **Blood Crimson** (`#EF4444` → `#FECACA`) |

> [!IMPORTANT]
> **Concept-Sheet Discrepancies Resolved Before Production:**
> 1. **Stray AI Callout Labels (Sheet 1):** Bottom-right detail panel has typo `DETAUTS` and stray pointers (`Staff_Chaos` / `Robe_Base`) pointing to the Death Staff shaft. Ignore those callout labels; use the canonical names `staff_death`, `staff_chaos`, `staff_blood`, and `robe_lower`.
> 2. **Chaos Staff Orb Color (Sheet 1 vs. Sheet 2):** Sheet 1 depicts a violet-magenta chaos orb; Sheet 2 depicts a fiery orange-red orb matching Chaos's eye/buckle palette. **Canonical lock:** Use a **Chaos Orange-Gold core (`#F97316`/`#FEF08A`)** on `staff_chaos` with faint violet-magenta outer spark particles so each sister has a 100% readable color-coded silhouette at 32-block combat range (Death = Violet, Chaos = Orange, Blood = Crimson).
> 3. **Staff Grip Orientation:** Sheet 1 shows staffs standing vertically beside each witch for turnaround readability. In the playable `.bbmodel`, mount every staff shaft **through the clenched fist (`ri`/`li`) pointing forward along `-Z`** (with tilted rest-pose `idle` holding it upright at `~70°` X via keyframe, pitching forward into `-Z` for casting/strikes).

---

## 2. Geometry, Cube & Vertex Budgets

**Core Minecraft Law:** *Detail lives in the 16 px/block pixel-art texture and crisp silhouette, never in micro-voxel clutter.*

### 2.1. Render Vertex Math (Minecraft `BakedQuad` / `item_display`)

Because Minecraft renders per-face flat normals and non-shared per-face UVs:
- **1 Solid Cube (6 visible faces):** `6 quads` = `12 triangles` = **`24` render vertices** (8 spatial corners × 3 adjacent faces).
- **1 Zero-Thickness Alpha-Cutout Plane** *(hair locks, tattered hems, ribbons, flame/blood-drip sprites)*: Only 2 opposing faces (`north`/`south` or `east`/`west`) carry textures; the 4 zero-area edge faces MUST still be declared with `{"uv": [0,0,0,0], "texture": null}` for **Blockbench 5.0 6-face completeness**. Rendered cost = `2 quads` = `4 triangles` = **`8` render vertices**.

### 2.2. Per-Sister & Combined Encounter Budgets

All three models target `mc_lint.py --tier dungeon --target display` hard caps (**35–70 cubes**, **12–18 bones**, **≤ 35% zero-thickness planes**, **0 sub-pixel cubes < 1 unit**):

| Subsystem / Bone Group | Death (Eldest) Cubes / Planes | Chaos (Middle) Cubes / Planes | Blood (Youngest) Cubes / Planes | Notes |
|---|---|---|---|---|
| `root` / `pelvis` / `robe_lower` | 4 cubes / 4 planes | 4 cubes / 4 planes | 4 cubes / 4 planes | Layered skirt + 4-sided tattered hem planes |
| `l_leg` + `r_leg` (feet/shins) | 4 cubes / 0 planes | 4 cubes / 0 planes | 4 cubes / 0 planes | Skeletal shins (Death) vs. boots (Chaos/Blood) |
| `torso` + belt accessories | 9 cubes / 0 planes | 8 cubes / 0 planes | 5 cubes / 0 planes | Death: 3 rib bars + skull buckle + 3 bone toggles; Chaos: 3 hip potion bottles; Blood: bodice + chest gem + clasp |
| `cloak_back` / `ribbon_l,r` | 1 cube / 2 planes | 2 cubes / 2 planes | 0 cubes / 4 planes | Death: tattered back cloak; Chaos: mantle stole; Blood: twin independent ribbon tails |
| `h_head` (face + nose + brow + hair) | 5 cubes / 4 planes | 5 cubes / 2 planes | 4 cubes / 2 planes | Recessed `2×1` eyes under overhanging brow cube; Blood omits bulky villager nose |
| `hat_base` + `hat_tip` (+ horns) | 6 cubes / 0 planes | 6 cubes / 0 planes | 10 cubes / 0 planes | Brim + band + buckle + 3 tapered hat tiers; Blood adds 2×2-segment curved horns |
| `l_arm` + `l_forearm` + `r_arm` + `r_forearm` | 8 cubes / 0 planes | 8 cubes / 0 planes | 6 cubes / 0 planes | Wide bell sleeves (Death/Chaos) vs. fitted sleeves (Blood) |
| `ri` / `li` (Signature Staff) | 5 cubes / 2 planes | 5 cubes / 2 planes | 5 cubes / 2 planes | Twisted/gnarled shaft (3 segments), head ornament + alpha-cutout flame/sparks/drips |
| `vfx_*` + `tag_name` + `b_*` (Locators) | 0 cubes | 0 cubes | 0 cubes | Empty rig bones (0 render geometry) |
| **Per-Sister Total** | **42 cubes + 12 planes (54)** | **42 cubes + 10 planes (52)** | **38 cubes + 12 planes (50)** | **Cutout ratio:** `22.2%` / `19.2%` / `24.0%` (`≤ 35%` PASS) |
| **Bones (Rendered / Total)** | **14 rendered / 18 total** | **14 rendered / 18 total** | **14 rendered / 18 total** | Within `12–18` dungeon boss bone cap |
| **Triangles / Render Vertices** | **552 tris / 1,104 verts** | **544 tris / 1,088 verts** | **504 tris / 1,008 verts** | Crisp low-poly vanilla-authentic density |

**Combined Active Trio Arena Budget (All 3 Sisters Spawned Simultaneously):**
- **Total Elements:** `156` (`122` solid cubes + `34` cutout planes)
- **Total Rendered Triangles / Vertices:** **`1,600` triangles / `3,200` render vertices**
- **Total `item_display` Bone Entities (BetterModel / Animated Java):** **`42` display entities** across the entire coven fight (well under the 80–120 entity threshold for 20 TPS stability on Paper 26.3).

### 2.3. Critical `[-16, +32]` Display-Space Normalization Rule

> [!WARNING]
> **Tall Boss Java Item Bounds Trap (`4.8 blocks = 77 px > 32`):**
> Minecraft Java item JSON models strictly reject element coordinates outside `[-16, +32]` (`48 px` span). Because the sisters stand **66–77 px** tall at `1:1` world scale, a naive single-origin export will fail `mc_lint.py` (`rng_bad`) and break Vanilla `item_display` compilation.

Choose **one** of the two validated engineering workflows depending on target engine:

1. **Workflow A — BetterModel 3.8 Native `1:1` World Voxels (Recommended for *Trip Monogatari* Paper 26.3):**
   - Author the `.bbmodel` at true world scale (`Death = 77 px`, `Chaos = 66 px`, `Blood = 67 px`, `16 px/block`).
   - Keep **every bone's local element bounding box within `≤ 48 px` span** around its bone pivot. BetterModel automatically centers each bone's generated Java item JSON at `[8, 8, 8]` and applies per-bone `translation` offsets in the `item_display` transform matrix.
2. **Workflow B — Strict `0.5×` Authored Scale + `2.0×` Runtime Display Scale (Required for Vanilla Animated Java / Strict `mc_lint --target display`):**
   - Author all three sisters at half-voxel coordinates keeping all coords inside `[-16, +32]` and every cube ≥ `1.0` unit.
   - Apply a uniform **`scale: [2.0, 2.0, 2.0]`** (or `2.4×` for Death) on the root `item_display` / BetterModel `scale` option so in-game height renders at the exact `4.8b / 4.1b / 4.2b` targets while keeping 100% strict Java item compliance.

### 2.4. Strict Rotation & Coordinate Constraints

| Rule | `display` Target (BetterModel / Animated Java / Java Item) | `geckolib` Target (Fabric / Forge / NeoForge) |
|---|---|---|
| **Element Rest Rotation** | **Single axis ONLY**, multiples of **`22.5°`**, clamped to **`[-45°, +45°]`** | Free 3-axis Euler rotations |
| **Bone Group Rest Rotation** | Always **`[0, 0, 0]`** (all static pose angles live on elements or keyframes) | Always **`[0, 0, 0]`** |
| **Orientation & Grounding** | Face **North (`-Z`)**, centered **`X = 0`**, lowest sole at **`Y = 0.0`** | Same (X mirrored automatically on `.geo.json` export) |
| **Minimum Cube Thickness** | `≥ 1.0` unit on all non-zero axes (0 sub-pixel slivers) | `≥ 1.0` unit |
| **Blockbench 5.0 Faces** | All 6 face keys (`north`, `east`, `south`, `west`, `up`, `down`) present on every cube/plane | Same |

---

## 3. Skeletal Rigging, Pivots & Animation Specifications

### 3.1. Shared Coven Bone Hierarchy (`18` Bones per Sister)

```mermaid
flowchart TD
    root["root [0, 0, 0] (Ground Anchor)"] --> pelvis["pelvis (Hips / Center of Mass)"]
    root --> vfx_aura["vfx_aura_base [0, 1, 0] (Ritual Sigil Locator)"]
    root --> b_body["b_body (Sub-Hitbox AABB)"]

    pelvis --> l_leg["l_leg (Left Leg / Boot)"]
    pelvis --> r_leg["r_leg (Right Leg / Boot)"]
    pelvis --> robe_lower["robe_lower (Skirt + Tattered Hem)"]
    pelvis --> torso["torso (Chest / Spine / Belt)"]

    torso --> cloak["cloak_back (Death/Chaos Cloak OR Blood Ribbon Anchor)"]
    torso --> belt_acc["belt_acc (Death Skull-Belt / Chaos Potions / Blood Clasp)"]
    torso --> h_head["h_head (Head-Tracking Yaw/Pitch)"]
    torso --> l_arm["l_arm (Left Shoulder)"]
    torso --> r_arm["r_arm (Right Shoulder)"]

    h_head --> hat_base["hat_base (Brim + Band + Blood Horns)"]
    hat_base --> hat_tip["hat_tip (Secondary Flop / Crooked Tip)"]
    h_head --> tag_name["tag_name (Floating Boss Nameplate)"]

    l_arm --> l_forearm["l_forearm (Left Elbow / Sleeve)"]
    l_forearm --> li["li (Blood Staff Mount / Death & Chaos Cast Hand)"]
    l_forearm --> vfx_cast_l["vfx_cast_l (Off-Hand Spell Locator)"]

    r_arm --> r_forearm["r_forearm (Right Elbow / Sleeve)"]
    r_forearm --> ri["ri (Death & Chaos Staff Mount / Blood Cast Hand)"]
    ri --> vfx_staff_tip["vfx_staff_tip (Primary Beam / Orb / Flame Emitter)"]
```

### 3.2. Exact World-Voxel Pivot Table (`16 px = 1 block`)

Every child bone's geometry MUST **overlap `1.5–2.5` units into its parent** at the pivot so extreme casting/death rotations (`±60°`) never trigger `floating` or `detachment` warnings in `bbmodel_validate_animations`.

| Bone Name | Engine Tag Function | Death Pivot `[X, Y, Z]` (`4.8b`) | Chaos Pivot `[X, Y, Z]` (`4.1b`) | Blood Pivot `[X, Y, Z]` (`4.2b`) | Joint Overlap Rule |
|---|---|---|---|---|---|
| `root` | Ground origin | `[0, 0, 0]` | `[0, 0, 0]` | `[0, 0, 0]` | Feet touch `Y = 0` |
| `pelvis` | Root locomotion / bob | `[0, 22, 0]` | `[0, 17, 0]` | `[0, 19, 0]` | Overlaps upper thighs `2 px` |
| `l_leg` / `r_leg` | Stride limbs | `[±4, 22, 0]` | `[±4, 17, 0]` | `[±3.5, 19, 0]` | Hidden beneath `robe_lower` at rest |
| `robe_lower` | Skirt sway (`-X` lag) | `[0, 22, 0]` | `[0, 17, 0]` | `[0, 19, 0]` | Top starts `2 px` inside `pelvis` |
| `torso` | Spine pitch / hunch | `[0, 23, 0]` | `[0, 18, 0]` | `[0, 20, 0]` | Base seated `2 px` into `pelvis` |
| `cloak_back` | Rear cloak / ribbons | `[0, 41, 4]` | `[0, 34, 4.5]` | `[0, 36, 3.5]` | Anchored at upper shoulders (`-X` billow only) |
| `belt_acc` | Hanging skulls / flasks | `[0, 24, -4]` | `[0, 19, -4.5]` | `[0, 21, -3.5]` | Secondary swing `±12° X/Z` |
| `h_head` | Auto yaw/pitch look | `[0, 44, -1]` | `[0, 36, -3]` | `[0, 39, 0]` | Neck stub overlaps `torso` `2 px` |
| `hat_base` | Brim + Blood horns | `[0, 56, -1]` | `[0, 48, -3]` | `[0, 50, 0]` | Sits `1.5 px` over crown of `h_head` |
| `hat_tip` | Crooked upper tip flop | `[0, 67, 0]` | `[0, 58, -1]` | `[0, 59, 0.5]` | Delayed `0.12s` squash/whip |
| `tag_name` | Nameplate / HP anchor | `[0, 81, 0]` | `[0, 70, 0]` | `[0, 71, 0]` | `4 px` clear above hat tip |
| `l_arm` / `r_arm` | Shoulder ball joint | `[±9, 41, -0.5]` | `[±9.5, 34, -1.5]` | `[±7.5, 37, 0]` | Embedded `2 px` into torso shoulders |
| `l_forearm` / `r_forearm` | Elbow hinge | `[±9.5, 30, -0.5]` | `[±10, 24, -2]` | `[±8, 27, 0]` | Overlaps upper arm `2 px` |
| `ri` / `li` | Held staff socket | `[-9.5, 21, -3]` | `[-10, 16, -4]` | `[+8, 18, -2.5]` | Shaft passes through fist (`-Z` forward) |
| `vfx_staff_tip` | Particle / beam origin | `[-9.5, 42, -9]` | `[-10, 35, -9]` | `[+8, 37, -8]` | Centered inside Skull / Orb / Heart |
| `vfx_cast_l` | Off-hand hex emitter | `[+9.5, 21, -3]` | `[+10, 16, -4]` | `[-8, 18, -2.5]` | Empty bone (`0` cubes) |
| `vfx_aura_base` | Ritual circle center | `[0, 1, 0]` | `[0, 1, 0]` | `[0, 1, 0]` | Ground-plane VFX anchor |

### 3.3. Blockbench Right-Hand-Rule Rotation & Calibration

Model faces **North (`-Z`)**, Up is **`+Y`**, Model's Left is **`+X`**. Always run a 1-frame calibration render (`h_head +30° X`, `l_arm +30° X`, `cloak_back -20° X`) before authoring full clips:
- **`+X` Pitch:** Raises downward-hanging arms **FORWARD / OVERHEAD (`+70°..+125° X`)** for staff casting & slams; tilts head up to laugh/chant.
- **`-X` Pitch:** Hunches torso forward (`-10°..-22° X`); **billows capes, robes, and Blood's rear ribbons BACKWARD (`-14°..-32° X`)** — *NEVER apply `+X` to capes/ribbons or they clip straight through the chest and legs.*
- **`±Y` Yaw / `±Z` Roll:** Swings arms outward/inward for sweeping hex gestures (`l_arm -25° Z` flares left arm outward; `r_arm +25° Z` flares right arm outward).
- **Exact Euler XYZ Tip Placement:** For crooked multi-tier witch hats and Blood's 2-segment curved horns, compute child origins via Blockbench's intrinsic XYZ rotation matrix (`_rot_xyz`) and pull the child `1.5 px` back along the parent axis.

### 3.4. Mandatory 10-Clip Animation Specification

All clips follow **40–50% Anticipation → 10–15% Snap → 35–45% Follow-Through**, with `hat_tip`, `cloak_back`, `robe_lower`, and `belt_acc` staggered **`0.10–0.20 s`** behind `torso`. Bake linear keyframes every `0.10–0.15 s` on fast arcs for `item_display` fidelity.

| Clip Name | Loop Mode | Duration | Key Action & Sister Differentiation |
|---|---|---|---|
| `idle` | `loop` | `2.4 s` | Slow hover-breathe (`pelvis.y ±0.8 px`), subtle staff sway, `hat_tip` bob. Death: stooped stillness; Chaos: hunched brew-sway; Blood: upright float with slow ribbon drift (`-16°..-22° X`). |
| `walk` | `loop` | `1.1 s` | Witch stride (`l_leg`/`r_leg ±24° X`), `robe_lower` trailing `-12° X`, rhythmic staff plant. |
| `run` | `loop` | `0.75 s` | Aggressive forward pursuit (`torso -14° X`, `cloak_back -28° X`, staff swept back). |
| `attack` | `once` | `0.85 s` | Staff bolt cast: `0.35 s` pull-back (`ri +35° X`) → `0.12 s` snap forward (`ri +95° X`) emitting at `vfx_staff_tip` → `0.38 s` recoil. |
| `hurt` | `once` | `0.45 s` | Sharp recoil (`torso +14° X`, `h_head +18° X`, `hat_tip` whip lag) paired with `damagetint=true`. |
| `spawn` | `once` | `1.6 s` | Rise from ground (`root.pos.y -24 → 0`), arms spread (`±40° Z`), `vfx_aura_base` burst. |
| `phase_enrage` | `once` | `1.4 s` | Levitate `+6 px`, both arms raised `+115° X`, staff pointed skyward, intense cape billow (`-32° X`), emissive pulse. |
| `skill_1` | `once` | `1.5 s` | **Signature Sister Cast** (`0.8 s` telegraph → `0.15 s` snap → `0.55 s` recovery): Death *Soul Harvest Beam*; Chaos *Volatile Flask Barrage*; Blood *Crimson Lance*. |
| `skill_2` | `once` | `2.0 s` | **Coven Ritual Channel:** Staff planted at `Y = 0`, free hand traces overhead sigil while `vfx_aura_base` expands ring telegraph (`0.9 s`), followed by AoE detonation. |
| `death` | `hold` | `1.8 s` | **Prone Collapse (`root.rot.z = 0`, 0 `ground_sink`):** Stagger (`0.3 s`, `root.pos.y +1.5`), knees buckle, torso pitches to `-80° X` onto `Y ≈ 2.0`, arms `-56° X`, `ri`/`li` counter-pitched **`+50° X`** so staff rests flat on `Y = 0.5`. |

---

## 4. Texture Atlas, UV Layout & Palette Architecture

### 4.1. Atlas Packing Strategy: Master `256×256` vs. Per-Sister `128×128`

| Quadrant (UV Pixels) | Master `256×256` Assignment | Modular Per-Sister Export (`128×128`) | Recommended Target |
|---|---|---|---|
| **Q1** `(0, 0) → (127, 127)` | Eldest Sister — **Death** | `witch_death.png` + `witch_death_e.png` | **BetterModel 3.8 / Animated Java** (`0 WARN` in `mc_lint --tier dungeon`) |
| **Q2** `(128, 0) → (255, 127)` | Middle Sister — **Chaos** | `witch_chaos.png` + `witch_chaos_e.png` | **BetterModel 3.8 / Animated Java** |
| **Q3** `(0, 128) → (127, 255)` | Youngest Sister — **Blood** | `witch_blood.png` + `witch_blood_e.png` | **BetterModel 3.8 / Animated Java** |
| **Q4** `(128, 128) → (255, 255)` | Shared Staffs, Potions & Swatches | Split into `32×32` Oraxen/RP weapon textures (`staff_{death,chaos,blood}.png`) | **GeckoLib Unified Pack / Dual-Context Loot Weapons** |

### 4.2. Official 5-Ramp 4-Tone Color Palette (Strict 60–30–10 Split)

| Ramp Name | Role (60-30-10) | Shadow (Tone 1) | Base (Tone 2) | Mid-Light (Tone 3) | Highlight (Tone 4) |
|---|---|---|---|---|---|
| **Obsidian Charcoal** | 60% Death robe / hair / shadows | `#14131A` | `#23212C` | `#363342` | `#4E4A5C` |
| **Witching Purple** | 60% Chaos robe / 30% Death trim | `#2B1B3D` | `#4A2B6B` | `#6B3F94` | `#8F5EB8` |
| **Corrupted Blood Velvet** | 60% Blood robe / hat / ribbons | `#2D0A10` | `#59121E` | `#8C1D2E` | `#B82E42` |
| **Decayed Bone & Witchwood** | 30% Ribcage, skulls, skin, gnarled shafts | `#4A3B31` / `#7C7468` | `#6E5643` / `#A89F91` | `#8F735B` / `#CFC7B8` | `#B29478` / `#EDE8DC` |
| **Emissive Accents (`≤ 10%`)** | Eyes, runes, flasks, staff cores | **Death:** `#7E22CE` → `#A855F7` → `#E9D5FF` | **Chaos:** `#C2410C` → `#F97316` → `#FEF08A` *(+ `#38BDF8`)* | **Blood:** `#B91C1C` → `#EF4444` → `#FECACA` | Pure `#000000` elsewhere in `_e.png` |

### 4.3. Automated AI-to-Pixel Projection Workflow (`bbgen.py` + `img2atlas.py`)

Never paste raw Sheet 2 pixels directly into Blockbench. Generate exact `1:1` integer UV boxes via `.agents/skills/minecraft-rpg-3d-modeling/scripts/bbgen.py`, then project Sheet 2 via `scripts/img2atlas.py`:
- `paste_cross_net(...)` for 6-face unfolded heads, hats, torsos, sleeves, and skulls (integer pixel snap + ramp quantization + despeckle).
- `paste_ai_region(...)` for tattered cloak hems, hair strands, Blood's rear ribbons, and staff flame/drip alpha cutouts.
- `project_emissive_guide(...)` against Sheet 2's black-background glow pass to auto-generate `*_e.png` / `*_emissive.png` (`≤ 10%` surface coverage).

---

## 5. Shader Configurations & Rendering Pipeline

### 5.1. Tier 1 — Pure Vanilla 26.3 Client (`pack_format: 97`, Zero Mods / Zero OptiFine)

- **Option 1A — Split `glow_` Sub-Elements (Recommended Default for BetterModel 3.8):** Place emissive cubes/planes (eyes, runes, staff skull flame, chaos orb, blood heart, hip potions) on `glow_` child bones rendered with `brightness: {sky: 15, block: 15}`. Zero shader conflicts with Sodium/Iris.
- **Option 1B — Alpha-Encoded Vanilla Core Entity Shader (Single-Mesh Emissive):** Encode emissive pixels in the albedo alpha channel as **`alpha = 254` (`0.996`)** and override `assets/minecraft/shaders/core/entity.fsh` *(26.2/26.3 core shader)* to bypass lightmap and directional shading:

```glsl
// assets/minecraft/shaders/core/entity.fsh (MC 26.2/26.3)
int alphaInt = int(round(color.a * 255.0));
if (alphaInt == 254) {
    color.a = 1.0;
    float pulse = 0.90 + 0.10 * sin(GameTime * 1800.0);
    fragColor = linear_fog(vec4(color.rgb * pulse, 1.0) * ColorModulator, vertexDistance, FogStart, FogEnd, FogColor);
    return;
}
```

- **Animated Coven Bossbar & Relic Text Shader (`assets/minecraft/shaders/core/text.vsh` + `assets/trip_monogatari/shaders/include/animated_text.glsl`):**
  - **Death Violet:** `#A854F6` `(168, 84, 246)` / Shadow `(42, 21, 61)` — necrotic violet-lavender wave.
  - **Chaos Orange:** `#F87216` `(248, 114, 22)` / Shadow `(62, 28, 5)` — alchemical amber-violet flicker.
  - **Blood Crimson:** `#EE4244` `(238, 66, 68)` / Shadow `(59, 16, 17)` — rhythmic vampiric crimson pulse.
- **3D `item_display` VFX Particles:** Author under `assets/trip_monogatari/items/_particle/coven_*.json` using `minecraft:range_dispatch` + `minecraft:composite` (`normal` + `glow` tinted layers, `brightness: {sky: 15, block: 15}`) and register textures in `assets/minecraft/atlases/items.json`.

### 5.2. Tier 2 — Iris / Complementary / BSL Shaderpacks (`LabPBR 1.3`)

Ship paired `*_s.png` specular maps alongside albedo textures:
- **Red (`Smoothness`):** Bone Cloth/Velvet `20–35`, Witchwood `40`, Metal Buckles/Crossguard `185–210`, Potion Glass/Heart Crystal `230–245`.
- **Green (`F0`):** Cloth/Bark `12`, Glass `16`, Iron Buckle `230`, Gold Buckle `231`.
- **Blue (`Porosity / SSS`):** Cloth `32`, Bone/Heart Crystal `140`.
- **Alpha (`Emissive`):** **`255` = non-emissive**, **`0–254` = linear glow** (Eyes/Staff Cores `240–254`, Robe Runes/Flasks `140–190`).

### 5.3. Tier 3 — Modded (`GeckoLib 4/5`) & Bedrock (`_mer.png`)

- **GeckoLib:** Export `.geo.json` + `.animation.json` + `_glowmask.png` and register `AutoGlowingGeoLayer` on the entity renderer.
- **Bedrock Deferred / RTX:** Pack `*_mer.png` (`R` = Metallic, `G` = Emissive, `B` = Roughness = `255 - Smoothness`).

---

## 6. Engine Integration Playbook (*Trip Monogatari* Paper 26.3)

### 6.1. Deliverable & Deployment Paths

```text
out/kaidaia_witch_sisters/
├── build_kaidaia_coven.py
├── trip_witch_{death,chaos,blood}.bbmodel
├── concept/{sheet1_model_sheet.jpg,sheet2_uv_atlas_emissive.jpg}
├── textures/{kaidaia_coven_atlas.png,witch_{death,chaos,blood}{,_e,_s}.png}
├── renders/
├── particles/
└── exports/

# Production Deploy Targets:
plugin-config/BetterModel/models/trip_witch_{death,chaos,blood}.bbmodel
plugin-config/MythicMobs/Mobs/group_4d_mini_bosses.yml
plugin-config/MythicMobs/Skills/trip_boss_skills_4d.yml
resourcepack/trip_monogatari/assets/trip_monogatari/items/weapon/staff_{death,chaos,blood}.json
```

### 6.2. MythicMobs 5.14 + BetterModel 3.8 Integration Snippet

Bind `TRIP_BOSS_WITCH_KAIDAIA` → `trip_witch_death`, `TRIP_BOSS_WITCH_MALIFICAIA` → `trip_witch_chaos`, and `TRIP_BOSS_WITCH_SYLVANAIA` → `trip_witch_blood` in `group_4d_mini_bosses.yml`, triggering skills from `@ModelPart{mid=trip_witch_<sister>;pid=vfx_staff_tip}` and `@ModelPart{mid=trip_witch_<sister>;pid=vfx_aura_base}` with mandatory 16-tick (`0.8 s`) telegraph rings before active damage ticks.

### 6.3. Standalone Dual-Context Staff Drops

Author `staff_death.json`, `staff_chaos.json`, and `staff_blood.json` using `minecraft:select` on `minecraft:display_context` (`32×32` 2D GUI sprite vs. `≤ 35`-cube 3D held model with `.png.mcmeta` animated emissive frames).

---

## 7. Mandatory 5-Gate QA & Validation Protocol

1. **Static Lint:** `python .agents/skills/minecraft-rpg-3d-modeling/scripts/mc_lint.py out/kaidaia_witch_sisters/trip_witch_<sister>.bbmodel --tier dungeon --target display` → `0 ERROR`.
2. **Geometry Validation:** `bbmodel_validate` → `0 Errors`, `0 Floating`, `0 Degenerate`, `0 Mirror warnings`.
3. **Animation Validation:** `bbmodel_validate_animations` → `0 Errors`, `0 Warnings` across all 10 clips (`0 detachment`, `0 ground_sink`).
4. **Visual Inspection Loop:** `bbmodel_contact_sheet` side-by-side against Sheet 1 & Sheet 2 (`front`, `right`, `back`, `3/4`, peak `skill_1`, `skill_2`, end `death`), achieving **MC-ness score ≥ 12/16**.
5. **Pack & Server Integration Validation:** `python tests/validate.py` and `python .agents/skills/minecraft-rpg-datapack-craft/scripts/dp_lint.py --dp datapack/trip_monogatari --rp resourcepack/trip_monogatari --target 26.3` → `0 Errors`, plus `bbmodel_web_url` live 3D review.
