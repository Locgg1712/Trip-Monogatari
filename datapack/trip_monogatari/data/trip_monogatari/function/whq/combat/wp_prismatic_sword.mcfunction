scoreboard players add @s tm.pswd_stk 1
execute unless score @s tm.pswd_stk matches 3.. run return 0
execute if score #now tm.misc < @s tm.pswd_cd run return 0
scoreboard players set @s tm.pswd_stk 0
scoreboard players operation @s tm.pswd_cd = #now tm.misc
scoreboard players set #cd_add tm.misc 120
execute if predicate trip_monogatari:whq/full_quartz run scoreboard players set #cd_add tm.misc 108
scoreboard players operation @s tm.pswd_cd += #cd_add tm.misc
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] at @s run damage @s 2.0 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute at @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] run particle minecraft:end_rod ~ ~1.0 ~ 0.35 0.35 0.35 0.03 10
