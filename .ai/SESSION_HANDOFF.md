# SESSION_HANDOFF.md — Trip Monogatari (Latest Snapshot)

> Use this file to start a fresh chat session with zero wasted context.

## 1. Current Verified State
- **Branch / Remote:** `main` synced with `origin/main` (last feature commit: `e2cf634`, followed by this AI docs handoff commit).
- **Architecture Locked (Pure Datapack Boss Engine):** `BetterModel 3.8`, `MythicMobs 5.14`, and `Oraxen` are **permanently removed**. All 22 boss 3D rigs (`345` part models `item_display` + `32` `interaction` hitboxes) run 100% in Datapack (`dp_boss/*` + minimal `BossHitboxBridgeListener`). Do NOT re-add them.
- **Completed (`IMPLEMENTED` — NOT yet live `TESTED` on Paper 26.3):**
  - **Four Elements Trials V3.0** + Element Skill HUD
  - **WHQ Equipment Balance V2** (3 armor sets `20/12/40% KB` with 2/4 & 4/4 bonuses + anti-swap sync, 11 weapons/tools V2, global 1s Soul Decay tick, Hell Pickaxe Auto-Smelt, Sculk Pickaxe Echo Resonance, Crystal Rapier, Boss `0.5×` safeguards; Java keeps only `-10%` Soul Decay heal hook in `EquipmentSetBonusListener.java`)
  - **Mod Recreation Wave 1** (`tools/build_mod_wave1.py`): `Archer's Paradox` (4 arrows), `Better Tridents` (End Void Loyalty rescue + 3×3 recipe), `More Totems` (3 native `minecraft:death_protection` totems), `XP Tome` (dupe-proof `1,395 XP` cap), 4 QoL (`EasierSleeping` 35%, `UniversalBoneMeal`, `Clumps`, `MoreDragonEggs`). (`TrampleNoMore` skipped in DP.)
  - **Wiki V2.0** synced with WHQ V2, Four Elements V3.0, Mod Wave 1, and legacy plugins removed.
- **Latest Verification Results:**
  - `tests/validate.py`: **ALL CHECKS PASSED** (`0 errors, 0 warnings`)
  - `dp_lint.py --target 26.3`: `ERRORS: 0 | WARNINGS: 13` (pre-existing only)
  - JUnit 5 (JDK 25 + Gradle 9.9.3): **81/81 PASS** (`TripMonogatariCore` `56/56`, `TripMonogatariTestSuite` `25/25`)
  - `dist/`: `31` datapacks · Unified RP Zero-Shader `5,730` files · `20.43 MB` · SHA-1 `e43aed8ac944d90f0600fbbda5d52cc62003db36`

## 2. Next Work Options (Pick One)
- **Option A — Mod Recreation Wave 2 (100% Datapack):** Biome Creeper/Enderman variants, `Nature's Compass` (`locate biome` helper), `Traveler's Titles`, `Scuba Gear` / `Deeper Oceans`.
- **Option B — Minimal Plugin Exception (Event-Driven, Low-TPS):** 2–3 quirky `Alex's Mobs` behaviors (e.g. `Raccoon` / `Seagull` / `Crow`). Must register in `.ai/PLUGIN_EXCEPTION_REGISTER.md` before coding.
- **Option C — Live Paper 26.3 + Vanilla Client 26.3 Smoke Test:** Verify `WHQ V2`, `Mod Wave 1`, `dp_boss` hitboxes/MSPT, and `Four Elements V3.0` to promote `IMPLEMENTED` → `TESTED`.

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
