# PLUGIN EXCEPTION REGISTER — Trip Monogatari

> Tuân thủ mẫu chuẩn Mục 9 của [`BAT_DAU_CHUYEN_DOI_PLUGIN_SANG_DATAPACK.md`](../BAT_DAU_CHUYEN_DOI_PLUGIN_SANG_DATAPACK.md).  
> Quy tắc: Mỗi ngoại lệ chỉ cấp cho **1 năng lực kỹ thuật cụ thể**, không cấp chung cho cả plugin. Mọi mục chưa có thử nghiệm chạy thật trên Paper 26.3 phải ghi rõ `NEEDS_TECHNICAL_VALIDATION`.

---

## 1. Custom Item Vanilla Craft & Repair Protection

- **Status:** `PROPOSED` *(proven MC 26.3 vanilla recipe spec limitation; awaiting Paper 26.3 live sign-off)*
- **Plugin:** `TripMonogatariCore`
- **Module:** `core/guard/CustomItemCraftGuard.java`
- **Exact capability required:** Block crafting matrix output whenever any ingredient carries `trip_monogatari:` `item_model`, PDC, or `custom_model_data`, except whitelisted `trip_monogatari:*` recipes and Backpack upgrades.
- **Why Datapack cannot provide it:** Vanilla MC 26.3 `crafting_shaped`, `crafting_shapeless`, `crafting_transmute`, and `crafting_special_repairitem` match ingredients strictly by Item ID or `#item_tag`, never by `minecraft:custom_data` or `minecraft:item_model`. Players can accidentally consume custom Eyes/Trophies/Weapons in vanilla recipes or merge two custom swords in a 2×2 grid via `repairitem`, stripping all custom components.
- **Datapack approaches investigated:** Custom recipes (`data/trip_monogatari/recipe/`), recipe overrides (`ender_eye.json`), non-craftable base items (impossible for swords/axes/shields/bows/armor).
- **Test/prototype evidence:** Verified directly against MC 26.3 vanilla recipe JSON schema (`items_combat_and_mechanics.md` & `worldgen_and_26x_compatibility.md`).
- **Why Resource Pack or Vanilla Entity cannot solve it:** Resource Packs are client visual-only; vanilla entities cannot intercept Crafting Table / 2×2 inventory matrix preparation.
- **Smallest plugin responsibility:** Single `PrepareItemCraftEvent` listener nulling forbidden results, exempting ONLY the validated center backpack slot (`slot 4`) or rollback WHQ template slot (`slot 1`) while still scanning all remaining slots, and scoping SNBT checks strictly to `minecraft:custom_data={...}` (`hasTripCustomData`).
- **Datapack responsibilities retained:** All actual custom recipes, item definitions, and World-Space Altar forging (including WHQ forging & template duplication).
- **Data exchanged between plugin and Datapack:** Read-only inspection of `DataComponentTypes.ITEM_MODEL` (`trip_monogatari:*`), PDC, `CUSTOM_MODEL_DATA`, and scoped `minecraft:custom_data`.
- **Dependencies:** Paper API 26.3 (`26.3.build.220-stable`) only (`Oraxen` and `PlaceholderAPI` removed from `paper-plugin.yml` in Phase 5).
- **Performance considerations:** Event-driven on craft matrix edit only (~0 TPS impact).
- **Security considerations:** Prevents accidental destruction/stripping of legendary boss/WHQ items in outer crafting slots and prevents false positives on Anvil-renamed items or Written Books.
- **Rollback plan:** Toggle `guards.block-custom-item-vanilla-craft` in `config.yml`.
- **Approval:** Pending Paper 26.3 live verification (Phase 5 unit-tested in `Phase5KernelConfigTest`).
- **Last reviewed:** 2026-12-14

---

## 2. Handheld Multi-Page 3D Backpack (9 → 180 Slots, Shulker-Compatible)

