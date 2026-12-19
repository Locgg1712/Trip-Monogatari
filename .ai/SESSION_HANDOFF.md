# SESSION_HANDOFF.md — Trip Monogatari (Latest Snapshot)

> Use this file to start a fresh chat session with zero wasted context.

## 1. Current Verified State
- **Branch / Remote:** `main` synced with `origin/main` (last feature commit: `e2cf634`, followed by this AI docs handoff commit).
- **Architecture Locked (Pure Datapack Boss Engine):** `BetterModel 3.8`, `MythicMobs 5.14`, and `Oraxen` are **permanently removed**. All 22 boss 3D rigs (`345` part models `item_display` + `32` `interaction` hitboxes) run 100% in Datapack (`dp_boss/*` + minimal `BossHitboxBridgeListener`). Do NOT re-add them.
- **Completed (`IMPLEMENTED` — NOT yet live `TESTED` on Paper 26.3):**
  - **Four Elements Trials V3.0** + Element Skill HUD
  - **WHQ Equipment Balance V2** (3 armor sets `20/12/40% KB` with 2/4 & 4/4 bonuses + anti-swap sync, 11 weapons/tools V2, global 1s Soul Decay tick, Hell Pickaxe Auto-Smelt, Sculk Pickaxe Echo Resonance, Crystal Rapier, Boss `0.5×` safeguards; Java keeps only `-10%` Soul Decay heal hook in `EquipmentSetBonusListener.java`)
  - **Mod Recreation Wave 1** (`tools/build_mod_wave1.py`): `Archer's Paradox` (4 arrows), `Better Tridents` (End Void Loyalty rescue + 3×3 recipe), `More Totems` (3 native `minecraft:death_protection` totems), `XP Tome` (dupe-proof `1,395 XP` cap), 4 QoL (`EasierSleeping` 35%, `UniversalBoneMeal`, `Clumps`, `MoreDragonEggs`). (`TrampleNoMore` skipped in DP.)
  - **Mod Recreation Wave 2** (`tools/build_mod_wave2.py`): `Biome Creeper & Enderman Variants` (4 Creeper + 4 Enderman, 45% one-time convert, boss-safe, zero End overwrite), `Nature's Compass` (MC 26.3 `dialog`, 16 biomes, 4-point `locate biome` triangulation for non-OP players), `Traveler's Titles` (20 bilingual region banners, boss-safe, `/trigger tm_titles`), `Scuba Gear & Deeper Oceans` (4-piece native `equipment/scuba.json`, `64×32` armor layers, Abyssal Pressure `Y≤45`, 22% `abyssal_salvage`).
  - `Quirky Wildlife & Ribbits (Option B)` (`tools/build_quirky_wildlife_models.py` + `core/wildlife/*`): Articulated joint-pivoted `ItemDisplay` rigs (`ArticulatedRig`, proximity sleep `>28b`, 0 `BetterModel`/`MythicMobs`): `Raccoon` (polished eyes + horizontal tail rings) / `Seagull` / `Crow` (cap `10`/world) + **Ribbits 5 professions** redesigned ~90% from Modrinth screenshots (squat olive-cream cube frog, vertical-ribbed belly, black+amber-gold outer eyes with zero z-fighting, **angled `±22.5°` Gardener straw hat + Sorcerer wizard hat hugging eyes cleanly**, **detailed Merchant backpack with stitched leather, brass rivets/buckle, bedroll+cinch straps, copper canteen, side pouch & wildflower**, **9 upgraded `128×128` multi-element 3D props** — sculpted Guitar, twin Bongos, bamboo Flute+tassel, Cello+bow, notched Lilypad+lotus bud, 8-petal Daisy umbrella, pinwheel Fishing Rod, upward-spout copper Watering Can, amethyst cluster Staff — **4 Vanilla MC `16×16` RGBA Jappa-style icons** generated directly by `build_quirky_wildlife_models.py`, **worldgen `ribbit_swamp_village.nbt` 29×14×29** auto-populated with all 5 professions, `Nitwit` 4-instrument Frog Band, `Merchant`/`Fisherman` Amethyst Shard trading + `Maraca`, `Gardener` watering, `Sorcerer` buffs, cap `12`/world). `8` `.bbmodel`, `33` articulated parts, `4` items + native `equipment/frontier_cap.json`, Section 2e in `.ai/PLUGIN_EXCEPTION_REGISTER.md`.
  - **Wiki V2.0** synced with WHQ V2, Four Elements V3.0, Mod Wave 1 & 2, Quirky Wildlife & Ribbits, and legacy plugins removed.
