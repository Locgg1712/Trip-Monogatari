# 1-tick player handler (keep ultra-light!)
execute if predicate trip_monogatari:dim/is_nether if items entity @s weapon.mainhand minecraft:fishing_rod[minecraft:custom_data~{"trip_monogatari:is_lava_rod":true}] run function trip_monogatari:fishing/scan_lava_bobber
execute if score @s tm.used_stick matches 1.. run function trip_monogatari:item/active/dispatch
