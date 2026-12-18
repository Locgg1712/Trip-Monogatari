execute if score #nid tm.sr_node_id matches 1 run scoreboard players set @s tm.tr_e_r1 1
execute if score #nid tm.sr_node_id matches 2 run scoreboard players set @s tm.tr_e_r2 1
execute if score #nid tm.sr_node_id matches 3 run scoreboard players set @s tm.tr_e_r3 1
execute if score #nid tm.sr_node_id matches 4 run scoreboard players set @s tm.tr_e_r4 1
execute if score #nid tm.sr_node_id matches 5 run scoreboard players set @s tm.tr_e_r5 1
execute if score #nid tm.sr_node_id matches 6 run scoreboard players set @s tm.tr_e_r6 1
playsound minecraft:block.moss.place player @s ~ ~ ~ 0.9 1.2
particle minecraft:happy_villager ~ ~1.2 ~ 0.5 0.5 0.5 0.04 12
scoreboard players set @s tm.sr_trial_prog 0
execute if score @s tm.tr_e_r1 matches 1.. run scoreboard players add @s tm.sr_trial_prog 1
execute if score @s tm.tr_e_r2 matches 1.. run scoreboard players add @s tm.sr_trial_prog 1
execute if score @s tm.tr_e_r3 matches 1.. run scoreboard players add @s tm.sr_trial_prog 1
execute if score @s tm.tr_e_r4 matches 1.. run scoreboard players add @s tm.sr_trial_prog 1
execute if score @s tm.tr_e_r5 matches 1.. run scoreboard players add @s tm.sr_trial_prog 1
execute if score @s tm.tr_e_r6 matches 1.. run scoreboard players add @s tm.sr_trial_prog 1
title @s actionbar [{"text":"🌿 Mạch Rễ Lục Bảo Kết Nối: ","color":"green","bold":true},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"yellow"},{"text":"/6 Nút","color":"white"}]
execute if score @s tm.sr_trial_prog matches 6.. run function trip_monogatari:spirit_realm/earth/rootwarden/stage_b_done
