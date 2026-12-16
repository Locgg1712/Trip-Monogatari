# Unlock Node: war_un_3 (Kiếm Sĩ / Bất Khuất T3, cost=3 SP)
execute unless score @s tm.class_id matches 1 run tellraw @s [{"text":"[Chức Nghiệp] ","color":"red"},{"text":"Nút này thuộc phái Kiếm Sĩ!","color":"yellow"}]
execute unless score @s tm.class_id matches 1 run return 0
execute if entity @s[tag=tm.cn.war_un_3] run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"aqua"},{"text":"Bạn đã mở khóa 'Bất Khuất Phản Sinh' rồi! (+2 Máu tối đa; khi máu thấp nhận Hồi Máu I (3s, 12s CD).)","color":"gray"}]
execute if entity @s[tag=tm.cn.war_un_3] run return 0
execute unless entity @s[tag=tm.cn.war_un_2] run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"red"},{"text":"Cần mở khóa nút T2 'Ý Chí Thép' trước!","color":"yellow"}]
execute unless entity @s[tag=tm.cn.war_un_2] run return 0
execute unless score @s tm.skill_pts matches 3.. run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"red"},{"text":"Cần 3 Điểm Kỹ Năng (hiện có: ","color":"yellow"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"gold"},{"text":"đ). Hạ Boss để nhận thêm SP!","color":"yellow"}]
execute unless score @s tm.skill_pts matches 3.. run return 0
scoreboard players remove @s tm.skill_pts 3
scoreboard players add @s tm.skill_pts_spent 3
tag @s add tm.cn.war_un_3
function trip_monogatari:classes/recalc_stats
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.85 1.35
particle minecraft:happy_villager ~ ~1.2 ~ 0.4 0.5 0.4 0.1 16 force @a[distance=..24]
tellraw @s [{"text":"✦ [Mở Khóa T3] ","color":"gold","bold":true},{"text":"Bất Khuất Phản Sinh","color":"#FB923C","bold":true},{"text":" — +2 Máu tối đa; khi máu thấp nhận Hồi Máu I (3s, 12s CD). (SP còn: ","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"green","bold":true},{"text":"đ)","color":"gray"}]
dialog show @s trip_monogatari:class_warrior
