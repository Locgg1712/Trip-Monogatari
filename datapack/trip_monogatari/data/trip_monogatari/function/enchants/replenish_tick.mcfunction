# Auto-replant mature crops broken with a Replenish hoe (zero loot table overrides)
execute if score @s tm.ench_crop_w matches 1.. run function trip_monogatari:enchants/replant_wheat
execute if score @s tm.ench_crop_c matches 1.. run function trip_monogatari:enchants/replant_carrots
execute if score @s tm.ench_crop_p matches 1.. run function trip_monogatari:enchants/replant_potatoes
execute if score @s tm.ench_crop_b matches 1.. run function trip_monogatari:enchants/replant_beetroots
execute if score @s tm.ench_crop_n matches 1.. run function trip_monogatari:enchants/replant_nether_wart
