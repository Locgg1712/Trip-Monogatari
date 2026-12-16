# Select Class: Thích Khách (decoupled from 8 Races & 4 Bending Elements)
execute if score @s tm.class_id matches 5 run return run dialog show @s trip_monogatari:class_assassin
execute if score @s tm.class_id matches 1.. run tellraw @s [{"text":"[Chức Nghiệp] ","color":"red","bold":true},{"text":"Bạn đã có chức nghiệp! Bấm '♻ Tẩy Toàn Bộ Điểm & Đổi Chức Nghiệp' trong Sổ Chức Nghiệp nếu muốn chuyển phái.","color":"yellow"}]
execute if score @s tm.class_id matches 1.. run return 0
scoreboard players set @s tm.class_id 5
execute unless score @s tm.skill_pts_earned matches 1.. run scoreboard players add @s tm.skill_pts 1
execute unless score @s tm.skill_pts_earned matches 1.. run scoreboard players set @s tm.skill_pts_earned 1
execute unless score @s tm.skill_pts_spent matches 0.. run scoreboard players set @s tm.skill_pts_spent 0
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.15
particle minecraft:enchant ~ ~1.2 ~ 0.5 0.6 0.5 0.2 24 force @a[distance=..32]
tellraw @s [{"text":"✦ [Chức Nghiệp] ","color":"gold","bold":true},{"text":"Bạn đã gia nhập phái ","color":"gray"},{"text":"🗡 Thích Khách","color":"#06B6D4","bold":true},{"text":"! (SP hiện có: ","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"green","bold":true},{"text":"đ)","color":"gray"}]
function trip_monogatari:classes/recalc_stats
dialog show @s trip_monogatari:class_assassin
