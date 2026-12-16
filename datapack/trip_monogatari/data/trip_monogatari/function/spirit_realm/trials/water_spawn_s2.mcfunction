function trip_monogatari:spirit_realm/trials/cleanup_nearby
scoreboard players set @s tm.sr_trial_stage 2
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.sr_trial_t 240
title @s subtitle {"text":"Giai đoạn 2/3","color":"#70DCEB"}
tellraw @s [{"text":"[Nymara] ","color":"#70DCEB","bold":true},{"text":"The Four Reflections: Kích hoạt 4 Gương Mặt Trăng theo đúng thứ tự I → II → III → IV!","color":"white"}]
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 1 1.2
summon minecraft:interaction ~4 ~0.5 ~4 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_water_s2","tm.tr_idx_1","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~4 ~0.5 ~4 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Ấn Ký #1",color:"#70DCEB",bold:true}}
summon minecraft:interaction ~-4 ~0.5 ~4 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_water_s2","tm.tr_idx_2","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~-4 ~0.5 ~4 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Ấn Ký #2",color:"#70DCEB",bold:true}}
summon minecraft:interaction ~4 ~0.5 ~-4 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_water_s2","tm.tr_idx_3","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~4 ~0.5 ~-4 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Ấn Ký #3",color:"#70DCEB",bold:true}}
summon minecraft:interaction ~-4 ~0.5 ~-4 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_water_s2","tm.tr_idx_4","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~-4 ~0.5 ~-4 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Ấn Ký #4",color:"#70DCEB",bold:true}}
