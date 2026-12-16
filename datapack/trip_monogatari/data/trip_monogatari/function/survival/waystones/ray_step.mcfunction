execute if score #ws_found tm.misc matches 1 run return 0
execute if block ~ ~ ~ minecraft:lodestone run function trip_monogatari:survival/waystones/anchor_here
execute if score #ws_found tm.misc matches 1 run return 0
execute if entity @e[type=minecraft:marker,tag=tm.waystone_node,distance=..0.65] at @n[type=minecraft:marker,tag=tm.waystone_node,distance=..0.65] if block ~ ~ ~ minecraft:lodestone run function trip_monogatari:survival/waystones/anchor_here
execute if score #ws_found tm.misc matches 1 run return 0
scoreboard players add #ws_ray tm.misc 1
execute if score #ws_ray tm.misc matches ..24 positioned ^ ^ ^0.25 run function trip_monogatari:survival/waystones/ray_step
