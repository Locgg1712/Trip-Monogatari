execute if score #now tm.misc < @s tm.wblade_cd run return 0
execute store result score #roll tm.misc run random value 1..100
execute unless score #roll tm.misc matches ..15 run return 0
scoreboard players operation @s tm.wblade_cd = #now tm.misc
scoreboard players add @s tm.wblade_cd 160
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] at @s run damage @s 1.0 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] run effect give @s minecraft:weakness 3 0 true
execute at @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] run particle minecraft:smoke ~ ~1.0 ~ 0.3 0.3 0.3 0.02 8
