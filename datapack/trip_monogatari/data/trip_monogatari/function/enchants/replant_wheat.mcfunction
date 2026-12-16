scoreboard players set @s tm.ench_crop_w 0
execute as @n[type=minecraft:item,distance=..6] if items entity @s contents minecraft:wheat_seeds at @s if block ~ ~-1 ~ minecraft:farmland if block ~ ~ ~ minecraft:air run function trip_monogatari:enchants/replant_wheat_do
