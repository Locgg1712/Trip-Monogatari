# Consume the soul and unlock the HUD slots.
execute unless items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:item":"spirit_soul_stone"}] run return 0
item replace entity @s weapon.mainhand with minecraft:air
scoreboard players set @s tm.elem_id 4
scoreboard players set @s tm.sr_ritual_el 0
tag @s add tm.spirit_bound.EARTH
tag @s add tm.spirit_bind_request.EARTH
scoreboard players set @s tm.skill_slot 1
execute unless entity @s[tag=tm.hud_off] unless score @s tm.hud_alert_cd matches 1.. run function trip_monogatari:survival/hud/render_actionbar
particle minecraft:totem_of_undying ~ ~1.4 ~ 0.8 1.0 0.8 0.2 56
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 0.9
title @s title {"text":"✦ THỨC TỈNH THỔ (EARTH) ✦","color":"#8CBF65","bold":true}
title @s subtitle {"text":"Đã mở 3 ô kỹ năng trên HUD!","color":"gold"}
tellraw @s {"text":"Nhấn Shift hai lần để dùng ô 1. Giữ A hoặc D khi nhấn lần hai để dùng ô 2 hoặc 3. Giữ Shift nếu cần vận chiêu. /trigger tm_skill_cfg mở bảng kỹ năng.","color":"aqua"}
