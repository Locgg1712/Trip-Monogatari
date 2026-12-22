# PLUGIN EXCEPTION REGISTER — Trip Monogatari

> Tuân thủ kiến trúc tại [`.ai/DATAPACK_FIRST_ARCHITECTURE.md`](DATAPACK_FIRST_ARCHITECTURE.md).  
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

## 2e. Quirky Wildlife & Ribbits — Event-Driven AI & Proximity-Gated Articulated `ItemDisplay` Rigs

- **Status:** `APPROVED` *(User-requested Option B + Ribbits Modrinth upgrade on 2026-12-19; tuned for 6 GB RAM / 400% CPU, 2–5 players; awaiting live Paper 26.3 `TESTED`)*
- **Plugin:** `TripMonogatariCore`
- **Module:** `core/wildlife/{WildlifeType, RibbitProfession, RibbitInstrument, WildlifeBehaviorLogic, ArticulatedRig, QuirkyWildlifeManager}.java`
- **Exact capability required:**
  1. **Raccoon (`Gấu Mèo` — base `Fox`, 5 articulated parts):** Untamed pilfers 1 plain vanilla food item from nearby `Chest`/`Barrel` (60s CD), washes it upright with animated paws + splash, tames on `Egg`/`Sweet Berries`/`Chicken`, weaves `Frontier Cap` from `Leather Helmet` + `Raccoon Tail`.
  2. **Seagull (`Mòng Biển` — base `Parrot`, 4 articulated parts):** Flaps wings continuously in flight, swoops to steal 1 plain vanilla food held by survival players within 10b (30s per-player immunity, skipped within 48b of active Bosses), bribes cleanly with fish for 120s immunity + coastal gift.
  3. **Crow (`Quạ Đen` — base `Parrot`, 4 articulated parts):** Flaps wings continuously in flight, untamed scavenges dropped vanilla shiny items; tamed on `Pumpkin Seeds` delivers safe ground drops to owner and grants 60s `Night Vision + Speed I` on `Crow Feather`.
  4. **Ribbits (`Ếch Làng Đầm Lầy` — base `Frog`, 6–7 articulated parts, 5 professions):** Spawned in Swamp/Mangrove Swamp clusters (3–4 frogs, `>= 64b` apart, cap `12`/world). `Nitwit` frogs form synchronized 4-instrument **Frog Bands** (`Guitar`, `Bongo`, `Flute`, `Cello`) with harmonized `note_block` melodies; `Merchant` & `Fisherman` open native Bukkit `Merchant` trade GUIs using **`Amethyst Shard`** (including **`Maraca`**); `Gardener` waters crops; `Sorcerer` casts buffs; all deploy a **Leaf Umbrella** (`Slow Falling`) in rain or falling (`>1.5b`) and relocate home on `Shift + Right-Click` with `Amethyst Shard`.
  5. **Proximity-Gated Articulated Animation Engine:** 3-tick `ItemDisplay` `Transformation` SLERP sync (`interpolationDuration=3`) gated strictly to `animation-active-radius: 28.0` blocks around online players (zero animation packets/CPU beyond 28b), ZERO `BetterModel`/`MythicMobs`/`Oraxen`.
- **Why Datapack cannot provide it:** Vanilla Datapack functions cannot safely inspect/mutate arbitrary `Chest`/`Barrel` slots while filtering custom/renamed/enchanted items, cannot open dynamic `Merchant` trade GUIs backed by `Amethyst Shard`, cannot synchronously compute smooth quaternion limb/instrument/umbrella animations per active mob with proximity sleep and chunk-reload rig re-attachment.
- **Anti-grief & Performance guarantees:** Hard caps `wildlife.max-active-per-world: 10` and `wildlife.max-ribbits-per-world: 12`. NEVER steals `trip_monogatari:*` custom items, renamed items, enchanted items, Shulker Boxes, Backpacks, or high-value foods (`Golden Apple`, `Enchanted Golden Apple`, `Chorus Fruit`).
- **Datapack & RP responsibilities retained:** 8 tracked `.bbmodel` archives (`models/wildlife/{raccoon,seagull,crow,ribbit_nitwit,ribbit_merchant,ribbit_fisherman,ribbit_gardener,ribbit_sorcerer}.bbmodel`), articulated RP part models + 5 dynamic props + 3 profession tools, 4 custom 16×16 icons (`raccoon_tail`, `crow_feather`, `frontier_cap`, `ribbit_maraca`), native `equipment/frontier_cap.json`, and 4 canonical item loot tables (`loot_table/item/wildlife/*`).
- **Rollback plan:** Set `wildlife.enabled: false` in `config.yml` (1-line toggle disables all spawns, tasks, and listeners).
- **Last reviewed:** 2026-12-19

