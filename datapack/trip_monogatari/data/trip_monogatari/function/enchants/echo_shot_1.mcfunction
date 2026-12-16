execute if entity @s[type=#trip_monogatari:invalid_targets] run return 0
execute if score @p[distance=..64] tm.ench_echo_cd matches 1.. run return 0
scoreboard players set @p[distance=..64] tm.ench_echo_cd 3
particle minecraft:sonic_boom ~ ~1.0 ~ 0 0 0 0 1 force @a[distance=..48]
particle minecraft:sculk_soul ~ ~1.0 ~ 0.8 0.5 0.8 0.04 10 force @a[distance=..48]
playsound minecraft:block.sculk_shrieker.shriek player @a[distance=..32] ~ ~ ~ 0.5 1.5
execute as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,distance=..3.5] run damage @s 3 minecraft:magic
