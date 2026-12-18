# FOUR ELEMENTS — MASTER INDEX, CANON & CODE IMPLEMENTATION ARCHITECTURE

> **Project:** Trip Monogatari (`Paper 26.3` · `Java 25 LTS` · `100% Vanilla Client` · **Zero-Shader** · **Datapack-First**)  
> **Version:** `V3.0 Production Spec`  
> **Status:** `IMPLEMENTED` *(8/8 Heroic Blockbench 5.0 `.bbmodel` rigs tracked at `models/spirits/` & compiled to Zero-Shader RP `models/entity/spirits/`, 100% Datapack multi-part rig/pose engine, 32 native MC 26.3 branching `dialog`s, 4×5=20 Trial Stages A–E, Spirit-only Recognition Rituals, Zero-Shader Bitmap Font Skill HUD & Skill Config Panel — awaiting live Paper 26.3 `TESTING`)*

---

## 1. Canon & Role Lock (Immutable Rules)

1. **The Ancient Turtle Era:** Early humans lived under the protection and governance of the **Ancient Turtles (Cổ Quy)**, who granted humanity the ability to connect with elemental power.
2. **The Great Departure:** Humanity matured and departed gradually to build its own civilizations (not assumed to be a war). Do not invent unapproved names, counts, deaths, or war history for individual Ancient Turtles, and do not equate the 4 Spirits with the Ancient Turtles.
3. **The Age of Spirits:** Ancient elemental currents are preserved in **Spirit Realm**.
4. **Strict Role Separation (NEVER invert):**
   - **Elemental Spirit (Linh Thể):** Ancient non-humanoid embodiment of the element's essence. **ZERO attack skills, ZERO damage, ZERO boss phases, ZERO death animation.** Conducts dialogue, philosophy, recognition, and **solely grants `Spirit Soul`**.
   - **Elemental Sentinel (Hộ Vệ):** Non-humanoid guardian appointed to protect the trial sanctum and conduct a fair, multi-stage trial (Observation -> Interaction/Puzzle -> Judgment -> Final Test). Cannot die permanently; **never grants `Spirit Soul`**, only validates trial completion (`sentinel_confirmed = true`) and opens the return path to the Spirit.
   - **Progression Loop:** `Spirit Realm -> Meet Spirit -> Sent to Sentinel -> Complete 5-Stage Trial -> Sentinel Confirms -> Return to Spirit -> Recognition Ritual -> Receive Spirit Soul -> Heart of Spirits -> Bind Element`.
5. **Non-Humanoid Visual Law:** All 8 entities are strictly non-humanoid (no armor, helmets, weapons, shields, or human anatomy), with clearly readable glowing eyes from Front & 3/4 views, and distinct silhouettes between each Spirit and its Sentinel.

---

## 2. Master 8-Entity 3D Asset Manifest (`out/<name>/`)

