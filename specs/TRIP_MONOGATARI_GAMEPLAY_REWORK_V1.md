# TRIP MONOGATARI --- GAMEPLAY UPDATE: CURRENT ISSUES & REWORK

**Version:** 1.0\
**Status:** **`IMPLEMENTED`** *(chờ `TESTING` thực nghiệm & cân chỉnh số liệu trên Paper 26.3 — xem [`../STATUS.md`](../STATUS.md))*\
**Lưu ý đồng bộ (`STATUS.md`):** Công thức scale giảm dần (`MINI/DUNGEON/RAID/WORLD`), `BossContributionTracker` đa vai trò chống overheal/self-damage và kiểm toán phụ thuộc chéo 32 chương đã `IMPLEMENTED`. Riêng mục **`SOL +20 HP` và `không mở trần Curios` đã `SUPERSEDED`** theo quyết định mới (bỏ cộng máu SOL → mở trần `max-health: 0.0` & `attack-damage: 0.0` cho Curios). Hệ số scaling/contribution trong bản này chờ playtest thực tế.\
**Scope:** Review and correction of existing gameplay systems\
**Foundation:** [`../STATUS.md`](../STATUS.md) and
`TRIP_MONOGATARI_GAMEPLAY_UPDATE_V2_1.md`\
**Platform target:** Paper 26.3 · Vanilla client (Zero-Shader) · Datapack + `TripMonogatariCore`

------------------------------------------------------------------------

## 1. Purpose

This document handles problems and design gaps in the gameplay systems
that already exist or are already planned for Trip Monogatari.

It is intentionally separate from the Race & Element system. Race &
Element is a new character customization feature and is documented in a
separate file. It must not be used as a reason to redesign unrelated
gameplay systems.

The goals are to:

1.  Preserve the four-branch gameplay direction established in V2.1.
2.  Improve the clarity, fairness and replay value of existing Combat
    content.
3.  Prevent Lifestyle, Fishing, Exploration and Collection from becoming
    mandatory prerequisites for Combat.
4.  Prevent Combat rewards from making non-combat activities feel
    pointless.
5.  Correct progression friction, excessive RNG and unclear reward
    structures.
6.  Keep existing datapacks and mod systems intact unless a specific,
    tested change is approved.

## 2. Core design principles

### 2.1 Four independent gameplay branches

Trip Monogatari supports four parallel ways to play:

  -----------------------------------------------------------------------
  Branch                  Main activities         What makes it rewarding
  ----------------------- ----------------------- -----------------------
  Combat                  Bosses, Dungeons,       Challenge, mastery,
                          Raids, weapons, armor   builds and combat
                          and Curios              rewards

  Lifestyle               Farming, cooking and    Relaxation, recipes,
                          daily survival          food use and personal
                                                  projects

  Exploration             Biomes, structures,     Discovery, resources,
                          dimensions, archaeology places and world
                          and secrets             knowledge

  Collection              Fish, food, records,    Completion, display,
                          relics, trophies and    recognition and
                          advancements            long-term goals
  -----------------------------------------------------------------------

These branches may connect naturally, but one branch must not become a
mandatory gate for another.

### 2.2 No forced participation

-   A Combat-focused player must not need to cook hundreds of dishes,
    collect every fish or complete Lifestyle collections to progress
    through the main Boss route.
-   A Lifestyle-focused player must be able to farm, cook, fish, build
    and collect without repeatedly defeating Bosses.
-   Exploration and Collection goals should be optional unless a
    specific quest has a clear narrative reason.
-   Optional rewards should not become mandatory power checks.

### 2.3 Not every reward needs combat stats

Suitable rewards include advancements, titles, trophies, display items,
cosmetics, recipes already supported by the source system, and
collection milestones. Do not turn every activity into a source of DPS,
HP or combat power.

## 3. Combat: Boss encounter quality

### 3.1 Boss identity

The existing V2 direction remains the design baseline: a Boss must be
mechanically recognizable, not merely a reskinned entity with higher HP
and damage.

For every major Boss, document:

-   Signature attack and movement pattern.
-   Main mechanic players must learn.
-   Telegraph and counterplay.
-   How later phases change the encounter.
-   Arena requirements and safe positioning.
-   Reward identity and its relationship to the encounter.

Phase structure is a tool, not a mandatory template. A Mini-Boss may use
one distinctive mechanic instead of multiple phases. Do not add phases
solely to make a fight longer.

### 3.2 Telegraph readability

Every dangerous attack should communicate:

1.  Where the attack will hit.
2.  When it will happen.
3.  What kind of attack it is and, where relevant, its direction.

V2 timing ranges remain starting points for playtesting, not final
values:

  Attack type                       Initial telegraph range
  ------------------------------- -------------------------
  Fast single-target attack                      0.6--0.8 s
  Sweep or small AoE                             0.9--1.2 s
  Large AoE or strong knockback                  1.2--1.6 s
  Arena-wide ultimate                            1.8--2.5 s
  Special interaction mechanic                   2.0--3.0 s

