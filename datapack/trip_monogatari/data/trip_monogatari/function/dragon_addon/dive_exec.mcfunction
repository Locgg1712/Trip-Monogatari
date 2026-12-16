execute unless entity @e[type=minecraft:ender_dragon,distance=0..300] run kill @e[type=minecraft:marker,tag=tm.drg_dive,distance=0..300]
execute unless entity @e[type=minecraft:ender_dragon,distance=0..300] run return 0
execute as @e[type=minecraft:marker,tag=tm.drg_dive,distance=0..300] at @s run function trip_monogatari:dragon_addon/dive_burst
kill @e[type=minecraft:marker,tag=tm.drg_dive,distance=0..300]
