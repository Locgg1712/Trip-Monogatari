scoreboard players enable @s tm_dialog
execute if score #fast_leaf_decay tm.cfg matches 1 if score @s tm.fld_cd matches 1.. run scoreboard players remove @s tm.fld_cd 1
execute if score #fast_leaf_decay tm.cfg matches 1 unless score @s tm.fld_cd matches 1.. if items entity @s weapon.mainhand #minecraft:axes run function trip_monogatari:mechanic/fast_leaf_decay/sweep_around
execute if score #end_remastered tm.cfg matches 1 if items entity @s weapon.mainhand minecraft:echo_shard[minecraft:custom_data~{"trip_monogatari:is_end_eye":true}] run function trip_monogatari:end_remastered/portal/scan_nearby
execute if items entity @s weapon.mainhand minecraft:fishing_rod[minecraft:custom_data~{"trip_monogatari:is_lava_rod":true}] run function trip_monogatari:fishing/tick_lava_rod
execute if entity @e[type=item,distance=..6] run function trip_monogatari:altar/scan_core_nearby