- **Status:** `PROPOSED` *(proven MC 26.3 container limitation)*
- **Plugin:** `TripMonogatariCore`
- **Module:** `core/survival/BackpackManager.java` + SQLite `handheld_backpacks`
- **Exact capability required:** Handheld container GUI scaling 9 → 18 → 27 → 45 → 90 (2 pages) → 180 (4 pages) slots, allowing nested Shulker Boxes while forbidding nested Backpacks and armor-slot equipping, with 3×3 surround tier upgrades (reading `custom_data`) and persistent SQLite item storage.
- **Why Datapack cannot provide it:** Vanilla has no handheld multi-page container GUI (`shulker_box` is 27 slots, place-only, and hardcodes rejecting Shulker-inside-Shulker; `bundle` holds 1 stack; MC 26.3 `dialog` has no item inventory slots). Datapack also cannot synchronously cancel `InventoryClickEvent` / hotbar-swap to prevent nested backpacks or read `custom_data` in 3×3 surround upgrade recipes.
- **Datapack approaches investigated:** `minecraft:container` component on `shulker_box`, `minecraft:bundle_contents`, Chest Minecart summoning (vulnerable to chunk unload/dupes/cannot paginate 180 slots or block specific `custom_data` clicks), MC 26.3 `dialog`.
- **Test/prototype evidence:** Verified against MC 26.3 item component and `dialog` specs; unit-tested in `BackpackManagerTest.java`.
- **Why Resource Pack or Vanilla Entity cannot solve it:** Display/Interaction entities cannot host native drag-and-drop inventory screens with anti-dupe click validation.
- **Smallest plugin responsibility:** `BackpackManager` storage/upgrade GUI + SQLite blob persistence + `saveAllOpenSync()` on shutdown.
- **Datapack responsibilities retained:** Tier I crafting recipe (`recipe/backpack_traveler.json`), base item loot table (`loot_table/item/backpack/traveler_backpack.json`), and all 16 3D item models in Unified RP.
- **Data exchanged between plugin and Datapack:** `custom_data` keys `trip_monogatari:is_backpack`, `trip_monogatari:backpack_slots`, and RP `item_model` `trip_monogatari:backpack/<skinId>`.
- **Dependencies:** Paper API 26.3, SQLite (`DatabaseManager`).
- **Performance considerations:** Event-driven + async SQLite save on close, sync flush on `onDisable()`.
- **Security considerations:** Strict anti-nesting check, armor-slot block, `SWAP_OFFHAND` & `InventoryDragEvent` guard, `/trip backpack` item-ownership check (`findHeldOrAnyBackpack`), per-player open lock (`openStoragePlayers`), sync shutdown save (`saveAllOpenSync()`).
- **Rollback plan:** Toggle `survival.backpacks.enabled` in `config.yml`.
- **Approval:** Pending Paper 26.3 live verification (`BackpackManagerTest` 4/4 PASS on JDK 25).
- **Last reviewed:** 2026-12-14

---

## 2b. Drag-and-Drop 6-Slot Curios Accessory Container GUI (`Hộp Cổ Vật`)

