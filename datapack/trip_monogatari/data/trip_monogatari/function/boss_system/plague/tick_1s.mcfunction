execute unless score @s tm.plague matches 1.. run return 0
execute store result score #now tm.misc run time query gametime
execute if score #now tm.misc >= @s tm.plague_exp run scoreboard players set @s tm.plague 0
execute if entity @e[type=minecraft:shulker,tag=trip_purify_beacon,distance=..3.5] run function trip_monogatari:boss_system/plague/cleanse
execute if score @s tm.plague matches 1..2 run effect give @s minecraft:poison 2 0 true
execute if score @s tm.plague matches 3..4 run effect give @s minecraft:poison 2 1 true
execute if score @s tm.plague matches 5.. run effect give @s minecraft:weakness 3 0 true
execute if score @s tm.plague matches 5.. run effect give @s minecraft:wither 3 0 true
