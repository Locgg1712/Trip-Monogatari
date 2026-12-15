execute unless score @s tm.pid matches 1.. run function trip_monogatari:survival/assign_pid
execute if score @s tm_curios matches 1 run dialog show @s trip_monogatari:curios
execute if score @s tm_curios matches 10 run function trip_monogatari:curios/equip_held
execute if score @s tm_curios matches 21 run function trip_monogatari:curios/unequip_slot {slot:"head",obj:"tm.cur_head"}
execute if score @s tm_curios matches 22 run function trip_monogatari:curios/unequip_slot {slot:"necklace",obj:"tm.cur_necklace"}
execute if score @s tm_curios matches 23 run function trip_monogatari:curios/unequip_slot {slot:"ring",obj:"tm.cur_ring"}
execute if score @s tm_curios matches 24 run function trip_monogatari:curios/unequip_slot {slot:"belt",obj:"tm.cur_belt"}
execute if score @s tm_curios matches 25 run function trip_monogatari:curios/unequip_slot {slot:"hands",obj:"tm.cur_hands"}
execute if score @s tm_curios matches 26 run function trip_monogatari:curios/unequip_slot {slot:"boots",obj:"tm.cur_boots"}
execute if score @s tm_curios matches 30 run function trip_monogatari:curios/show_equipped
execute if score @s tm_curios matches 40 run function trip_monogatari:curios/recalc_stats
scoreboard players set @s tm_curios 0
scoreboard players enable @s tm_curios
