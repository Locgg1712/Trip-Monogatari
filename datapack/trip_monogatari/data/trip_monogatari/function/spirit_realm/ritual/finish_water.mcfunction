# Signal TripMonogatariCore bridge tag + consume Spirit Soul + lock Element + grant 3 Bending Gems!
execute unless items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:item":"spirit_soul_tide"}] run return 0
item replace entity @s weapon.mainhand with minecraft:air
scoreboard players set @s tm.elem_id 2
scoreboard players set @s tm.sr_ritual_el 0
tag @s add tm.spirit_bound.WATER
tag @s add tm.spirit_bind_request.WATER
function trip_monogatari:spirit_realm/ritual/reissue_bending_gems
execute unless entity @s[tag=tm.hud_off] unless score @s tm.hud_alert_cd matches 1.. run function trip_monogatari:survival/hud/render_actionbar
particle minecraft:totem_of_undying ~ ~1.4 ~ 0.8 1.0 0.8 0.2 56
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 0.9
title @s title {"text":"✦ THỨC TỈNH THỦY (WATER) ✦","color":"#70DCEB","bold":true}
title @s subtitle {"text":"Đã mở khóa trọn bộ 3 Ấn Kỹ Năng Bending!","color":"gold"}
tellraw @s [{"text":"[Heart of Spirits] ","color":"aqua","bold":true},{"text":"Liên kết thành công với nguyên tố THỦY (WATER)! Hãy đặt 3 Ấn Bending lên thanh Hotbar và chuột phải để thi triển.","color":"green"}]
