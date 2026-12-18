# 04 — EARTH: TERRAVA & ROOTWARDEN

> **Element:** Earth / Thổ · **Spirit Soul:** `Spirit Soul: Stone`  
> **Region:** `Rootbound Citadel` · **Spirit Point:** `The Deep Foundation` · **Trial Zone:** `The Buried Foundation` (`The Foundation Trial`)  
> **Status:** `IMPLEMENTED` *(3D models compiled to Zero-Shader RP, 100% Datapack multi-part rigs, branching dialogs & 5-stage Buried Foundation implemented; awaiting live Paper 26.3 `TESTING`)*

---

## 1. Canon & Lore Summary

- **Ancient Turtle Heritage:** Remembers the first foundations, stone hearths, and rooted settlements built by humanity after leaving the lands governed by the Ancient Turtles.
- **Terrava (Elemental Spirit — *The Heart Beneath the Roots*):** Embodiment of stability, responsibility, endurance, growth, and living foundation. Grounded, patient, practical, never mistakes stubbornness for strength. **Zero attack/combat skills.**
- **Rootwarden (Elemental Sentinel — *The Keeper of the Deep Foundation*):** *(Proposal)* A steadfast geological guardian spirit awakened by Terrava to protect `Rootbound Citadel` and test whether seekers build, repair, and preserve rather than smash through obstacles. **Never requires killing Rootwarden or bulk block mining.**

---

## 2. 3D Model, Texture & Animation Spec (Heroic V3.1 — Approved)

### A. Terrava (`out/terrava/`)
- **Files:** [`terrava.bbmodel`](../../out/terrava/terrava.bbmodel) · [`build_terrava.py`](../../out/terrava/build_terrava.py) · [Ref Art](../../out/terrava/concept/user_ref.jpg) · [Compare vs Ref](../../out/terrava/renders/compare_vs_ref.png) · [Blockbench Web](../../out/terrava/open_in_blockbench_web.html)
- **Specs:** `125` elements (`29` planes) · `22` bones · `Y = 0.2..78.5` (~4.9b heroic scale, antler crown + golden emerald halo + outstretched blessing arms + floating boulders) · `256×256` Albedo + Emissive · `0` errors / `0` warnings (`bbmodel_validate` & `bbmodel_validate_animations`).
- **12 Spirit Animations (ZERO combat):** `idle`, `appear`, `float`, `turn_to_player`, `talk`, `listen`, `explain`, `concerned`, `recognize`, `grant_spirit_soul`, `farewell`, `disappear`.
- **Particles:** [`terrava_aura.json`](../../out/terrava/particles/terrava_aura.json), [`terrava_blessing.json`](../../out/terrava/particles/terrava_blessing.json).

### B. Rootwarden (`out/rootwarden/`)
- **Files:** [`rootwarden.bbmodel`](../../out/rootwarden/rootwarden.bbmodel) · [`build_rootwarden.py`](../../out/rootwarden/build_rootwarden.py) · [Ref Art](../../out/rootwarden/concept/user_ref.jpg) · [Compare vs Ref](../../out/rootwarden/renders/compare_vs_ref.png) · [Blockbench Web](../../out/rootwarden/open_in_blockbench_web.html)
- **Specs:** `125` elements (`23` planes) · `23` bones · `Y = 0.0..83.0` (~5.2b hulking ancient stone-and-root guardian, giant rocky claws, stag horns, vine halo) · `256×256` Albedo + Emissive · `0` errors / `0` warnings (`bbmodel_validate` & `bbmodel_validate_animations`).
- **14 Sentinel Animations:** `dormant`, `awaken`, `idle_guard`, `appear`, `observe_player`, `explain_trial`, `trial_start`, `activate_mechanism`, `judge`, `hint`, `acknowledge_success`, `trial_failed`, `reset_trial`, `farewell`.
- **Particles:** [`rootwarden_aura.json`](../../out/rootwarden/particles/rootwarden_aura.json), [`rootwarden_foundation.json`](../../out/rootwarden/particles/rootwarden_foundation.json).

---

## 3. Trial Design — *The Trial of Endurance* (`The Buried Foundation`)

| Stage | Name | Core Mechanic (Datapack-First — ZERO Bulk Mining) | Success / Fail & Checkpoint |
|---|---|---|---|
| **A** | **Read the Foundation** | Inspect 4 cracked support columns (`interaction` + particle dust + tremor sound clues) to identify structural weaknesses and seal them in load-bearing order. | 4 seals stabilized (`cp=1`). Wrong order explains which pillar shifted and resets only Stage A. |
| **B** | **Restore the Roots** | Rotate 6 root-conduit nodes (`interaction` + `item_display` glowing emerald veins) to reconnect broken energy channels from the core to outer chamber anchors. | Continuous glowing root circuit (`cp=2`). Reset affects only the active branch. |
| **C** | **Weight of the Stone** | Move virtual/interactive counterweight stones (`interaction` carry/place) onto 4 load plinths matching etched pillar stress glyphs (no special pickaxe/items required). | Balanced platform locks flush (`cp=3`). |
| **D** | **The Living Foundation** | Protect the central geological core across 3 telegraphed seismic pulses by activating brace pillars and sealing floor fissures (positioning & mechanism activation, NOT mob wave combat). | Core integrity >= 1 after 3 pulses (`cp=4`). Collapse resets Stage D cleanly. |
| **E** | **What You Leave Behind** | Final judgment: 2 keystone charges available across 3 structural nodes — choosing to reinforce the shared central foundation & bridge (rather than a selfish shortcut vault) stabilizes the whole chamber. | Shared foundation stabilized (`cp=5`, `sentinel_confirmed=1`). Selfish shortcut triggers calm explanation & fair retry. |

**Completion & Recognition Ritual:**
1. Rootwarden plays `acknowledge_success`, sets `tm.elem_earth_state = 5`, and raises the stone steps back to `The Deep Foundation`.
2. Terrava invites the player to touch the foundation stone (`interaction`), illuminates the ancient root network, affirms responsibility in `dialog`, and plays `grant_spirit_soul` (mineral crystal separates from the core into `Spirit Soul: Stone`).
3. `TripMonogatariCore` records `soul_granted` atomically and awards `Spirit Soul: Stone` (once per UUID).

---

## 4. Dialogue States & Datapack Function Map (For Code Phase)

- **Terrava Dialogues (`dialog/spirit_earth_*.json`):** `first_meet`, `ask_turtles`, `ask_earth_philosophy`, `direct_to_warden`, `return_incomplete`, `return_after_fail`, `recognition_prompt`, `grant_soul`, `post_soul_blessing`.
- **Rootwarden Dialogues (`dialog/sentinel_earth_*.json`):** `awaken`, `rules`, `stage_a..e_intro`, `mistake_unstable_pillar`, `hint_l1`, `hint_l2`, `stage_fail`, `retry`, `checkpoint_saved`, `trial_confirmed`.
- **Target Datapack Paths:**
  - `function/spirit_realm/earth/terrava/{spawn,tick,interact,ritual}.mcfunction`
  - `function/spirit_realm/earth/rootwarden/{spawn,tick,interact,trial_start,stage_a..e,reset,confirm}.mcfunction`
