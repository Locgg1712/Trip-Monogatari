execute if block ~ ~ ~ #minecraft:replaceable run setblock ~ ~ ~ minecraft:crying_obsidian
execute unless block ~ ~ ~ minecraft:crying_obsidian if block ~ ~1 ~ #minecraft:replaceable run setblock ~ ~1 ~ minecraft:crying_obsidian
summon minecraft:marker ~ ~1.0 ~ {Tags:["tm.marker","tm.summon_altar","tm.sa_tremorzilla","smithed.entity"]}
summon minecraft:item_display ~ ~1.55 ~ {Tags:["tm.sa_disp","tm.sa_disp_tremorzilla","smithed.entity"],item:{id:"minecraft:emerald",count:1},billboard:"fixed",Glowing:1b,brightness:{block:15,sky:15},transformation:{left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[0.0f,0.0f,0.0f],scale:[0.65f,0.65f,0.65f]}}
summon minecraft:text_display ~ ~2.45 ~ {Tags:["tm.sa_text","tm.sa_text_tremorzilla","smithed.entity"],billboard:"center",background:1711276032,see_through:0b,brightness:{block:15,sky:15},text:[{"text": "✦ BÀN TẾ TRIỆU HỒI: Tremorzilla — Quái Thú Hạt Nhân\n", "color": "#4ADE80", "bold": true}, {"text": "Ném (Q) [Lõi Hạt Nhân Sơ Khai] lên bệ để khai chiến!", "color": "gray"}]}
particle minecraft:soul_fire_flame ~ ~1.5 ~ 0.8 0.8 0.8 0.1 40 force
playsound minecraft:block.beacon.activate block @a[distance=..48] ~ ~ ~ 1.2 0.85
tellraw @a[distance=..48] [{"text":"✦ [BÀN TẾ TRIỆU HỒI] ","color":"gold","bold":true},{"text":"Bạn đã phát hiện Bàn Tế của ","color":"gray"},{"text":"Tremorzilla — Quái Thú Hạt Nhân","color":"#4ADE80","bold":true},{"text":"! Ném (Q) ","color":"gray"},{"text":"Lõi Hạt Nhân Sơ Khai","color":"yellow","bold":true},{"text":" lên bệ để khai chiến!","color":"gray"}]
