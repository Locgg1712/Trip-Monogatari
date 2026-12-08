# Engine Bone Tags, Paper 26.3 Compatibility & `.geo.json` Conversion

Quick reference for targeting **BetterModel (Paper 26.3 — Free / MIT)**, **ModelEngine R4**, and **Animated Java (Datapack)** from a single clean `.bbmodel`.

---

## 1. Engine Comparison for Paper 26.3

| Feature | **BetterModel** *(Recommended Free)* | **ModelEngine R4** *(Paid)* | **Animated Java** *(Datapack)* |
|---|---|---|---|
| **Paper 26.3 Support** | **Native** (1.21–26.3 via Modrinth) | Depends on R4 updates | Vanilla `item_display` (needs 26.3 pack format) |
| **Input Format** | Reads **`.bbmodel`** directly | Reads **`.bbmodel`** directly | Compiles `.bbmodel` → Datapack + RP |
| **MythicMobs Integration** | Built-in (`model`, `state`, `remapmodel`, hitbox & mount listeners) | Industry standard (native mechanics) | Manual scoreboard/function triggers |
| **License / Cost** | **Free / Open Source (MIT)** | Paid plugin | Free Blockbench plugin |
| **Best Use Case** | All Paper 26.3 Bosses & Custom Mobs | Paid MCModels packs requiring MEG-only configs | Pure vanilla Datapack worlds without plugins |

---

## 2. Bone Naming Tags Reference (BetterModel & ModelEngine)

Always place tags as prefixes on **Blockbench Group (Bone) names**, e.g. `h_head`, `b_tail_hit`, `p_saddle`.

| Prefix / Tag | Behavior | Notes |
|---|---|---|
| `h_` | **Head tracking** | Bone tracks entity yaw/pitch independently of body |
| `hi_` | **Inherited head** *(ModelEngine)* | Child bones automatically inherit head look-tracking |
| `p_` / `seat_` | **Passenger / Mount seat** | Pivot point defines exact rider seat position |
| `b_` | **Sub-hitbox (AABB)** | Axis-aligned extra collision/damage box following bone position |
| `ob_` | **Oriented Bounding Box (OBB)** | Rotating hitbox attached to swinging limbs/tails/wings |
| `hit_` | **Named Hitbox Zone** | Allows MythicMobs conditions per limb (e.g., headshot vs body) |
| `tag_` / `mtag_` | **Nametag anchor** | Positions floating boss name / HP display above tall bosses |
| `glow_` | **Emissive / Glow part** | Marks bone/group for full-bright glowing display (engine-dependent) |
| `li` / `ri` | **Left / Right held item** | Dynamically displays equipped MythicMobs weapons in boss hands |
| `vfx_` / `p_emitter` | **Skill VFX locator** | Empty bone (0 cubes) marking mouth, staff tip, or hand for MythicMobs `modelpart` particles/projectiles |

> **Pro Tip (Skill VFX Locators):** Always add 1–3 empty locator bones (e.g., `vfx_mouth`, `vfx_hand_r`, `vfx_core`) on every Boss so MythicMobs laser beams, breath attacks, and shockwave particles spawn from the EXACT animated mouth/claw position instead of the entity center!

---

## 3. Converting Mod GeckoLib `.geo.json` + `.animation.json` → `.bbmodel`

Many Forge/Fabric mods (e.g., `Illager Additions`, `The Undead Revamped`, `Enderman Overhaul`, `Creeper Overhaul`) already ship complete Bedrock/GeckoLib assets inside their JAR:
- Geometry: `assets/<mod>/geo/<mob>.geo.json`
- Animations: `assets/<mod>/animations/<mob>.animation.json`
- Textures: `assets/<mod>/textures/entity/<mob>.png` (and optional `_glow.png` / `_e.png`)

### Conversion Checklist
1. Extract the `.geo.json`, `.animation.json`, and `.png` texture(s) from the mod JAR.
2. Import into Blockbench (or convert cleanly via Python into `.bbmodel` `format_version: "5.0"`, `model_format: "free"`):
   - Convert Bedrock `origin` + `size` coordinates accurately (note Bedrock X-axis mirroring: `from_x = -(origin_x + size_x)`, `to_x = -origin_x` when converting to standard Blockbench/Java space, and preserve `pivot`, `rotation`, `inflate`, and `uv` per-face or box-UV).
   - Map GeckoLib bone hierarchy (`parent` links) into Blockbench `groups` + `outliner`.
   - Import keyframes from `.animation.json` (`rotation`, `position`, `scale`), normalizing any Molang expressions to clean keyframes if targeting BetterModel/Animated Java.
3. Add BetterModel/ModelEngine prefixes (`h_` on head, `vfx_` locators, `tag_` above head).
4. Run the mandatory `bbmodel_validate` + `bbmodel_validate_animations` + `bbmodel_contact_sheet` verification loop before deploying to Paper 26.3!