- **Status:** `APPROVED` *(Wave A user decision — proven MC 26.3 container limitation; pending live Paper 26.3 `TESTED`)*
- **Plugin:** `TripMonogatariCore`
- **Module:** `core/curios/CuriosGuiManager.java` + `IroncladCounterListener.java` + SQLite `curios_slots`
- **Exact capability required:** Open a native drag-and-drop 6-slot accessory chest GUI (`Head / Necklace / Ring / Belt / Hands / Boots`) when the player right-clicks physical item `Hộp Cổ Vật` (`trip_monogatari:curios_pouch`), allowing direct drag-and-drop from the player's inventory without holding relics in mainhand or typing chat commands, while enforcing slot type matching, B2 stat caps (open HP/DMG), Stellarity trinket exclusion, and anti-dupe SQLite persistence.
- **Why Datapack cannot provide it:** Vanilla MC 26.3 `dialog` has buttons only and NO drag-and-drop item inventory slots (requiring clunky mainhand-hold equip). Datapack `chest_minecart` GUIs lack synchronous per-slot `custom_data` validation and are vulnerable to chunk-unload/lag duplication.
- **Smallest plugin responsibility:** 27-slot Drag-and-Drop GUI + right-click `curios_pouch` listener + SQLite `curios_slots` persistence + Ironclad Counter listener reading those slots.
- **Datapack responsibilities retained:** All 16 Artifacts + 6 Boss Relics + `Hộp Cổ Vật` (`loot_table/item/curios_pouch.json`, `recipe/curios_pouch.json`, `textures/item/curios_pouch.png`), and Datapack Curios execution is strictly gated off (`#curios_dp tm.cfg = 0`) for zero duplicate execution.
- **Rollback plan:** Set `curios.enabled: false` in `config.yml` and set `#curios_dp tm.cfg 1` in Datapack.
- **Last reviewed:** 2026-12-16

---

## 2c. Authoritative Spirit Soul Atomic Binding, Protection & 9→4 Legacy Migration

- **Status:** `APPROVED` *(Wave D1 user spec `TRIP_MONOGATARI_FOUR_ELEMENTS_SPIRIT_AWAKENING_V1.md` §5, §9, §13; `61/61` Core JUnit 5 PASS; awaiting live Paper 26.3 `TESTED`)*
- **Plugin:** `TripMonogatariCore`
- **Module:** `core/spirit/{SpiritElement, SpiritProfile, SpiritProfileManager, SpiritSoulListener}.java` + SQLite schema v5 (`spirit_profiles`, `profile_audit_log`)
- **Exact capability required:**
  1. Non-destructive one-time migration from legacy 9-element `player_profiles` (`FIRE/WATER/WIND/EARTH` mapped; `LIGHTNING/ICE/LIGHT/SHADOW/VOID` preserved as `LEGACY_UNMAPPED` with `needs_migration = 1` without silent overwrite).
  2. Atomic per-UUID Spirit Soul binding at Heart of Spirits pedestals (DB transaction first, consume 1 Soul second, synchronous rollback if item removal fails) immune to disconnect/dupe exploits.
  3. Keep-on-death (`EventPriority.LOW`, GravesX-compatible), anti-drop, anti-burn, and anti-villager-trade protection for `Spirit Soul` and `Bending Skill Gems`, plus audited `/trip admin spirit` overrides.
- **Why Datapack cannot provide it:** Vanilla Datapack scoreboards lack atomic SQLite rollback transactions across disconnects, cannot cancel `PlayerDropItemEvent` / `InventoryClickEvent` (villager trade) / `PlayerDeathEvent` before GravesX snapshots drops, and cannot perform non-destructive SQLite schema migrations with persistent UTC audit logs.
- **Datapack responsibilities retained:** 100% of Spirit Realm dimension/biomes/Jigsaw structures, 4 3D voxel Spirits & 4 Trial Guardians, 4×3 Trials, 12 Elemental Bending Skills (`ability/*`), and 4 Avatar Celestial Events (`celestial/*`).
- **Data exchanged between plugin and Datapack:** Scoreboard `tm.elem_id` (`0..4`), player tag `tm.spirit_trial_done.<FIRE|WATER|AIR|EARTH>`, pedestal interaction tag `tm.spirit_pedestal.<ELEMENT>`, scoped `custom_data` keys `trip_monogatari:spirit_soul` & `trip_monogatari:bending_skill`, loot tables `trip_monogatari:item/spirit/*` & `trip_monogatari:item/bending/*`.
- **Last reviewed:** 2026-12-16

---

## 2d. Multi-Part Datapack Boss Hitbox Damage Bridge (`Wave B`)

