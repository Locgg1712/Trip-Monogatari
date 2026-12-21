# Spirit Recognition Ritual — ONLY Zephyra can grant Spirit Soul: Gale (NEVER Sentinel!)
execute unless score @s tm.elem_air_state matches 5..6 run return run tellraw @s [{"text":"[Zephyra] ","color":"#C8FFF2","bold":true},{"text":"Ngươi cần hoàn thành 5 giai đoạn cùng Gale Sentinel trước khi nhận lễ công nhận.","color":"yellow"}]
execute unless entity @s[tag=tm.spirit_sentinel_confirmed.AIR] run return 0
execute if entity @s[tag=tm.spirit_soul_granted.AIR] run return run dialog show @s trip_monogatari:spirit_air_blessed
execute store result score #soul tm.misc run loot give @s loot trip_monogatari:item/spirit/spirit_soul_gale
execute unless score #soul tm.misc matches 1 run return run tellraw @s {"text":"Chưa trao được linh hồn. Hãy dọn hành trang và thử lại.","color":"yellow"}
scoreboard players set @s tm.elem_air_state 7
scoreboard players set @s tm.sr_zephyra_done 1
tag @s add tm.spirit_trial_done.AIR
tag @s add tm.spirit_soul_granted.AIR
execute as @e[type=minecraft:marker,tag=tm.se_id.zephyra,distance=..12] run scoreboard players set @s tm.se_pose 2
particle minecraft:cloud ~ ~1.8 ~ 1.4 1.2 1.4 0.08 45
particle minecraft:end_rod ~ ~2.0 ~ 1.0 1.0 1.0 0.05 24
playsound minecraft:block.bell.resonate player @a[distance=..24] ~ ~ ~ 1.0 1.1
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.05
title @s title {"text":"✦ Spirit Soul: Gale","color":"#C8FFF2","bold":true}
title @s subtitle {"text":"Zephyra đã công nhận bạn!","color":"white"}
tellraw @s [{"text":"[Zephyra] ","color":"#C8FFF2","bold":true},{"text":"\"Ngươi đã biết lắng nghe tiếng gió và chọn tự do đi kèm tỉnh thức. Hãy đón nhận Spirit Soul: Gale và mang tới Điện Tâm Linh (Heart of Spirits).\"","color":"yellow","italic":true}]
