> Đây là các ví dụ pose và dáng cơ thể cho nhân vật nguyên bản. Tùy chỉnh theo chiều dài chi, khớp, phong cách và định dạng thực tế. Các ví dụ nhắc tới nhân vật khác chỉ để so tỷ lệ. Không sao chép tài sản. Góc tự do nằm trên xương của rig hỗ trợ, không ép sang Java tĩnh. Dùng bbmodel_sample_pose và bbmodel_validate_animations để kiểm tra lại.

# Boss Archetypes, Anatomy Blueprints & Blockbench Rotation Cheat Sheet

Các số liệu bên dưới là ví dụ. Ưu tiên bảng ngân sách và loại asset trong SKILL.md. Kiểm hướng quay bằng render trước khi dựng toàn bộ chuyển động.

## 1. Blockbench Right-Hand-Rule Rotation Cheat Sheet

Model faces **North (`-Z`)**, **Up is `+Y`**, **Left (model's left / viewer's right in front view) is `+X`**.

| Rotation Axis | Positive Angle (`+θ`) Effect on Forward (`-Z`) / Up (`+Y`) | Practical Boss Usage |
|---|---|---|
| **`+X` (Pitch)** | Pitches `-Z` **UP** (`+Y`); pitches `+Y` **BACK** (`+Z`); pitches hanging **`-Y` FORWARD (`-Z`)** | Tilting a head back to roar; **raising downward-hanging arms FORWARD/OVERHEAD (`+95°..+130°` X)**; stretching quadruped **front legs FORWARD (`+74°..+82°` X)** in `death` |
| **`-X` (Pitch)** | Pitches `-Z` **DOWN** (`-Y`); pitches `+Y` **FORWARD (`-Z`)**; pitches hanging **`-Y` BACKWARD (`+Z`)** | Curving a beak/proboscis **downward**; lowering a vertical **`+Y` sauropod neck ALL THE WAY FLAT (`-76°..-84°` X)**; **billowing hanging capes/cloaks BACKWARD (`-14°..-32°` X)** behind the boss (NEVER `+X` on capes or they clip through the chest!) |
| **`+Y` (Yaw)** | Rotates `-Z` toward **`-X`** (model's right / inward from `+X` side) | Curving right-side pincers/horns **inward** (`+X` side uses `+Y` to hook inward toward `X=0`) |
| **`-Y` (Yaw)** | Rotates `-Z` toward **`+X`** (model's left / outward from `+X` side) | Flaring `+X` mandible/wing/shoulder **outward** away from centerline |
| **`+Z` (Roll)** | Tilts `+Y` toward **`-X`** (inward from `+X` side) | Sloping shoulders/trapezius inward; banking wings down on `+X` side |
| **`-Z` (Roll)** | Tilts `+Y` toward **`+X`** (outward from `+X` side) | Flaring bat ears, horns, or deltoid crests **outward** on `+X` side |

### Exact Euler XYZ Tip Formula (`_rot_xyz`) & Bidirectional Wingtip UVs
Keep **all bone groups at rest `rotation = [0, 0, 0]`** and apply static sweep/arch rotations to elements. Compute exact child bone origins (e.g., elbow → outer wing, wingtip spar, curved horn segments) with Blockbench's intrinsic XYZ Euler matrix:
```python
def _rot_xyz(dx, dy, dz, rx_d, ry_d, rz_d):
    rx, ry, rz = map(math.radians, (rx_d, ry_d, rz_d))
    # Rotate around X, then Y, then Z (matches Blockbench element rotation)
    y1, z1 = dy*math.cos(rx) - dz*math.sin(rx), dy*math.sin(rx) + dz*math.cos(rx)
    x2, z2 = dx*math.cos(ry) + z1*math.sin(ry), -dx*math.sin(ry) + z1*math.cos(ry)
    x3, y3 = x2*math.cos(rz) - y1*math.sin(rz), x2*math.sin(rz) + y1*math.cos(rz)
    return x3, y3, z2
```
- **Joint Overlap Rule:** Start every child bone/segment **`0.5–2.0` units inside** the computed tip of its parent spar/limb so extreme animation swings (`±60°`) NEVER trigger `floating` or `detachment` warnings.
- **Tapered 3-Stage Wingtip UV Rule:** For outer tapered membrane tiles (`bat_tip`, tapering left-to-right from full height to a razor tip), flip UVs horizontally depending on side AND face so BOTH `north` and `south` faces point outward:
  - Right/Left wing outer membrane: `north` uses `[u0, v0, u1, v1]` on `+X` wing and `[u1, v0, u0, v1]` on `-X` wing; `south` uses the opposite horizontal direction so the membrane tapers cleanly from both front and back camera angles.
- **Off-Center Coiled Segment Rule:** On S-curved serpentine bosses (`Void Worm`), NEVER call `mirror_cube` (mirrors across `X = 0`) on segments where `cx != 0`. Compute flank armor & side fins explicitly at `cx + offset` and `cx - offset` with neutral suffixes (`_a`, `_b`) to avoid detached stray blocks.

---

## 2. The 5 AAA Boss Archetypes & Blueprints

### Archetype A — Dark Fantasy Knight / Samurai / Necromancer
*Examples: Crow Knight, Fallen King, Shogun, Mega Knight, Necromancer, Hollow King*
- **Scale:** `2.4–3.5 blocks` tall (`38–56 px`), broader shoulders than player (`1.4×` shoulder-to-waist ratio).
- **Silhouette Keys:**
  - Layered multi-tier pauldrons (2–3 angled overlapping plates with `inflate: 0.3`).
  - Dramatic headgear: sweeping horns, samurai kabuto crest, floating halo/crown, or hooded cowl with shadowed face + glowing emissive eyes.
  - Tattered 3-bone cloak/cape + waist tassets made from **zero-thickness alpha-cutout planes** (animated with delayed lag).
  - Oversized signature weapon attached to `ri` / `right_hand` bone (greatsword, halberd, scythe, staff).
- **Bone Count:** 16–24 bones.
- **Signature Animations:** Heavy 2-handed overhead cleave (0.6s windup → 0.15s slam → 0.5s recovery), sweeping combo slash, summoning stance (staff raised + cape billowing).

### Archetype B — Quadruped Abyssal Beast / Colossal Brute / Minotaur
*Examples: Warped Mosco, Grimgar the Ferocious Bugbear, Baron Gorgemore, Redstone Golem, Sculk Goliath*
- **Scale:** `3.0–5.0 blocks` tall (`48–80 px`). **NEVER default quadruped beasts to stiff bipedal stone-golem boxes!**
- **Silhouette Keys (Quadruped Abyssal Beast — e.g. Warped Mosco):**
  - Low center of gravity with a **steeply hunched, sloped armored carapace** curving down toward the rear, exposing a **glowing crimson ribcage** and dangling undersides beneath the shell.
  - Distinct forward-slung head separated from shoulders: twin curved horns, glowing deep-set eyes, and articulated mandibles or **5-segment curved proboscis**.
  - Massive forward-planted forelimbs (`4 splayed borderless-emissive claws` per hand) decorated with **2-part tapered crystal spires** (wide base + sharp narrower cap) along shoulders, elbows, and back.
  - Optional **3-stage tapered bat wings** mounted behind the carapace hump (actively flapped in `walk`/`run`/`fly`).
- **Silhouette Keys (Bipedal Brute / Bugbear — e.g. Grimgar, Redstone Golem):**
  - Massive upper-body triangle (hunched traps `16°–24°` + boulder pauldrons + narrow waist + digitigrade bent legs), oversized forearms (`1.3×` biceps), and colossal 2-handed club/maul/greataxe.
- **Bone Count:** 14–20 bones (150–280 sculpted parts for hero beasts).
- **Signature Animations:** Ground-pound shockwave (`skill_1`), pounce/charge slam (`skill_2`), wing-assisted bounding `walk` + swoop `run` + `fly` (if winged), and **prone splayed-limb `death`** (never sideways roll).

### Archetype C — Grand Winged Dragon / Archdemon / Undead Wyvern
*Examples: The Forsaken, Blazing Devil, Angel of Death, Elemental Dragons*
- **Scale:** Wingspan `≥ 0.5–2.0×` body length (`110–145+ px`) paired with a **full, commanding horizontal 4-legged body** (`36–46 px` torso + `44–56 px` spiked tail) — NEVER shrink or hide the hindquarters behind the wings!
- **Silhouette Keys:**
  - **3-Stage Tapered Pointed Wings:** `wing_in` (shoulder pivot, swept up-back with thick leading spar + scalloped membrane) → `wing_out` (elbow pivot, wide angled fingers + torn membrane) → **narrowing tip stage** (`wing_spar_tip_a` → razor `wing_spar_tip_b` + `bat_tip` tapered alpha membrane with bidirectional UVs — ZERO flat vertical cutoffs!).
  - **Exposed Skeletal Grandeur (Undead / Blind Demons):** Dark obsidian skull + high-contrast white lower jaw & horns; **6 pairs of prominently exposed white ribs + sternum keel + scapulae + dorsal vertebrae + pelvis crest + joint bone spurs** framing a deep dark/blood-crimson cavity.
  - **Clean Leg Accents:** Wide-spaced muscular 4-legged stance (`~28–32 px` front-to-back leg separation) with narrow inset glowing vein strips (`0.3–0.5` protrusion), never chunky `45°`-rotated neon leg wraps.
- **Bone Count:** 18–26 bones (160–240 parts).
- **Signature Animations:** Active wing-beating `walk`, low-altitude airborne swoop `run`, dedicated **`fly` loop**, sonic screech / breath barrage (`skill_1`), wing-buffet / dive slam (`skill_2`), and **prone skeletal-ribcage collapse `death`** (legs splayed `±60°–75°` Z, wings folded flat at `±12°/±4°` Z).

### Archetype D — Serpentine Leviathan / Cosmic Wyrm / Deep-Sea Monster
*Examples: Void Worm, Solvanyx, Hullbreaker, Abyssal Sea Leviathan*
- **Scale:**
  - *Cosmic Wyrm (`Void Worm`):* `10–15 blocks` long (`180–230 px`) across **10–12 coiled segments** with organic S-curve undulations, oversized fanged head, glowing dorsal crystal spine ridge, and razor-tapered tail tip. Remember the **Off-Center Coiled Segment Rule** (no `mirror_cube` across `X = 0` when `cx != 0`).
  - *Deep-Sea Leviathan (`Hullbreaker`):* Compact predatory head (`~20%` of total length — never oversized bobblehead!), **deep-bellied 6-segment expanded body**, **4 layered gill plates**, multi-layer jaw fangs, glowing bioluminescent eyes + arched lure, plus full dorsal, pectoral, pelvic, and forked caudal fins.
- **Silhouette Keys:**
  - **Chamfered Octagonal Segments:** Combine core cube + `45°`-rotated diamond armor shell (`0.78×` radius) + smooth segment taper.
  - **Layered Alpha-Cutout Fins & Spines:** Swept dorsal spines/fins along every segment + massive forked tail fin.
- **Bone Count:** 11–18 bones (95–150 parts).
- **Signature Animations:** Continuous phase-shifted sinusoidal S-wave (`45°–60°` phase offset per spine bone), coiled lunge bite, void beam / abyssal surge (`skill_1`/`skill_2`), and **flat belly-down coiled/seabed slump `death`**.

### Archetype E — Bipedal Kaiju / Volcanic Sauropod Colossus
*Examples: Tremorzilla, Luxtructosaurus, Ancient Devourer*
- **Scale:** `4.5–7.0 blocks` tall (`72–115 px`), long heavy tail (`+30–40%` extended length across **6–7 segments**) counterbalancing the torso.
- **Silhouette Keys:**
  - **Bipedal Kaiju (`Tremorzilla`):** **Athletic forward-leaning predator stance (`~28°–32°`)**, **flush muscular abdominal scutes (NEVER a protruding potbelly!)**, thunderous digitigrade thighs, multi-scale neon emissive dorsal spines from crown to tail, and a **7-segment sweeping tail touching and dragging along `Y = 0`**.
  - **Volcanic Sauropod (`Luxtructosaurus`):** Broad muscular chest & armored plating, 3-segment S-curved armored neck, horned/crested skull, magma fissures + **concentrated fire plumes along neck, spine, and fiery tail club**, and elongated 6-segment tail (`~85–95 px`).
- **Bone Count:** 15–20 bones (120–160 parts).
- **Signature Animations:** Atomic/volcanic breath charge (`skill_1`), sweeping tail-whip / seismic eruption (`skill_2`), heavy stomping `walk`/`run`, and **prone collapse `death`** (Tremorzilla pitches forward onto chest with tail counter-pitched flat at `Y = 0`; Luxtructosaurus buckles all 4 legs outward `±60°–75°` Z so torso settles flat with `0 ground_sink`).

---

## 3. Prone `death` & Winged Locomotion Keyframe Recipes

### Prone / Lie-Down `death` Tuning (Avoiding `ground_sink` Warnings)
When dropping `root.pos.y` to rest a boss belly-down on `Y = 0`:
1. **4-Legged Front-Stretch & Rear-Extend (0.0s → 1.6s):** Include a tiny early stumble lift (`root.pos.y = +1.5..+2.2` at `0.3s–0.45s`) so feet clear `Y = 0` as they begin moving; stretch **both front legs FORWARD (`+74°..+82°` X, `±12°..16°` Z)** flat along the ground beside the head, and stretch rear legs backward with outward splay (`-56°..-72°` X, `±48°..72°` Z) as `root` settles down cleanly (`-6.0` to `-14.5`).
2. **Gradual Full-Length Long-Neck Collapse (0.0s → 2.4s):** For dragons and sauropods, NEVER leave a long neck hovering upright in mid-air! Stagger keyframes across `neck_base` → `neck_mid` → `neck_top` → `h_head` (`0.8s → 1.6s → 2.4s`) pitching downward (`-42°` for forward-angled dragon necks; `-76°..-84°` X for vertical sauropod necks) and counter-leveling `h_head` (`+24°..+66°` X) so the ENTIRE neck and chin rest flat right on `Y ≈ 0.5–2.0`.
3. **Fold Wings Flat (Winged Bosses):** Set `wing_in.rot.z` gently outward (`±10°..12°` max, NOT `±45°` downward which sinks wingtips underground!) and `wing_out.rot.z` nearly flat (`±4°`), draped back along the ground.
4. **Counter-Pitch Ground-Touching Tails & Bipedal Arms:** On `Tremorzilla`-style bosses where the tail already rests at `Y = 0`, remove upward torso wind-ups (`+X`) in `death` and counter-pitch lower tail segments. On bipedal weapon bosses pitching forward (`root.rot.x = -76°..-82°`), swing arms `-58°` X and counter-pitch `ri` `+48°..+54°` X so hands and weapons rest flat along the ground without dipping below `Y = 0`.

### Winged Boss Locomotion (`walk`, `run`, `fly`)
| Clip | Duration | `root.pos.y` | `wing_in` Stroke (Z / X) | `wing_out` Secondary Lag | Legs & Tail |
|---|---|---|---|---|---|
| **`walk`** | `1.1–1.2s` | `0 → +2.0` bounce | Moderate supporting flaps (`±14°–22°` Z) synced to stride | Delayed `0.15s` whip (`±10°–18°`) | Heavy alternating quadruped stride |
| **`run`** | `0.75–0.85s` | `+5.0 → +10.0` low swoop | Deep aggressive beats (`+28°` up → `-26°` down) | Delayed `0.10s` snap (`±24°`) | Legs tucked back (`+24°–38°` X), predatory forward lean (`-8°–12°` X) |
| **`fly`** | `1.0–1.15s` | `+12.0 → +18.0` hover sine | Full soaring arc (`+36°` upstroke → `-32°` downstroke) | Delayed `0.15–0.20s` fold & snap (`±32°`) | Legs trailed neatly underneath, smooth sinusoidal tail glide |

---

## 4. Datapack FK & Joint Continuity Checklist (Lessons from Real Boss Audits)

Before shipping ANY multi-part boss rig (`display`, `bettermodel`, or `geckolib`), verify these 6 items:

1. **Full Forward Kinematics (FK) Baking for Datapacks:** NEVER animate flat, unlinked `item_display` parts rotating around fixed local origins (`arm_r`, `forearm_r`, `ri_weapon` detach at the shoulder/elbow mid-swing!). Bake full parent-child FK `transformation` matrices per tick from the `.bbmodel` animation clips.
2. **Bone Pivot Proximity (`bad_joints = 0`):** Every animating bone's pivot MUST sit inside or within `<= 2.5u` of its own cubes' joint face. Far-flung pivots cause teeth, armor plates, eyes, and spines to swing off the body in wide arcs.
3. **Connected Rig Components (`detached parts = 0`):** Ensure limbs, shoulders, tails, and armor connect to the body with `0.5–2.0u` joint overlap. Prefix deliberate floaters (`float_`, `orbit_`, `halo_`, `vfx_`, `glow_`) so the linter distinguishes intentional magic from detached errors.
4. **No Angle-Snap Distortion:** If targeting vanilla `item_display`, author elements strictly on single-axis `±22.5°/±45°` within `[-16, 32]`. Never rely on an exporter snapping arbitrary multi-axis rotations after the fact — that warps horns, jaws, and shoulder plates away from the Blockbench silhouette.
5. **20 TPS Grid + Smooth Easing:** Snap EVERY keyframe to multiples of `0.05s` (`50ms`) and choose interpolation to match the movement. Grounded bosses must rest cleanly at `minY = 0.0` (avoid sinking `< -0.5` or floating `>= 1.0`).
6. **Selective Emissive Separation:** Emit `"light_emission": 15` directly on eye/core cubes instead of flagging whole mixed metal+glow `item_display` parts `brightness: 15`. Keep spirit/mini-boss cube budgets disciplined (avoid 180–240 cube voxel clutter and copy-pasted halos across multiple entities).
