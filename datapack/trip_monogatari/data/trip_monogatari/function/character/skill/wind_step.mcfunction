execute unless score #steps tm.misc matches 1.. run return 0
execute positioned ^ ^ ^1.0 unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:water run return 0
execute positioned ^ ^ ^1.0 unless block ~ ~1 ~ #minecraft:air unless block ~ ~1 ~ minecraft:water run return 0
execute positioned ^ ^ ^1.0 run tp @s ~ ~ ~
execute positioned ^ ^ ^1.0 run particle minecraft:cloud ~ ~0.5 ~ 0.25 0.2 0.25 0.03 6
execute positioned ^ ^ ^1.0 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..2.0] at @s run damage @s 2.5 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
scoreboard players remove #steps tm.misc 1
execute positioned ^ ^ ^1.0 run function trip_monogatari:character/skill/wind_step
