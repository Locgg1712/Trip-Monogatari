execute if score @s tm.ench_lava_cd matches 1.. run return 0
scoreboard players set #near_lava tm.ench_tmp 0
execute if block ~ ~-1 ~ minecraft:lava run scoreboard players set #near_lava tm.ench_tmp 1
execute if block ~ ~ ~ minecraft:lava run scoreboard players set #near_lava tm.ench_tmp 1
execute if block ~1 ~-1 ~ minecraft:lava run scoreboard players set #near_lava tm.ench_tmp 1
execute if block ~-1 ~-1 ~ minecraft:lava run scoreboard players set #near_lava tm.ench_tmp 1
execute if block ~ ~-1 ~1 minecraft:lava run scoreboard players set #near_lava tm.ench_tmp 1
execute if block ~ ~-1 ~-1 minecraft:lava run scoreboard players set #near_lava tm.ench_tmp 1
execute unless score #near_lava tm.ench_tmp matches 1 run return 0
scoreboard players set @s tm.ench_lava_cd 8
effect give @s minecraft:fire_resistance 6 0 true
particle minecraft:flame ~ ~0.2 ~ 0.35 0.1 0.35 0.02 8 force @a[distance=..24]
playsound minecraft:block.lava.extinguish player @s ~ ~ ~ 0.45 1.4
