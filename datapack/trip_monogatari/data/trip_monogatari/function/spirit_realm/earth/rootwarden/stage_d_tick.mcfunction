scoreboard players add @s tm.trial_phase 1
execute if score @s tm.trial_phase matches 6.. run scoreboard players set @s tm.trial_phase 0
execute if score @s tm.trial_sub matches 1 at @e[type=minecraft:interaction,tag=tm.tr_st_4,tag=tm.tr_idx_1,distance=..22] run particle minecraft:end_rod ~ ~1.5 ~ 0.4 0.6 0.4 0.02 10
execute if score @s tm.trial_sub matches 2 at @e[type=minecraft:interaction,tag=tm.tr_st_4,tag=tm.tr_idx_2,distance=..22] run particle minecraft:end_rod ~ ~1.5 ~ 0.4 0.6 0.4 0.02 10
execute if score @s tm.trial_phase matches 4 run playsound minecraft:entity.ravager.step player @s ~ ~ ~ 0.8 0.7
execute if score @s tm.trial_phase matches 4 run title @s actionbar {"text":"⚠ ĐỊA CHẤN SẮP ĐẾN! CHẠM TRỤ GIA CỐ PHÁT SÁNG NGAY!","color":"gold","bold":true}
execute if score @s tm.trial_phase matches 5 if score @s tm.trial_carry matches 0 run scoreboard players remove @s tm.trial_bal 1
execute if score @s tm.trial_phase matches 5 if score @s tm.trial_carry matches 0 run playsound minecraft:entity.generic.explode player @s ~ ~ ~ 0.4 0.6
execute if score @s tm.trial_phase matches 5 if score @s tm.trial_carry matches 1 run scoreboard players add @s tm.sr_trial_prog 1
execute if score @s tm.trial_phase matches 5 if score @s tm.trial_carry matches 1 run scoreboard players set @s tm.trial_carry 0
execute if score @s tm.trial_phase matches 5 if score @s tm.trial_sub matches 1 run scoreboard players set @s tm.trial_sub 3
execute if score @s tm.trial_phase matches 5 if score @s tm.trial_sub matches 2 run scoreboard players set @s tm.trial_sub 1
execute if score @s tm.trial_phase matches 5 if score @s tm.trial_sub matches 3 run scoreboard players set @s tm.trial_sub 2
execute if score @s tm.trial_bal matches ..0 run scoreboard players set @s tm.trial_bal 3
execute if score @s tm.trial_bal matches ..0 run scoreboard players set @s tm.sr_trial_prog 0
execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/earth/rootwarden/stage_d_done
