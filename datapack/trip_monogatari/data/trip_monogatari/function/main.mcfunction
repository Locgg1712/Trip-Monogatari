# Global tick counter (20t = 1s; #tick_2s -> 2s; #tick_4s -> 4s; #tick_5s -> 5s)
scoreboard players add #tick tm.clock 1
execute if score #tick tm.clock matches 20.. run scoreboard players set #tick tm.clock 0
execute if score #tick tm.clock matches 0 run scoreboard players add #tick_2s tm.clock 1
execute if score #tick_2s tm.clock matches 2.. run scoreboard players set #tick_2s tm.clock 0
execute if score #tick tm.clock matches 0 run scoreboard players add #tick_4s tm.clock 1
execute if score #tick_4s tm.clock matches 4.. run scoreboard players set #tick_4s tm.clock 0
execute if score #tick tm.clock matches 0 run scoreboard players add #tick_5s tm.clock 1
execute if score #tick_5s tm.clock matches 5.. run scoreboard players set #tick_5s tm.clock 0
scoreboard players add #tick_4t tm.clock 1
execute if score #tick_4t tm.clock matches 4.. run scoreboard players set #tick_4t tm.clock 0

# Modular dispatch
function trip_monogatari:mechanic/main
function trip_monogatari:item/main
function trip_monogatari:entity/main

# Unified single marker loop (all world altars / temporary VFX markers run here)
execute as @e[type=minecraft:marker,tag=tm.marker] at @s run function trip_monogatari:loop/marker/main

# Staggered player & boss clocks
execute as @a at @s run function trip_monogatari:loop/player/main_1t
function trip_monogatari:ability/tick_1t
execute as @a[scores={tm_class=1..}] at @s run function trip_monogatari:classes/handle_trigger
execute as @a[scores={tm_fish=1..}] at @s run function trip_monogatari:fishing_v2/handle_trigger
execute as @a[scores={tm_compass=1..}] at @s run function trip_monogatari:mod_wave2/compass/handle_trigger
execute as @a[scores={tm_titles=1..}] at @s run function trip_monogatari:mod_wave2/titles/handle_trigger
function trip_monogatari:fishing_v2/tick_2t
execute if score #tick_4t tm.clock matches 0 run function trip_monogatari:whq/combat/tick_4t
execute if score #dp_t2 tm.dp_t2 matches 0 run function trip_monogatari:mod_wave1/tick_2t
execute if score #tick tm.clock matches 0 run execute as @a at @s run function trip_monogatari:loop/player/main_1s
execute if score #tick tm.clock matches 0 run function trip_monogatari:whq/combat/tick_global_1s
execute if score #tick tm.clock matches 0 run function trip_monogatari:boss_system/dummy/tick_1s
execute if score #tick tm.clock matches 0 run function trip_monogatari:boss_engine/tick_1s
function trip_monogatari:dp_boss/tick
execute if score #tick tm.clock matches 0 run function trip_monogatari:dragon_addon/tick_1s
execute if score #tick tm.clock matches 0 run function trip_monogatari:enchants/tick_1s
execute if score #tick tm.clock matches 0 run function trip_monogatari:spirit_realm/tick_1s
execute if score #tick tm.clock matches 0 run function trip_monogatari:classes/tick_1s
execute if score #tick tm.clock matches 0 run function trip_monogatari:fishing_v2/tick_1s
execute if score #tick tm.clock matches 0 run function trip_monogatari:mod_wave1/tick_1s
execute if score #tick tm.clock matches 0 run function trip_monogatari:mod_wave2/tick_1s
execute if score #tick tm.clock matches 0 if score #tick_2s tm.clock matches 0 run function trip_monogatari:mod_wave2/tick_2s
execute if score #tick tm.clock matches 0 if score #tick_5s tm.clock matches 0 run function trip_monogatari:boss_system/scaling/tick_5s
