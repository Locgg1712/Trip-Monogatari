# RPG Items, Zero-Tick Combat Hooks, Altar Crafting & Dialog GUIs

Production patterns for building deep RPG gear, custom combat mechanics, world-space crafting altars, custom blocks, and native in-game menus in Vanilla 1.21.11 – 26.3.

---

## 1. Custom RPG Items via Loot Tables (`data/<ns>/loot_table/item/...`)

Define EVERY custom weapon, armor piece, trinket, or boss drop as a **canonical Loot Table** so `/loot give`, boss drops, chests, and altar crafting all produce the exact same components!

```json
{
  "pools": [
    {
      "rolls": 1,
      "entries": [
        {
          "type": "minecraft:item",
          "name": "minecraft:netherite_sword",
          "modifier": [
            {
              "type": "minecraft:set_components",
              "components": {
                "minecraft:unbreakable": {},
                "minecraft:tooltip_display": {
                  "hidden_components": ["minecraft:unbreakable"]
                },
                "minecraft:item_model": "<ns>:sunblade",
                "minecraft:custom_data": {
                  "<ns>:item": "sunblade",
                  "<lib>:right_click": true
                },
                "minecraft:rarity": "epic",
                "minecraft:damage_resistant": { "types": "#minecraft:is_fire" }
              }
            },
            {
              "type": "minecraft:set_lore",
              "entity": "this",
              "mode": "replace_all",
              "lore": [
                "",
                { "translate": "item.<ns>.sunblade.desc.1", "color": "#EEEEEE", "italic": false },
                { "translate": "item.<ns>.sunblade.flavor", "color": "#AAAAAA", "italic": true },
                "",
                { "translate": "Trip Monogatari", "color": "#eaa7ff", "font": "<ns>:tooltip", "italic": false }
              ]
            },
            {
              "type": "minecraft:set_attributes",
              "modifiers": [
                {
                  "id": "minecraft:base_attack_damage",
                  "attribute": "minecraft:attack_damage",
                  "amount": 9.0,
                  "operation": "add_value",
                  "slot": "mainhand"
                },
                {
                  "id": "minecraft:base_attack_speed",
                  "attribute": "minecraft:attack_speed",
                  "amount": -2.2,
                  "operation": "add_value",
                  "slot": "mainhand"
                }
              ]
            }
          ]
        }
      ]
    }
  ]
}
```
> **Version Note:** Author root `data/` in `26.3+` format (`"modifier": [{"type": "..."}]`), and backport `"functions": [{"function": "..."}]` only inside `overlay_data_26_2` / `overlay_data_26_1` / `overlay_data_1_21_11`.

---

## 2. Zero-Tick Event Hooks (NEVER Poll What an Event Can Fire!)

### A. Hidden `_technical` Enchantments (On-Hit / Projectile / Block Hit)
Put non-obtainable (`weight: 1`, `min_cost: 0`, not in `#minecraft:in_enchanting_table`) technical enchantments under `data/<ns>/enchantment/_technical/<id>.json` and bake them onto your RPG weapon via `minecraft:enchantments`!

```json
{
  "description": { "translate": "enchantment.<ns>.solar_edge", "color": "#D600F4" },
  "supported_items": ["minecraft:netherite_sword"],
  "weight": 1,
  "max_level": 1,
  "min_cost": { "base": 0, "per_level_above_first": 0 },
  "max_cost": { "base": 0, "per_level_above_first": 0 },
  "anvil_cost": 2,
  "slots": ["mainhand"],
  "effects": {
    "minecraft:post_attack": [
      {
        "enchanted": "attacker",
        "affected": "victim",
        "effect": {
          "type": "minecraft:run_function",
          "function": "<ns>:item/sunblade/on_hit"
        },
        "requirements": {
          "type": "minecraft:all_of",
          "terms": [
            {
              "type": "minecraft:damage_source_properties",
              "predicate": {
                "is_direct": true,
                "tags": [
                  { "id": "#<ns>:melee", "expected": true },
                  { "id": "#minecraft:bypasses_invulnerability", "expected": false }
                ]
              }
            }
          ]
        }
      }
    ]
  }
}
```
- **Why this crushes polling:** Zero commands run while exploring; the function fires with `@s` = victim (or attacker) on the exact tick of impact!

