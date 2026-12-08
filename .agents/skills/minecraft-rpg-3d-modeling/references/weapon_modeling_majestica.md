# 3D RPG Weapon Modeling Playbook (*Blades of Majestica* & Oraxen / Paper 26.3)

Distilled from **Realm of Majestica (*Blades of Majestica*)** and AAA marketplace RPG weapon packs for **Oraxen**, **ItemsAdder**, and vanilla **Paper 26.3 `item_model`**.

---

## 1. Anatomy of an AAA Non-Blocky 3D Minecraft Weapon

Standard Minecraft swords are flat 16×16 extruded sprites. High-end 3D RPG weapons (*True Excalibur*, *Requiem of the Ninth Abyss*, boss drop relics) achieve a forged fantasy look with **18–55 elements** using 5 key techniques:

1. **Multi-Layer Beveled Blade:**
   - **Central Spine (Fuller):** Narrower, slightly thicker cuboid (`thickness: 0.7–1.0 px`) running down the blade center, textured with metallic sheen or glowing rune channels.
   - **Cutting Edge Bevels:** Slightly thinner (`0.25–0.4 px`) wider cuboids or angled edge strips rotated `22.5°`/`45°` at the tip to create a razor spear-point instead of a blunt square end.
   - **Notches / Serrations:** Use thin alpha-cutout planes along the outer edge for curved flames, jagged demonic teeth, or scythe hooks.
2. **Sculpted Crossguard & Ricasso (Focal Anchor):**
   - Build crossguards from **symmetrical mirrored angled wings** (`±22.5°` or `±45°`) framing a central gemstone, skull, or emissive arcane core.
   - Add small collar rings (`inflate` or slightly larger cuboids) where the blade meets the guard and where the grip meets the pommel so transitions never look glued together.
3. **Ergonomic Wrapped Hilt & Counterweight Pommel:**
   - Octagonal or diamond-rotated (`45°`) grip shaft (`1.2–1.5 px` wide) with diagonal leather-wrap texture bands.
   - Distinct flared or crystal-tipped pommel at the base for visual balance.
4. **Floating / Detached Arcane Accents (Staves, Grimoires, Boss Relics):**
   - Surround staff heads or scythe blades with rotated rune rings, floating shards, or twin crescent blades hovering `0.5–1.5 px` off the shaft on an emissive texture layer.
5. **Strict Element Budget for Server Performance:**
   - Normal RPG weapon: **15–35 cubes/planes**.
   - Legendary Boss Relic / Scythe / Greatstaff: **35–65 cubes/planes** (avoid > 90 elements per item to keep FPS silky in crowded multiplayer hubs).

---

## 2. Weapon Archetype Recipes

| Weapon Type | Typical Length (Blockbench units) | Key Non-Blocky Trick |
|---|---|---|
| **Greatsword / Claymore** | `26–36` units | 3-part tapered blade + `45°` spear tip + swept winged crossguard + glowing fuller groove |
| **Katana / Odachi** | `24–34` units | Subtle 2–3 segment curve (`3° → 6° → 9°` pitch per blade segment) + circular `45°`-layered tsuba guard + tassel plane on pommel |
| **Battleaxe / Greataxe** | `24–32` units | Curved crescent axe head built from 3 angled wedge plates + alpha-cutout curved cutting edge + rear spike |
| **War Scythe / Halberd** | `30–42` units | Long `45°`-rotated pole + 3-segment sweeping curved scythe blade (`-22.5° → -45° → -67.5°`) + glowing rune ribbon |
| **Arcane Staff / Scepter** | `28–38` units | Twisted/angled upper prongs cradling a `45°`-tilted floating emissive crystal + orbiting thin halo ring |
| **Colossal Warhammer** | `26–34` units | Chamfered octagonal hammer head (`45°` bevel plates) + glowing lava/rune core recessed inside iron bands |

---

## 3. Java Block/Item Export & Display Presets (Paper 26.3 / Oraxen)

> **Java Item JSON Rotation Constraint:** Standard vanilla Java item models (`models/item/*.json`) only allow element rotations of **`-45`, `-22.5`, `0`, `22.5`, `45`** on a **single axis** per element! (Minecraft 1.21.4+ / 26.x relaxed some limits, but sticking to `±22.5° / ±45°` single-axis rotations guarantees **100% compatibility** across every vanilla client and Oraxen pack compiler.)

### Recommended `display` Block Starting Presets
- **`thirdperson_righthand`:** `rotation: [0, -90, 55]` (or `[0, 0, 0]` if modeled standing vertical along `+Y`), `translation: [0, 3.5, 1.0]`, `scale: [1.1, 1.1, 1.1]` (use `1.25–1.4` for colossal boss weapons).
- **`firstperson_righthand`:** `rotation: [0, -90, 25]`, `translation: [1.13, 3.2, 1.13]`, `scale: [0.85, 0.85, 0.85]` (keep upper blade out of crosshair!).
- **`gui` (Inventory Icon):** Tilt diagonally (`rotation: [0, 0, -45]`) or render a clean crisp 2D icon texture via `item_model` condition (`display_context: gui`) while keeping full 3D in hand! *(Classic AAA trick used by top RPG servers!)*

### Paper 26.3 / Oraxen Integration Path
- **Oraxen:** Place exported `.json` in `plugins/Oraxen/pack/assets/<ns>/models/item/`, `.png` in `textures/item/`, and register under `plugins/Oraxen/items/<pack>.yml`.
- **Vanilla Paper 26.3 (`item_model` component):** Works natively with **zero OptiFine/CIT needed** via the `minecraft:item_model` item component (e.g., `trip_monogatari:void_reaper`), including animated `.mcmeta` glowing textures and `gui` vs `in_hand` model switching!
