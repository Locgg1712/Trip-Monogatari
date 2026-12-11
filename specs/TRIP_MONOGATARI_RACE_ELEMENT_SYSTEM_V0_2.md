# TRIP MONOGATARI --- RACE & ELEMENT SYSTEM

**Version:** 0.2\
**Status:** **`IMPLEMENTED`** *(đã hoàn thiện mã nguồn Java/SQLite/GUI trong `TripMonogatariCore` — chưa `TESTED`, chờ compile JDK 25 & playtest cân bằng số liệu trên Paper 26.3; xem [`../STATUS.md`](../STATUS.md))*\
**Quyết định đã chốt cho các mục mở (C2 trong `STATUS.md`):**
- Trùng lặp Tộc đã tách hoàn toàn: **Tiên Tộc** giữ `-20%` fall damage + `+0.5` `STEP_HEIGHT`; **Thiên Tộc** giữ `-15%` Wither + `-20%` Curse; **Hải Tộc** độc quyền bơi/oxy.
- Chọn Tộc ngay qua `/trip character`; Nguyên Tố thức tỉnh ngẫu nhiên 1/9; không cho người chơi tự reroll/đổi (chỉ `/trip admin` ghi audit log); PvP tuân theo `world.getPVP()` hệ số `0.50×`.
- Giữ trần Curios `Armor/Speed/Luck/Reach` như cũ (`max-health` & `attack-damage` mở trần sau khi bỏ cộng máu SOL).\
**Scope:** 8 Races, 9 Elements, character identity, one active Element
skill, balance and implementation\
**Platform target:** Paper 26.3 · Vanilla client (Zero-Shader) · `TripMonogatariCore` +
Datapack + Resource Pack

------------------------------------------------------------------------

## 1. Purpose and relationship to the main gameplay design

This document specifies the proposed Race & Element feature only. It is
separate from the document that corrects existing gameplay systems.

The system should add character identity and a small amount of tactical
choice without becoming a second RPG progression layer that competes
with weapons, armor, Curios, Boss rewards or the four gameplay branches.

Design constraints:

-   8 Races.
-   9 Elements.
-   One selected Race and one awakened Element per player.
-   Each Race has a compact identity built around passive/utility
    benefits.
-   Each Element has exactly one active skill.
-   No Element ultimate, skill tree, level, skill points or upgrade
    branches in the initial design.
-   No Race or Element is mandatory for a Boss, quest or gameplay
    branch.
-   Combat power remains primarily determined by equipment, build
    choices and player skill.

The main Gameplay Update document defines the wider rules for Combat,
Lifestyle, Exploration and Collection. Race & Element must obey those
rules.

## 2. System overview

  ------------------------------------------------------------------------
  Component                                    Count Function
  --------------------- ---------------------------- ---------------------
  Race                                             8 Character identity
                                                     and passive/utility
                                                     advantages

  Element                                          9 One signature active
                                                     skill

  Combinations                                    72 Race × Element
                                                     combinations

  Element skills per                               1 The skill belonging
  player                                             to the player's
                                                     Element

  Element ultimate                                 0 Not included

  Element skill trees                              0 Not included

  Element levels                                   0 Not included
  ------------------------------------------------------------------------

The 72 combinations should be viable, but they do not need to be equally
strong in every situation. The goal is that no combination becomes the
only sensible choice.

## 3. Race system

### 3.1 General rules

-   A player selects one Race.
-   Race benefits should be useful but not replace equipment.
-   Avoid large flat damage or HP bonuses.
-   Avoid passive effects that duplicate another Race or Element without
    a clear reason.
-   When two sources grant the same type of effect, use a defined
    non-stacking rule rather than blindly adding them.
-   Race changes, if enabled, must remove old modifiers cleanly.

### 3.2 Proposed Races

All values below are starting proposals and require playtesting.

#### 3.2.1 Elf --- Tiên Tộc

**Identity:** Mobility and wilderness traversal.

-   Passive proposal: reduce fall damage by 20%.
-   Utility proposal: improve swimming speed by 10%.
-   Role: safer traversal and exploration.

**Balance note:** Swimming overlaps with the proposed Merfolk benefit.
The two effects should not stack additively. Consider replacing one of
these benefits before approval.

#### 3.2.2 Dwarf --- Người Lùn

