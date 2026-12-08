---
name: minecraft-rpg-datapack-craft
description: >-
  Architect, build, visually polish, optimize, and validate high-craft Vanilla RPG
  Datapacks and paired Resource Packs for Minecraft 1.21.11 through 26.1–26.3
  (inspired by Stellarity 6.0.1 engineering). Covers dual 2D/3D item definitions,
  non-OptiFine custom armor & wings, item_display 3D VFX particles, core text
  shaders, Animated Java & composite vanilla bosses, multi-phase state machines,
  zero-tick enchantment/advancement triggers, macro custom damage, world-space
  altar crafting, vanilla dialog GUIs, worldgen, multi-version overlays, and
  TPS-safe command architecture. Use whenever the user asks to design or build
  an RPG datapack, vanilla custom boss/mob mechanics, custom weapons/abilities,
  paired resource pack visuals/VFX/shaders, altar crafting, or migrate/lint a
  datapack for Minecraft 26.1–26.3.
---

# Vanilla RPG Datapack & Resource Pack Craft (1.21.11 – 26.3)

Goal: build paired **Datapack + Resource Pack** RPG expansions that look, sound, and play like a full mod — at **20 TPS** in pure Vanilla / Paper **26.1–26.3**, with zero OptiFine dependency.

**Core Engineering Law:** *Never poll every tick what an event can trigger, never spawn an entity where a `marker` works, and never leave visuals flat when `item_display`, `equipment`, `items/*.json`, and core shaders can make them pop.*

*(Patterns distilled from production-grade 26.3 architecture; always author original namespace `<ns>`, assets, and lore — never copy third-party copyrighted assets.)*

---

## Pipeline (follow in order)

### 0. Intake — Lock Scope (infer what you can, ask only what is missing)
1. **Namespace & Target Version:** `<ns>` (lowercase, e.g. `trip_monogatari`), target MC version (`26.3` default, plus optional multi-version overlays `1.21.11` / `26.1` / `26.2` / `26.3`).
2. **Deliverable Scope:** paired **DP + RP** (recommended), DP-only, or RP-only.
3. **Feature Pillar(s):**
   - **Visuals & RP:** dual 2D-GUI / 3D-held items, custom armor/wings (`equipment/`), `item_display` 3D particles, animated `.mcmeta` textures, animated text shader (`text.vsh`), custom tooltip/UI fonts, layered SFX.
   - **Bosses & Mobs:** Animated Java 3D boss, composite vanilla-entity boss, vanilla boss overhaul, or custom elite mobs & 26.x mob variants.
   - **Items & Combat:** Data Component weapons/armor, zero-tick `_technical` enchantments & event advancements, macro custom damage (regular + armor-piercing), right-click / bow hooks.
   - **World & Systems:** Altar world-crafting, custom placeable blocks, vanilla `dialog` config/admin menus, custom biomes / jigsaw structures / timelines.
4. **Compatibility Baseline:** Enforce `smithed.entity` / `smithed.strict` tags and `#<ns>:invalid_targets` filtering so multiple RPG datapacks coexist cleanly.

---

### 1. Scaffold Cleanly First
Run [dp_scaffold.py](./scripts/dp_scaffold.py) to generate a clean, version-correct DP + RP skeleton with:
- Dual `pack.mcmeta` (`min_format` / `max_format` + `overlays` for `1.21.11`, `26.1`, `26.2`, `26.3`).
- `load.json` + `tick.json` wired to a **3-layer layout**:
  - `<ns>:init` (bossbars, scoreboards, config defaults, migrations)
  - `<ns>:main` -> modular dispatch (`item/main`, `entity/main`, `mechanic/main`, `sfx/main`, `block/main`) + **staggered player clocks** (`main_2t`, `main_5t`, `main_1s`) + single unified `marker` loop!
  - Reusable combat/VFX engine (`<lib>:damage/*`, `<lib>:particles/*`, `<lib>:right_click/*`).

```bash
python scripts/dp_scaffold.py --namespace trip_monogatari --out ./out_pack --boss example_king
```

---

