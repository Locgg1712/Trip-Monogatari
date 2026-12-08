# Visual & Resource Pack Craftsmanship (Vanilla 1.21.11 – 26.3)

How top-tier Vanilla RPG datapacks achieve "mod-quality" visuals, custom armor, animated 3D VFX particles, rainbow item titles, and rich audio **without OptiFine or client mods**.

---

## 1. Client Item Definitions (`assets/<ns>/items/*.json`)

Since 1.21.4+, items reference `minecraft:item_model: "<ns>:<id>"` directly — stop abusing `CustomModelData` integers on vanilla items!

### A. Dual-Context 2D Icon (GUI) + 3D Sculpted Model (In-Hand)
Keep inventory slots crisp & readable (16×16 or 32×32 pixel art) while showing a detailed 3D weapon in first/third person:

```json
{
  "model": {
    "type": "minecraft:select",
    "property": "minecraft:display_context",
    "cases": [
      {
        "when": [
          "thirdperson_righthand",
          "thirdperson_lefthand",
          "firstperson_righthand",
          "firstperson_lefthand"
        ],
        "model": {
          "type": "minecraft:model",
          "model": "<ns>:item/sunblade_3d"
        }
      }
    ],
    "fallback": {
      "type": "minecraft:model",
      "model": "<ns>:item/sunblade"
    }
  }
}
```

### B. Dynamic Bow / Charged Weapon Pulling States
```json
{
  "model": {
    "type": "minecraft:condition",
    "property": "minecraft:using_item",
    "on_false": {
      "type": "minecraft:model",
      "model": "<ns>:item/void_bow"
    },
    "on_true": {
      "type": "minecraft:range_dispatch",
      "property": "minecraft:use_duration",
      "scale": 0.05,
      "fallback": { "type": "minecraft:model", "model": "<ns>:item/void_bow_pulling_0" },
      "entries": [
        { "threshold": 0.65, "model": { "type": "minecraft:model", "model": "<ns>:item/void_bow_pulling_1" } },
        { "threshold": 0.90, "model": { "type": "minecraft:model", "model": "<ns>:item/void_bow_pulling_2" } }
      ]
    }
  }
}
```

### C. Animated Pixel-Art Item & Boss Textures (`.png.mcmeta`)
Stack vertical frames (`16×64`, `16×112`, `16×240`, `64×256` for animated boss forms) and pair with `<name>.png.mcmeta`:
```json
{
  "animation": {
    "interpolate": true,
    "frametime": 2
  }
}
```
- `16×16` for standard RPG icons & materials (majority of pack — stays vanilla-consistent).
- `32×32` for legendary weapons, spellbooks, boss drops, and complex sprites.
- `64×32` / `64×64` / `128×128` for custom armor layers, Animated Java boss rigs, and paintings.

---

## 2. Custom Armor & Custom Wings Without OptiFine (`assets/<ns>/equipment/`)

In 1.21.4+ / 26.x, attach `"minecraft:equippable": {"slot": "chest", "asset_id": "<ns>:royal_armor"}` on the item loot table, then create `assets/<ns>/equipment/royal_armor.json`:

**Armor Set:**
```json
{
  "layers": {
    "humanoid": [
      { "texture": "<ns>:royal_armor" }
    ],
    "humanoid_leggings": [
      { "texture": "<ns>:royal_armor" }
    ]
  }
}
```
- Place textures at `assets/<ns>/textures/entity/equipment/humanoid/royal_armor.png` and `humanoid_leggings/royal_armor.png`.

**Custom Elytra / Boss Wings:**
```json
{
  "layers": {
    "wings": [
      {
        "texture": "<ns>:boss_wings",
        "use_player_texture": false
      }
    ]
  }
}
```
- Place texture at `assets/<ns>/textures/entity/equipment/wings/boss_wings.png` (`64×32`).

---

## 3. Custom 3D Animated VFX Particles via `item_display`

Vanilla `/particle` cannot render huge crescent slashes, boss sigils, glowing shockwaves, or spinning runes. Solve this with a lightweight **`item_display` particle engine**:

### A. Resource Pack Particle Item (`assets/<ns>/items/_particle/large_sweep_glowing.json`)
Combine `range_dispatch` (animation frame via `custom_model_data.floats[0]`) + `composite` (base texture + emissive glow overlay, each independently tintable via `custom_model_data.colors[0..1]`!):

```json
{
  "model": {
    "type": "minecraft:range_dispatch",
    "property": "minecraft:custom_model_data",
    "index": 0,
    "scale": 1,
    "entries": [
      {
        "threshold": 1,
        "model": {
          "type": "minecraft:composite",
          "models": [
            {
              "type": "minecraft:model",
              "model": "<ns>:item/_particle/sweep/normal/1",
              "tints": [{ "type": "minecraft:custom_model_data", "index": 0, "default": 16777215 }]
            },
            {
              "type": "minecraft:model",
              "model": "<ns>:item/_particle/sweep/glow/1",
              "tints": [{ "type": "minecraft:custom_model_data", "index": 1, "default": 16777215 }]
            }
          ]
        }
      }
    ]
  }
}
```
- Keep custom particle textures inside `assets/<ns>/textures/particle_custom/` and register that directory in `assets/minecraft/atlases/items.json` (and `blocks.json` if needed) so Minecraft stitches them cleanly!

