scoreboard players add #rstep tm.ench_tmp 1
execute if block ~ ~ ~ minecraft:wheat[age=7] run function trip_monogatari:enchants/harvest_wheat
execute if block ~ ~ ~ minecraft:carrots[age=7] run function trip_monogatari:enchants/harvest_carrots
execute if block ~ ~ ~ minecraft:potatoes[age=7] run function trip_monogatari:enchants/harvest_potatoes
execute if block ~ ~ ~ minecraft:beetroots[age=3] run function trip_monogatari:enchants/harvest_beetroots
execute if block ~ ~ ~ minecraft:nether_wart[age=3] run function trip_monogatari:enchants/harvest_nether_wart
execute if score #rstep tm.ench_tmp matches ..9 if block ~ ~ ~ minecraft:air positioned ^ ^ ^0.5 run function trip_monogatari:enchants/replenish_ray
