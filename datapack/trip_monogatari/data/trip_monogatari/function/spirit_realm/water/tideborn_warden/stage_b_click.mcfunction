execute if score #nid tm.sr_node_id matches 1 run scoreboard players add @s tm.tr_w_m1 1
execute if score #nid tm.sr_node_id matches 2 run scoreboard players add @s tm.tr_w_m2 1
execute if score #nid tm.sr_node_id matches 3 run scoreboard players add @s tm.tr_w_m3 1
execute if score #nid tm.sr_node_id matches 4 run scoreboard players add @s tm.tr_w_m4 1
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.8 1.25
scoreboard players set @s tm.sr_trial_prog 0
execute if score @s tm.tr_w_m1 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1
execute if score @s tm.tr_w_m2 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1
execute if score @s tm.tr_w_m3 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1
execute if score @s tm.tr_w_m4 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1
title @s actionbar [{"text":"🪞 Bốn Mặt Gương Trăng Hội Tụ: ","color":"aqua","bold":true},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/4 Gương Khớp","color":"white"}]
execute if score @s tm.sr_trial_prog matches 4.. run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_b_done
