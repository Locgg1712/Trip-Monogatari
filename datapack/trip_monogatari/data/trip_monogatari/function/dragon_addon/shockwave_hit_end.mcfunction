execute if entity @e[type=minecraft:ender_dragon,distance=0..300] as @e[type=minecraft:marker,tag=tm.drg_shock,distance=0..300] at @s run function trip_monogatari:dragon_addon/shockwave_r14_ring
kill @e[type=minecraft:marker,tag=tm.drg_shock,distance=0..300]