### B. Datapack Particle Spawner Macro (`<lib>:particles/spawn_particle`)
```mcfunction
$execute summon item_display run function <lib>:particles/settings/spawn_settings {speed:$(speed),billboard:$(billboard),model:'$(model)',despawn_value:$(despawn_value),state:$(state),spread_initial:$(spread_initial),spread_radius:$(spread_radius),id:$(id)}
```
- Tag every display particle with `<lib>.particles` and a despawn score `<lib>.particles.despawn`.
- Tick loop increments age, advances frame/scale (`transformation` + `interpolation_duration`), handles `floating` / `falling` / `spread` motion, and `kill @s` on expiry so particle entities NEVER leak!
- Always set `brightness:{sky:15,block:15}` on glowing magic sigils/slashes so they stay vibrant at night and in caves.

---

## 4. Animated Shimmering / Rainbow Item & Boss Names (Core Text Shader)

To give Boss names, Legendary loot, and rare Enchantments animated rainbow/pulsing text in pure Vanilla:

1. **Create a shared GLSL snippet** at `assets/<ns>/shaders/include/animated_text.glsl`:
```glsl
ivec3 colorInt = ivec3(Color.rgb * 255);
float time = abs(fract(fract(GameTime * 300.0) / 1.0) - 0.5) * 2.0;
float t = abs(fract(time) - 0.5) * 2.0;
float hue = mod(time * 0.5, 1.0);

// Example: Reserve #FF76D0 (255, 118, 208) for rainbow Boss drops
if (colorInt == ivec3(255, 118, 208)) {
    color = vec4(hsvToRgb(hue, 1.0, 1.0), Color.a);
}
// Example: Reserve #D600F4 (214, 0, 244) for pulsing Void enchants
else if (colorInt == ivec3(214, 0, 244)) {
    color = mix(vec4(0.7, 0.0, 0.7, Color.a), vec4(1.0, 0.0, 1.0, Color.a), t);
}

// IMPORTANT: Always match the 25%-brightness text shadow (floor(RGB / 4))!
if (colorInt == ivec3(63, 29, 52)) {
    color = vec4(hsvToRgb(hue, 1.0, 0.25), Color.a);
}
else if (colorInt == ivec3(53, 0, 61)) {
    color = mix(vec4(0.175, 0.0, 0.175, Color.a), vec4(0.25, 0.0, 0.25, Color.a), t);
}
```
2. **Version-specific Vertex Shader Overlay (CRITICAL for 26.2 / 26.3!):**
   - **1.21.11 & 26.1:** `overlay_assets_26_1/assets/minecraft/shaders/core/rendertype_text.vsh`
   - **26.2 & 26.3:** `overlay_assets_26_3/assets/minecraft/shaders/core/text.vsh`
   - Include `#include <<ns>:animated_text.glsl>` right before applying lightmap/outputting `vertexColor`.
3. **Never pick common vanilla hex colors** as shader triggers — pick distinct magic RGB triples and document them in one central table so normal chat/UI text is never accidentally animated.

---

## 5. Custom Fonts, Tooltip Badges & Atlas Registration

- **Pack Signature Tooltip Font (`assets/<ns>/font/tooltip.json`):** Give every custom RPG item a styled footer line (e.g., `{"translate": "Trip Monogatari", "color": "#eaa7ff", "font": "<ns>:tooltip", "italic": false}`).
- **Negative-Space Shifting (`assets/space/font/default.json`):** Use AmberW/Space bitmap font characters to align custom HUD bars, boss title banners, or lore icons pixel-perfectly.
- **Invisible Text Font (`assets/<ns>/font/invisible_text.json`):** Useful for hiding vanilla advancement/GUI titles when drawing custom bitmap overlays.
- **Atlas Stitching (`assets/minecraft/atlases/items.json` & `blocks.json`):** Explicitly declare custom texture subdirectories (like `particle_custom`, `blueprint`, `trims/color_palettes`) if they live outside standard `item/` or `block/`.
- **Custom Sky & Dimension Atmosphere:** Pair `assets/<ns>/sky/*.json` + cubemap PNGs with Datapack `timeline/` and `dimension_type/` environment attributes.

---

## 6. Layered Audio & Custom Boss Music (`sounds.json` & `jukebox_song`)

- **Never rely on a single flat sound** for boss spawns, phase shifts, or ultimate skills. Stack **3–4 complementary sounds** at distinct volumes and pitches:
  ```mcfunction
  playsound minecraft:item.trident.thunder hostile @a[distance=..64] ~ ~1 ~ 1.0 0.8
  playsound minecraft:entity.warden.sonic_boom hostile @a[distance=..64] ~ ~1 ~ 0.5 1.0
  playsound <ns>:boss.roar hostile @a[distance=..64] ~ ~1 ~ 1.4 0.95
  ```
- **Variation Pools in `assets/<ns>/sounds.json`:** Group 3–5 OGG takes (`attack_1`..`attack_5`) under one event ID with tuned `attenuation_distance` (e.g., `8` for ambient/buff cues, `32–64` for boss telegraphs) + `subtitle` translation key for accessibility.
- **Custom Boss Music / Discs:** Register `data/<ns>/jukebox_song/<track>.json` pointing to a custom `sound_event` in `sounds.json` (`"stream": true` on long music OGGs so Minecraft streams instead of stalling RAM!).