| Element | Role | Entity | Cubes (Planes) | Bones | Clips | Concept Sheet | Model & Script | Renders & Web Preview |
|---|---|---|---:|---:|---:|---|---|---|
| **Fire** | Spirit | **Eternal Flame** *(Remastered)* | 93 (32) | 22 | 12 | [Sheet](../../out/eternal_flame/concept/production_sheet.jpg) | [`.bbmodel`](../../out/eternal_flame/eternal_flame.bbmodel) · [`build`](../../out/eternal_flame/build_eternal_flame.py) | [3/4](../../out/eternal_flame/renders/three_quarter.png) · [Web](../../out/eternal_flame/open_in_blockbench_web.html) |
| **Fire** | Sentinel | **Ignis Warden** | 95 (14) | 26 | 14 | [Sheet](../../out/ignis_warden/concept/production_sheet.jpg) | [`.bbmodel`](../../out/ignis_warden/ignis_warden.bbmodel) · [`build`](../../out/ignis_warden/build_ignis_warden.py) | [3/4](../../out/ignis_warden/renders/three_quarter.png) · [Web](../../out/ignis_warden/open_in_blockbench_web.html) |
| **Water** | Spirit | **Nymara** | 96 (44) | 20 | 12 | [Sheet](../../out/nymara/concept/production_sheet.jpg) | [`.bbmodel`](../../out/nymara/nymara.bbmodel) · [`build`](../../out/nymara/build_nymara.py) | [3/4](../../out/nymara/renders/three_quarter.png) · [Web](../../out/nymara/open_in_blockbench_web.html) |
| **Water** | Sentinel | **Tideborn Warden** | 101 (43) | 23 | 14 | [Sheet](../../out/tideborn_warden/concept/production_sheet.jpg) | [`.bbmodel`](../../out/tideborn_warden/tideborn_warden.bbmodel) · [`build`](../../out/tideborn_warden/build_tideborn_warden.py) | [3/4](../../out/tideborn_warden/renders/three_quarter.png) · [Web](../../out/tideborn_warden/open_in_blockbench_web.html) |
| **Air** | Spirit | **Zephyra** | 103 (40) | 24 | 12 | [Sheet](../../out/zephyra/concept/production_sheet.jpg) | [`.bbmodel`](../../out/zephyra/zephyra.bbmodel) · [`build`](../../out/zephyra/build_zephyra.py) | [3/4](../../out/zephyra/renders/three_quarter.png) · [Web](../../out/zephyra/open_in_blockbench_web.html) |
| **Air** | Sentinel | **Gale Sentinel** | 103 (29) | 24 | 14 | [Sheet](../../out/gale_sentinel/concept/production_sheet.jpg) | [`.bbmodel`](../../out/gale_sentinel/gale_sentinel.bbmodel) · [`build`](../../out/gale_sentinel/build_gale_sentinel.py) | [3/4](../../out/gale_sentinel/renders/three_quarter.png) · [Web](../../out/gale_sentinel/open_in_blockbench_web.html) |
| **Earth** | Spirit | **Terrava** | 125 (29) | 22 | 12 | *[user_ref](../../out/terrava/concept/user_ref.jpg)* | [`.bbmodel`](../../out/terrava/terrava.bbmodel) · [`build`](../../out/terrava/build_terrava.py) | [3/4](../../out/terrava/renders/three_quarter.png) · [Web](../../out/terrava/open_in_blockbench_web.html) |
| **Earth** | Sentinel | **Rootwarden** | 125 (23) | 23 | 14 | [Sheet](../../out/rootwarden/concept/production_sheet.jpg) | [`.bbmodel`](../../out/rootwarden/rootwarden.bbmodel) · [`build`](../../out/rootwarden/build_rootwarden.py) | [3/4](../../out/rootwarden/renders/three_quarter.png) · [Web](../../out/rootwarden/open_in_blockbench_web.html) |

- **Side-by-side comparison showcase:** [`out/four_elements_showcase_8_models.png`](../../out/four_elements_showcase_8_models.png)
- **Element Specification Files (Split for Code Phase):**
  1. [01_FIRE_ETERNAL_FLAME_AND_IGNIS_WARDEN.md](01_FIRE_ETERNAL_FLAME_AND_IGNIS_WARDEN.md)
  2. [02_WATER_NYMARA_AND_TIDEBORN_WARDEN.md](02_WATER_NYMARA_AND_TIDEBORN_WARDEN.md)
  3. [03_AIR_ZEPHYRA_AND_GALE_SENTINEL.md](03_AIR_ZEPHYRA_AND_GALE_SENTINEL.md)
  4. [04_EARTH_TERRAVA_AND_ROOTWARDEN.md](04_EARTH_TERRAVA_AND_ROOTWARDEN.md)

---

## 3. Quest State Machine & Data Ownership (Datapack-First + Minimal Kernel)

```text
LOCKED -> DISCOVERED -> SPIRIT_MET -> TRIAL_AVAILABLE -> TRIAL_ACTIVE
  ├── Failure -> CHECKPOINT / RETRY (no item loss, stage-local reset)
  └── Success -> SENTINEL_CONFIRMED -> RETURN_TO_SPIRIT -> RECOGNIZED -> SOUL_GRANTED -> ELEMENT_COMPLETE
```