Do not change an attack's direction unpredictably after its telegraph
has completed. Particles must not obscure the player, arena or warning
markers.

### 3.3 Party scaling

The V2 document identifies a risk in the current linear HP scaling: a
large party can produce an excessively long encounter while Boss damage
does not rise at the same rate.

Use a diminishing-return curve as a candidate, not as an automatically
approved formula:

`HP_final = HP_base × (1 + a × (N - 1)^b)`

Where `N` is the number of eligible encounter participants, `a` and `b`
are configurable per encounter category, and `b < 1`.

Required rules:

-   Count only players actually participating in the encounter.
-   Define how late joiners and leavers affect scaling.
-   Avoid abrupt Boss HP changes when a player dies, respawns or
    disconnects.
-   Set a maximum participant count for scaling.
-   Tune Mini-Boss, Dungeon, Raid and World Boss categories
    independently.

Test at 1, 2, 4, 6 and 10 players. Record kill time, deaths, damage
taken, mechanic success and server performance before choosing final
coefficients.

### 3.4 Contribution and loot eligibility

Do not use raw damage as the only meaningful contribution measure.

A contribution model may include:

-   Effective damage dealt to the Boss.
-   Effective healing, capped at actual missing HP restored.
-   Damage prevented for teammates.
-   Completion of important mechanics or secondary objectives.
-   Limited participation credit for staying active in the encounter.

Anti-abuse requirements:

-   No points for overhealing.
-   No farming contribution from unrelated targets.
-   Repeated actions must have diminishing returns or caps.
-   Self-damage followed by self-healing must not generate contribution.
-   Require a minimum participation condition.

Keep reward categories distinct:

-   Participation Reward.
-   Boss Clear Reward.
-   Contribution Reward.
-   Rare Drop.
-   Personal Progress, such as quest or advancement progress.

Exact weights and thresholds remain **PROPOSED** until tested.

## 4. Weapons, Curios and combat balance

### 4.1 Reward identity

Not every Boss needs to drop a weapon. Rewards may include weapons,
shields, armor, relics, focus items, crafting materials, trophies or
cosmetics.

Every combat reward needs a defined role. Avoid making each new item a
strictly stronger replacement for the previous one.

### 4.2 Build diversity

Keep build archetypes as emergent playstyles, not locked classes:

-   Berserker: burst damage and aggressive combos, with weaker defense.
-   Guardian: mitigation, protection and counterattacks, with lower
    personal DPS.
-   Ranger: ranged pressure and target marking, with vulnerability at
    close range.
-   Arcanist: abilities and control, constrained by cooldowns or
    resources.
-   Survivor: recovery and durability, with lower DPS.
-   Duelist: parry, evasion and counterattacks, demanding player skill.

### 4.3 Curios and stacking

-   Audit combined HP, armor, damage, speed, lifesteal, shields and
    party buffs.
-   Give each item one primary effect and, at most, one meaningful
    secondary effect unless there is a specific reason otherwise.
-   Strong effects need a cooldown, condition, cap or trade-off.
-   Execute effects must not skip Boss phases.
-   Lifesteal must have a practical healing cap.
-   Party buffs must not stack without limit.
-   Test Trip Curios together with Stellarity armor, trinkets,
    enchantments and potions.
-   Do not raise existing stat caps simply to accommodate new items.

## 5. Lifestyle: preserve the source systems

### 5.1 Crop & Kettle v1.4

-   Preserve the datapack's original mechanics, recipes, ingredients and
    processing stations.
-   Do not add chef levels, cooking skill trees or extra cooking buffs
    as part of this gameplay correction.
-   Do not rewrite recipes just to connect food to Boss progression.
-   The project's documentation describes 200+ dishes; this does not
    mean every dish must be included in every collection milestone.

### 5.2 SOL: Carrot

The existing Step 6 design describes a 40-food optional progression: 24
Vanilla foods and 16 special fish, with +2 HP per four newly consumed
foods and a maximum of +20 HP at 40 foods.

V2.1 retains SOL as an optional Lifestyle/Collection objective, not a
requirement for the main Boss route. Do not silently expand the 40-food
scope to all Crop & Kettle dishes.

**Open balance decision:** Whether the +20 HP reward should remain
unchanged, be reduced, or be redesigned must be handled as an explicit
balance decision. This document does not silently remove or re-author
the existing SOL reward.

### 5.3 Fishing

The documented collection contains 28 fish across three dimensions:

  Area        Source system                      Count
  ----------- ------------------------------- --------
  Overworld   Aquaculture 2                         10
  Nether      Nether Depths Upgrade                  6
  The End     Stellarity 6.0.1 Void Fishing         12
  **Total**                                     **28**

