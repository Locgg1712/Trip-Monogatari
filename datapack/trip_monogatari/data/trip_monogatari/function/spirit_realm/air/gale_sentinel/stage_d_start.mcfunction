# AIR Stage D (4/5) — Choose Your Route
execute unless entity @n[type=minecraft:marker,tag=tm.court.air,distance=..36] run return run tellraw @s {"text":"Chưa tìm thấy sân hộ vệ. Hãy đến đền mới hoặc chờ khu vực tải xong.","color":"yellow"}
execute positioned ~2 ~ ~3 unless entity @e[type=marker,tag=tm.court.air,distance=..0.1] at @n[type=minecraft:marker,tag=tm.court.air,distance=..36] positioned ~-2 ~ ~-3 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_d_start
function trip_monogatari:spirit_realm/trials/cleanup_player
scoreboard players set @s tm.sr_trial_id 3
scoreboard players set @s tm.sr_trial_stage 4
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.trial_sub 0
scoreboard players set @s tm.trial_phase 0
scoreboard players set @s tm.trial_bal 50
scoreboard players set @s tm.trial_hold 0
scoreboard players set @s tm.trial_carry 0
scoreboard players set @s tm.sr_trial_t 360
title @s title {"text":"Giai Đoạn 4/5","color":"#C8FFF2","bold":true}
title @s subtitle {"text":"Choose Your Route","color":"white"}
tellraw @s [{"text":"[Gale Sentinel — 4/5 Choose Your Route] ","color":"#C8FFF2","bold":true},{"text":"Cầu phân nhánh trước mắt: chọn [Lối Ngắn Gió Mạnh] (quan sát nhịp gió) hoặc [Lối Dài Êm Ả] (bền bỉ từng bước). Cả hai đều hợp lệ — Gale Sentinel trân trọng lý do chọn lựa của ngươi!","color":"white"}]
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.7 1.1
summon minecraft:interaction ~-5 ~0 ~5 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_air","tm.tr_st_4","tm.tr_idx_1","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 3
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 4
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 1
summon minecraft:text_display ~-5 ~1.7 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_4_1","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"⚡ Lối Ngắn Gió Mạnh (Kỹ Thuật)",color:"#FACC15",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~-5 ~0.8 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_4_1","smithed.entity"],item:{id:"minecraft:feather",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
summon minecraft:interaction ~5 ~0 ~5 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_air","tm.tr_st_4","tm.tr_idx_2","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 3
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 4
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 2
summon minecraft:text_display ~5 ~1.7 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_4_2","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🕊 Lối Dài Êm Ả (Điềm Tĩnh)",color:"#6EE7F8",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~5 ~0.8 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_4_2","smithed.entity"],item:{id:"minecraft:phantom_membrane",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
