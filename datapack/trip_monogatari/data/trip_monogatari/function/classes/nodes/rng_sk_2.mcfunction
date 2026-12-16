# Unlock Node: rng_sk_2 (Cung Thủ / Du Kích T2, cost=2 SP)
execute unless score @s tm.class_id matches 3 run tellraw @s [{"text":"[Chức Nghiệp] ","color":"red"},{"text":"Nút này thuộc phái Cung Thủ!","color":"yellow"}]
execute unless score @s tm.class_id matches 3 run return 0
execute if entity @s[tag=tm.cn.rng_sk_2] run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"aqua"},{"text":"Bạn đã mở khóa 'Nhảy Vượt Địa Hình' rồi! (+0.5 Độ cao bước & +2.0 block rơi an toàn.)","color":"gray"}]
execute if entity @s[tag=tm.cn.rng_sk_2] run return 0
execute unless entity @s[tag=tm.cn.rng_sk_1] run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"red"},{"text":"Cần mở khóa nút T1 'Bước Chân Rừng Xanh' trước!","color":"yellow"}]
execute unless entity @s[tag=tm.cn.rng_sk_1] run return 0
execute unless score @s tm.skill_pts matches 2.. run tellraw @s [{"text":"[Cây Kỹ Năng] ","color":"red"},{"text":"Cần 2 Điểm Kỹ Năng (hiện có: ","color":"yellow"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"gold"},{"text":"đ). Hạ Boss để nhận thêm SP!","color":"yellow"}]
execute unless score @s tm.skill_pts matches 2.. run return 0
scoreboard players remove @s tm.skill_pts 2
scoreboard players add @s tm.skill_pts_spent 2
tag @s add tm.cn.rng_sk_2
function trip_monogatari:classes/recalc_stats
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.85 1.35
particle minecraft:happy_villager ~ ~1.2 ~ 0.4 0.5 0.4 0.1 16 force @a[distance=..24]
tellraw @s [{"text":"✦ [Mở Khóa T2] ","color":"gold","bold":true},{"text":"Nhảy Vượt Địa Hình","color":"#34D399","bold":true},{"text":" — +0.5 Độ cao bước & +2.0 block rơi an toàn. (SP còn: ","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"green","bold":true},{"text":"đ)","color":"gray"}]
dialog show @s trip_monogatari:class_ranger
