execute unless entity @e[type=minecraft:ender_dragon,distance=0..300] run return 0
execute as @n[type=minecraft:ender_dragon] at @s if entity @p[gamemode=survival,distance=..96] run function trip_monogatari:dragon_addon/fireball_launch