### 2. Visual & Resource Pack Architecture
Read [references/visual_resourcepack_craft.md](./references/visual_resourcepack_craft.md) before authoring any RP assets. Key rules:
- **Dual-Context Weapons (`assets/<ns>/items/<id>.json`):** Use `minecraft:select` on `property: "minecraft:display_context"` so inventory/GUI shows a crisp 16×16/32×32 icon while `firstperson_*` / `thirdperson_*` render the sculpted 3D model.
- **Bows / Charged Items:** Use `minecraft:condition` (`using_item`) + `minecraft:range_dispatch` (`use_duration`, `scale: 0.05`, thresholds `0.65` / `0.90`).
- **Armor & Wings Without OptiFine:** Use `minecraft:equippable` (`asset_id: "<ns>:<set>"`) -> `assets/<ns>/equipment/<set>.json` (`humanoid`, `humanoid_leggings`, `wings`).
- **3D Animated VFX Particles:** Define billboarded `item_display` items under `assets/<ns>/items/_particle/` with `minecraft:range_dispatch` (`custom_model_data`) + `minecraft:composite` (`normal` + `glow` tinted layers) driven by tick-interpolated `transformation`!
- **Animated Boss / Legendary Names:** Put magic RGB keys (plus exact `R/4, G/4, B/4` shadow keys) in `assets/<ns>/shaders/include/animated_text.glsl`, included inside `overlay_assets_26_3/assets/minecraft/shaders/core/text.vsh` (and `rendertype_text.vsh` for `<= 26.1`).
- **UI & Audio Polish:** Branded lore footer font (`font: "<ns>:tooltip"`), negative-space alignment font, and **layered multi-sound SFX** (3–4 pitched vanilla + custom OGGs per boss ability).

---

### 3. Bosses & Custom Mobs
Read [references/boss_and_mob_architecture.md](./references/boss_and_mob_architecture.md) to pick the right archetype:
1. **Animated Java / Display-Rig Boss** *(best for flagship custom bosses)*: Invisible `NoAI, Silent, NoGravity` hitbox mob (`vindicator` / `iron_golem` / `warden`) with `totem_of_undying` in hands (to catch fatal hits cleanly for death cutscenes) + `animated_java` multi-bone `item_display` rig snapped via `@n[type=item_display,tag=...root]` + hurt-flash variant swap + HP%-driven phase transitions.
2. **Composite Vanilla Entity Boss** *(flying/floating bosses without external rig)*: Invisible `allay` movement brain (`Brain.memories."minecraft:liked_player"` set to `@r` UUID) carrying a `NoAI` armored passenger (`shulker` / `guardian`) + orbiting `item_display` parts + weighted `random value` attack selector.
3. **Vanilla Boss Overhaul** *(Dragon / Wither / Warden)*: Preserve native pathing, add secondary objective bossbar (`notched_10`), cooldown-gated custom attacks, and a paired helper `marker` for death VFX & guaranteed loot.
4. **Custom Elites & Mob Variants:** Spawn via `execute summon <mob> run function <ns>:entity/<id>/convert` (`attribute ... modifier add`, custom `equipment`, `smithed.entity`), plus 26.x data-driven `wolf/cat/pig/cow/chicken/frog_variant` JSONs.

**Mandatory Boss Checklist:**
- Gate every boss tick loop behind a global scoreboard flag: `execute if score #<boss>.is_alive <ns>.misc matches 1 ...`
- Sync `bossbar` via `execute store result bossbar <ns>:<boss> value run ...` and compute `health_percent` via `attribute @s minecraft:max_health get` (never hardcode max HP).
- Every attack needs **3 phases**: Telegraph (0.4–0.9s particle/sound/glow) -> Active Hitbox (`kohara`-style macro damage) -> Recovery/Cooldown (`random value`).

---

