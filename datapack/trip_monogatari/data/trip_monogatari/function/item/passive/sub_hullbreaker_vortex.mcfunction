# Combo 3/3: Xoáy Nước Áp Suất (Hullbreaker)
scoreboard players set @p[distance=..7] tm.combo 0
tag @s add tm.vortex_center
particle minecraft:bubble_pop ~ ~1 ~ 2.0 0.8 2.0 0.1 40 force
particle minecraft:splash ~ ~1 ~ 2.0 0.8 2.0 0.2 35 force
playsound minecraft:entity.elder_guardian.curse player @a[distance=..20] ~ ~ ~ 0.55 1.3
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,tag=!tm.vortex_center,distance=0.5..4.5] at @s facing entity @n[tag=tm.vortex_center] feet run tp @s ^ ^0.1 ^1.0
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run effect give @s minecraft:slowness 3 2 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run damage @s 5.0 trip_monogatari:rpg_magic
effect give @p[distance=..7] minecraft:dolphins_grace 4 0 true
tag @s remove tm.vortex_center
