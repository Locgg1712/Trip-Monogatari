execute if entity @s[type=#trip_monogatari:invalid_targets] run return 0
execute if score @p[distance=..64] tm.ench_storm_cd matches 1.. run return 0
scoreboard players set @p[distance=..64] tm.ench_storm_cd 4
summon minecraft:lightning_bolt ~ ~ ~
particle minecraft:electric_spark ~ ~1.0 ~ 0.5 0.6 0.5 0.1 12 force @a[distance=..48]