- **Status:** `APPROVED` *(Wave B user decision — 22 Bosses migrated to 100% Datapack `item_display` + `interaction` hitboxes; awaiting live Paper 26.3 `TESTED`)*
- **Plugin:** `TripMonogatariCore`
- **Module:** `core/boss/BossHitboxBridgeListener.java`
- **Exact capability required:** Forward melee (`PrePlayerAttackEntityEvent`) and projectile (`ProjectileHitEvent`) hits landed on enlarged multi-part `minecraft:interaction` hitbox shells (`tm.dp_hitbox`, `tm.boss_uid`, `tm.hitbox_{head,body,tail}`) directly to the invisible core boss entity with 250ms per-attacker ICD and Void Worm directional multiplier (`1.25×` head / `0.75×` body), solving the small vanilla hitbox issue on giant 3D boss models.
- **Why Datapack cannot provide it:** Vanilla `minecraft:interaction` entities cannot natively forward weapon enchantments, critical hits, sweep damage, or arrow/trident velocity damage to a separate living entity synchronously without losing attacker attribution and weapon attributes.
- **Datapack responsibilities retained:** All 22 Boss 3D rigs (`345` `item_display` parts), `32` positioned hitbox shells, animations, attacks, phase shifts, VFX, and loot drops (`dp_boss/*`).
- **Rollback plan:** Switch `#boss_backend tm.cfg 0` (or `/tmtest boss backend mythic`) to fall back immediately to preserved `MythicMobs + BetterModel` configs.
- **Last reviewed:** 2026-12-16

---

## 3. Synchronous Boss Phase Gate Clamping, Pre-Damage Multipliers & 24h UTC Fatigue

- **Status:** `NEEDS_TECHNICAL_VALIDATION` *(partial proven limitations, partial to be benchmarked on Paper 26.3)*
- **Plugin:** `TripMonogatariCore`
- **Module:** `core/boss/BossMechanicsListener.java`, `core/boss/BossMechanicsEngine.java`, SQLite `boss_fatigue`
- **Exact capability required:**
  1. Synchronously clamp a single burst hit on `EntityDamageEvent` so Boss HP cannot bypass `65%/45%/35%` (Mini `50%`) Phase Gates or kill The Immortal before Phylactery triggers at `<=20%` HP.
  2. Apply exact pre-damage directional/state multipliers (Royal Guard frontal `-80%`, Witch link `-35%`, Fair Challenger mark `-60%` & parry, Shogun parry reflect/backstab, Void Worm head `×1.25`/body `×0.75`, Recovery `×1.15–1.50`, World Boss solo outgoing `×0.85`).
  3. Persist real wall-clock 24-hour UTC Boss Fatigue windows across server restarts.
