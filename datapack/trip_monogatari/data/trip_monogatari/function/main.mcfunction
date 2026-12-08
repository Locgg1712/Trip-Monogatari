# Global tick counter
scoreboard players add #tick tm.clock 1
execute if score #tick tm.clock matches 20.. run scoreboard players set #tick tm.clock 0

# Modular dispatch
function trip_monogatari:mechanic/main
function trip_monogatari:item/main
function trip_monogatari:entity/main

# Unified single marker loop (all world altars / temporary VFX markers run here)
execute as @e[type=minecraft:marker,tag=tm.marker] at @s run function trip_monogatari:loop/marker/main

# Staggered player clocks
execute as @a at @s run function trip_monogatari:loop/player/main_1t
execute if score #tick tm.clock matches 0 run execute as @a at @s run function trip_monogatari:loop/player/main_1s