**Identity:** Mining and environmental resilience.

-   Passive proposal: reduce explosion damage by 15%.
-   Utility proposal: increase mining speed by 10%.
-   Role: resource gathering and safer work around explosive hazards.

**Balance note:** Mining speed should not bypass block restrictions or
server protection rules.

#### 3.2.3 Human --- Nhân Tộc

**Identity:** Adaptability and reliable skill use.

-   Passive proposal: reduce Element cooldown by 15%.
-   Utility proposal: gain 15% more Trip quest experience.
-   Cooldown floor: final Element cooldown cannot be lower than 8
    seconds.
-   Role: flexible progression and more frequent access to the signature
    skill.

Formula:

`FinalCooldown = max(BaseCooldown × 0.85, 8 seconds)`

Human should not gain direct bonus damage. Its value comes from
flexibility and quest progression. The quest EXP bonus must apply only
to the relevant Trip quest reward source, not all server XP.

#### 3.2.4 Demon --- Ác Quỷ

**Identity:** Resistance to hostile Nether conditions.

-   Passive proposal: reduce Burning duration by 25%.
-   Utility proposal: optional interaction with specifically designated
    Demon/Nether-themed mechanics, only if such content is later
    approved.
-   Role: improved survival in fire-related encounters and Nether
    exploration.

**Balance note:** No full fire or lava immunity. Do not add the optional
themed interaction until a concrete use case exists.

#### 3.2.5 Celestial --- Thiên Tộc

**Identity:** Resistance to curses and decay.

-   Passive proposal: reduce Wither duration by 15%.
-   Utility proposal: reduce fall damage by 10%.
-   Role: protection against selected hostile effects.

**Balance note:** Fall damage overlaps with Elf. Replace one of the two
fall-damage benefits or define a non-stacking rule. Avoid giving
Celestial two versions of the same defensive identity.

#### 3.2.6 Merfolk --- Hải Tộc

**Identity:** Underwater exploration.

-   Passive proposal: increase swimming speed by 20%.
-   Utility proposal: increase underwater air duration by 15%.
-   Role: ocean exploration, ruins and underwater structures.

**Balance note:** Swimming speed overlaps with Elf. Do not stack both
bonuses additively. If differentiation is preferred, replace Elf's
swimming benefit with a land-traversal or exploration utility.

#### 3.2.7 Dragonkin --- Long Duệ

**Identity:** Heat and lava resilience.

-   Passive proposal: reduce fire damage by 15%.
-   Utility proposal: reduce lava damage by 10%.
-   Role: survival in hot environments and Nether exploration.

**Balance note:** Fire and lava damage are distinct damage sources only
if the implementation reliably distinguishes them. No full immunity.

#### 3.2.8 Beastkin --- Thú Nhân

**Identity:** Predator instincts and unarmored mobility.

-   Passive proposal: deal 12% additional damage to ordinary mobs when
    the target is above 80% of its maximum health.
-   Utility proposal: gain 10% movement speed while wearing no armor.
-   Boss restriction: the bonus damage does not apply to Bosses or
    designated minibosses.
-   Role: strong opening pressure against ordinary mobs and faster
    unarmored travel.

**Balance note:** This is intentionally a conditional opening advantage,
not a permanent damage multiplier. Test it against fast-farming and
low-tier mob encounters. The armor condition should be defined
consistently, including whether cosmetic or special armor slots count.

## 4. Element system

### 4.1 One-dimensional design rule

Each Element grants exactly one active skill.

There are no:

-   Ultimate abilities.
-   Element passive trees.
-   Element levels.
-   Skill points.
-   Upgrade branches.
-   Multiple active skills per Element.

The skill should be easy to understand, visually recognizable and
tactically useful. It should support the player's equipment-based build
rather than replace it.

### 4.2 Proposed nine Elements

#### 4.2.1 Fire --- Hỏa

**Skill:** `Flame Burst`\
**Base cooldown:** 14 seconds

-   Creates a small fire burst around the player.
-   Deals close-range area damage.
-   May apply a short Burning effect to ordinary mobs.
-   Boss damage uses a separate multiplier.
-   Does not interrupt a Boss's major action.

#### 4.2.2 Water --- Thủy

**Skill:** `Water Pulse`\
**Base cooldown:** 16 seconds

