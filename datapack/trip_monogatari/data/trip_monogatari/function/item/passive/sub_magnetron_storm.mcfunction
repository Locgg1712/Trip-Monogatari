# Combo 3/3: Từ Trường Lôi Đình (Magnetron)
scoreboard players set @p[distance=..7] tm.combo 0
tag @s add tm.vortex_center
particle minecraft:electric_spark ~ ~1 ~ 2.0 1.0 2.0 0.2 42 force
playsound minecraft:entity.lightning_bolt.thunder player @a[distance=..24] ~ ~ ~ 0.7 1.3
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,tag=!tm.vortex_center,distance=0.5..4.5] at @s facing entity @n[tag=tm.vortex_center] feet run tp @s ^ ^0.1 ^1.0
summon minecraft:lightning_bolt ~ ~ ~
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run damage @s 4.5 trip_monogatari:rpg_magic
tag @s remove tm.vortex_center
