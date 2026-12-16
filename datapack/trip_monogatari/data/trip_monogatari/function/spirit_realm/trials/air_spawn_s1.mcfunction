summon minecraft:interaction ~5 ~0.5 ~ {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_air_s1","tm.tr_idx_1","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~5 ~0.5 ~ {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Điểm Thử Thách #1",color:"#B8F5E8",bold:true}}
summon minecraft:interaction ~-5 ~0.5 ~ {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_air_s1","tm.tr_idx_2","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~-5 ~0.5 ~ {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Điểm Thử Thách #2",color:"#B8F5E8",bold:true}}
summon minecraft:interaction ~ ~0.5 ~5 {Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_air_s1","tm.tr_idx_3","smithed.entity"],width:1.4f,height:1.8f,response:true}
summon minecraft:text_display ~ ~0.5 ~5 {Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Điểm Thử Thách #3",color:"#B8F5E8",bold:true}}
effect give @s minecraft:jump_boost 120 1 true
