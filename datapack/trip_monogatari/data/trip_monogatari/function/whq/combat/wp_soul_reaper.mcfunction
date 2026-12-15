execute unless score @s tm.sfrags matches 1.. run return 0
scoreboard players remove @s tm.sfrags 1
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] at @s run damage @s 1.5 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute at @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] run particle minecraft:soul ~ ~1.0 ~ 0.3 0.3 0.3 0.02 6
