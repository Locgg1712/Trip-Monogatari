# Worldgen, Multi-Version Overlays (1.21.11 – 26.3) & TPS Guardrails

Exact compatibility matrix verified against **Minecraft 1.21.11, 26.1, 26.2, and 26.3** plus mandatory server-side TPS guardrails.

---

## 1. Exact Pack Format & Multi-Version Overlay Matrix

### Resource Pack (`pack.mcmeta`)
| MC Version | `pack_format` | Overlay Directory | Key Asset Difference |
|---|---:|---|---|
| **1.21.11** | `75` | `overlay_assets_1_21_11` | `shaders/core/rendertype_text.vsh` |
| **26.1** | `84` | `overlay_assets_26_1` | `shaders/core/rendertype_text.vsh`, `atlases/armor_trims.json` |
| **26.2** | `88` | `overlay_assets_26_2` | **`shaders/core/text.vsh`** (renamed from `rendertype_text.vsh`!) |
| **26.3** | `97` (`[97, 1]`) | `overlay_assets_26_3` | **`shaders/core/text.vsh`** (26.3 `#include <minecraft:globals.glsl>` layout) |

```json
{
  "pack": {
    "pack_format": 88,
    "min_format": 75,
    "max_format": [97, 1],
    "description": [{ "text": "Trip Monogatari RP", "color": "#CB4BFF" }]
  },
  "overlays": {
    "entries": [
      { "directory": "overlay_assets_1_21_11", "min_format": 75, "max_format": 75 },
      { "directory": "overlay_assets_26_1",    "min_format": 84, "max_format": 84 },
      { "directory": "overlay_assets_26_2",    "min_format": 88, "max_format": 88 },
      { "directory": "overlay_assets_26_3",    "min_format": 97, "max_format": 97 }
    ]
  }
}
```

### Datapack (`pack.mcmeta`)
| MC Version | `pack_format` | Overlay Directory |
|---|---:|---|
| **1.21.11** | `94` | `overlay_data_1_21_11` (`min: [94, 1], max: [94, 1]`) |
| **26.1** | `[101, 1]` | `overlay_data_26_1` (`min: [94, 1], max: [101, 1]`) |
| **26.2 / 26.3** | `[107, 1]`+ | `overlay_data_26_2` (`min: [94, 1], max: [107, 1]` or `max_format: 999`) |

---

## 2. CRITICAL 26.2 vs 26.3 Breaking Schema Changes (Verified Against Stellarity 6.0.1!)

> **Overlay Strategy:** Author **root `data/`** in the **latest `26.3+` schema**, and use `overlay_data_26_2`, `overlay_data_26_1`, and `overlay_data_1_21_11` to backport only files that changed!

| Area | Old (`<= 26.1`) | `26.2` | `26.3+` (Root `data/`) |
|---|---|---|---|
| **Entity Predicate Type** | `"type": "minecraft:shulker"` | **`"entity_type": "minecraft:shulker"`** | **`"entity_type": "minecraft:shulker"`** |
| **Type-Specific Predicate** | `"type_specific": {"type": "minecraft:player", ...}` | **`"minecraft:type_specific/player": {...}`** | **`"minecraft:type_specific/player": {...}`** |
| **Entity NBT Fall Distance** | `"{FallDistance:0.0f}"` | **`"{fall_distance:0.0d}"`** | **`"{fall_distance:0.0d}"`** |
| **Core Text Vertex Shader** | `shaders/core/rendertype_text.vsh` | **`shaders/core/text.vsh`** | **`shaders/core/text.vsh`** |
| **Loot Entry Modifiers** | `"functions": [{"function": "minecraft:set_components", ...}]` | `"functions": [{"function": "..."}]` | **`"modifier": [{"type": "minecraft:set_components", ...}]`** |
| **Advancement / Enchant Condition** | `"condition": "minecraft:entity_properties"` | `"condition": "..."` | **`"type": "minecraft:entity_properties"`** + `"minecraft:int_value_check"` |
| **Dimension Type Attributes** | Legacy top-level booleans | `"attributes": {"gameplay/...": false}` | `"attributes": {"gameplay/...": false}` |
| **Armor Trim Material** | Legacy `asset_name` | `"palette_id"` + `"palette"` | `"palette_id"` + `"palette"` |

