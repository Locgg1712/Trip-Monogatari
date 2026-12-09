# Combo 3/3: Vết Nứt Hư Vô (Void Worm)
scoreboard players set @p[distance=..7] tm.combo 0
tag @s add tm.vortex_center
particle minecraft:portal ~ ~1 ~ 1.8 1.0 1.8 0.2 50 force
particle minecraft:dragon_breath ~ ~1 ~ 1.4 0.6 1.4 0.05 24 force
playsound minecraft:entity.enderman.scream player @a[distance=..24] ~ ~ ~ 0.7 1.3
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,tag=!tm.vortex_center,distance=0.5..4.5] at @s facing entity @n[tag=tm.vortex_center] feet run tp @s ^ ^0.15 ^1.1
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run damage @s 5.0 trip_monogatari:rpg_pierce
tag @s remove tm.vortex_center
