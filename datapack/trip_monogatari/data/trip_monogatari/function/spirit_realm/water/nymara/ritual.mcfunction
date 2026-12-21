# Spirit Recognition Ritual — ONLY Nymara can grant Spirit Soul: Tide (NEVER Sentinel!)
execute unless score @s tm.elem_water_state matches 5..6 run return run tellraw @s [{"text":"[Nymara] ","color":"#6EE7F8","bold":true},{"text":"Ngươi cần hoàn thành 5 giai đoạn cùng Tideborn Warden trước khi nhận lễ công nhận.","color":"yellow"}]
execute unless entity @s[tag=tm.spirit_sentinel_confirmed.WATER] run return 0
execute if entity @s[tag=tm.spirit_soul_granted.WATER] run return run dialog show @s trip_monogatari:spirit_water_blessed
execute store result score #soul tm.misc run loot give @s loot trip_monogatari:item/spirit/spirit_soul_tide
execute unless score #soul tm.misc matches 1 run return run tellraw @s {"text":"Chưa trao được linh hồn. Hãy dọn hành trang và thử lại.","color":"yellow"}
scoreboard players set @s tm.elem_water_state 7
scoreboard players set @s tm.sr_nymara_done 1
tag @s add tm.spirit_trial_done.WATER
tag @s add tm.spirit_soul_granted.WATER
execute as @e[type=minecraft:marker,tag=tm.se_id.nymara,distance=..12] run scoreboard players set @s tm.se_pose 2
particle minecraft:bubble_pop ~ ~1.8 ~ 1.4 1.2 1.4 0.08 45
particle minecraft:end_rod ~ ~2.0 ~ 1.0 1.0 1.0 0.05 24
playsound minecraft:block.bell.resonate player @a[distance=..24] ~ ~ ~ 1.0 1.1
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.05
title @s title {"text":"✦ Spirit Soul: Tide","color":"#6EE7F8","bold":true}
title @s subtitle {"text":"Nymara đã công nhận bạn!","color":"white"}
tellraw @s [{"text":"[Nymara] ","color":"#6EE7F8","bold":true},{"text":"\"Ngươi đã biết lắng nghe nhịp điệu mặt hồ thay vì vùng vẫy ngược dòng. Hãy đón nhận Spirit Soul: Tide và mang tới Điện Tâm Linh (Heart of Spirits).\"","color":"yellow","italic":true}]