-   Sends a short-range cone or arc of water forward.
-   Deals low-to-medium damage.
-   Pushes ordinary mobs back and briefly slows them.
-   Boss knockback is heavily reduced or disabled.

#### 4.2.3 Wind --- Phong

**Skill:** `Gale Dash`\
**Base cooldown:** 18 seconds

-   Dashes in the direction the player is facing.
-   Used for evasion, short traversal or repositioning.
-   Cannot pass through walls or Boss arena barriers.
-   Does not deal high damage.

#### 4.2.4 Earth --- Thổ

**Skill:** `Stone Guard`\
**Base cooldown:** 22 seconds

-   Creates a temporary stone shield.
-   Absorbs or reduces a limited amount of incoming damage.
-   Has a clear duration and absorption limit.
-   Cannot stack into an unlimited shield or grant invulnerability.

#### 4.2.5 Lightning --- Lôi

**Skill:** `Thunder Strike`\
**Base cooldown:** 14 seconds

-   Strikes one target in line of sight.
-   Deals single-target damage.
-   Any brief interruption effect is limited to ordinary mobs.
-   Bosses receive damage but are not locked in a long stun.

#### 4.2.6 Ice --- Băng

**Skill:** `Frost Lance`\
**Base cooldown:** 15 seconds

-   Fires a straight-line ice projectile.
-   Deals single-target damage.
-   Briefly slows ordinary targets.
-   Boss slow duration is reduced or resisted.

#### 4.2.7 Light --- Quang

**Skill:** `Holy Ray`\
**Base cooldown:** 12 seconds

-   Fires a beam of light in a straight line.
-   Damages targets hit by the beam.
-   A small bonus against undead may be considered after testing.
-   No wide-area healing in the initial design.

#### 4.2.8 Shadow --- Ảnh

**Skill:** `Shadow Step`\
**Base cooldown:** 20 seconds

-   Teleports the player a short distance in the direction they are
    facing.
-   Used to evade or reposition.
-   Cannot pass through walls, locked gates or Boss arena barriers.
-   May leave a short visual shadow effect.

#### 4.2.9 Void --- Hư Không

**Skill:** `Rift Pull`\
**Base cooldown:** 20 seconds

-   Creates a rift that pulls ordinary mobs toward a point.
-   Helps group mobs for weapon attacks or area skills.
-   Cannot pull Bosses, minibosses or entities explicitly marked immune.
-   Does not create a hard lock or prevent ordinary mobs from responding
    indefinitely.

## 5. Cooldown and activation rules

  Element     Skill              Base cooldown
  ----------- ---------------- ---------------
  Fire        Flame Burst                 14 s
  Water       Water Pulse                 16 s
  Wind        Gale Dash                   18 s
  Earth       Stone Guard                 22 s
  Lightning   Thunder Strike              14 s
  Ice         Frost Lance                 15 s
  Light       Holy Ray                    12 s
  Shadow      Shadow Step                 20 s
  Void        Rift Pull                   20 s

Activation rules:

-   A player can activate only the skill belonging to their saved
    Element.
-   The player must be alive and not in a state that disables abilities.
-   Cooldown begins when activation succeeds.
-   Define whether a failed activation consumes cooldown; the
    recommended default is no, unless the skill has already executed.
-   Show cooldown through a compact ActionBar, GUI or other low-noise
    indicator.
-   Prevent repeated activation through packet or command spam.
-   Cooldown must persist across logout and server restart.

Human cooldown calculation:

`FinalCooldown = max(BaseCooldown × 0.85, 8 seconds)`

Use a consistent tick/time rounding rule in the plugin.

## 6. Race and Element overlap audit

The current proposals contain overlapping effects:

  -----------------------------------------------------------------------
  Overlap                 Risk                    Required handling
  ----------------------- ----------------------- -----------------------
  Elf fall reduction /    Duplicate benefit       Replace one or use
  Celestial fall                                  strongest-only
  reduction                                       

  Elf swimming / Merfolk  Duplicate benefit       Replace one or use
  swimming                                        strongest-only

  Demon Burning duration  Potential future        Keep damage resistance
  / Fire-themed effects   overlap                 and duration reduction
                                                  distinct

  Dragonkin fire          Stacking risk           Define damage-source
  resistance / other fire                         and stacking rules
  protection                                      

  Human cooldown          Cooldown stacking       Apply a global minimum
  reduction / future                              and define order
  cooldown items                                  
  -----------------------------------------------------------------------

