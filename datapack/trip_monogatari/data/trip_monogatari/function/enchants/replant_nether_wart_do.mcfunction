setblock ~ ~ ~ minecraft:nether_wart[age=0]
execute store result score #cnt tm.ench_tmp run data get entity @s Item.count
scoreboard players remove #cnt tm.ench_tmp 1
execute if score #cnt tm.ench_tmp matches ..0 run kill @s
execute if score #cnt tm.ench_tmp matches 1.. store result entity @s Item.count byte 1 run scoreboard players get #cnt tm.ench_tmp
particle minecraft:happy_villager ~ ~0.3 ~ 0.25 0.2 0.25 0 6 force @a[distance=..24]
playsound minecraft:item.crop.plant block @a[distance=..16] ~ ~ ~ 0.8 1.0
