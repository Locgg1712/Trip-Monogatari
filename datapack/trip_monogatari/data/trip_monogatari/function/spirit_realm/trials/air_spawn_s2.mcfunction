function trip_monogatari:spirit_realm/trials/cleanup_nearby
scoreboard players set @s tm.sr_trial_stage 2
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.sr_trial_t 240
title @s subtitle {"text":"Giai đoạn 2/3","color":"#B8F5E8"}
tellraw @s [{"text":"[Zephyra] ","color":"#B8F5E8","bold":true},{"text":"Listen to Silence: Thiền & chạm 3 Chuông Gió theo làn lá chuyển động!","color":"white"}]
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 1 1.2
summon minecraft:interaction ~4 ~0.5 ~4 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_air_s2","tm.tr_idx_1","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~4 ~0.5 ~4 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Ấn Ký #1",color:"#B8F5E8",bold:true}}
summon minecraft:interaction ~-4 ~0.5 ~4 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_air_s2","tm.tr_idx_2","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~-4 ~0.5 ~4 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Ấn Ký #2",color:"#B8F5E8",bold:true}}
summon minecraft:interaction ~4 ~0.5 ~-4 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_air_s2","tm.tr_idx_3","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~4 ~0.5 ~-4 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Ấn Ký #3",color:"#B8F5E8",bold:true}}