- **Why Datapack cannot provide it:** Vanilla Datapack functions run on tick boundaries (after damage is applied) and cannot intercept/clamp a lethal or phase-skipping hit synchronously before death (`totem_of_undying` only intercepts at 0 HP, not arbitrary % thresholds). Datapack also has zero access to real-world UTC epoch time (`gametime` stops when server is offline).
- **Datapack approaches investigated:** Tick-loop HP floor restore (1-tick race condition lets high-burst weapons skip phases or 1-shot Immortal), `Resistance V` (reactive, misses the burst hit itself), `gametime` fatigue (resets/pauses when server stops).
- **Test/prototype evidence:** Verified by MC tick order & `BossMechanicsEngineTest.java`; live Paper 26.3 timing validation still pending.
- **Why Resource Pack or Vanilla Entity cannot solve it:** Pure server combat event interception & OS clock persistence.
- **Smallest plugin responsibility:** Keep synchronous `EntityDamageEvent` Phase Gate clamp + Phylactery lethal guard + directional/parry/recovery pre-damage multiplier + UTC fatigue recorder, reading Boss state tags/scoreboards shared with Datapack.
- **Datapack responsibilities retained:** 20 Boss Drop Tables (`loot_table/boss_drop/*`), Boss Dynamic HP Scaling + Solo `×0.75` HP (`boss_system/scaling/*`), Altar Rank I–III (`boss_system/altar_rank/*`), Blighted Marrow Plague & Purify (`boss_system/plague/*`), The Forsaken Acoustic Noise (`boss_system/noise/*`), Add-Death Stagger triggers (`boss_system/adds/*`), Grimgar Rage timer, `TRIP_DUMMY` live 5s DPS/TTK meter (`boss_system/dummy/*`).
- **Data exchanged between plugin and Datapack:** Scoreboard tags (`trip_boss`, `trip_redstone_pylon`, `trip_soul_lantern`, `trip_morbex_orb`, `trip_blood_sac`, `trip_lux_meteor`, `trip_purify_beacon`, `trip_dummy`) and scoreboards (`tm.boss_peak`, `tm.boss_recover`, `tm.boss_parry`, `tm.boss_interrupt`).
- **Dependencies:** Paper API 26.3, SQLite (`boss_fatigue`).
- **Performance considerations:** Event-driven on boss hits only; zero global tick loops.
- **Security considerations:** Prevents phase-skip exploits and infinite boss farming.
- **Rollback plan:** Config switches under `boss-system.datapack-owned.*` in `config.yml` allow toggling each sub-feature back to Java instantly.
- **Approval:** Pending Paper 26.3 live verification (`BossMechanicsEngineTest` 14/14 PASS & minimal 3-table SQLite provisioning verified in `Phase5KernelConfigTest` on JDK 25).
- **Last reviewed:** 2026-12-14

---

## 4. Exact Multi-Role Boss Contribution Metering & Heal Reduction Hook

- **Status:** `NEEDS_TECHNICAL_VALIDATION`
- **Plugin:** `TripMonogatariCore`
- **Module:** `core/boss/BossCombatListener.java` (meter only) + `core/equipment/EquipmentSetBonusListener.java` (`-10%` Soul Decay heal reduction only)
- **Exact capability required:**
  1. Read exact post-armor `getFinalDamage()`, missing-HP healing (`EntityRegainHealthEvent` with 4s anti-self-damage lockout), and `DamageModifier.BLOCKING` / `ABSORPTION` mitigated values per player per boss encounter.
  2. Reduce incoming healing by `-10%` on targets tagged `tm.whq.soul_decay` (Hell 4/4 set bonus).
- **Why Datapack cannot provide it:** Vanilla advancements (`player_hurt_entity`, `entity_hurt_player`) trigger on hit but do NOT expose exact floating-point post-armor damage, blocked damage, or healed HP into scoreboards; vanilla has no `EntityRegainHealthEvent` or heal-multiplier attribute.
- **Datapack approaches investigated:** `minecraft.custom:damage_dealt` / `damage_blocked_by_shield` scoreboards (global across ALL mobs, cannot isolate per-boss when adds are present, and has no healing/anti-overheal tracking).
- **Test/prototype evidence:** Verified against MC 26.3 scoreboard criteria & advancement predicates.
- **Why Resource Pack or Vanilla Entity cannot solve it:** Server combat event math.
- **Smallest plugin responsibility:** Record per-player contribution scores & push leaderboard/reward triggers to Datapack; apply `0.90x` multiplier on `EntityRegainHealthEvent` when entity has tag `tm.whq.soul_decay`.
- **Datapack responsibilities retained:** Dynamic Boss HP scaling (`boss_system/scaling/*`), Top-3 reward/loot distribution (`boss_drop/*`), and 100% of WHQ Armor/Weapon procs (`whq/combat/*`).
- **Data exchanged between plugin and Datapack:** Scoreboard tag `tm.whq.soul_decay`, scoreboards `tm.boss_contrib` / `tm.boss_peak`.
- **Dependencies:** Paper API 26.3.
- **Performance considerations:** Event-driven only during active boss fights / Soul Decay window.
- **Security considerations:** Prevents overheal and self-damage contribution farming.
- **Rollback plan:** Toggle `boss-system.datapack-owned.scaling` and `equipment.datapack-owned` in `config.yml`.
- **Approval:** Pending Paper 26.3 live verification (`BossContributionTrackerTest` 3/3 PASS on JDK 25).
- **Last reviewed:** 2026-12-14