### 4. Items, Zero-Tick Combat Hooks & Mechanics
Read [references/items_combat_and_mechanics.md](./references/items_combat_and_mechanics.md) when building RPG gear, skills, crafting, or menus:
- **Item Definition = Loot Table (`data/<ns>/loot_table/item/...`):** Set `minecraft:item_model`, `minecraft:custom_data: {"<ns>:item": "<id>"}`, `minecraft:equippable`, `minecraft:tooltip_display`, `set_lore`, and `set_attributes`. Never rely on fragile `CustomModelData` ints for item identity!
- **Zero-Tick Triggers (TPS First!):**
  - Weapon on-hit / projectile / block-hit passives -> hidden **`data/<ns>/enchantment/_technical/*.json`** (`minecraft:post_attack`, `minecraft:projectile_spawned`, `minecraft:hit_block`) running `minecraft:run_function`.
  - Armor set bonuses, shield blocks, kills, eating custom food -> **`data/<ns>/advancement/event/*.json`** (`player_hurt_entity`, `entity_hurt_player`, `consume_item`, `player_killed_entity`) with `rewards.function` that immediately revokes itself!
- **Macro Custom Damage Pipeline:** Support regular + armor-piercing split damage (`#damage` + `#damage_ap`), custom `damage_type` death messages, and suppressed duplicate vanilla death messages (`gamerule show_death_messages`).
- **World-Space Altar Crafting:** `marker` + rotating `item_display` centerpiece; tag dropped items within `1.5` blocks via macro, match exact item counts, preserve parent weapon enchants/components via `item_modifier` / `copy_components`, and spawn reward via `$loot spawn`.
- **In-Game Menus:** Build Admin/Config/Guide/Give screens with native 1.21.6+/26.x **`data/<ns>/dialog/*.json`** (`minecraft:multi_action`).

---

### 5. Multi-Version 26.x Compatibility & TPS Guardrails
Read [references/worldgen_and_26x_compatibility.md](./references/worldgen_and_26x_compatibility.md) before shipping. Critical 26.2 / 26.3 traps (author **root `data/`** for `26.3+`, backport older versions via `overlays`):
- **26.2+:** Entity predicates use **`"entity_type"`** (NOT `"type"`), type-specific predicates use **`"minecraft:type_specific/player"`** (NOT `"type_specific": {"type": ...}`), fall distance NBT is **`fall_distance: 0.0d`** (NOT `FallDistance: 0.0f`), and core text shader is **`assets/minecraft/shaders/core/text.vsh`** (NOT `rendertype_text.vsh`).
- **26.3+:** Loot entry modifiers switch from `"functions": [{"function": ...}]` to **`"modifier": [{"type": ...}]`**, and advancement/enchantment predicates use `"type"` + `"minecraft:int_value_check"`.
- **Cross-Dimension Safety:** Always guard dimension checks with `execute in <dim> if entity @p[distance=0..] if loaded <x> <y> <z> ...` so empty dimensions never stall chunks!

---

### 6. Mandatory Validation Before Delivery
Run [dp_lint.py](./scripts/dp_lint.py) on BOTH the Datapack and Resource Pack:

```bash
python scripts/dp_lint.py --dp ./out_pack/datapack --rp ./out_pack/resourcepack --target 26.3
```

Resolve **all `ERROR`s** and inspect/justify every `WARN` (ungated `@e`, missing `type=` first in `@e`, `armor_stand` misuse, legacy 26.1 keys inside 26.2/26.3 files, broken `function` / `predicate` / `loot_table` / `item_model` links, invalid JSON, missing `pack.mcmeta` formats). Re-run after any edit.

---

## Reference Index
- [references/visual_resourcepack_craft.md](./references/visual_resourcepack_craft.md) — Dual 2D/3D items, `equipment/`, `item_display` 3D particles, `text.vsh` animated text shader, fonts, SFX
- [references/boss_and_mob_architecture.md](./references/boss_and_mob_architecture.md) — 4 boss/mob archetypes, Animated Java rigs, multi-phase state machines, telegraphs, bossbars, 26.x mob variants
- [references/items_combat_and_mechanics.md](./references/items_combat_and_mechanics.md) — RPG item loot tables, `_technical` enchantments, event advancements, macro damage, Altar crafting, custom blocks, `dialog` GUIs
- [references/worldgen_and_26x_compatibility.md](./references/worldgen_and_26x_compatibility.md) — Exact 1.21.11–26.3 schema matrix & overlays, worldgen/structures/timelines, TPS guardrails & Smithed standards
- [scripts/dp_scaffold.py](./scripts/dp_scaffold.py) · [scripts/dp_lint.py](./scripts/dp_lint.py) — Automated pack generator & 26.3 + TPS validator