Recommended global rule: identical effects from Race, Element, equipment
or other systems should not stack additively by default. Use the
strongest applicable value or an explicitly capped combined value.

Do not approve the final Race table until the duplicated benefits have
been resolved.

## 7. Boss, PvP and protection rules

### 7.1 Boss safeguards

  Effect          Ordinary mobs                   Bosses
  --------------- ------------------------------- -------------------------------
  Knockback       Normal skill behavior           Reduced or immune
  Pull            Allowed where appropriate       Immune
  Slow            Normal short duration           Reduced or resisted
  Stun            Avoid or keep extremely short   No prolonged stun
  Dash/Teleport   Within skill limits             Cannot bypass arena locks
  Shield          Limited absorption              Cannot create invulnerability
  AoE damage      Normal skill coefficient        Boss-specific coefficient

Mandatory constraints:

1.  No Element can prevent a Boss from responding indefinitely.
2.  Rift Pull cannot move a Boss out of its arena.
3.  Shadow Step cannot bypass locked progression gates.
4.  Stone Guard cannot provide permanent or unlimited protection.
5.  Element damage must not exceed the intended role of Boss weapons.
6.  Balance evaluation must include damage, control, mobility and
    defense, not damage alone.

### 7.2 PvP

Initial proposal:

-   Reduce Element damage against players compared with PvE.
-   Shorten or reduce knockback, slow and other control effects in PvP.
-   Respect protected regions and server PvP rules.
-   Prevent skills from damaging players through walls or safe zones.

Exact PvP multipliers and control durations remain **OPEN** and must be
tested.

## 8. Progression and player choice

The existing design draft proposes:

1.  Complete the initial tutorial.
2.  Choose one Race.
3.  Awaken one Element randomly.
4.  Learn the assigned skill.
5.  Continue normal survival and exploration progression.

The draft currently specifies player-selected Race and randomly awakened
Element. This is the working proposal, not a claim that the feature is
implemented.

### Open progression decisions

-   Is Race selected immediately or after an introductory quest?
-   Is Element always random, or can the player choose it through a
    later approved system?
-   Can a player change Race? If yes, what cost, cooldown and
    restrictions apply?
-   Can a player change Element? If yes, what cost, cooldown and
    restrictions apply?
-   Is PvP fully enabled for skills with reduced coefficients, or are
    some skills disabled in PvP?

Do not add a reroll item, rebirth system or 72-hour change cooldown as a
finalized feature until explicitly approved.

## 9. Relationship with existing systems

### Weapons and armor

-   Weapons remain the primary source of combat identity and sustained
    damage.
-   Element is a cooldown-based tactical tool.
-   Element must not make Boss weapons irrelevant.
-   Do not add Element damage to every basic attack unless a separate
    balance review approves it.

### Curios

-   Curios remain the equipment-based customization layer.
-   Race must not create uncapped attribute stacking.
-   Evaluate Race + Element + Curios + armor + enchantments + potions
    together.
-   Do not raise Curios caps automatically to accommodate this system.

### Food and Lifestyle

-   Do not require food collections to unlock Race or Element.
-   Preserve existing cooking systems and their own purpose.
-   Do not add cooking content solely to strengthen Race or Element.

### Fishing, Exploration and Collection

-   Do not require catching fish or completing collections to obtain or
    improve Race/Element.
-   Optional quests may introduce lore or cosmetic recognition, but must
    not gate the core character system behind unrelated collection
    grinds.

### Bosses and quests

-   No Boss should require a specific Race or Element.
-   No quest should require one exact ability if an alternative route is
    reasonable.
-   Boss-specific interactions must have multiple viable solutions where
    possible.

## 10. Technical architecture proposal

Implement the feature in `TripMonogatariCore`. Do not directly modify
Stellarity namespaces.

  Module                  Responsibility
  ----------------------- --------------------------------------------
  `PlayerProfile`         UUID, Race, Element and profile version
  `RaceManager`           Selection, passive application and cleanup
  `ElementManager`        Awakening, persistence and lookup
  `ElementSkillManager`   Skill conditions and execution
  `CooldownManager`       Cooldown calculation and persistence
  `CharacterGUI`          Character profile and selection UI
  `AwakeningManager`      Awakening sequence and presentation
  `ProfileStorage`        SQLite persistence and migration