---

## 5. BetterModel 3.8 — 22 Custom 3D Boss Rigs & Smooth Animation Rendering

- **Status:** `NEEDS_TECHNICAL_VALIDATION` *(Preserved as zero-downtime rollback backend `#boss_backend = 0` after Wave B migrated 22 Bosses to Datapack `item_display` + multi-part hitboxes)*
- **Plugin:** `bettermodel-3.8.0-paper.jar`
- **Module:** `plugin-config/BetterModel/models/trip_*.bbmodel` (22 models, 54–235 cubes each, 189 animation states)
- **Exact capability required:** Render 22 complex articulated `.bbmodel` rigs (up to 235 cubes & 20 animations per boss, up to 3 simultaneous sisters in Witch Coven) with packet-level bone interpolation, `damagetint`, and smooth `li/lo` transition blending on Vanilla Client 26.3.
- **Why Datapack cannot provide it (Pending Benchmark):** Animated Java / `item_display` rigs spawn 50–150+ real server-side entities per boss ticked every tick via mcfunction, without smooth client bone interpolation or packet-only entity tracking.
- **Datapack approaches investigated:** `minecraft-rpg-datapack-craft` Archetype A (Animated Java `item_display` rig + `HurtTime` swap). Requires Paper 26.3 MSPT benchmark with 3–5 concurrent bosses before reversing D4.
- **Test/prototype evidence:** Pending live Paper 26.3 MSPT benchmark (`STATUS.md` D4 currently locks BetterModel).
- **Why Resource Pack or Vanilla Entity cannot solve it:** Vanilla entities have fixed skeletons; pure RP cannot add custom animated multi-bone boss skeletons without either Display Entities (Animated Java) or packet-level model engine (BetterModel).
- **Smallest plugin responsibility:** Model rendering and bone animation playback ONLY (no gameplay decisions, no loot, no scaling).
- **Datapack responsibilities retained:** Boss spawning triggers, 3D skill VFX (`boss_vfx/*`), 20 Drop Tables, HP Scaling, companion mechanics.
- **Data exchanged between plugin and Datapack:** BetterModel `mid` + animation `state` identifiers.
- **Dependencies:** Paper 26.3, SkinsRestorer (soft), MythicMobs (current trigger bridge).
- **Performance considerations:** Packet-only fake entities minimize server tick overhead vs hundreds of real Display Entities.
- **Security considerations:** Visual-only packet rendering.
- **Rollback plan:** Existing 22 `.bbmodel` configs preserved unchanged in `plugin-config/BetterModel/models/`.
- **Approval:** Temporarily kept per D4; requires explicit user re-approval + benchmark to replace.
- **Last reviewed:** 2026-12-13

---

## 6. MythicMobs 5.14 — Multi-Player `ImmunityTable`, `ThreatTable` & BetterModel Bridge

- **Status:** `NEEDS_TECHNICAL_VALIDATION` *(Under progressive decomposition per `BOSS_20_AUDIT.md`)*
- **Plugin:** `MythicMobs-5.14.0.jar`
- **Module:** `plugin-config/MythicMobs/Mobs/*.yml` & `Skills/*.yml` (DropTables migrated to Datapack)
- **Exact capability required:**
  1. `ImmunityTable`: Independent per-attacker hurt invulnerability ticks so 4–10 co-op players do not cancel each other's attacks on a shared 10-tick vanilla `HurtTime`.
  2. `ThreatTable`: Weighted multi-player aggro targeting for arbitrary vanilla mob types (`IRON_GOLEM`, `VINDICATOR`, `BLAZE`, `RAVAGER`, `ELDER_GUARDIAN`, `WITCH`, `EVOKER`, `WITHER_SKELETON`, `ZOMBIE`).
  3. Triggering BetterModel `model{}` and `state{}` animations synchronized with boss attacks.
