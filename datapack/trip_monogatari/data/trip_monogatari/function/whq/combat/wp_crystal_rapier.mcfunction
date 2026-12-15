execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] run effect give @s minecraft:glowing 3 0 true
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] at @s run damage @s 0.75 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
