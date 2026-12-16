scoreboard players set #clicked tm.misc 0
execute if entity @n[type=minecraft:interaction,tag=tm.tr_water_s2,tag=tm.tr_idx_1,distance=..4.5] run scoreboard players set #clicked tm.misc 1
execute if entity @n[type=minecraft:interaction,tag=tm.tr_water_s2,tag=tm.tr_idx_2,distance=..4.5] run scoreboard players set #clicked tm.misc 2
execute if entity @n[type=minecraft:interaction,tag=tm.tr_water_s2,tag=tm.tr_idx_3,distance=..4.5] run scoreboard players set #clicked tm.misc 3
execute if entity @n[type=minecraft:interaction,tag=tm.tr_water_s2,tag=tm.tr_idx_4,distance=..4.5] run scoreboard players set #clicked tm.misc 4
scoreboard players operation #expect tm.misc = @s tm.sr_trial_prog
scoreboard players add #expect tm.misc 1
execute unless score #clicked tm.misc = #expect tm.misc run scoreboard players set @s tm.sr_trial_prog 0
execute unless score #clicked tm.misc = #expect tm.misc run playsound minecraft:block.water.ambient player @s ~ ~ ~ 1 0.6
execute unless score #clicked tm.misc = #expect tm.misc run tellraw @s [{"text":"[Nymara] ","color":"#70DCEB","bold":true},{"text":"Gương nước gợn sóng — hãy kích hoạt đúng thứ tự Ấn Ký #1 → #2 → #3 → #4!","color":"yellow"}]
execute unless score #clicked tm.misc = #expect tm.misc run return 0

scoreboard players add @s tm.sr_trial_prog 1
playsound minecraft:block.amethyst_cluster.chime player @s ~ ~ ~ 1 1.4
particle minecraft:bubble_pop ~ ~1 ~ 0.4 0.4 0.4 0.05 16
execute if score @s tm.sr_trial_prog matches 4.. run function trip_monogatari:spirit_realm/trials/water_spawn_s3