- **Why Datapack cannot provide it (Pending Prototype):** Vanilla mobs share a single global `HurtTime` across all attackers and cannot arbitrarily set `Mob.setTarget()` via NBT for most mob types. Triggering BetterModel without MythicMobs requires prototyping a direct BetterModel command/API bridge.
- **Datapack approaches investigated:** See full 20-Boss decomposition in [`BOSS_20_AUDIT.md`](../BOSS_20_AUDIT.md). DropTables, HP scaling, 3D VFX, Altar Rank, Plague, Noise, Add-Death Stagger, and Dummy DPS are migrated to Datapack first; full skill/AI prototype requires Paper 26.3 testing.
- **Test/prototype evidence:** Static audit complete in `BOSS_20_AUDIT.md`; live Paper 26.3 prototype for BetterModel bridge & per-attacker damage queue pending.
- **Why Resource Pack or Vanilla Entity cannot solve it:** Vanilla entity AI/HurtTime engine behavior.
- **Smallest plugin responsibility:** Temporarily holds `ImmunityTable`, `ThreatTable`, and BetterModel animation calls while Loot, Scaling, and Companion mechanics move to Datapack.
- **Datapack responsibilities retained:** 20 Boss DropTables (`loot_table/boss_drop/*` + `boss_system/drops/*`), 3D Boss VFX (`boss_vfx/*`), Boss HP Scaling, Summon Altars & Structure Guardians, Companion Mechanics.
- **Data exchanged between plugin and Datapack:** Datapack summons `minecraft:marker` tagged `["tm.spawn_boss","tm.spawn.<MYTHIC_ID>"]` → `TripMonogatariCore` (`BossSpawnBridgeTask`, validated `^[A-Z0-9_]{3,64}$`, removes marker before dispatch) invokes `mm mobs spawn` cleanly after Paper 26.3 startup (zero raw `/mm` commands inside `.mcfunction`); MythicMobs invokes `function trip_monogatari:boss_engine/*`, `vfx/*`, `boss_vfx/*`, `boss_system/drops/*`; shared scoreboard tags (`trip_boss`, `trip_*`).
- **Dependencies:** Paper 26.3, BetterModel 3.8.
- **Performance considerations:** Event/timer driven (`BossSpawnBridgeTask` polls every 5t for `Marker` entities only); zero duplicate logic between MM, Java, and DP.
- **Security considerations:** Prevent double loot drops between MM DropTables and DP loot functions; strict regex whitelist in `BossSpawnBridgeTask` prevents command injection.
- **Rollback plan:** Original MythicMobs configs backed up before edits; DropTables simply delegate to DP functions and can be reverted cleanly.
- **Approval:** Under progressive validation per User Decision A1 (`BossSpawnBridgeTest` 6/6 PASS on JDK 25).
- **Last reviewed:** 2026-12-15

---

## 7. Out-of-Scope External Plugins (Not Migrated)

- **`GravesX-2026.4.9.3.jar`** — Status: `NOT_IN_MIGRATION_SCOPE` (Explicitly kept by user: *"plugin graveX đang tốt của bên ngoài nên k cần làm về này"*). Only verified config bug (`grave.yml:937-939` `death.entity: true`, `death.environmental: true`) fixed. Dormant fallback `CorpseGraveManager` in `TripMonogatariCore` stays disabled.
- **`EssentialsX`, `Chunky`, `Multiverse-Core`, `SkinsRestorer`, `PlaceholderAPI`, `VaultUnlocked`** — Status: `NOT_IN_MIGRATION_SCOPE` (Operational server infrastructure / shared plugin dependencies).
- **`oraxen-1.221.0.jar`** — Status: `REJECTED` / Unused (`STATUS.md` D2). Do not deploy.
