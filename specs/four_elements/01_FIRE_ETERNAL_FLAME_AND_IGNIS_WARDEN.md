# 01 — FIRE: ETERNAL FLAME & IGNIS WARDEN

> **Element:** Fire / Hỏa · **Spirit Soul:** `Spirit Soul: Flame`  
> **Region:** `Verdant Ember Sanctum` · **Spirit Point:** `Ember Altar` · **Trial Zone:** `The Crucible of Resolve`  
> **Status:** `IMPLEMENTED` *(3D models compiled to Zero-Shader RP, 100% Datapack multi-part rigs, branching dialogs & 5-stage Crucible of Resolve implemented; awaiting live Paper 26.3 `TESTING`)*

---

## 1. Canon & Lore Summary

- **Ancient Turtle Heritage:** Preserves the memory of the first humans who received fire's warmth under the Ancient Turtles and carried the hearth outward during the Great Departure.
- **Eternal Flame (Elemental Spirit — *The First Kindling*):** Embodiment of willpower, life, warmth, creation, destruction, and renewal. Calm, warm, dignified, never aggressive. Tests **nothing directly** and has **zero combat skills**. Evaluates whether the player knows *what fire must protect*, not how loudly it burns.
- **Ignis Warden (Elemental Sentinel — *The Keeper of the Measured Flame*):** *(Proposal)* An ancient elemental guardian spirit appointed by Eternal Flame to oversee `The Crucible of Resolve` so reckless seekers learn restraint before approaching the primordial core. Strict, fair, disciplined, never mocking. Uses controlled telegraphed hazards and mechanisms — **never requires killing Ignis Warden**.

---

## 2. 3D Model, Texture & Animation Spec (Heroic V3.1 — Approved)

### A. Eternal Flame (`out/eternal_flame/`)
- **Files:** [`eternal_flame.bbmodel`](../../out/eternal_flame/eternal_flame.bbmodel) · [`build_eternal_flame.py`](../../out/eternal_flame/build_eternal_flame.py) · [Ref Art](../../out/eternal_flame/concept/user_ref.jpg) · [Compare vs Ref](../../out/eternal_flame/renders/compare_vs_ref.png) · [Blockbench Web](../../out/eternal_flame/open_in_blockbench_web.html)
- **Specs:** `93` elements (`32` planes) · `22` bones · `Y = 2.0..78.5` (~4.8b heroic scale, 1:15 head ratio) · `256×256` Albedo + Emissive · `0` errors / `0` warnings (`bbmodel_validate` & `bbmodel_validate_animations`).
- **12 Spirit Animations (ZERO combat):** `idle`, `appear`, `float`, `turn_to_player`, `talk`, `listen`, `explain`, `concerned`, `recognize`, `grant_spirit_soul`, `farewell`, `disappear`.
- **Particles:** [`eternal_flame_aura.json`](../../out/eternal_flame/particles/eternal_flame_aura.json), [`eternal_flame_blessing.json`](../../out/eternal_flame/particles/eternal_flame_blessing.json).

### B. Ignis Warden (`out/ignis_warden/`)
- **Files:** [`ignis_warden.bbmodel`](../../out/ignis_warden/ignis_warden.bbmodel) · [`build_ignis_warden.py`](../../out/ignis_warden/build_ignis_warden.py) · [Ref Art](../../out/ignis_warden/concept/user_ref.jpg) · [Compare vs Ref](../../out/ignis_warden/renders/compare_vs_ref.png) · [Blockbench Web](../../out/ignis_warden/open_in_blockbench_web.html)
- **Specs:** `95` elements (`14` planes) · `26` bones · `Y = 2.7..79.8` (~4.8b heroic scale, 6-tablet rune halo + serrated flame halberd) · `256×256` Albedo + Emissive · `0` errors / `0` warnings (`bbmodel_validate` & `bbmodel_validate_animations`).
- **14 Sentinel Animations:** `dormant`, `awaken`, `idle_guard`, `appear`, `observe_player`, `explain_trial`, `trial_start`, `activate_mechanism`, `judge`, `hint`, `acknowledge_success`, `trial_failed`, `reset_trial`, `farewell`.
- **Particles:** [`ignis_warden_aura.json`](../../out/ignis_warden/particles/ignis_warden_aura.json), [`ignis_warden_crucible.json`](../../out/ignis_warden/particles/ignis_warden_crucible.json).

---

## 3. Trial Design — *The Trial of Resolve* (`The Crucible of Resolve`)

| Stage | Name | Core Mechanic (Datapack-First) | Success / Fail & Checkpoint |
|---|---|---|---|
| **A** | **Walk Through Ash** | 3–4 telegraphed thermal vents (reverse ash particles + rising `campfire.crackle` 1.5s before burst) + marked safe alcoves. | Reach corridor end (`cp=1`). Hit pushes gently back to last safe alcove (no death/item loss). |
| **B** | **The Fading Flame** | Distinguish 3 genuine `Ember Cores` (steady warm gold pulse + calm flame particle) from unstable decoy embers (erratic red sparks + hiss) and place on altar pedestals via `interaction`. | All 3 valid pedestals lit (`cp=2`). Decoy extinguishes & resets cleanly with hint. |
| **C** | **The Three Hearths** | Read carved wall relief (`Warmth -> Forge -> Renewal`) and ignite 3 braziers in matching order via `interaction`. | All 3 braziers burn steady gold (`cp=3`). Wrong order resets only Stage C sequence. |
| **D** | **Controlled Inferno** | Overheating furnace room with 3 pressure valves (`interaction` toggles). Redirect heat evenly into safe ducts & close overloaded vents for 12s (NO attacking furnace/Sentinel). | Heat meter balanced for 12s (`cp=4`). Overload vents safely & resets Stage D after warning. |
| **E** | **The Final Ember** | Carry/escort a fragile small flame (`item_display` + `marker`) through gusting hot ash corridor by timing shelters and closing wind shutters. | Fragile flame reaches final hearth (`cp=5`, `sentinel_confirmed=1`). Extinguished flame restarts at Stage E entry. |

**Completion & Recognition Ritual:**
1. Ignis Warden plays `acknowledge_success`, sets `tm.elem_fire_state = 5` (`SENTINEL_CONFIRMED`), and opens the Ember Path back to `Ember Altar`.
2. Eternal Flame plays `recognize`, asks 1 brief confirmation choice in MC 26.3 `dialog`, then plays `grant_spirit_soul` with non-damaging golden fire ring particles + `block.bell.resonate`.
3. `TripMonogatariCore` records `soul_granted` atomically and awards `Spirit Soul: Flame` (once per UUID).

---

## 4. Dialogue States & Datapack Function Map (For Code Phase)

- **Eternal Flame Dialogues (`dialog/spirit_fire_*.json`):** `first_meet`, `ask_turtles`, `ask_fire_philosophy`, `direct_to_warden`, `return_incomplete`, `return_after_fail`, `recognition_prompt`, `grant_soul`, `post_soul_blessing`.
- **Ignis Warden Dialogues (`dialog/sentinel_fire_*.json` + ActionBar/Chat cues):** `awaken`, `rules`, `stage_a..e_intro`, `mistake_reckless`, `hint_l1`, `hint_l2`, `stage_fail`, `retry`, `checkpoint_saved`, `trial_confirmed`.
- **Target Datapack Paths:**
  - `function/spirit_realm/fire/eternal_flame/{spawn,tick,interact,ritual}.mcfunction`
  - `function/spirit_realm/fire/ignis_warden/{spawn,tick,interact,trial_start,stage_a..e,reset,confirm}.mcfunction`
