particle minecraft:reverse_portal ~ ~ ~ 1.5 0.8 1.5 0.08 45
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,tag=!trip_pull_immune,type=!player,distance=..5.0] at @s run damage @s 3.5 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,tag=!trip_pull_immune,type=!player,distance=1.5..5.0] run tp @s ~ ~ ~
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,tag=!trip_pull_immune,type=!player,distance=1.5..5.0] facing ~ ~ ~ positioned as @s run tp @s ^ ^0.2 ^1.8