### B. Event Advancements (`data/<ns>/advancement/event/...`)
Use silent advancements (root without `display`) for **full armor set bonuses**, **killing blows**, **shield blocks**, **eating custom food**, and **player_hurt_entity** thresholds:

```json
{
  "parent": "<ns>:event/root",
  "criteria": {
    "hit": {
      "trigger": "minecraft:entity_hurt_player",
      "conditions": {
        "player": {
          "type": "minecraft:entity_properties",
          "entity": "this",
          "predicate": {
            "equipment": {
              "head":  { "predicates": { "minecraft:custom_data": { "<ns>:item": "royal_helmet" } } },
              "chest": { "predicates": { "minecraft:custom_data": { "<ns>:item": "royal_chestplate" } } },
              "legs":  { "predicates": { "minecraft:custom_data": { "<ns>:item": "royal_leggings" } } },
              "feet":  { "predicates": { "minecraft:custom_data": { "<ns>:item": "royal_boots" } } }
            }
          }
        },
        "damage": { "blocked": false }
      }
    }
  },
  "rewards": {
    "function": "<ns>:item/armor/royal/on_hurt"
  }
}
```
- **Mandatory First Line of Reward Function:**
  ```mcfunction
  advancement revoke @s only <ns>:event/item/armor/royal_on_hurt
  ```

### C. Right-Click & Bow Detection
- **Right-Click:** Either use `minecraft:consumable` (`consume_seconds: 2147483647`, `animation: "none"`) + `using_item` advancement/predicate, OR `warped_fungus_on_a_stick` / `carrot_on_a_stick` scoreboard (`minecraft.used:...`) checked via:
  ```mcfunction
  execute if items entity @s weapon.* *[custom_data~{"<lib>:right_click":1b}] at @s run function #<lib>:right_click
  scoreboard players reset @s <lib>.detect.right_click
  ```
- **Bow Shots:** Track bow draw via `using_item` advancement + countdown score (`<lib>.shot_bow`) so arrows inherit custom weapon tags cleanly on release.

---

## 3. Macro-Driven Custom Damage Engine (`<lib>:damage/*`)

Never hardcode raw `/damage` calls scattered across 50 weapon files. Centralize into one macro pipeline supporting:
1. **Regular + Armor-Piercing Split:** Pass base `#damage`, `armor_penetration` (0–100%), `damage_boost_efficiency`, `damage_type`, and `ap_damage_type`!
2. **Custom `damage_type` Registry (`data/<ns>/damage_type/*.json`):** Define thematic death messages (`"death.attack.<ns>.solar_edge"`) and armor-bypass tags (`#minecraft:bypasses_armor` for DoTs like Frostburn / Bleed / Prismatic Inferno).
3. **Avoid Double Death Messages:** Save & temporarily toggle `show_death_messages`:
   ```mcfunction
   execute store result score #death_messages <lib>.misc run gamerule show_death_messages
   gamerule show_death_messages false
   function <lib>:damage/apply/macro with storage <lib>:temp damage
   execute if score #death_messages <lib>.misc matches 1 run gamerule show_death_messages true
   ```
4. **Macro Application (`<lib>:damage/apply/macro.mcfunction`):**
   ```mcfunction
   $execute if entity @s[type=player] if score #damage_ap <lib>.misc matches 1.. run function <lib>:damage/apply/armor_piercing {damage_ap:$(damage_ap),attacker:"$(attacker)",type:"$(type_ap)"}
   $damage @s $(damage) $(type)$(attacker)
   $execute if entity @s[type=!player] if score #damage_ap <lib>.misc matches 1.. run function <lib>:damage/apply/armor_piercing {damage_ap:$(damage_ap),attacker:"$(attacker)",type:"$(type_ap)"}
   ```
   *(Ordering armor-piercing BEFORE main hit on players and AFTER on mobs respects hurt-tick immunity cleanly!)*