---

## 3. Worldgen, Structures & Environment Architecture

Organize `data/<ns>/worldgen/` cleanly into 10 modular registries:
- `biome/` — Custom atmospheric biomes (sky/fog/water/grass colors, ambient particles, mob spawns, carved features).
- `density_function/` & `noise/` — Procedural islands, floating sanctuaries, craters, and cavern arches.
- `feature/` & `placed_feature/` — Custom trees, crystal clusters, ruin props, ore veins.
- `structure/` + `structure_set/` + `template_pool/` + `processor_list/` — Jigsaw boss dungeons & shrines (pair with `data/<ns>/structure/*.nbt`).
  - **Boss Dungeon Spawner Trick:** Embed a `marker` (`tag=<ns>.dungeon.marker`) inside the Jigsaw NBT structure. On first load (`tag=!<ns>.oriented`), run `marker_init` once to orient props, summon stationary guardians/boss altars, and tag `<ns>.oriented` so chunk generation never re-runs!
- `timeline/` + `dimension_type/` — Custom day/night/ambient environmental curves and dimension gameplay rules.
- `context_int_provider/` — Reusable numeric providers for dynamic loot/enchantment scaling.

---

## 4. Mandatory TPS-First Performance Guardrails (20 TPS at Scale)

1. **Global `is_alive` Scoreboard Gates:**
   - NEVER run `execute as @e[type=vindicator,tag=<ns>.boss]` unconditionally every tick!
   - Gate it: `execute if score #<boss>.is_alive <ns>.misc matches 1 as @e[type=vindicator,tag=<ns>.boss] ...`
2. **Dimension & Chunk-Load Guards (Prevents 15-Second Server Stalls!):**
   - NEVER touch `execute in minecraft:the_end` or fixed coordinates without verifying a player is present AND chunks are loaded:
     ```mcfunction
     execute in minecraft:the_end if entity @p[distance=0..] positioned 0.5 61 0.5 if entity @p[distance=..96] if loaded -6 60 -6 if loaded 6 60 6 run ...
     ```
3. **Staggered Player Clocks (`loop/player/main`):**
   - Only time-critical combat/flight checks run at `1t`.
   - Move passive scans to staggered counters:
     - `main_2t` (10 Hz): HUD/actionbar updates, hold-to-charge bars.
     - `main_5t` (4 Hz): aura effects, proximity triggers.
     - `main_1s` (20t / 1 Hz): biome checks, passive armor regen, periodic ambience.
4. **Unified Marker Loop (`loop/marker/main`):**
   - Tag every managed marker with `<ns>.marker` so `main.mcfunction` performs **ONE** `@e[type=marker,tag=<ns>.marker]` scan per tick and dispatches by specific sub-tag inside, rather than 25 separate `@e[type=marker,tag=...]` scans!
5. **Selector Micro-Optimization:**
   - Use **`@n[...]`** (1.21+ nearest) instead of `@e[..., limit=1, sort=nearest]`.
   - Always put **`type=` FIRST** in `@e[type=..., tag=..., distance=...]` — never write `@e[tag=...]` without `type=` (except inside a bounded `distance=..10` AoE sweep filtered by `type=!#<lib>:invalid_targets`).
   - Prefer `predicate=` (cached/fast) over raw `nbt={...}` checks on players or entities every tick!
   - Use `marker` (zero physics, zero client packets) for timers/projectiles/anchors; NEVER use `armor_stand` as a logic marker.
6. **Multi-Datapack Compatibility (`Smithed` Conventions):**
   - Add `"smithed.entity"` (and `"smithed.strict"` when external packs must not mutate NBT/movement) to all custom bosses, markers, and displays.
   - Maintain `#<lib>:invalid_targets` (`marker`, `item_display`, `block_display`, `text_display`, `interaction`, `armor_stand`, `area_effect_cloud`, `item`, `experience_orb`, `painting`, `item_frame`, `glow_item_frame`) and exclude it from EVERY combat/AoE selector!
7. **Uninstall & Config Reset Functions:**
   - Always ship `<ns>:_cmd/uninstall` (removes bossbars, scoreboards, custom markers) and `<ns>:config/reset` (restores default boss HP & feature toggles) so server admins can safely manage or update the pack.