### Layer Split (Aligned with `.ai/DATAPACK_FIRST_ARCHITECTURE.md` & `.ai/PLUGIN_EXCEPTION_REGISTER.md` §2c)

| Layer | Exact Responsibility |
|---|---|
| **Unified RP (`resourcepack/trip_monogatari/`)** | Compiled `item_display` part models from the 8 `.bbmodel` rigs (`256×256` Albedo + `glow_` bone `brightness:{sky:15,block:15}` Zero-Shader emissive), 4 `Spirit Soul` item icons, custom sounds/ambient cues — **0 shaders**. |
| **Datapack (`datapack/trip_monogatari/`)** | Spirit Realm regions (`Verdant Ember Sanctum`, `Moonwell Sanctuary`, `Skyborne Monastery`, `Rootbound Citadel`, `Heart of Spirits`); all 8 `item_display` + `interaction` entity rigs & animation loops (ticked ONLY when `@p[distance=..48]` is present); native MC 26.3 `dialog` branching conversations; all 4×5-stage Sentinel trials, telegraphs, hints, checkpoints & non-destructive virtual/restorable mechanisms; Spirit Recognition rituals. |
| **`TripMonogatariCore` (Exception §2c ONLY)** | Per-UUID SQLite v5 persistence (`spirit_profiles`), strict separation of `sentinel_confirmed` vs `soul_granted` (prevents Sentinel from ever granting a Soul & blocks duplicate grants), atomic Heart of Spirits binding, keep-on-death/anti-drop/anti-trade protection for `Spirit Soul`, and multiplayer session locking. |

### Scoreboard / Tag Bridge Contract (Code Phase)
- Per-element player state score `tm.elem_<fire|water|air|earth>_state`:
  - `0` = `LOCKED`, `1` = `DISCOVERED`, `2` = `SPIRIT_MET`, `3` = `TRIAL_AVAILABLE`, `4` = `TRIAL_ACTIVE`, `5` = `SENTINEL_CONFIRMED`, `6` = `RECOGNIZED`, `7` = `SOUL_GRANTED`
- Checkpoint score `tm.trial_cp` (`0..5` per active trial), failure/hint counter `tm.trial_fails` (unlocks Hint L1 at 2 fails, Hint L2 at 4 fails).
- Authoritative tags synced with `TripMonogatariCore`: `tm.spirit_trial_done.<FIRE|WATER|AIR|EARTH>`, `tm.spirit_soul_granted.<FIRE|WATER|AIR|EARTH>`.
- Multiplayer isolation: trial mechanisms operate via player-bound `marker` sessions or per-stage cooldown locks; leaving/logging out cleans up only that player's active trial markers without resetting other players.

---

## 4. Next Phase (Code Implementation Roadmap — Awaiting User Sign-off)

1. **Step 1 (RP Compilation):** Compile all 8 approved `.bbmodel` rigs -> `resourcepack/trip_monogatari/assets/trip_monogatari/models/entity/spirits/<entity>/<part>.json` + `256×256` textures + `glow_` full-bright `item_display` bindings (same proven pipeline as Wave B 22 Bosses).
2. **Step 2 (Entity Rig & Animation Driver):** Build `datapack/trip_monogatari/data/trip_monogatari/function/spirit_realm/entities/<entity>/*` with player-proximity-gated idle/talk/trial/blessing pose playback and `interaction` hitboxes.
3. **Step 3 (Dialogues & 4×5-Stage Trials):** Implement native MC 26.3 `dialog/*.json` trees + 20 trial stage functions (`fire/trial/*`, `water/trial/*`, `air/trial/*`, `earth/trial/*`) with checkpoints, hints, safe resets, and multiplayer guards.
4. **Step 4 (Recognition Rituals & Kernel Sync):** Hook Spirit-only recognition rituals to `SpiritProfileManager` / `SpiritSoulListener` SQLite v5 anti-dupe grants, rebuild Unified RP zip, and pass `python tests/validate.py` (`0` errors, `0` warnings) + `mvn test`.
