# Strip all previous race modifiers & tags
attribute @s minecraft:step_height modifier remove trip_monogatari:race_step
attribute @s minecraft:fall_damage_multiplier modifier remove trip_monogatari:race_fall
attribute @s minecraft:block_break_speed modifier remove trip_monogatari:race_mine
attribute @s minecraft:explosion_knockback_resistance modifier remove trip_monogatari:race_blast
attribute @s minecraft:burning_time modifier remove trip_monogatari:race_burn
attribute @s minecraft:water_movement_efficiency modifier remove trip_monogatari:race_swim
attribute @s minecraft:oxygen_bonus modifier remove trip_monogatari:race_oxy
attribute @s minecraft:movement_speed modifier remove trip_monogatari:race_beast_spd
tag @s remove tm.race.elf
tag @s remove tm.race.dwarf
tag @s remove tm.race.human
tag @s remove tm.race.demon
tag @s remove tm.race.celestial
tag @s remove tm.race.merfolk
tag @s remove tm.race.dragonkin
tag @s remove tm.race.beastkin
execute if score @s tm.race_id matches 1 run tag @s add tm.race.elf
execute if score @s tm.race_id matches 1 run attribute @s minecraft:step_height modifier add trip_monogatari:race_step 0.5 add_value
execute if score @s tm.race_id matches 1 run attribute @s minecraft:fall_damage_multiplier modifier add trip_monogatari:race_fall -0.20 add_value
execute if score @s tm.race_id matches 2 run tag @s add tm.race.dwarf
execute if score @s tm.race_id matches 2 run attribute @s minecraft:block_break_speed modifier add trip_monogatari:race_mine 0.10 add_multiplied_base
execute if score @s tm.race_id matches 2 run attribute @s minecraft:explosion_knockback_resistance modifier add trip_monogatari:race_blast 0.15 add_value
execute if score @s tm.race_id matches 3 run tag @s add tm.race.human
execute if score @s tm.race_id matches 4 run tag @s add tm.race.demon
execute if score @s tm.race_id matches 4 run attribute @s minecraft:burning_time modifier add trip_monogatari:race_burn -0.25 add_multiplied_base
execute if score @s tm.race_id matches 5 run tag @s add tm.race.celestial
execute if score @s tm.race_id matches 6 run tag @s add tm.race.merfolk
execute if score @s tm.race_id matches 6 run attribute @s minecraft:water_movement_efficiency modifier add trip_monogatari:race_swim 0.20 add_value
execute if score @s tm.race_id matches 6 run attribute @s minecraft:oxygen_bonus modifier add trip_monogatari:race_oxy 0.18 add_value
execute if score @s tm.race_id matches 7 run tag @s add tm.race.dragonkin
execute if score @s tm.race_id matches 7 run attribute @s minecraft:burning_time modifier add trip_monogatari:race_burn -0.15 add_multiplied_base
execute if score @s tm.race_id matches 8 run tag @s add tm.race.beastkin
