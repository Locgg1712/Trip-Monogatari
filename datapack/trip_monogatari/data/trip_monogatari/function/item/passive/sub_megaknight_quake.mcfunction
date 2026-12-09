# Combo 3/3: Liên Hoàn Địa Chấn (Mega Knight)
scoreboard players set @p[distance=..7] tm.combo 0
particle minecraft:crit ~ ~0.6 ~ 2.0 0.4 2.0 0.2 35 force
playsound minecraft:entity.iron_golem.damage player @a[distance=..20] ~ ~ ~ 0.9 0.7
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.0] run effect give @s minecraft:slowness 3 1 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.0] run damage @s 3.5 trip_monogatari:rpg_magic
effect give @p[distance=..7] minecraft:resistance 2 0 true
