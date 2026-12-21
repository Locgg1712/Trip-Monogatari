# AIR Stage C (3/5) — The Three Horizons
execute unless entity @n[type=minecraft:marker,tag=tm.court.air,distance=..36] run return run tellraw @s {"text":"Chưa tìm thấy sân hộ vệ. Hãy đến đền mới hoặc chờ khu vực tải xong.","color":"yellow"}
execute positioned ~2 ~ ~3 unless entity @e[type=marker,tag=tm.court.air,distance=..0.1] at @n[type=minecraft:marker,tag=tm.court.air,distance=..36] positioned ~-2 ~ ~-3 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_c_start
function trip_monogatari:spirit_realm/trials/cleanup_player
scoreboard players set @s tm.sr_trial_id 3
scoreboard players set @s tm.sr_trial_stage 3
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.trial_sub 0
scoreboard players set @s tm.trial_phase 0
scoreboard players set @s tm.trial_bal 50
scoreboard players set @s tm.trial_hold 0
scoreboard players set @s tm.trial_carry 0
scoreboard players set @s tm.sr_trial_t 360
title @s title {"text":"Giai Đoạn 3/5","color":"#C8FFF2","bold":true}
title @s subtitle {"text":"The Three Horizons","color":"white"}
tellraw @s [{"text":"[Gale Sentinel — 3/5 The Three Horizons] ","color":"#C8FFF2","bold":true},{"text":"Xoay 3 Thấu Kính Bầu Trời căn thẳng hàng với 3 địa danh tu viện trên chân trời (Đỉnh Bắc, Tháp Đông, Chuông Nam).","color":"white"}]
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.7 1.1
summon minecraft:interaction ~0 ~0 ~5 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_air","tm.tr_st_3","tm.tr_idx_1","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 3
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 3
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 1
summon minecraft:text_display ~0 ~1.7 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_3_1","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🔭 Thấu Kính Đỉnh Bắc",color:"#C8FFF2",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~0 ~0.8 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_3_1","smithed.entity"],item:{id:"minecraft:spyglass",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
summon minecraft:interaction ~5 ~0 ~2 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_air","tm.tr_st_3","tm.tr_idx_2","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 3
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 3
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 2
summon minecraft:text_display ~5 ~1.7 ~2 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_3_2","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🔭 Thấu Kính Tháp Đông",color:"#C8FFF2",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~5 ~0.8 ~2 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_3_2","smithed.entity"],item:{id:"minecraft:spyglass",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
summon minecraft:interaction ~-5 ~0 ~2 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_air","tm.tr_st_3","tm.tr_idx_3","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 3
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 3
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 3
summon minecraft:text_display ~-5 ~1.7 ~2 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_3_3","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🔭 Thấu Kính Chuông Nam",color:"#C8FFF2",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~-5 ~0.8 ~2 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_3_3","smithed.entity"],item:{id:"minecraft:spyglass",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
scoreboard players set @s tm.tr_a_l1 0
scoreboard players set @s tm.tr_a_l2 0
scoreboard players set @s tm.tr_a_l3 0
