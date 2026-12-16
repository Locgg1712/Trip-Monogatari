scoreboard players set #ws_found tm.misc 0
scoreboard players set #ws_ray tm.misc 0
execute anchored eyes positioned ^ ^ ^0.25 run function trip_monogatari:survival/waystones/ray_step
execute if score #ws_found tm.misc matches 0 align xyz run function trip_monogatari:survival/waystones/fallback_nearby
execute if score #ws_found tm.misc matches 0 if entity @e[type=minecraft:marker,tag=tm.waystone_node,distance=..5.5] at @n[type=minecraft:marker,tag=tm.waystone_node,distance=..5.5] if block ~ ~ ~ minecraft:lodestone run function trip_monogatari:survival/waystones/anchor_here
