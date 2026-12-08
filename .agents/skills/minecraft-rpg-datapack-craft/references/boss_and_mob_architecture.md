# Boss & Custom Mob Architecture (Vanilla 1.21.11 – 26.3)

Four production-tested vanilla architectures for turning custom Blockbench models and native Minecraft entities into responsive, lag-free RPG Bosses and Elites.

---

## 1. Choose the Right Boss / Mob Archetype

| Archetype | Visual Backbone | Hitbox / AI Brain | Best Used For |
|---|---|---|---|
| **A. Animated Java / Display-Rig Boss** | Multi-bone `item_display` rig (`animated_java` or BetterModel) | Invisible `vindicator` / `iron_golem` / `warden` (`NoAI`, `Silent`, `NoGravity` if flying) | Flagship custom bosses with bespoke silhouettes, attack animations, wings, & phase skins |
| **B. Composite Vanilla Boss** | Armored `shulker` / `guardian` passenger + orbiting `item_display` props | Invisible `allay` (`Brain.memories."minecraft:liked_player"` -> `@r` UUID) | Hovering/floating arcane bosses without needing an external rig |
| **C. Native Boss Overhaul** | Vanilla `ender_dragon` / `wither` / `warden` + `item_display` VFX & extra bossbars | Native vanilla AI + custom cooldown-gated attack functions | Reworking vanilla bosses into multi-phase endgame encounters |
| **D. Custom Elite & Mob Variants** | Vanilla mob with custom `equipment` (`item_model` heads/weapons/armor) OR 26.x `*_variant` JSON | Vanilla AI + `attribute ... modifier add` + event-driven abilities | Dungeon elites, biome mobs, minions, mini-bosses |

---

## 2. Archetype A — Full 3D Animated Java Boss Pattern

### A. Spawn Sequence (Marker Cutscene -> Hitbox Anchor -> Animated Rig)
1. **Never pop a flagship boss instantly out of nowhere.** Summon a cutscene `marker` (`Tags:["<ns>.<boss>.spawn_animation","<ns>.marker","smithed.entity","smithed.strict"]`), play 1.5–3.0s of rising particles/auroras/layered audio, then summon the boss + kill the marker.
2. **Hitbox & HP Anchor Setup:**
   ```mcfunction
   summon minecraft:vindicator ~ ~ ~ {
     NoAI:1b, NoGravity:1b, PersistenceRequired:1b, Silent:1b, Invulnerable:1b,
     active_effects:[{id:"minecraft:invisibility",duration:-1,show_particles:0b}],
     Tags:["<ns>.<boss>","<lib>.boss","<ns>.<boss>.phase_1","smithed.entity","smithed.strict"],
     attributes:[
       {id:"minecraft:max_health",base:600d},
       {id:"minecraft:armor",base:12d},
       {id:"minecraft:armor_toughness",base:4d}
     ],
     equipment:{
       mainhand:{id:"minecraft:totem_of_undying",count:1},
       offhand:{id:"minecraft:totem_of_undying",count:1}
     },
     drop_chances:{mainhand:0.0f,offhand:0.0f},
     Health:600f, DeathLootTable:""
   }
   ```
   - **Pro Trick (`totem_of_undying` in hands):** When the player delivers the killing blow, the totem intercepts instant vanilla deletion! Your death check detects `equipment` missing the totem (or HP <= threshold), makes the anchor `Invulnerable:1b`, plays a **cinematic multi-second death animation** on the Animated Java rig, drops loot at the climax, and cleans up both anchor & rig cleanly!
3. **Spawn the 3D Rig & Flip Global Gate:**
   ```mcfunction
   function <ns>:util/animated_java/<boss>/summon {args:{animation:'idle',variant:'default',start_animation:true}}
   scoreboard players set #<boss>.is_alive <ns>.misc 1
   ```

### B. Main Tick Loop (`<ns>:entity/<boss>/main`)
- **Always gated at caller:**
  ```mcfunction
  execute if score #<boss>.is_alive <ns>.misc matches 1 as @e[type=vindicator,tag=<ns>.<boss>] at @s run function <ns>:entity/<boss>/main
  ```
- **Sync Rig to Hitbox Anchor (`@n` nearest):**
  ```mcfunction
  execute unless entity @s[tag=<ns>.<boss>.no_rotate] rotated as @s run tp @n[type=item_display,tag=<ns>.util.animated_java.<boss>.root] ~ ~ ~ ~ 0
  execute if entity @s[tag=<ns>.<boss>.face_player] as @n[type=item_display,tag=<ns>.util.animated_java.<boss>.root] at @s facing entity @p eyes run tp @s ~ ~ ~ ~ 0
  ```
- **Hurt-Flash Feedback (crucial game feel!):**
  Read `HurtTime` into a scoreboard (`execute store result score @s <ns>.<boss>.hurt_time run data get entity @s HurtTime`). When `2..`, apply the red-tinted Animated Java `*_hurt` variant and play layered hurt audio; when `..1`, swap back to normal / phase-2 variant!
- **Dynamic Bossbar & HP% Phase Machine (never hardcode max HP):**
  ```mcfunction
  execute store result score @s <ns>.<boss>.health run data get entity @s Health
  execute store result bossbar <ns>:<boss> value run scoreboard players get @s <ns>.<boss>.health
  scoreboard players set #100 <ns>.misc 100
  scoreboard players operation @s <ns>.<boss>.hp_pct = @s <ns>.<boss>.health
  scoreboard players operation @s <ns>.<boss>.hp_pct *= #100 <ns>.misc
  execute store result score #max <ns>.misc run attribute @s minecraft:max_health get
  scoreboard players operation @s <ns>.<boss>.hp_pct /= #max <ns>.misc
  execute if entity @s[tag=<ns>.<boss>.phase_1,scores={<ns>.<boss>.hp_pct=..50}] run function <ns>:entity/<boss>/phase_2/start
  ```
