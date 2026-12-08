execute unless items entity @s weapon.mainhand minecraft:chorus_fruit[minecraft:custom_data~{"trip_monogatari:item":"summon_mysterious_worm"}] run tellraw @s [{"text":"[Bàn Tế Triệu Hồi] ","color":"red","bold":true},{"text":"Bạn cần cầm ","color":"gray"},{"text":"Trùng Hư Vô Bí Ẩn (Triệu Hồi Void Worm)","color":"#A855F7","bold":true},{"text":" trên tay chính để triệu hồi!","color":"gray"}]
execute unless items entity @s weapon.mainhand minecraft:chorus_fruit[minecraft:custom_data~{"trip_monogatari:item":"summon_mysterious_worm"}] run return 0

clear @s minecraft:chorus_fruit[minecraft:custom_data~{"trip_monogatari:item":"summon_mysterious_worm"}] 1
playsound minecraft:entity.wither.spawn hostile @a[distance=..64] ~ ~ ~ 1.4 0.75
particle minecraft:portal ~ ~1.2 ~ 2.0 1.5 2.0 0.2 120 force
particle minecraft:end_rod ~ ~1.5 ~ 1.5 2.0 1.5 0.08 80 force
tellraw @a [{"text":"✦ [TRIỆU HỒI BOSS] ","color":"#A855F7","bold":true},{"selector":"@s","color":"gold"},{"text":" đang triệu hồi ","color":"gray"},{"text":"Void Worm","color":"#A855F7","bold":true},{"text":" — chuẩn bị chiến đấu trong 3 giây!","color":"gray"}]
execute at @s run summon minecraft:marker ~ ~0.2 ~ {Tags:["tm.summon_ritual","tm.summon_void_worm","tm.marker","smithed.entity","smithed.strict"]}
