function trip_monogatari:spirit_realm/trials/cleanup_nearby
scoreboard players set @s tm.sr_trial_stage 3
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.sr_trial_t 300
title @s subtitle {"text":"Giai đoạn 3/3 — Stone Guardian","color":"#8CBF65"}
tellraw @s [{"text":"[Terrava] ","color":"#8CBF65","bold":true},{"text":"The Unmoving Mountain: Tránh chấn động Stone Guardian & kích hoạt 4 Trụ Đá!","color":"white"}]
playsound minecraft:entity.elder_guardian.curse player @s ~ ~ ~ 0.6 1.3
summon minecraft:item_display ~ ~1.4 ~3 {Tags:["tm.spirit_trial_vis","tm.spirit_guardian","tm.guardian_earth","smithed.entity"],item:{id:"minecraft:flint",count:1,components:{"minecraft:item_model":"trip_monogatari:spirit/stone_guardian"}},item_display:"fixed",billboard:"fixed",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.6f,1.6f,1.6f]}}
summon minecraft:text_display ~ ~3.0 ~3 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"⚔ Stone Guardian",color:"#8CBF65",bold:true}}
summon minecraft:interaction ~5 ~0.5 ~3 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_earth_s3","tm.tr_idx_1","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~5 ~0.5 ~3 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Lõi Kích Hoạt #1",color:"#8CBF65",bold:true}}
summon minecraft:interaction ~-5 ~0.5 ~3 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_earth_s3","tm.tr_idx_2","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~-5 ~0.5 ~3 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Lõi Kích Hoạt #2",color:"#8CBF65",bold:true}}
summon minecraft:interaction ~ ~0.5 ~-6 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_earth_s3","tm.tr_idx_3","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~ ~0.5 ~-6 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Lõi Kích Hoạt #3",color:"#8CBF65",bold:true}}
summon minecraft:interaction ~ ~0.5 ~6 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_earth_s3","tm.tr_idx_4","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~ ~0.5 ~6 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Lõi Kích Hoạt #4",color:"#8CBF65",bold:true}}
