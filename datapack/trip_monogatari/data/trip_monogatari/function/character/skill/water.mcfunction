scoreboard players set #skill_cd tm.misc 320
playsound minecraft:entity.dolphin.splash player @a[distance=..20] ~ ~ ~ 1.0 1.1
execute positioned ^ ^1.1 ^2.5 run particle minecraft:splash ~ ~ ~ 0.9 0.4 0.9 0.1 35
execute positioned ^ ^1.1 ^4.5 run particle minecraft:bubble_pop ~ ~ ~ 1.1 0.4 1.1 0.08 25
execute positioned ^ ^1.0 ^3.5 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..3.2] at @s run damage @s 5.5 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
execute positioned ^ ^1.0 ^3.5 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..3.2] run effect give @s minecraft:slowness 3 0 true
execute positioned ^ ^1.0 ^3.5 as @e[type=!#trip_monogatari:invalid_targets,tag=trip_boss,distance=..3.2] at @s run damage @s 2.75 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
