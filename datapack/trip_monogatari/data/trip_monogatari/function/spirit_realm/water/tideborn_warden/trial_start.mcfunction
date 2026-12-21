# Start or Resume The Trial of Adaptation (Thử Thách Thích Nghi) from player's saved checkpoint (tm.trial_cp 0..4)
execute if score @s tm.elem_water_state matches 5.. run return run dialog show @s trip_monogatari:sentinel_water_confirmed
execute unless entity @n[type=minecraft:marker,tag=tm.court.water,distance=..36] run return run tellraw @s {"text":"Chưa tìm thấy sân hộ vệ. Hãy đến đền mới hoặc chờ khu vực tải xong.","color":"yellow"}
execute unless score @s tm.pid matches 1.. run function trip_monogatari:survival/assign_pid
execute if score @s tm.sr_trial_id matches 2 unless score @s tm.cp_water matches 0..5 run scoreboard players operation @s tm.cp_water = @s tm.trial_cp
execute unless score @s tm.cp_water matches 0..4 run scoreboard players set @s tm.cp_water 0
scoreboard players operation @s tm.trial_cp = @s tm.cp_water
execute unless score @s tm.sr_trial_id matches 2 run scoreboard players set @s tm.trial_fails 0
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
