# Signal TripMonogatariCore bridge tag + consume Spirit Soul + lock Element + grant 3 Bending Gems!
clear @s minecraft:flint[minecraft:custom_data~{"trip_monogatari:item":"spirit_soul_tide"}] 1
scoreboard players set @s tm.elem_id 2
scoreboard players set @s tm.sr_ritual_el 0
tag @s add tm.spirit_bound.WATER
tag @s add tm.spirit_bind_request.WATER
loot give @s loot trip_monogatari:item/bending/water_1
loot give @s loot trip_monogatari:item/bending/water_2
loot give @s loot trip_monogatari:item/bending/water_3
particle minecraft:totem_of_undying ~ ~1.4 ~ 0.8 1.0 0.8 0.2 56
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 0.9
title @s title {"text":"✦ THỨC TỈNH THỦY (WATER) ✦","color":"#70DCEB","bold":true}
title @s subtitle {"text":"Đã mở khóa trọn bộ 3 Ấn Kỹ Năng Bending!","color":"gold"}
tellraw @s [{"text":"[Heart of Spirits] ","color":"aqua","bold":true},{"text":"Liên kết thành công với nguyên tố THỦY (WATER)! Hãy đặt 3 Ấn Bending lên thanh Hotbar và chuột phải để thi triển.","color":"green"}]
