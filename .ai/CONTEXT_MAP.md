# CONTEXT_MAP.md — Scoped / Lazy Folder Loading Map

> Purpose: Route straight to the 1–3 files a task actually needs. **Do NOT scan the whole repository.**

## 1. Task → Exact Files Table

Prefer editing **generator scripts** (`tools/build_*.py`) instead of hand-reading or hand-editing generated JSON/mcfunction outputs.

| Domain / Task | Primary Builder Script(s) | Key Source / Target Folder(s) |
|---|---|---|
| **WHQ Equipment V2** (3 armor sets, 11 weapons/tools, Codex) | `tools/build_whq_equipment.py`, `tools/build_migration_wave2_whq.py` | `plugin/TripMonogatariCore/src/.../EquipmentSetBonusListener.java` (only `-10%` Soul Decay heal hook) |
| **Pure Datapack Boss Engine** (20 bosses, 22 rigs, 345 models) | `tools/build_datapack_boss_rigs.py`, `tools/build_phase5_boss_engine.py`, `tools/build_migration_wave3_bosses.py`, `tools/build_step4_20_bosses.py`, `tools/build_step4b_structures_and_altars.py`, `tools/build_boss_3d_vfx.py`, `tools/build_boss_drops_art.py` | `models/bosses/*.bbmodel`, `plugin/TripMonogatariCore/src/.../BossHitboxBridgeListener.java` |
| **Four Elements Trials V3.0 & HUD** | `tools/build_four_elements_trials.py`, `tools/build_four_elements_entities.py`, `tools/build_element_skill_hud.py`, `tools/build_wave_d1_spirit_awakening.py` | Open only a specific `.mcfunction` in `spirit_realm/` when debugging |
| **Mod Recreation Wave 1 & Wave 2** | `tools/build_mod_wave1.py`, `tools/build_mod_wave2.py` | `datapack/trip_monogatari/data/trip_monogatari/function/mod_wave1/`, `.../function/mod_wave2/` |
| **Quirky Wildlife (Option B)** | `tools/build_quirky_wildlife_models.py` | `models/wildlife/`, `plugin-source/TripMonogatariCore/src/.../wildlife/` |
| **Classes** | `tools/build_wave_d2_classes.py` | Generated into `datapack/trip_monogatari/` |
| **Fishing V2** | `tools/build_wave_e_fishing_v2.py`, `tools/build_step6_sol_fishing.py` | Generated into `datapack/trip_monogatari/` |
| **Character / Curios / Waystones / Thirst** | `tools/build_migration_wave1.py`, `tools/build_migration_wave2_character.py`, `tools/build_migration_wave2_curios.py` | Generated into `datapack/trip_monogatari/` |
| **16 Eyes / Dragon & Enchants** | `tools/build_step3_12_eyes.py`, `tools/build_wave_c_dragon_and_enchants.py` | Generated into `datapack/trip_monogatari/` |
| **Java Plugins** (`TripMonogatariCore`, `TripMonogatariTestSuite`) | Gradle 9.9.3 + JDK 25 (`--offline --no-daemon`) | `plugin/TripMonogatariCore/`, `plugin/TripMonogatariTestSuite/`, `.ai/PLUGIN_EXCEPTION_REGISTER.md` |
| **Wiki** | `tools/sync_wiki_content.py`, `tools/build_wiki.py` | `wiki/src/`, `wiki/scripts/`, `.github/workflows/deploy-wiki.yml` (Astro + MDX + Pagefind) |
| **Release Packaging & Validation** | `tools/build_step8_quests_and_release.py` | `tests/validate.py`, `.agents/skills/minecraft-rpg-datapack-craft/scripts/dp_lint.py` |

## 2. DO NOT READ / SCAN BY DEFAULT (Context-Bloat Traps)

Only inspect these when the user explicitly asks or when debugging one exact file:

- `mod-source/` (~1.16 GB, 166 Forge JARs)
- `server-resourcepack tham khao/` (~25k reference files)
- `dist/` (generated release ZIPs)
- `out/` (raw Blockbench working directory)
- `wiki/data.js` (328 KB generated JS — edit `tools/build_wiki.py` instead)
- `resourcepack/trip_monogatari/models/boss/` (345 generated model JSONs)
- `datapack/trip_monogatari/data/trip_monogatari/function/dp_boss/` (135+ generated mcfunctions — edit `tools/build_datapack_boss_rigs.py` instead)
- `datapack/trip_monogatari/data/trip_monogatari/function/spirit_realm/` (193 generated mcfunctions — edit `tools/build_four_elements_trials.py` / `build_four_elements_entities.py` instead)

## 3. 3-Step Scoped Loading Workflow

1. **Orient minimally:** Read `AGENTS.md`, `STATUS.md`, `.ai/CONTEXT_MAP.md` (and `.ai/SESSION_HANDOFF.md` at the start of a fresh session). Read `.ai/DATAPACK_FIRST_ARCHITECTURE.md` and `.ai/PLUGIN_EXCEPTION_REGISTER.md` before changing architecture or Java plugin scope.
2. **Jump straight to target:** Open only the 1–3 builder scripts/source files mapped above for the requested subsystem. Once **Graphify** is installed, query indexed symbols/callers instead of globbing or reading whole folders.
3. **Keep domain guides lazy:** Domain procedures live in `.agents/skills/<name>/SKILL.md` (`minecraft-rpg-datapack-craft`, `minecraft-rpg-3d-modeling`), which Antigravity loads only when the task needs them.
