# Decrement per-skill cooldowns & double-fire guard
execute as @a[scores={tm.cd_b1=1..}] run scoreboard players remove @s tm.cd_b1 1
execute as @a[scores={tm.cd_b2=1..}] run scoreboard players remove @s tm.cd_b2 1
execute as @a[scores={tm.cd_b3=1..}] run scoreboard players remove @s tm.cd_b3 1
execute as @a[scores={tm.b_fired_t=1..}] run scoreboard players remove @s tm.b_fired_t 1

# Right-click dispatch for Torn Spirit Map + 12 Bending Skill Gems
execute as @a[scores={tm.used_bending=1..}] at @s run function trip_monogatari:ability/dispatch

# Tick active channeled / stance abilities
execute as @a[scores={tm.b_charge=1..}] at @s run function trip_monogatari:ability/fire/dragons_breath_tick
execute as @a[scores={tm.b_shield_t=1..}] at @s run function trip_monogatari:ability/air/air_shield_tick
execute as @a[scores={tm.b_wshield_t=1..}] at @s run function trip_monogatari:ability/water/water_shield_tick

# Tick virtual projectiles & temporary Earth blocks/visuals
execute as @e[type=minecraft:marker,tag=tm.bending_proj] at @s run function trip_monogatari:ability/projectile/tick
execute as @e[type=minecraft:marker,tag=tm.temp_block] at @s run function trip_monogatari:ability/temporary/block_restore
execute as @e[type=minecraft:block_display,tag=tm.temp_vfx] at @s run function trip_monogatari:ability/temporary/entity_cleanup