Minimum player data:

``` json
{
  "uuid": "player-uuid",
  "race": "HUMAN",
  "element": "FIRE",
  "race_selected_at": 0,
  "element_awakened_at": 0,
  "element_cooldown_until": 0,
  "profile_version": 1
}
```

This is a schema illustration, not a real player record.

Implementation requirements:

-   Store data by UUID, never player name.
-   Save the Element immediately after successful awakening.
-   Persist cooldown using timestamps so relogging does not reset it.
-   Never reroll Element on login.
-   Add profile migration when the schema changes.
-   Log Race/Element changes and administrative overrides.
-   Remove old attribute modifiers and effects when Race changes.
-   Prefer event-driven processing; do not poll every player every tick.
-   Prevent simultaneous duplicate skill execution.
-   Add activation rate limits.

## 11. User interface

Character GUI should display:

-   Race name and icon.
-   Race benefits and restrictions.
-   Element name and icon.
-   Skill name and concise description.
-   Current cooldown.
-   Activation instructions.

Example ActionBar:

`[FIRE] Flame Burst — Ready`

During cooldown:

`[FIRE] Flame Burst — 8.4s`

Awakening presentation should display the Element name and description,
then persist the result immediately. If the player disconnects during
the animation, the saved result must remain intact.

## 12. Acceptance checklist

### Race

-   [ ] All eight Races have recognizable and useful identities.
-   [ ] Human's cooldown and quest EXP bonuses work only on their
    intended sources.
-   [ ] Beastkin's damage bonus affects ordinary mobs only and respects
    the HP threshold.
-   [ ] Beastkin's unarmored condition is unambiguous.
-   [ ] Duplicate Race effects are resolved.
-   [ ] Race changes cleanly remove previous modifiers.
-   [ ] No Race is mandatory for a Boss or quest.

### Element

-   [ ] All nine Elements have exactly one active skill.
-   [ ] No ultimate, skill tree, level or skill-point system exists.
-   [ ] Cooldowns persist through logout and restart.
-   [ ] Failed activation follows the documented cooldown rule.
-   [ ] No skill can be spammed through commands or packets.
-   [ ] Element damage and utility are balanced against existing gear.

### Boss and PvP

-   [ ] Pull and knockback do not break Boss arenas.
-   [ ] Slow and stun do not lock Boss actions.
-   [ ] Dash and teleport cannot bypass progression barriers.
-   [ ] Shields cannot create invulnerability.
-   [ ] PvP coefficients and control durations are tested.

### Integration

-   [ ] No Lifestyle or Collection grind is required to unlock the
    system.
-   [ ] No Race/Element combination is mandatory for core progression.
-   [ ] Curios, Stellarity equipment, enchantments and potions are
    included in balance tests.
-   [ ] The implementation does not overwrite unrelated source-system
    behavior.

## 13. Decision register

  -----------------------------------------------------------------------
  Item                                Current state
  ----------------------------------- -----------------------------------
  Number of Races                     8 --- proposed

  Number of Elements                  9 --- proposed

  Race selection                      Player-selected --- working
                                      proposal

  Element acquisition                 Random awakening --- working
                                      proposal

  Number of combinations              72

  Element skills                      One active skill per Element

  Ultimate                            Not included

  Skill tree                          Not included

  Element levels                      Not included

  Human                               15% cooldown reduction, minimum 8
                                      seconds; +15% Trip quest EXP

  Beastkin                            +12% opening damage against
                                      ordinary mobs above 80% HP; +10%
                                      movement speed without armor

  Storage                             SQLite proposal

  Implementation                      Not confirmed
  -----------------------------------------------------------------------

## 14. Change management

Use explicit states:

-   `PROPOSED`
-   `APPROVED`
-   `IMPLEMENTING`
-   `IMPLEMENTED`
-   `TESTING`
-   `TESTED`
-   `REJECTED`

Do not describe a proposal as a live feature. Do not finalize numerical
balance values before testing on the actual Paper 26.3 server with
existing weapons, Bosses, Curios, armor, enchantments and potions.

**Final principle:** Race defines a player's identity. Element provides
one recognizable tactical skill. Equipment and player skill remain the
foundation of combat progression.