- **Latest Verification Results:**
  - `tests/validate.py`: **ALL CHECKS PASSED** (`0 errors, 0 warnings`)
  - `dp_lint.py --target 26.3`: `ERRORS: 0 | WARNINGS: 13` (pre-existing only) — `759` JSON, `1,320` mcfunctions
  - JUnit 5 (JDK 25 + Gradle 9.9.3): **86/86 PASS** (`TripMonogatariCore` `11/11` suites `61/61`, `TripMonogatariTestSuite` `25/25` untouched)
  - `dist/`: `31` datapacks (`core=1,353,122 B`) · Unified RP Zero-Shader `5,837` files · `20.49 MB` · SHA-1 `bd986438d020da9b3037525fdb343c43787587bf`

## 2. Next Work Options (Pick One)
- **Option C — Live Paper 26.3 + Vanilla Client 26.3 Smoke Test (6 GB RAM / 400% CPU, 2–5 players):** Verify `WHQ V2`, `Mod Wave 1 & 2`, `Quirky Wildlife` (Raccoon/Seagull/Crow poses & theft filters), `dp_boss` hitboxes/`spark` MSPT, and `Four Elements V3.0` to promote `IMPLEMENTED` → `TESTED`.
- **Git Commit / Push:** Review `git status` and commit Mod Wave 2 + Quirky Wildlife.

## 3. Windows Toolchain & MC 26.3 Gotchas
- **Python** (bare `python` hits broken WindowsApps alias):
  `& "C:\Users\Admin\AppData\Local\Python\bin\python.exe"`
- **JDK 25 LTS** (default `java` on PATH is 17):
  `$env:JAVA_HOME = "C:\Users\Admin\.jdks\temurin-25"`
- **Gradle 9.9.3** (run outside sandbox):
  `& "C:\Users\Admin\.gradle\portable-9.9.3\bin\gradle.bat" ... --offline --no-daemon`
- **Git write/push** (`git add/commit/push`): requires `BypassSandbox: true` on Windows (sandbox blocks `.git/index.lock` and network).
- **MC 26.3 schema traps:**
  - Gamerules are `snake_case` (e.g. `players_sleeping_percentage`, NOT `playersSleepingPercentage`).
  - Damage predicates use `damage.type.direct_entity` (inside `type`, NOT top-level `damage`).
  - Totems use native `minecraft:death_protection` with `death_effects: [{type: "minecraft:clear_all_effects"}, {type: "minecraft:apply_effects", effects: [...]}]`.
- **Always run** `tests/validate.py` after Datapack/RP edits and update relevant `.md` docs when finishing work.

## 4. Copy-Paste Starter Prompt for New Session
```text
Đọc AGENTS.md, STATUS.md, .ai/CONTEXT_MAP.md và .ai/SESSION_HANDOFF.md.
Chỉ mở đúng file liên quan theo CONTEXT_MAP.md, KHÔNG quét toàn bộ dự án (bỏ qua mod-source/, dist/, out/, wiki/data.js, models/boss/, server-resourcepack tham khao/).
Nhiệm vụ tiếp theo: [Chọn Option A: Mod Wave 2 / Option B: Plugin Mob vặt / Option C: Checklist test live Paper 26.3].
```
