# Bounce arrow once when hitting a solid block
execute unless entity @s[type=#minecraft:arrows,tag=!tm.rebounded] run return 0
tag @s add tm.rebounded
data modify entity @s inGround set value 0b
execute store result score #vx tm.ench_tmp run data get entity @s Motion[0] 100
execute store result score #vz tm.ench_tmp run data get entity @s Motion[2] 100
execute store result entity @s Motion[0] double -0.006 run scoreboard players get #vx tm.ench_tmp
data modify entity @s Motion[1] set value 0.45d
execute store result entity @s Motion[2] double -0.006 run scoreboard players get #vz tm.ench_tmp
particle minecraft:crit ~ ~ ~ 0.15 0.15 0.15 0.1 6 force @a[distance=..32]
playsound minecraft:entity.slime.jump_small block @a[distance=..24] ~ ~ ~ 0.7 1.4
