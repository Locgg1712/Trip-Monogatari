# Start or Resume The Trial of Adaptation (Thử Thách Thích Nghi) from player's saved checkpoint (tm.trial_cp 0..4)
execute if score @s tm.elem_water_state matches 5.. run return run dialog show @s trip_monogatari:sentinel_water_confirmed
scoreboard players set @s tm.elem_water_state 4
scoreboard players set @s tm.sr_trial_id 2
execute unless score @s tm.trial_cp matches 0..4 run scoreboard players set @s tm.trial_cp 0
execute store result score @s tm.sr_chk_x run data get entity @s Pos[0] 1
execute store result score @s tm.sr_chk_y run data get entity @s Pos[1] 1
execute store result score @s tm.sr_chk_z run data get entity @s Pos[2] 1
execute if score @s tm.trial_cp matches 0 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_a_start
execute if score @s tm.trial_cp matches 1 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_b_start
execute if score @s tm.trial_cp matches 2 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_c_start
execute if score @s tm.trial_cp matches 3 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_d_start
execute if score @s tm.trial_cp matches 4 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_e_start
