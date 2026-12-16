scoreboard players set @s tm.ench_crop_n 0
execute as @n[type=minecraft:item,distance=..6] if items entity @s contents minecraft:nether_wart at @s if block ~ ~-1 ~ minecraft:soul_sand if block ~ ~ ~ minecraft:air run function trip_monogatari:enchants/replant_nether_wart_do