Preserve the source fishing systems. Do not overwrite Vanilla or
Stellarity fishing loot tables where the current design expects them to
remain intact. Fishing may support cooking, collection and discovery,
but catching all 28 fish must not be required for Boss progression.

V2.1 does not require a new fishing minigame or complex progression
system merely to justify fishing as gameplay.

## 6. Exploration and Collection

Exploration content may include Terralith, Incendium, Nullscape and
Stellarity biomes, structures, Dungeons, Stronghold progression, the 16
Ender Eyes system, archaeology, pottery, armor trims, music discs and
special locations.

Collection may include food, fish, records, relics, Curios, Boss
trophies and advancements.

Rules:

-   Keep optional collections optional.
-   Do not place optional collection rewards behind mandatory combat
    gates.
-   Reward discovery with recognition, display, cosmetics, trophies or
    other suitable non-power rewards.
-   Avoid turning every discovered location into a mandatory checklist.
-   Allow players to switch between playstyles without restarting their
    entire progression.

## 7. Cross-branch dependency audit

  -----------------------------------------------------------------------
  System                  May support             Must not become
  ----------------------- ----------------------- -----------------------
  Lifestyle               Survival supplies,      A mandatory Boss
                          recipes and optional    preparation grind
                          utility                 

  Fishing                 Food ingredients,       A required 28-fish gate
                          discovery and           
                          collections             

  Exploration             Resources, secrets and  A compulsory visit to
                          progression clues       every location

  Collection              Advancements, titles    A requirement to
                          and display             complete every set

  Combat                  Boss rewards, gear and  The only meaningful way
                          challenge               to progress
  -----------------------------------------------------------------------

When a reward from one branch affects another, evaluate whether it
creates a mandatory advantage. If it does, redesign the reward or
provide a viable alternative route.

## 8. Quest and progression review

Review the existing 32-chapter quest structure without assuming every
chapter must be rewritten.

For each quest, record:

-   Main progression or optional objective.
-   Gameplay branch.
-   Required item, location or encounter.
-   Whether it blocks a core route.
-   Alternative completion route, if appropriate.
-   Reward category and whether it creates a mandatory power advantage.

The 16 Ender Eyes and Stronghold route should be audited as Exploration
progression. Do not turn unrelated Lifestyle or Collection checklists
into additional Stronghold requirements.

## 9. Technical and compatibility constraints

Target platform remains Paper 26.3 with a Vanilla client and the
project's Datapack + Plugin architecture.

-   Preserve the original namespaces and behavior of Stellarity and
    other source systems unless a specific integration is approved.
-   Avoid duplicate ownership of the same loot table, advancement
    trigger or entity behavior.
-   Keep gameplay configuration separate from implementation code where
    practical.
-   Test with the actual installed versions of plugins, datapacks and
    resource packs.
-   Do not mark a design proposal as implemented without server-side
    verification.

## 10. Acceptance checklist

### Combat

-   [ ] Major Bosses have distinct mechanics and readable telegraphs.
-   [ ] Phase changes alter encounter behavior meaningfully.
-   [ ] Party scaling is tested at multiple party sizes.
-   [ ] Contribution rewards cannot be farmed through overhealing or
    unrelated actions.
-   [ ] Boss rewards do not invalidate earlier gear or other gameplay
    branches.

### Lifestyle

-   [ ] Crop & Kettle source mechanics remain intact.
-   [ ] SOL remains optional and its 40-food scope is preserved unless
    explicitly changed.
-   [ ] No new cooking progression is added without a separate approved
    design.

### Fishing

-   [ ] All 28 documented fish remain obtainable through their intended
    systems.
-   [ ] Source fishing loot tables are not unintentionally overwritten.
-   [ ] Fishing is not required for the main Boss route.

### Exploration and Collection

-   [ ] Optional collections do not block core progression.
-   [ ] Exploration rewards have value beyond combat stats.
-   [ ] Players can pursue these branches at their own pace.

### Overall

-   [ ] Combat-focused, Lifestyle-focused and
    Exploration/Collection-focused playstyles are all viable.
-   [ ] Players can switch between playstyles without restarting.
-   [ ] No unapproved system has been silently added or removed.

## 11. Change management

Use these states for every change:

-   `PROPOSED`
-   `APPROVED`
-   `IMPLEMENTING`
-   `IMPLEMENTED`
-   `TESTING`
-   `TESTED`
-   `REJECTED`

A design is not an implementation. A feature is not `TESTED` until it
has been verified in the actual target server environment.

## 12. Relationship to the Race & Element document

Race & Element is specified in a separate document. It must follow the
four-branch philosophy in this file:

-   Race and Element may enrich character identity and combat options.
-   They must not force players to farm Lifestyle or Collection content.
-   They must not make a particular Race or Element mandatory for a
    Boss.
-   They must not replace weapons, Curios or player skill as the primary
    determinants of combat builds.

**Final principle:** Improve the existing gameplay without making every
activity serve Boss combat. Each branch should have its own reason to
exist.
