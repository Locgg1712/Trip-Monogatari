scoreboard players add @s tm.echo_stk 1
scoreboard players set #max_stk tm.misc 4
execute if predicate trip_monogatari:whq/full_warden run scoreboard players set #max_stk tm.misc 3
execute unless score @s tm.echo_stk >= #max_stk tm.misc run return 0
execute if score #now tm.misc < @s tm.echo_cd run return 0
scoreboard players set @s tm.echo_stk 0
scoreboard players operation @s tm.echo_cd = #now tm.misc
scoreboard players add @s tm.echo_cd 140
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] at @s run damage @s 2.5 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute at @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] run particle minecraft:sonic_boom ~ ~1.0 ~ 0 0 0 0 1
playsound minecraft:block.sculk_shrieker.shriek player @a[distance=..16] ~ ~ ~ 0.55 1.5
