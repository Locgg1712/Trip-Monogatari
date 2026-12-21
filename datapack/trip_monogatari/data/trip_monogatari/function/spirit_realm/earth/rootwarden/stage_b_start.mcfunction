# EARTH Stage B (2/5) — Restore the Roots
execute unless entity @n[type=minecraft:marker,tag=tm.court.earth,distance=..36] run return run tellraw @s {"text":"Chưa tìm thấy sân hộ vệ. Hãy đến đền mới hoặc chờ khu vực tải xong.","color":"yellow"}
execute positioned ~2 ~ ~3 unless entity @e[type=marker,tag=tm.court.earth,distance=..0.1] at @n[type=minecraft:marker,tag=tm.court.earth,distance=..36] positioned ~-2 ~ ~-3 run return run function trip_monogatari:spirit_realm/earth/rootwarden/stage_b_start
function trip_monogatari:spirit_realm/trials/cleanup_player
scoreboard players set @s tm.sr_trial_id 4
scoreboard players set @s tm.sr_trial_stage 2
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.trial_sub 0
scoreboard players set @s tm.trial_phase 0
scoreboard players set @s tm.trial_bal 50
scoreboard players set @s tm.trial_hold 0
scoreboard players set @s tm.trial_carry 0
scoreboard players set @s tm.sr_trial_t 360
title @s title {"text":"Giai Đoạn 2/5","color":"#86EFAC","bold":true}
title @s subtitle {"text":"Restore the Roots","color":"white"}
tellraw @s [{"text":"[Rootwarden — 2/5 Restore the Roots] ","color":"#86EFAC","bold":true},{"text":"Xoay 6 Nút Mạch Rễ để nối liền dòng năng lượng lục bảo từ lõi cổ thụ ra các trụ biên.","color":"white"}]
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.7 1.1
summon minecraft:interaction ~-6 ~0 ~3 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_earth","tm.tr_st_2","tm.tr_idx_1","tm.earth_root_1","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 4
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 2
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 1
summon minecraft:text_display ~-6 ~1.7 ~3 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_2_1","tm.earth_root_1","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🌿 Mạch Rễ #1",color:"#86EFAC",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~-6 ~0.8 ~3 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_2_1","tm.earth_root_1","smithed.entity"],item:{id:"minecraft:moss_block",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
scoreboard players set @s tm.tr_e_r1 0
summon minecraft:interaction ~-2 ~0 ~5 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_earth","tm.tr_st_2","tm.tr_idx_2","tm.earth_root_2","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 4
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 2
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 2
summon minecraft:text_display ~-2 ~1.7 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_2_2","tm.earth_root_2","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🌿 Mạch Rễ #2",color:"#86EFAC",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~-2 ~0.8 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_2_2","tm.earth_root_2","smithed.entity"],item:{id:"minecraft:moss_block",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
scoreboard players set @s tm.tr_e_r2 0
summon minecraft:interaction ~2 ~0 ~5 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_earth","tm.tr_st_2","tm.tr_idx_3","tm.earth_root_3","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 4
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 2
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 3
summon minecraft:text_display ~2 ~1.7 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_2_3","tm.earth_root_3","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🌿 Mạch Rễ #3",color:"#86EFAC",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~2 ~0.8 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_2_3","tm.earth_root_3","smithed.entity"],item:{id:"minecraft:moss_block",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
scoreboard players set @s tm.tr_e_r3 0
summon minecraft:interaction ~6 ~0 ~3 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_earth","tm.tr_st_2","tm.tr_idx_4","tm.earth_root_4","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 4
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 2
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 4
summon minecraft:text_display ~6 ~1.7 ~3 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_2_4","tm.earth_root_4","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🌿 Mạch Rễ #4",color:"#86EFAC",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~6 ~0.8 ~3 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_2_4","tm.earth_root_4","smithed.entity"],item:{id:"minecraft:moss_block",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
scoreboard players set @s tm.tr_e_r4 0
summon minecraft:interaction ~-3 ~0 ~-3 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_earth","tm.tr_st_2","tm.tr_idx_5","tm.earth_root_5","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 4
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 2
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 5
summon minecraft:text_display ~-3 ~1.7 ~-3 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_2_5","tm.earth_root_5","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🌿 Mạch Rễ #5",color:"#86EFAC",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~-3 ~0.8 ~-3 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_2_5","tm.earth_root_5","smithed.entity"],item:{id:"minecraft:moss_block",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
scoreboard players set @s tm.tr_e_r5 0
summon minecraft:interaction ~3 ~0 ~-3 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_earth","tm.tr_st_2","tm.tr_idx_6","tm.earth_root_6","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 4
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 2
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 6
summon minecraft:text_display ~3 ~1.7 ~-3 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_2_6","tm.earth_root_6","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🌿 Mạch Rễ #6",color:"#86EFAC",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~3 ~0.8 ~-3 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_2_6","tm.earth_root_6","smithed.entity"],item:{id:"minecraft:moss_block",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
scoreboard players set @s tm.tr_e_r6 0
