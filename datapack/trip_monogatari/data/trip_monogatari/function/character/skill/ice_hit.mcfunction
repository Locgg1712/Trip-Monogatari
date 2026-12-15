scoreboard players set #hit_found tm.misc 1
particle minecraft:snowflake ~ ~0.8 ~ 0.5 0.5 0.5 0.05 25
execute as @n[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..2.0] at @s run damage @s 7.5 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
execute as @n[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..2.0] run effect give @s minecraft:slowness 3 1 true
execute as @n[type=!#trip_monogatari:invalid_targets,tag=trip_boss,distance=..2.0] at @s run damage @s 3.75 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
