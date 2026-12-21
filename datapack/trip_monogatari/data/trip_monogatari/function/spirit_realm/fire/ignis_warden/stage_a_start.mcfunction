# FIRE Stage A (1/5) — Walk Through Ash
execute unless entity @n[type=minecraft:marker,tag=tm.court.fire,distance=..36] run return run tellraw @s {"text":"Chưa tìm thấy sân hộ vệ. Hãy đến đền mới hoặc chờ khu vực tải xong.","color":"yellow"}
execute positioned ~2 ~ ~3 unless entity @e[type=marker,tag=tm.court.fire,distance=..0.1] at @n[type=minecraft:marker,tag=tm.court.fire,distance=..36] positioned ~-2 ~ ~-3 run return run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_a_start
function trip_monogatari:spirit_realm/trials/cleanup_player
scoreboard players set @s tm.sr_trial_id 1
scoreboard players set @s tm.sr_trial_stage 1
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.trial_sub 0
scoreboard players set @s tm.trial_phase 0
scoreboard players set @s tm.trial_bal 50
scoreboard players set @s tm.trial_hold 0
scoreboard players set @s tm.trial_carry 0
scoreboard players set @s tm.sr_trial_t 360
title @s title {"text":"Giai Đoạn 1/5","color":"#FF9638","bold":true}
title @s subtitle {"text":"Walk Through Ash","color":"white"}
tellraw @s [{"text":"[Ignis Warden — 1/5 Walk Through Ash] ","color":"#FF9638","bold":true},{"text":"Băng qua Hành Lang Tro Nóng: quan sát 3 lỗ thông nhiệt (tro bay ngược + tiếng lửa nổ 1.5s trước khi phun), nấp ở hốc an toàn rồi chạm Bếp Lò Cuối.","color":"white"}]
playsound minecraft:block.bell.resonate player @s ~ ~ ~ 0.7 1.1
summon minecraft:interaction ~0 ~0 ~5 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_fire","tm.tr_st_1","tm.tr_idx_1","tm.fire_safe","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 1
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 1
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 1
summon minecraft:text_display ~0 ~1.7 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_1_1","tm.fire_safe","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🛡 Hốc Trú Ẩn #1",color:"#FFD166",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~0 ~0.8 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_1_1","tm.fire_safe","smithed.entity"],item:{id:"minecraft:deepslate_bricks",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
summon minecraft:interaction ~0 ~0 ~10 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_fire","tm.tr_st_1","tm.tr_idx_2","tm.fire_safe","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 1
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 1
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 2
summon minecraft:text_display ~0 ~1.7 ~10 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_1_2","tm.fire_safe","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🛡 Hốc Trú Ẩn #2",color:"#FFD166",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~0 ~0.8 ~10 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_1_2","tm.fire_safe","smithed.entity"],item:{id:"minecraft:deepslate_bricks",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
summon minecraft:interaction ~0 ~0 ~15 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_fire","tm.tr_st_1","tm.tr_idx_3","tm.fire_goal","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 1
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 1
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 3
summon minecraft:text_display ~0 ~1.7 ~15 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_1_3","tm.fire_goal","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"🔥 Bếp Lò Cuối Hành Lang",color:"#FF9638",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~0 ~0.8 ~15 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_1_3","tm.fire_goal","smithed.entity"],item:{id:"minecraft:campfire",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
summon minecraft:marker ~ ~ ~3 {Tags:["tm.marker","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.fire_vent","smithed.entity"]}
scoreboard players operation @e[type=minecraft:marker,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:marker ~ ~ ~8 {Tags:["tm.marker","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.fire_vent","smithed.entity"]}
scoreboard players operation @e[type=minecraft:marker,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:marker ~ ~ ~13 {Tags:["tm.marker","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.fire_vent","smithed.entity"]}
scoreboard players operation @e[type=minecraft:marker,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
