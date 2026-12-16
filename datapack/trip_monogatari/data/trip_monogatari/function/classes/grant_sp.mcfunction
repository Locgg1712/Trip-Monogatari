# Grant +1 Skill Point up to strict cap 15
execute if score @s tm.skill_pts_earned matches 15.. run return 0
scoreboard players add @s tm.skill_pts 1
scoreboard players add @s tm.skill_pts_earned 1
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.9 1.4
tellraw @s [{"text":"✦ [+1 ĐIỂM KỸ NĂNG] ","color":"gold","bold":true},{"text":"Bạn nhận được +1 Điểm Kỹ Năng Chức Nghiệp! (Tổng: ","color":"green"},{"score":{"name":"@s","objective":"tm.skill_pts_earned"},"color":"yellow","bold":true},{"text":"/15 · Khả dụng: ","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"aqua","bold":true},{"text":"đ)","color":"gray"}]
