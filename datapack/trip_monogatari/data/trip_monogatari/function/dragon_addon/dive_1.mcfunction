# Dive Swoop Burst #1
execute in minecraft:the_end if entity @a[distance=0..300] run function trip_monogatari:dragon_addon/dive_exec
execute in minecraft:the_end if entity @a[distance=0..300] if entity @e[type=minecraft:ender_dragon,distance=0..300] run function trip_monogatari:dragon_addon/dive_lock
