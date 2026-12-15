execute unless score #steps tm.misc matches 1.. run return 0
execute unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:water run return 0
particle minecraft:end_rod ~ ~ ~ 0.08 0.08 0.08 0.01 3
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.holy_hit,tag=!trip_boss,type=!player,type=!#minecraft:undead,distance=..1.5] at @s run damage @s 7.0 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.holy_hit,tag=!trip_boss,type=#minecraft:undead,distance=..1.5] at @s run damage @s 8.4 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.holy_hit,tag=trip_boss,distance=..1.5] at @s run damage @s 3.5 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
tag @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,distance=..1.5] add tm.holy_hit
scoreboard players remove #steps tm.misc 1
execute positioned ^ ^ ^1.0 run function trip_monogatari:character/skill/light_ray
