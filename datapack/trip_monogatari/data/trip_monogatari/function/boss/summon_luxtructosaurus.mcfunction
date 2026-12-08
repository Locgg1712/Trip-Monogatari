execute unless items entity @s weapon.mainhand minecraft:blaze_powder[minecraft:custom_data~{"trip_monogatari:item":"summon_amber_curiosity_summon"}] run tellraw @s [{"text":"[Bàn Tế Triệu Hồi] ","color":"red","bold":true},{"text":"Bạn cần cầm ","color":"gray"},{"text":"Hổ Phách Cổ Đại (Triệu Hồi Luxtructosaurus)","color":"#F97316","bold":true},{"text":" trên tay chính để triệu hồi!","color":"gray"}]
execute unless items entity @s weapon.mainhand minecraft:blaze_powder[minecraft:custom_data~{"trip_monogatari:item":"summon_amber_curiosity_summon"}] run return 0

clear @s minecraft:blaze_powder[minecraft:custom_data~{"trip_monogatari:item":"summon_amber_curiosity_summon"}] 1
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 1.4 0.75
particle minecraft:portal ~ ~1.2 ~ 2.0 1.5 2.0 0.2 120 force
particle minecraft:end_rod ~ ~1.5 ~ 1.5 2.0 1.5 0.08 80 force
tellraw @a [{"text":"✦ [TRIỆU HỒI BOSS] ","color":"#F97316","bold":true},{"selector":"@s","color":"gold"},{"text":" đang triệu hồi ","color":"gray"},{"text":"Luxtructosaurus","color":"#F97316","bold":true},{"text":" — chuẩn bị chiến đấu trong 3 giây!","color":"gray"}]
execute at @s run summon minecraft:marker ~ ~0.2 ~ {Tags:["tm.summon_ritual","tm.summon_luxtructosaurus","tm.marker","smithed.entity","smithed.strict"]}