- **Orphan Cleanup:** If `#<boss>.is_alive` is `1` but neither boss anchor nor spawn marker exists, clear lingering projectiles/rigs and reset `#<boss>.is_alive` to `0`!

---

## 3. Archetype B — Composite Floating Boss (`Allay` Brain + Armored Passenger)

When you want smooth 3D hovering movement + player tracking without hand-coding raycast pathfinding:
1. Summon an invisible `allay` (`Silent:1b, Invulnerable:1b, attributes:[{id:"minecraft:scale",base:2}]`) with a `NoAI:1b` `shulker` (or `guardian`) inside `Passengers:[...]`.
2. **Smooth Auto-Follow AI Trick:** Periodically point the Allay's `liked_player` memory at a nearby survival player!
   ```mcfunction
   data modify entity @s Brain.memories."minecraft:liked_player".value set from entity @r[distance=..50,gamemode=!creative,gamemode=!spectator] UUID
   execute if data entity @s Brain.memories."minecraft:liked_player".value run data modify entity @s Brain.memories."minecraft:liked_player".ttl set value 9999999999999999l
   ```
3. **Weighted Attack Selector:**
   ```mcfunction
   execute store result score @s <ns>.cooldown run random value 60..120
   execute store result score @s <ns>.roll run random value 1..170
   execute if score @s <ns>.roll matches 1..50   run function <ns>:entity/<boss>/attacks/spikes
   execute if score @s <ns>.roll matches 51..100 run function <ns>:entity/<boss>/attacks/ray
   execute if score @s <ns>.roll matches 101..130 run function <ns>:entity/<boss>/attacks/explosive_orb with entity @s Passengers[0]
   execute if score @s <ns>.roll matches 131..170 run function <ns>:entity/<boss>/attacks/summon_minions
   ```
4. **Orbiting Visual Props:** Spawn `item_display` shields/rods/crystals linked by scoreboard ID and rotate them around `@s` via `rotated ~<deg> 0 positioned ^ ^ ^<r>`.

---

## 4. Archetype C — Native Boss Overhaul Pattern

- **Dual Bossbars:** Primary HP bar (`progress`) + mechanic bar (e.g. `notched_10` for Shield Crystals / Pillars). While `#crystal_count >= 1`, grant boss damage immunity or regen and display the mechanic bar!
- **Phase-Scaled Cooldowns:** Shorten attack cooldowns as `health_percent` drops (`51..100` -> `1000t`, `16..50` -> `700t`, `..15` -> `450t`).
- **Projectile Markers:** Spawn lightweight `marker` entities aimed with `facing entity @p feet`, advance along `^ ^ ^<step>` each tick, render a custom `item_display` or particle trail, and detonate on `!block ~ ~ ~ #replaceable` or nearby player!
- **Dimension Guard (CRITICAL):** Never run End/Nether boss scans unless a player is actually inside that dimension (`execute in minecraft:the_end if entity @p[distance=0..] ...`).

---

## 5. Archetype D — Custom Elites, Spawn Eggs & 26.x Mob Variants

### A. Clean Elite Mob Conversion (`spawn` -> `convert`)
```mcfunction
# entity/voided_zombie/spawn.mcfunction
execute summon minecraft:zombie run function <ns>:entity/voided_zombie/convert

# entity/voided_zombie/convert.mcfunction
attribute @s minecraft:max_health modifier add <ns>:mob_stat 8 add_value
attribute @s minecraft:attack_damage modifier add <ns>:mob_stat 3 add_value
attribute @s minecraft:armor modifier add <ns>:mob_stat 3 add_value
attribute @s minecraft:knockback_resistance modifier add <ns>:mob_stat 0.15 add_value
data modify entity @s Health set value 28.0f
tag @s add <ns>.voided_zombie
tag @s add smithed.entity
```
- **Custom Spawn Eggs:** Give a vanilla spawn egg with `minecraft:entity_data: {id:"minecraft:marker", Tags:["<ns>.spawn_egg"], data:{mob:"voided_zombie"}}`; `entity/main` catches `marker[tag=<ns>.spawn_egg]`, runs `handle_spawn_egg with entity @s data` (macro `$function <ns>:entity/$(mob)/spawn`), and immediately `kill @s`!

### B. 1.21.5+ / 26.x Data-Driven Mob Variants
Register biome-native reskins cleanly with zero tick cost in `data/<ns>/{wolf,cat,pig,cow,chicken,frog}_variant/<id>.json` pointing to custom textures in your paired RP!

---

## 6. Boss Attack Design Checklist (Telegraph -> Impact -> Recovery)
1. **Telegraph (0.4–1.0s):** Place bright `item_display` warning sigils/lines (`large_sweep`, `sigil_glow`, `ethereal_lance` aimed swords) + rising pitch `playsound` before damage triggers.
2. **Projectile Color Coding:** Use variant sub-functions or `custom_model_data.colors` to tint attack projectiles by element/phase so players read danger in 100ms.
3. **Fair Hitboxes:** Exclude creative/spectator players and `#<lib>:invalid_targets` from all AoE/dash damage sweeps.
4. **Death & Loot Guarantee:** Trigger loot via `loot spawn ~ ~ ~ loot <ns>:entity/<boss>` on a tracked helper `marker` (or totem-intercept death sequence) so boss drops never fall into void or despawn unseen.
