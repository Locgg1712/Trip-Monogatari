# 02 — WATER: NYMARA & TIDEBORN WARDEN

> **Element:** Water / Thủy · **Spirit Soul:** `Spirit Soul: Tide`  
> **Region:** `Moonwell Sanctuary` · **Spirit Point:** `Moonwell` · **Trial Zone:** `The Drowned Confluence`  
> **Status:** `IMPLEMENTED` *(3D models compiled to Zero-Shader RP, 100% Datapack multi-part rigs, branching dialogs & 5-stage Drowned Confluence implemented; awaiting live Paper 26.3 `TESTING`)*

---

## 1. Canon & Lore Summary

- **Ancient Turtle Heritage:** Holds memories of the earliest coastal and river communities that learned to live in harmony with rain, currents, and tides under the Ancient Turtles before the Great Departure.
- **Nymara (Elemental Spirit — *The Keeper of the Living Tide*):** Embodiment of adaptation, patience, healing, memory, and balance. Serene, perceptive, unhurried. Never punishes impatience harshly — invites observation. **Zero attack/combat skills.**
- **Tideborn Warden (Elemental Sentinel — *The Watcher of Changing Currents*):** *(Proposal)* A disciplined hydraulic guardian spirit awakened by Nymara to maintain `The Drowned Confluence`. Calm, precise, fair; redirects water channels to test whether seekers adapt to flow rather than fighting it blindly. **Never requires killing Tideborn Warden.**

---

## 2. 3D Model, Texture & Animation Spec (Heroic V3.1 — Approved)

### A. Nymara (`out/nymara/`)
- **Files:** [`nymara.bbmodel`](../../out/nymara/nymara.bbmodel) · [`build_nymara.py`](../../out/nymara/build_nymara.py) · [Ref Art](../../out/nymara/concept/user_ref.jpg) · [Compare vs Ref](../../out/nymara/renders/compare_vs_ref.png) · [Blockbench Web](../../out/nymara/open_in_blockbench_web.html)
- **Specs:** `96` elements (`44` planes) · `20` bones · `Y = 2.0..76.2` (~4.6b heroic scale, 1:13.5 head ratio, crescent filigree halo + aquatic fin veil) · `256×256` Albedo + Emissive · `0` errors / `0` warnings (`bbmodel_validate` & `bbmodel_validate_animations`).
- **12 Spirit Animations (ZERO combat):** `idle`, `appear`, `float`, `turn_to_player`, `talk`, `listen`, `explain`, `concerned`, `recognize`, `grant_spirit_soul`, `farewell`, `disappear`.
- **Particles:** [`nymara_aura.json`](../../out/nymara/particles/nymara_aura.json), [`nymara_blessing.json`](../../out/nymara/particles/nymara_blessing.json).

### B. Tideborn Warden (`out/tideborn_warden/`)
- **Files:** [`tideborn_warden.bbmodel`](../../out/tideborn_warden/tideborn_warden.bbmodel) · [`build_tideborn_warden.py`](../../out/tideborn_warden/build_tideborn_warden.py) · [Ref Art](../../out/tideborn_warden/concept/user_ref.jpg) · [Compare vs Ref](../../out/tideborn_warden/renders/compare_vs_ref.png) · [Blockbench Web](../../out/tideborn_warden/open_in_blockbench_web.html)
- **Specs:** `101` elements (`43` planes) · `23` bones · `Y = 2.0..76.0` (~4.6b heroic scale, sapphire rune halo + ocean trident + surging wave vortex) · `256×256` Albedo + Emissive · `0` errors / `0` warnings (`bbmodel_validate` & `bbmodel_validate_animations`).
- **14 Sentinel Animations:** `dormant`, `awaken`, `idle_guard`, `appear`, `observe_player`, `explain_trial`, `trial_start`, `activate_mechanism`, `judge`, `hint`, `acknowledge_success`, `trial_failed`, `reset_trial`, `farewell`.
- **Particles:** [`tideborn_warden_aura.json`](../../out/tideborn_warden/particles/tideborn_warden_aura.json), [`tideborn_warden_current.json`](../../out/tideborn_warden/particles/tideborn_warden_current.json).

---

## 3. Trial Design — *The Trial of Adaptation* (`The Drowned Confluence`)

| Stage | Name | Core Mechanic (Datapack-First) | Success / Fail & Checkpoint |
|---|---|---|---|
| **A** | **Changing Currents** | Observe bubble columns & drifting water particles to read shifting flow direction across 3 sluice gates (`interaction` switches) instead of swimming against currents. | Open gates in current-aligned order (`cp=1`). Misaligned channel returns player to safe ledge. |
| **B** | **The Four Reflections** | Circular chamber with 4 water mirrors (`interaction` + `item_display` beam) and moon-phase mural. Rotate mirrors to converge light onto the central pool. | 4 beams converge (`cp=2`). Resets locally without losing Stage A. |
| **C** | **The Sinking Archive** | Multi-tier submerged archive with generous air pockets, dry walkways, and Water Breathing grace pods; collect 3 submerged memory prisms and place on dry archive pedestals. | 3 prisms restored (`cp=3`). Low air teleports player safely to nearest air pocket (never unfair drowning). |
| **D** | **The Balanced Flow** | 3 reservoir basins with wall water-level etchings & sluice valves (`interaction`). Balance inflow/outflow so all 3 stay within marked safe band for 10s. | Balanced 10s (`cp=4`). Overflow/dry resets only Stage D valves. |
| **E** | **Still Water** | Central Moonwell Core pulses with alternating turbulent ripples and brief glassy calm windows (visual + chime cue). Interact ONLY during calm phase 3 times. | 3 calm activations (`cp=5`, `sentinel_confirmed=1`). Rushing during ripples disturbs water and restarts Stage E rhythm. |

**Completion & Recognition Ritual:**
1. Tideborn Warden plays `acknowledge_success`, sets `tm.elem_water_state = 5`, and opens the tidal gate back to `Moonwell`.
2. Nymara stills the pool surface, displays reflective concentric rings, confirms adaptation in `dialog`, and plays `grant_spirit_soul` (luminous droplet crystallizes into `Spirit Soul: Tide`).
3. `TripMonogatariCore` records `soul_granted` atomically and awards `Spirit Soul: Tide` (once per UUID).

---

## 4. Dialogue States & Datapack Function Map (For Code Phase)

- **Nymara Dialogues (`dialog/spirit_water_*.json`):** `first_meet`, `ask_turtles`, `ask_water_philosophy`, `direct_to_warden`, `return_incomplete`, `return_after_fail`, `recognition_prompt`, `grant_soul`, `post_soul_blessing`.
- **Tideborn Warden Dialogues (`dialog/sentinel_water_*.json`):** `awaken`, `rules`, `stage_a..e_intro`, `mistake_rushing`, `hint_l1`, `hint_l2`, `stage_fail`, `retry`, `checkpoint_saved`, `trial_confirmed`.
- **Target Datapack Paths:**
  - `function/spirit_realm/water/nymara/{spawn,tick,interact,ritual}.mcfunction`
  - `function/spirit_realm/water/tideborn_warden/{spawn,tick,interact,trial_start,stage_a..e,reset,confirm}.mcfunction`
