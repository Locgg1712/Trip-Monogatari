# 03 — AIR: ZEPHYRA & GALE SENTINEL

> **Element:** Air / Phong · **Spirit Soul:** `Spirit Soul: Gale`  
> **Region:** `Skyborne Monastery` · **Spirit Point:** `Eye of the Gale` · **Trial Zone:** `The Unbound Aerie`  
> **Status:** `IMPLEMENTED` *(3D models compiled to Zero-Shader RP, 100% Datapack multi-part rigs, branching dialogs & 5-stage Unbound Aerie implemented; awaiting live Paper 26.3 `TESTING`)*

---

## 1. Canon & Lore Summary

- **Ancient Turtle Heritage:** Remembers the first moment humanity looked past the protected lands of the Ancient Turtles toward open horizons during the Great Departure.
- **Zephyra (Elemental Spirit — *The Voice Beyond the Horizon*):** Embodiment of freedom, awareness, flexibility, and responsible choice. Curious, light, questioning rather than commanding. Never rewards reckless leaps. **Zero attack/combat skills.**
- **Gale Sentinel (Elemental Sentinel — *The Listener at the Edge of the Sky*):** *(Proposal)* A keen atmospheric guardian spirit awakened by Zephyra to watch over `The Unbound Aerie`. Sharp, perceptive, disciplined; guides players to read wind cues and weigh consequences instead of rushing blindly. **Never requires killing Gale Sentinel; never requires Elytra.**

---

## 2. 3D Model, Texture & Animation Spec (Heroic V3.1 — Approved)

### A. Zephyra (`out/zephyra/`)
- **Files:** [`zephyra.bbmodel`](../../out/zephyra/zephyra.bbmodel) · [`build_zephyra.py`](../../out/zephyra/build_zephyra.py) · [Ref Art](../../out/zephyra/concept/user_ref.jpg) · [Compare vs Ref](../../out/zephyra/renders/compare_vs_ref.png) · [Blockbench Web](../../out/zephyra/open_in_blockbench_web.html)
- **Specs:** `103` elements (`40` planes) · `24` bones · `Y = 2.0..73.7` (~4.5b heroic scale, 91u 3-stage feathered wingspan, 7-star rune halo) · `256×256` Albedo + Emissive · `0` errors (`bbmodel_validate` & `bbmodel_validate_animations`).
- **12 Spirit Animations (ZERO combat):** `idle`, `appear`, `float`, `turn_to_player`, `talk`, `listen`, `explain`, `concerned`, `recognize`, `grant_spirit_soul`, `farewell`, `disappear`.
- **Particles:** [`zephyra_aura.json`](../../out/zephyra/particles/zephyra_aura.json), [`zephyra_blessing.json`](../../out/zephyra/particles/zephyra_blessing.json).

### B. Gale Sentinel (`out/gale_sentinel/`)
- **Files:** [`gale_sentinel.bbmodel`](../../out/gale_sentinel/gale_sentinel.bbmodel) · [`build_gale_sentinel.py`](../../out/gale_sentinel/build_gale_sentinel.py) · [Ref Art](../../out/gale_sentinel/concept/user_ref.jpg) · [Compare vs Ref](../../out/gale_sentinel/renders/compare_vs_ref.png) · [Blockbench Web](../../out/gale_sentinel/open_in_blockbench_web.html)
- **Specs:** `103` elements (`29` planes) · `24` bones · `Y = 2.0..75.6` (~4.6b heroic scale, 3-stage armored sky wings + diagonal wind-vortex spear) · `256×256` Albedo + Emissive · `0` errors (`bbmodel_validate` & `bbmodel_validate_animations`).
- **14 Sentinel Animations:** `dormant`, `awaken`, `idle_guard`, `appear`, `observe_player`, `explain_trial`, `trial_start`, `activate_mechanism`, `judge`, `hint`, `acknowledge_success`, `trial_failed`, `reset_trial`, `farewell`.
- **Particles:** [`gale_sentinel_aura.json`](../../out/gale_sentinel/particles/gale_sentinel_aura.json), [`gale_sentinel_wind_trial.json`](../../out/gale_sentinel/particles/gale_sentinel_wind_trial.json).

---

## 3. Trial Design — *The Trial of Freedom* (`The Unbound Aerie`)

| Stage | Name | Core Mechanic (Datapack-First — ZERO Elytra Required) | Success / Fail & Checkpoint |
|---|---|---|---|
| **A** | **Listen to the Wind** | Observation deck with wind chimes (`block.amethyst_block.chime`), directional particle streams, and swaying banner flags pointing toward the true wind archway (always >= 2 clear cues). | Cross 3 correct archways (`cp=1`). Wrong arch gently gusts player back to deck. |
| **B** | **The Unseen Path** | Stepping platforms materialize via `block_display` + temporary barrier/stone bridge only when wind gusts pass over them (telegraphed by glowing leaf/dust trails). | Reach far observatory (`cp=2`). Falling triggers instant updraft rescue to Stage B checkpoint (zero fall death). |
| **C** | **The Three Horizons** | Rotate 3 sky-lenses (`interaction`) to align with 3 distant monastery landmarks visible on the horizon. | All 3 horizon chimes resonate (`cp=3`). |
| **D** | **Choose Your Route** | Branching bridge: Short Route (requires careful wind-timing observation) vs Long Route (more checkpoints, calmer wind). Both are valid; Gale Sentinel comments thoughtfully on the player's reasoning. | Complete chosen route (`cp=4`). |
| **E** | **The Open Sky** | Timed updraft lift sequence (using controlled `levitation` / wind-charge launch pads — fair vanilla jumps, generous landing ledges) culminating in the choice between a reckless unguarded leap vs activating the wind-anchor tether first. | Reach Eye Platform & activate wind column (`cp=5`, `sentinel_confirmed=1`). |

**Completion & Recognition Ritual:**
1. Gale Sentinel plays `acknowledge_success`, sets `tm.elem_air_state = 5`, and opens the serene updraft back to `Eye of the Gale`.
2. Zephyra shifts all monastery wind streams inward, affirms responsible freedom in `dialog`, and plays `grant_spirit_soul` (spiraling wind ring condenses into `Spirit Soul: Gale`).
3. `TripMonogatariCore` records `soul_granted` atomically and awards `Spirit Soul: Gale` (once per UUID).

---

## 4. Dialogue States & Datapack Function Map (For Code Phase)

- **Zephyra Dialogues (`dialog/spirit_air_*.json`):** `first_meet`, `ask_turtles`, `ask_air_philosophy`, `direct_to_sentinel`, `return_incomplete`, `return_after_fail`, `recognition_prompt`, `grant_soul`, `post_soul_blessing`.
- **Gale Sentinel Dialogues (`dialog/sentinel_air_*.json`):** `awaken`, `rules`, `stage_a..e_intro`, `route_comment_short`, `route_comment_safe`, `hint_l1`, `hint_l2`, `stage_fail`, `retry`, `checkpoint_saved`, `trial_confirmed`.
- **Target Datapack Paths:**
  - `function/spirit_realm/air/zephyra/{spawn,tick,interact,ritual}.mcfunction`
  - `function/spirit_realm/air/gale_sentinel/{spawn,tick,interact,trial_start,stage_a..e,reset,confirm}.mcfunction`
