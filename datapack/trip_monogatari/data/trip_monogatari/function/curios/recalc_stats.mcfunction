# Clear all previous Curios attribute modifiers
attribute @s minecraft:max_health modifier remove trip_monogatari:curios_hp
attribute @s minecraft:attack_damage modifier remove trip_monogatari:curios_dmg
attribute @s minecraft:armor modifier remove trip_monogatari:curios_armor
attribute @s minecraft:movement_speed modifier remove trip_monogatari:curios_spd
attribute @s minecraft:luck modifier remove trip_monogatari:curios_luck
attribute @s minecraft:entity_interaction_range modifier remove trip_monogatari:curios_reach
attribute @s minecraft:burning_time modifier remove trip_monogatari:curios_burn
attribute @s minecraft:block_break_speed modifier remove trip_monogatari:curios_mine
attribute @s minecraft:block_interaction_range modifier remove trip_monogatari:curios_breach
attribute @s minecraft:oxygen_bonus modifier remove trip_monogatari:curios_oxy
attribute @s minecraft:water_movement_efficiency modifier remove trip_monogatari:curios_swim
attribute @s minecraft:gravity modifier remove trip_monogatari:curios_grav
attribute @s minecraft:safe_fall_distance modifier remove trip_monogatari:curios_fall
attribute @s minecraft:armor_toughness modifier remove trip_monogatari:curios_tough
attribute @s minecraft:jump_strength modifier remove trip_monogatari:curios_jump
attribute @s minecraft:attack_speed modifier remove trip_monogatari:curios_aspd
attribute @s minecraft:step_height modifier remove trip_monogatari:curios_step
attribute @s minecraft:knockback_resistance modifier remove trip_monogatari:curios_kb
# Reset accumulators (×100 fixed-point)
scoreboard players set #c_hp tm.misc 0
scoreboard players set #c_dmg tm.misc 0
scoreboard players set #c_arm tm.misc 0
scoreboard players set #c_spd tm.misc 0
scoreboard players set #c_lck tm.misc 0
scoreboard players set #c_rch tm.misc 0
execute if score @s tm.cur_head matches 1 run scoreboard players add #c_hp tm.misc 400
execute if score @s tm.cur_head matches 1 run scoreboard players add #c_arm tm.misc 300
execute if score @s tm.cur_head matches 2 run scoreboard players add #c_dmg tm.misc 100
execute if score @s tm.cur_head matches 2 run attribute @s minecraft:burning_time modifier add trip_monogatari:curios_burn -0.5 add_multiplied_base
execute if score @s tm.cur_head matches 3 run scoreboard players add #c_hp tm.misc 200
execute if score @s tm.cur_head matches 3 run scoreboard players add #c_lck tm.misc 150
execute if score @s tm.cur_head matches 4 run attribute @s minecraft:block_break_speed modifier add trip_monogatari:curios_mine 0.25 add_multiplied_base
execute if score @s tm.cur_head matches 4 run attribute @s minecraft:block_interaction_range modifier add trip_monogatari:curios_breach 1.0 add_value
execute if score @s tm.cur_head matches 5 run attribute @s minecraft:oxygen_bonus modifier add trip_monogatari:curios_oxy 6.0 add_value
execute if score @s tm.cur_head matches 5 run attribute @s minecraft:water_movement_efficiency modifier add trip_monogatari:curios_swim 0.4 add_value
execute if score @s tm.cur_head matches 6 run attribute @s minecraft:gravity modifier add trip_monogatari:curios_grav -0.15 add_multiplied_base
execute if score @s tm.cur_head matches 6 run attribute @s minecraft:safe_fall_distance modifier add trip_monogatari:curios_fall 5.0 add_value
execute if score @s tm.cur_necklace matches 7 run scoreboard players add #c_hp tm.misc 400
execute if score @s tm.cur_necklace matches 8 run attribute @s minecraft:armor_toughness modifier add trip_monogatari:curios_tough 2.0 add_value
execute if score @s tm.cur_necklace matches 8 run attribute @s minecraft:burning_time modifier add trip_monogatari:curios_burn -0.6 add_multiplied_base
execute if score @s tm.cur_necklace matches 9 run scoreboard players add #c_lck tm.misc 200
execute if score @s tm.cur_ring matches 10 run scoreboard players add #c_hp tm.misc 200
execute if score @s tm.cur_ring matches 10 run scoreboard players add #c_dmg tm.misc 80
execute if score @s tm.cur_ring matches 11 run scoreboard players add #c_spd tm.misc 6
execute if score @s tm.cur_ring matches 11 run scoreboard players add #c_rch tm.misc 45
execute if score @s tm.cur_belt matches 12 run attribute @s minecraft:jump_strength modifier add trip_monogatari:curios_jump 0.22 add_multiplied_base
execute if score @s tm.cur_belt matches 12 run attribute @s minecraft:safe_fall_distance modifier add trip_monogatari:curios_fall 4.0 add_value
execute if score @s tm.cur_hands matches 13 run scoreboard players add #c_dmg tm.misc 120
execute if score @s tm.cur_hands matches 13 run attribute @s minecraft:attack_speed modifier add trip_monogatari:curios_aspd 0.08 add_multiplied_base
execute if score @s tm.cur_hands matches 14 run attribute @s minecraft:block_break_speed modifier add trip_monogatari:curios_mine 0.35 add_multiplied_base
execute if score @s tm.cur_boots matches 15 run scoreboard players add #c_spd tm.misc 12
execute if score @s tm.cur_boots matches 15 run attribute @s minecraft:step_height modifier add trip_monogatari:curios_step 0.5 add_value
execute if score @s tm.cur_boots matches 16 run scoreboard players add #c_arm tm.misc 200
execute if score @s tm.cur_boots matches 16 run attribute @s minecraft:knockback_resistance modifier add trip_monogatari:curios_kb 0.35 add_value
execute if score @s tm.cur_necklace matches 17 run attribute @s minecraft:oxygen_bonus modifier add trip_monogatari:curios_oxy 4.0 add_value
execute if score @s tm.cur_necklace matches 17 run attribute @s minecraft:water_movement_efficiency modifier add trip_monogatari:curios_swim 0.35 add_value
execute if score @s tm.cur_necklace matches 17 run attribute @s minecraft:armor_toughness modifier add trip_monogatari:curios_tough 2.0 add_value
execute if score @s tm.cur_ring matches 18 run scoreboard players add #c_dmg tm.misc 100
execute if score @s tm.cur_necklace matches 19 run scoreboard players add #c_lck tm.misc 150
execute if score @s tm.cur_necklace matches 19 run scoreboard players add #c_rch tm.misc 40
execute if score @s tm.cur_belt matches 20 run scoreboard players add #c_hp tm.misc 200
execute if score @s tm.cur_belt matches 20 run scoreboard players add #c_arm tm.misc 100
execute if score @s tm.cur_ring matches 21 run scoreboard players add #c_dmg tm.misc 100
execute if score @s tm.cur_ring matches 21 run scoreboard players add #c_arm tm.misc 100
execute if score #c_arm tm.misc matches 601.. run scoreboard players set #c_arm tm.misc 600
execute if score #c_spd tm.misc matches 21.. run scoreboard players set #c_spd tm.misc 20
execute if score #c_lck tm.misc matches 401.. run scoreboard players set #c_lck tm.misc 400
execute if score #c_rch tm.misc matches 51.. run scoreboard players set #c_rch tm.misc 50
data modify storage trip_monogatari:temp cur_stats set value {hp:0.0d,dmg:0.0d,arm:0.0d,spd:0.0d,lck:0.0d,rch:0.0d}
execute store result storage trip_monogatari:temp cur_stats.hp double 0.01 run scoreboard players get #c_hp tm.misc
execute store result storage trip_monogatari:temp cur_stats.dmg double 0.01 run scoreboard players get #c_dmg tm.misc
execute store result storage trip_monogatari:temp cur_stats.arm double 0.01 run scoreboard players get #c_arm tm.misc
execute store result storage trip_monogatari:temp cur_stats.spd double 0.01 run scoreboard players get #c_spd tm.misc
execute store result storage trip_monogatari:temp cur_stats.lck double 0.01 run scoreboard players get #c_lck tm.misc
execute store result storage trip_monogatari:temp cur_stats.rch double 0.01 run scoreboard players get #c_rch tm.misc
function trip_monogatari:curios/apply_stats_macro with storage trip_monogatari:temp cur_stats
execute if score @s tm.cur_hands matches 22 run tag @s add tm.curio.ironclad_gauntlets
execute unless score @s tm.cur_hands matches 22 if entity @s[tag=tm.curio.ironclad_gauntlets] run scoreboard players set @s tm.ic_stacks 0
execute unless score @s tm.cur_hands matches 22 run tag @s remove tm.curio.ironclad_gauntlets
