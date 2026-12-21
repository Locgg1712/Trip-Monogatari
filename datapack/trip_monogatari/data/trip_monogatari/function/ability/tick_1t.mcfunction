# Decrement per-skill cooldowns & double-fire guard
execute as @a[scores={tm.cd_b1=1..}] run scoreboard players remove @s tm.cd_b1 1
execute as @a[scores={tm.cd_b2=1..}] run scoreboard players remove @s tm.cd_b2 1
execute as @a[scores={tm.cd_b3=1..}] run scoreboard players remove @s tm.cd_b3 1
execute as @a[scores={tm.b_fired_t=1..}] run scoreboard players remove @s tm.b_fired_t 1
# Skill Config Panel trigger
execute as @a[scores={tm_skill_cfg=1..}] at @s run function trip_monogatari:ability/skill_cfg_trigger
execute as @a[tag=!tm.hud_migrated,scores={tm.elem_id=1..4}] run function trip_monogatari:ability/migrate_items
execute as @a[tag=!tm.tap_off,gamemode=!spectator,scores={tm.elem_id=1..4}] at @s run function trip_monogatari:ability/input
# Right click still opens the spirit map
execute as @a[scores={tm.used_bending=1..}] at @s run function trip_monogatari:ability/dispatch
# Smooth 10-tick (2 Hz) Skill HUD refresh for players with an Element (skips if alert/trial active!)
execute if score #tick tm.clock matches 10 as @a[tag=!tm.hud_off,scores={tm.elem_id=1..4}] at @s unless score @s tm.hud_alert_cd matches 1.. unless score @s tm.sr_trial_id matches 1..4 run function trip_monogatari:survival/hud/render_actionbar
# Tick active channeled / stance abilities
execute as @a[scores={tm.b_charge=1..}] at @s run function trip_monogatari:ability/fire/dragons_breath_tick
execute as @a[scores={tm.b_shield_t=1..}] at @s run function trip_monogatari:ability/air/air_shield_tick
execute as @a[scores={tm.b_wshield_t=1..}] at @s run function trip_monogatari:ability/water/water_shield_tick
# Tick virtual projectiles & temporary Earth blocks/visuals
execute as @e[type=minecraft:marker,tag=tm.bending_proj] at @s run function trip_monogatari:ability/projectile/tick
execute as @e[type=minecraft:marker,tag=tm.temp_block] at @s run function trip_monogatari:ability/temporary/block_restore
execute as @e[type=minecraft:block_display,tag=tm.temp_vfx] at @s run function trip_monogatari:ability/temporary/entity_cleanup
