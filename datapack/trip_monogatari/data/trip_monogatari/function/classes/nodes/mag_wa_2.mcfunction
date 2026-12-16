# Unlock Node: mag_wa_2 (Pháp Sư / Hộ Mệnh T2, cost=2 SP)
execute unless score @s tm.class_id matches 2 run tellraw @s [{"text":"[Chức Nghiệp] ","color":"red"},{"text":"Nút này thuộc phái Pháp Sư!","color":"yellow"}]
execute unless score @s tm.class_id matches 2 run return 0
execute if entity @s[tag=tm.cn.mag_wa_2] run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"aqua"},{"text":"Bạn đã mở khóa 'Kháng Chấn Khí Quyển' rồi! (+1.5 Độ cứng giáp & +15% Kháng đẩy lùi vụ nổ.)","color":"gray"}]
execute if entity @s[tag=tm.cn.mag_wa_2] run return 0
execute unless entity @s[tag=tm.cn.mag_wa_1] run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"red"},{"text":"Cần mở khóa nút T1 'Áo Choàng Ma Pháp' trước!","color":"yellow"}]
execute unless entity @s[tag=tm.cn.mag_wa_1] run return 0
execute unless score @s tm.skill_pts matches 2.. run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"red"},{"text":"Cần 2 Điểm Kỹ Năng (hiện có: ","color":"yellow"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"gold"},{"text":"đ). Hạ Boss để nhận thêm SP!","color":"yellow"}]
execute unless score @s tm.skill_pts matches 2.. run return 0
scoreboard players remove @s tm.skill_pts 2
scoreboard players add @s tm.skill_pts_spent 2
tag @s add tm.cn.mag_wa_2
function trip_monogatari:classes/recalc_stats
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.85 1.35
particle minecraft:happy_villager ~ ~1.2 ~ 0.4 0.5 0.4 0.1 16 force @a[distance=..24]
tellraw @s [{"text":"✦ [Mở Khóa T2] ","color":"gold","bold":true},{"text":"Kháng Chấn Khí Quyển","color":"#818CF8","bold":true},{"text":" — +1.5 Độ cứng giáp & +15% Kháng đẩy lùi vụ nổ. (SP còn: ","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"green","bold":true},{"text":"đ)","color":"gray"}]
dialog show @s trip_monogatari:class_mage
