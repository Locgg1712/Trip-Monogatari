# Unlock Node: mag_as_4 (Pháp Sư / Tinh Tú T4, cost=3 SP)
execute unless score @s tm.class_id matches 2 run tellraw @s [{"text":"[Chức Nghiệp] ","color":"red"},{"text":"Nút này thuộc phái Pháp Sư!","color":"yellow"}]
execute unless score @s tm.class_id matches 2 run return 0
execute if entity @s[tag=tm.cn.mag_as_4] run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"aqua"},{"text":"Bạn đã mở khóa 'Tinh Vân' rồi! (+3% tốc độ di chuyển.)","color":"gray"}]
execute if entity @s[tag=tm.cn.mag_as_4] run return 0
execute if entity @s[tag=tm.cn.mag_re_4] run return run tellraw @s {"text":"Đã chọn Mạch Năng Lượng. Tẩy điểm để đổi chuyên tinh T4.","color":"yellow"}
execute if entity @s[tag=tm.cn.mag_wa_4] run return run tellraw @s {"text":"Đã chọn Khiên Tinh Tú. Tẩy điểm để đổi chuyên tinh T4.","color":"yellow"}
execute unless entity @s[tag=tm.cn.mag_as_3] run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"red"},{"text":"Cần mở khóa nút T3 'Tinh Cầu Phá Hủy' trước!","color":"yellow"}]
execute unless entity @s[tag=tm.cn.mag_as_3] run return 0
execute unless score @s tm.skill_pts matches 3.. run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"red"},{"text":"Cần 3 Điểm Kỹ Năng (hiện có: ","color":"yellow"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"gold"},{"text":"đ). Hạ Boss để nhận thêm SP!","color":"yellow"}]
execute unless score @s tm.skill_pts matches 3.. run return 0
scoreboard players remove @s tm.skill_pts 3
scoreboard players add @s tm.skill_pts_spent 3
tag @s add tm.cn.mag_as_4
function trip_monogatari:classes/recalc_stats
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.85 1.35
particle minecraft:happy_villager ~ ~1.2 ~ 0.4 0.5 0.4 0.1 16 force @a[distance=..24]
tellraw @s [{"text":"✦ [Mở Khóa T4] ","color":"gold","bold":true},{"text":"Tinh Vân","color":"#E879F9","bold":true},{"text":" — +3% tốc độ di chuyển. (SP còn: ","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"green","bold":true},{"text":"đ)","color":"gray"}]
dialog show @s trip_monogatari:class_mage
