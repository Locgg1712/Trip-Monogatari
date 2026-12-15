execute if score #has_ench tm.misc matches 1 run data modify entity @s Item.components."minecraft:enchantments" set from storage trip_monogatari:altar saved_enchants
execute if score #has_name tm.misc matches 1 run data modify entity @s Item.components."minecraft:custom_name" set from storage trip_monogatari:altar saved_name
execute if score #has_dmg tm.misc matches 1 run data modify entity @s Item.components."minecraft:damage" set from storage trip_monogatari:altar saved_dmg
