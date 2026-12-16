# Zero-conflict item transform for raw iron/gold/copper drops within 6b
execute as @e[type=minecraft:item,distance=..6,tag=!tm.no_smelt] if items entity @s contents minecraft:raw_iron at @s run function trip_monogatari:enchants/smelt_iron
execute as @e[type=minecraft:item,distance=..6,tag=!tm.no_smelt] if items entity @s contents minecraft:raw_gold at @s run function trip_monogatari:enchants/smelt_gold
execute as @e[type=minecraft:item,distance=..6,tag=!tm.no_smelt] if items entity @s contents minecraft:raw_copper at @s run function trip_monogatari:enchants/smelt_copper
