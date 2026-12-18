# Route trial node clicks strictly to the player's active element & stage (1..5)
scoreboard players set #nid tm.sr_node_id 0
execute if entity @e[type=minecraft:interaction,tag=tm.tr_v3,tag=tm.tr_idx_1,distance=..4.5] run scoreboard players set #nid tm.sr_node_id 1
execute if entity @e[type=minecraft:interaction,tag=tm.tr_v3,tag=tm.tr_idx_2,distance=..4.5] run scoreboard players set #nid tm.sr_node_id 2
execute if entity @e[type=minecraft:interaction,tag=tm.tr_v3,tag=tm.tr_idx_3,distance=..4.5] run scoreboard players set #nid tm.sr_node_id 3
execute if entity @e[type=minecraft:interaction,tag=tm.tr_v3,tag=tm.tr_idx_4,distance=..4.5] run scoreboard players set #nid tm.sr_node_id 4
execute if entity @e[type=minecraft:interaction,tag=tm.tr_v3,tag=tm.tr_idx_5,distance=..4.5] run scoreboard players set #nid tm.sr_node_id 5
execute if entity @e[type=minecraft:interaction,tag=tm.tr_v3,tag=tm.tr_idx_6,distance=..4.5] run scoreboard players set #nid tm.sr_node_id 6
execute if score #nid tm.sr_node_id matches 0 run return 0
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 1 run return run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_a_click
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 2 run return run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_b_click
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 3 run return run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_c_click
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 4 run return run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_d_click
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 5 run return run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_e_click
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 1 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_a_click
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 2 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_b_click
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 3 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_c_click
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 4 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_d_click
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 5 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_e_click
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 1 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_a_click
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 2 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_b_click
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 3 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_c_click
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 4 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_d_click
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 5 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_e_click
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 1 run return run function trip_monogatari:spirit_realm/earth/rootwarden/stage_a_click
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 2 run return run function trip_monogatari:spirit_realm/earth/rootwarden/stage_b_click
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 3 run return run function trip_monogatari:spirit_realm/earth/rootwarden/stage_c_click
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 4 run return run function trip_monogatari:spirit_realm/earth/rootwarden/stage_d_click
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 5 run return run function trip_monogatari:spirit_realm/earth/rootwarden/stage_e_click
