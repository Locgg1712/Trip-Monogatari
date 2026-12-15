scoreboard players set #skill_cd tm.misc 280
particle minecraft:flame ~ ~1.0 ~ 1.4 0.5 1.4 0.08 45
playsound minecraft:item.firecharge.use player @a[distance=..20] ~ ~ ~ 1.0 0.9
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..3.5] at @s run damage @s 7.0 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!trip_boss,type=!player,distance=..3.5] run data modify entity @s Fire set value 60s
execute as @e[type=!#trip_monogatari:invalid_targets,tag=trip_boss,distance=..3.5] at @s run damage @s 3.5 trip_monogatari:rpg_magic by @p[tag=tm.caster_tmp]
