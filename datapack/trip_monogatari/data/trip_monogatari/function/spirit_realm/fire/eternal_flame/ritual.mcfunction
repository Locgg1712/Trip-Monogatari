# Spirit Recognition Ritual — ONLY Eternal Flame can grant Spirit Soul: Flame (NEVER Sentinel!)
execute unless score @s tm.elem_fire_state matches 5..6 run return run tellraw @s [{"text":"[Eternal Flame] ","color":"#FF9638","bold":true},{"text":"Ngươi cần hoàn thành 5 giai đoạn cùng Ignis Warden trước khi nhận lễ công nhận.","color":"yellow"}]
execute unless entity @s[tag=tm.spirit_sentinel_confirmed.FIRE] run return 0
execute if entity @s[tag=tm.spirit_soul_granted.FIRE] run return run dialog show @s trip_monogatari:spirit_fire_blessed
execute store result score #soul tm.misc run loot give @s loot trip_monogatari:item/spirit/spirit_soul_flame
execute unless score #soul tm.misc matches 1 run return run tellraw @s {"text":"Chưa trao được linh hồn. Hãy dọn hành trang và thử lại.","color":"yellow"}
scoreboard players set @s tm.elem_fire_state 7
scoreboard players set @s tm.sr_cinder_done 1
tag @s add tm.spirit_trial_done.FIRE
tag @s add tm.spirit_soul_granted.FIRE
execute as @e[type=minecraft:marker,tag=tm.se_id.eternal_flame,distance=..12] run scoreboard players set @s tm.se_pose 2
particle minecraft:flame ~ ~1.8 ~ 1.4 1.2 1.4 0.08 45
particle minecraft:end_rod ~ ~2.0 ~ 1.0 1.0 1.0 0.05 24
playsound minecraft:block.bell.resonate player @a[distance=..24] ~ ~ ~ 1.0 1.1
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.05
title @s title {"text":"✦ Spirit Soul: Flame","color":"#FF9638","bold":true}
title @s subtitle {"text":"Eternal Flame đã công nhận bạn!","color":"white"}
tellraw @s [{"text":"[Eternal Flame] ","color":"#FF9638","bold":true},{"text":"\"Ngọn lửa của ngươi không còn cuồng nộ vô định — nó đã biết sưởi ấm và bảo hộ. Hãy đón nhận Spirit Soul: Flame và mang tới Điện Tâm Linh (Heart of Spirits).\"","color":"yellow","italic":true}]