---

## 3. Synchronous Boss Phase Gate Clamping, Pre-Damage Multipliers & 24h UTC Fatigue

**V4 trial · IMPLEMENTING.** The datapack owns the cast clock, pattern geometry, object UID and interrupt state. The existing synchronous damage listener reads the active guard, recovery and linked object tags, signals breaks to the clock and applies ignition on fire skill damage. The original proximity fallback runs only for legacy entities. Verify damage cancellation, phase transitions and interrupts on Paper before promotion.

- **Status:** `NEEDS_TECHNICAL_VALIDATION` *(partial proven limitations, partial to be benchmarked on Paper 26.3)*
- **Plugin:** `TripMonogatariCore`
- **Module:** `core/boss/BossMechanicsListener.java`, `core/boss/BossMechanicsEngine.java`, `core/boss/BossCombatListener.java`, `core/boss/BossFatigueStore.java`, SQLite `boss_fatigue`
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

## 5. BetterModel 3.8 — REMOVED / SUPERSEDED

- **Status:** `REMOVED / SUPERSEDED` *(Permanently removed by explicit user decision on 2026-12-19. Jars, configs, `dist/plugin-config/BetterModel`, and `BetterModel-build.zip` deleted; all 22 bosses render 100% via Datapack `item_display` rigs in `dp_boss/*` and source `.bbmodel` files remain in `models/bosses/`.)*

---

## 6. MythicMobs 5.14 — REMOVED / SUPERSEDED

- **Status:** `REMOVED / SUPERSEDED` *(Permanently removed by explicit user decision on 2026-12-19. Jars, configs, `dist/plugin-config/MythicMobs`, `BossSpawnBridgeTask`, `tm.spawn_boss` markers, and `paper-plugin.yml` dependencies deleted. All 20 boss spawners invoke `trip_monogatari:dp_boss/spawn/*` directly.)*

---

## 7. Out-of-Scope External Plugins (Not Migrated)

- **`GravesX-2026.4.9.3.jar`** — Status: `NOT_IN_MIGRATION_SCOPE` (Explicitly kept by user: *"plugin graveX đang tốt của bên ngoài nên k cần làm về này"*). Only verified config bug (`grave.yml:937-939` `death.entity: true`, `death.environmental: true`) fixed. Dormant fallback `CorpseGraveManager` in `TripMonogatariCore` stays disabled.
- **`EssentialsX`, `Chunky`, `Multiverse-Core`, `SkinsRestorer`, `PlaceholderAPI`, `VaultUnlocked`** — Status: `NOT_IN_MIGRATION_SCOPE` (Operational server infrastructure / shared plugin dependencies).
- **`oraxen-1.221.0.jar`** — Status: `REJECTED` / Unused (`STATUS.md` D2). Do not deploy.

### Paper input bridge for the elemental HUD
Vanilla lacks a cancellable swap-hand criterion. SpiritSoulListener translates sneak + swap and left/right into existing tm_skill_cfg values 11–13 for bound players. Cast checks, costs, damage and cooldowns remain in the datapack. The existing death listener also retains the Curios pouch through Paper getItemsToKeep.

### Boss death confirmation
A missing core is not proof of a kill. The vanilla player_killed_entity reward function runs as the player without access to the victim's scoreboard UID. The existing Paper combat listener records a one-shot #won.<uid> score only on uncancelled Survival player kills, suppresses vanilla duplicate drops and guards cores from terrain hazards. The datapack owns consumption, XP, loot and cooldown. Update Core together with the pack, with boss-system.enabled enabled.
