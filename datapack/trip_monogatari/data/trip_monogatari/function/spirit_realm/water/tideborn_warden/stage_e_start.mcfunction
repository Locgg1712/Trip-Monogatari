# WATER Stage E (5/5) — Still Water
execute unless entity @n[type=minecraft:marker,tag=tm.court.water,distance=..36] run return run tellraw @s {"text":"Chưa tìm thấy sân hộ vệ. Hãy đến đền mới hoặc chờ khu vực tải xong.","color":"yellow"}
execute positioned ~2 ~ ~3 unless entity @e[type=marker,tag=tm.court.water,distance=..0.1] at @n[type=minecraft:marker,tag=tm.court.water,distance=..36] positioned ~-2 ~ ~-3 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_e_start
function trip_monogatari:spirit_realm/trials/cleanup_player
scoreboard players set @s tm.sr_trial_id 2
scoreboard players set @s tm.sr_trial_stage 5
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.trial_sub 0
scoreboard players set @s tm.trial_phase 0
scoreboard players set @s tm.trial_bal 50
scoreboard players set @s tm.trial_hold 0
scoreboard players set @s tm.trial_carry 0
scoreboard players set @s tm.sr_trial_t 360
title @s title {"text":"Giai Đoạn 5/5","color":"#6EE7F8","bold":true}
title @s subtitle {"text":"Still Water","color":"white"}
tellraw @s [{"text":"[Tideborn Warden — 5/5 Still Water] ","color":"#6EE7F8","bold":true},{"text":"Lõi Hồ Trăng luân phiên giữa Sóng Xao Động và Khoảnh Khắc Tĩnh Lặng (tiếng chuông pha lê + vòng ánh sáng trắng). Chỉ chạm Lõi Hồ 3 lần đúng lúc Tĩnh Lặng!","color":"white"}]
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.7 1.1
summon minecraft:interaction ~0 ~0 ~5 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_water","tm.tr_st_5","tm.tr_idx_1","tm.water_core","smithed.entity"],width:1.4f,height:1.9f,response:true}
scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el 2
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st 5
scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id 1
summon minecraft:text_display ~0 ~1.7 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_5_1","tm.water_core","smithed.entity"],billboard:"center",line_width:135,transformation:{translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},background:1073741824,text:{text:"✦ Lõi Hồ Trăng (Chạm Khi Tĩnh Lặng)",color:"#D5FFFF",bold:true}}
scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
summon minecraft:item_display ~0 ~0.8 ~5 {Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_5_1","tm.water_core","smithed.entity"],item:{id:"minecraft:heart_of_the_sea",count:1},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid
tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new
