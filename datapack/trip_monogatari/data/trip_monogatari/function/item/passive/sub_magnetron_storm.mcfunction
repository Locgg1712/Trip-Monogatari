scoreboard players set @p[distance=..7] tm.combo 0
execute store result score @p[distance=..7] tm.wp_cd run time query gametime
tag @s add tm.vortex_center
particle minecraft:electric_spark ~ ~1 ~ 1.8 0.9 1.8 0.18 36 force
playsound minecraft:entity.lightning_bolt.thunder player @a[distance=..24] ~ ~ ~ 0.7 1.35
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,tag=!tm.vortex_center,distance=0.5..4.0] at @s facing entity @n[tag=tm.vortex_center] feet run tp @s ^ ^0.1 ^0.95
summon minecraft:lightning_bolt ~ ~ ~
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..3.5] run damage @s 4.0 trip_monogatari:rpg_magic
tag @s remove tm.vortex_center
