# DATAPACK-FIRST ARCHITECTURE — Trip Monogatari (MC 26.3 / Paper 26.3)

> **Status:** `APPROVED` (Locked by user during Datapack-First Migration)  
> **Target Runtime:** Minecraft Java Edition `26.3` · Paper `26.3` · Java `25 LTS` · 100% Vanilla Client `26.3` · Zero-Shader Unified Resource Pack

---

## 1. Technology Selection Order (Mandatory)

Every gameplay capability MUST be designed and evaluated in strict priority order:

1. **Vanilla Datapack (MC 26.3):** `function` (including macros `$`), `predicate`, `advancement` (zero-tick event triggers), `loot_table`, `item_modifier`, `recipe`, `enchantment/_technical`, `damage_type`, `dialog` (`minecraft:multi_action` / `notice` / `confirmation`), `tag`, `scoreboard`, `data storage`, `bossbar`, `attribute`, `schedule`, `worldgen`.
2. **Datapack + Unified Zero-Shader Resource Pack:** `items/*.json` (`minecraft:select` dual 2D/3D), `equipment/*.json` (native 26.3 non-OptiFine armor), `models/`, `textures/`, `sounds/`, custom fonts — strictly **0 shaders**.
3. **Datapack + Vanilla Display/Interaction Entities:** `marker` (logic anchor, zero client packets), `interaction` (right-click/attack hitbox), `item_display` / `block_display` / `text_display` (3D VFX, altars, telegraphs). Never use `armor_stand` for logic.
4. **Minimal Existing Plugin Hook:** ONLY when a specific technical limitation of MC 26.3 Datapack is proven or marked `NEEDS_TECHNICAL_VALIDATION`, and scoped strictly to the smallest possible signal/event boundary.
5. **New Java Plugin Code:** Last resort, requires explicit technical proof, prototype evidence, and user approval.

---

## 2. Hard MC 26.3 Datapack Engineering Standards

- **Zero-Tick First:** Never poll every tick what an advancement (`consume_item`, `player_hurt_entity`, `entity_hurt_player`, `player_killed_entity`, `fishing_rod_hooked`, `item_used_on_block`) or `_technical` enchantment (`post_attack`, `projectile_spawned`, `hit_block`) can trigger.
- **Staggered Clocks:** Keep `loop/player/main_1t` minimal; place passive checks in `main_1s` (20t) or `main_2s` (40t). Keep a single unified `@e[type=marker,tag=tm.marker]` dispatch loop.
- **Selector Hygiene:** Always place `type=` first in `@e[...]`; exclude `#trip_monogatari:invalid_targets` in all combat AoE sweeps; guard cross-dimension operations with `if entity @p[distance=0..]` and `if loaded`.
- **Unified ActionBar Bus:** Only one Datapack function (`survival/hud/render_actionbar`) writes to the player's normal-state ActionBar (combining Temperature, Thirst, Element Skill cooldown, and active combat state) so systems never overwrite each other.
- **Rollback Discipline:** Migrated Java listeners are NOT deleted during development; they are gated by explicit `config.yml` switches (default `false` once replaced by Datapack) so rollback is a 1-line config toggle until live Paper 26.3 testing signs off.
- **Smithed & Stellarity Compatibility:** Tag custom logic markers/displays cleanly; never overwrite `stellarity:*` namespaces or vanilla chest/entity/fishing loot tables (use advancement events or `minecraft.mined:*` scoreboards instead).

---

## 3. Target Layer Ownership After Migration

| Layer | Owned Responsibilities |
|---|---|
| **Datapack (`datapack/trip_monogatari/`)** | 16 Ender Eyes + End Portal Guard; Thirst & Temperature + Unified ActionBar HUD; Waystones (`dialog` + `data storage` + macro `/tp`); WHQ 3-Branch Altar Forging & 7-Diamond Template Duplication + WHQ Set Bonuses & 11 Weapon/Tool Procs + Amethyst Geode drop; 6-Slot Curios (`dialog` + `data storage` + stat caps + Stellarity block + Ironclad Counter); 8 Races × 9 Elements (`dialog` + 3-pick-1 Awakening + Focus Rune / `/trigger` casting + 9 skills + passives); 20 Boss canonical Loot Tables (`boss_drop/*`), Boss Dynamic HP Scaling + Solo `×0.75` HP, Boss Altar Rank I–III, Boss Plague/Purify/Noise/Add-Death/Dummy DPS mechanics; 24 Boss Rewards V2 + 16 Artifacts; 40 SOL + 28 Fish; 4 Tab Advancements (92 milestones) + native 26.3 Dialogs; Tremorzilla Arena + 6 Summon Altars + 14 Structure Guardians + Fast Leaf Decay. |
| **Unified RP (`resourcepack/trip_monogatari/`)** | All 2D/3D item models, 16 Backpack skins, 3 native `equipment/*.json` sets, 48 Ender Eye models, 3D VFX display items, SFX `.ogg` — Zero-Shader. |
| **`TripMonogatariCore` (Minimal Kernel)** | Strictly proven technical exceptions registered in `.ai/PLUGIN_EXCEPTION_REGISTER.md`: (1) `CustomItemCraftGuard` (vanilla recipes ignore `custom_data`), (2) `BackpackManager` (180-slot 4-page handheld Shulker-compatible container GUI + SQLite), (3) Minimal synchronous combat kernel (`BossMechanicsListener` Phase Gate HP clamping / Phylactery lethal cancel / directional pre-damage math / 24h UTC Fatigue + `BossCombatListener` exact multi-role `getFinalDamage`/`EntityRegainHealthEvent`/`BLOCKING` contribution meter + `-10%` Hell Soul Decay heal reduction). All migrated Java listeners disabled by default in `config.yml` and retained solely for rollback. |
| **`BetterModel 3.8` (`NEEDS_TECHNICAL_VALIDATION`)** | Temporarily kept for 22 `.bbmodel` 3D boss rigs (54–235 cubes) per locked Decision D4 until benchmarked. |
| **`MythicMobs 5.14` (`DATAPACK_PARTIALLY_MIGRATABLE`)** | Temporarily kept ONLY as rollback (`#boss_backend = 0`) and for multi-player `ImmunityTable` (per-attacker i-frames), `ThreatTable`, and BetterModel animation state bridge while 22 Datapack bosses, loot, scaling, and companion mechanics run in Datapack; current status tracked in `STATUS.md`. |
| **`GravesX` & Ops Plugins (`NOT_IN_MIGRATION_SCOPE`)** | `GravesX` (external grave plugin explicitly kept by user), `EssentialsX`, `Chunky`, `Multiverse-Core`, `SkinsRestorer`, `PlaceholderAPI`, `VaultUnlocked`. |
