scoreboard players set #hit_found tm.misc 1
summon minecraft:lightning_bolt ~ ~ ~ {effect:1b}
execute as @n[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..2.0] at @s run damage @s 8.5 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
execute as @n[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..2.0] run effect give @s minecraft:slowness 1 2 true
execute as @n[type=!#trip_monogatari:invalid_targets,tag=trip_boss,distance=..2.0] at @s run damage @s 4.25 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