---

## 4. World-Space Altar Crafting (`Altar of the Accursed` Pattern)

For legendary weapons/relics that feel like an RPG ritual rather than a vanilla 3×3 grid:
1. **Altar Anchor:** A `marker` at the altar block + rotating `item_display` centerpiece.
2. **Ingredient Tagging (`distance=..1.5`):** For each dropped `item` entity on the altar:
   - Read its `Item.count` into `<ns>.altar.count`.
   - If it has `Item.components."minecraft:custom_data"."<ns>:item"`, run a macro to tag it `<ns>.altar.<ns>.<item_id>`; otherwise tag `<ns>.altar.minecraft.<item_id>`!
   - Count total distinct item stacks on the altar into `@s <ns>.misc`.
3. **Recipe Match -> Macro Craft (Preserving Parent Enchants!):**
   ```mcfunction
   execute if score @s <ns>.misc matches 3 \
     if entity @e[type=item,distance=..1.5,tag=<ns>.altar.<ns>.boss_core,scores={<ns>.altar.count=1}] \
     if entity @e[type=item,distance=..1.5,tag=<ns>.altar.minecraft.diamond,scores={<ns>.altar.count=4}] \
     if entity @e[type=item,distance=..1.5,tag=<ns>.altar.minecraft.netherite_sword,scores={<ns>.altar.count=1}] \
     run function <ns>:mechanic/altar/craft_weapon {loot:"<ns>:item/weapon/sunblade", parent:"minecraft.netherite_sword"}
   ```
   - `craft_weapon` spawns the new loot (`$loot spawn ~ ~-.4 ~ loot $(loot)`), copies `minecraft:enchantments` from the consumed parent sword so players NEVER lose their Mending/Sharpness V, kills the consumed ingredients, and fires ritual VFX + lightning/chime SFX!

---

## 5. Custom Placeable Blocks (`glow_item_frame` Placement Trick)

1. Give a custom block item based on `minecraft:glow_item_frame` with `minecraft:entity_data: {Invisible:1b, Tags:["<ns>.place_block"], data:{"<ns>:block":{id:"altar_block", valid_placement:"floor"}}}`.
2. On placement, `block/place` checks:
   - `execute align xyz if entity @e[dx=0,dy=0,dz=0,type=!#<ns>:place_block_hitbox]` (no colliding entities)
   - `execute unless block ~ ~ ~ #minecraft:replaceable`
   - Facing constraint (`Facing:1b` = floor, `0b` = ceiling, `2b..5b` = wall).
3. On success: place `barrier` (or `light`/`note_block`) + summon aligned `item_display` + `interaction` (for right-click / break detection) + `kill @s` + `stopsound @a[distance=..32] * entity.glow_item_frame.place`!

---

## 6. Native In-Game RPG Menus via `dialog` (`data/<ns>/dialog/*.json`)

Minecraft 1.21.6+ / 26.x supports native server-driven GUI dialogs (`minecraft:multi_action`, `minecraft:notice`, `minecraft:confirmation`) — zero plugins or chat-spam menus needed:

```json
{
  "type": "minecraft:multi_action",
  "title": { "translate": "gui.<ns>.main.title", "fallback": "RPG Configuration" },
  "can_close_with_escape": true,
  "after_action": "none",
  "pause": false,
  "columns": 2,
  "body": {
    "type": "minecraft:plain_message",
    "width": 350,
    "contents": [{ "text": "Manage Boss HP, Difficulty & Rewards", "color": "gold" }]
  },
  "actions": [
    {
      "label": { "text": "Toggle Hard Mode", "color": "#ff76d0" },
      "action": { "type": "minecraft:run_command", "command": "/trigger <ns>.config set 1" }
    }
  ],
  "exit_action": { "label": { "translate": "gui.done", "fallback": "Done" } }
}
```
- Open anytime via `/dialog show @s <ns>:main` or wire a `/trigger` scoreboard so non-OP players can open an in-game Compendium / Boss Guide!
