# Unlock Node: asn_le_1 (Thích Khách / Chí Mạng T1, cost=1 SP)
execute unless score @s tm.class_id matches 5 run tellraw @s [{"text":"[Chức Nghiệp] ","color":"red"},{"text":"Nút này thuộc phái Thích Khách!","color":"yellow"}]
execute unless score @s tm.class_id matches 5 run return 0
execute if entity @s[tag=tm.cn.asn_le_1] run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"aqua"},{"text":"Bạn đã mở khóa 'Đòn Rạch Chớp Nhoáng' rồi! (+5% Tốc độ đánh.)","color":"gray"}]
execute if entity @s[tag=tm.cn.asn_le_1] run return 0
execute unless score @s tm.skill_pts matches 1.. run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"red"},{"text":"Cần 1 Điểm Kỹ Năng (hiện có: ","color":"yellow"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"gold"},{"text":"đ). Hạ Boss để nhận thêm SP!","color":"yellow"}]
execute unless score @s tm.skill_pts matches 1.. run return 0
scoreboard players remove @s tm.skill_pts 1
scoreboard players add @s tm.skill_pts_spent 1
tag @s add tm.cn.asn_le_1
function trip_monogatari:classes/recalc_stats
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.85 1.35
particle minecraft:happy_villager ~ ~1.2 ~ 0.4 0.5 0.4 0.1 16 force @a[distance=..24]
tellraw @s [{"text":"✦ [Mở Khóa T1] ","color":"gold","bold":true},{"text":"Đòn Rạch Chớp Nhoáng","color":"#38BDF8","bold":true},{"text":" — +5% Tốc độ đánh. (SP còn: ","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"green","bold":true},{"text":"đ)","color":"gray"}]
dialog show @s trip_monogatari:class_assassin
