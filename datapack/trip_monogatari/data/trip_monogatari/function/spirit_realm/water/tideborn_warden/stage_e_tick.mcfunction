scoreboard players add @s tm.trial_phase 1
execute if score @s tm.trial_phase matches 6.. run scoreboard players set @s tm.trial_phase 0
execute if score @s tm.trial_phase matches 0..3 at @e[type=minecraft:interaction,tag=tm.water_core,distance=..20] run particle minecraft:splash ~ ~1.2 ~ 0.9 0.4 0.9 0.08 18
execute if score @s tm.trial_phase matches 0..3 run title @s actionbar {"text":"🌊 Sóng Đang Xao Động — Hãy Chờ Đợi...","color":"blue"}
execute if score @s tm.trial_phase matches 4..5 at @e[type=minecraft:interaction,tag=tm.water_core,distance=..20] run particle minecraft:end_rod ~ ~1.4 ~ 0.6 0.3 0.6 0.01 8
execute if score @s tm.trial_phase matches 4 run playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.9 1.4
execute if score @s tm.trial_phase matches 4..5 run title @s actionbar {"text":"✦ MẶT HỒ TĨNH LẶNG — CHẠM LÕI HỒ NGAY!","color":"aqua","bold":true}
