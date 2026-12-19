scoreboard players set @s tm.cc_stacks 0
scoreboard players operation @s tm.pp_cd = #now tm.misc
scoreboard players add @s tm.pp_cd 240
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..3.5] at @s run function trip_monogatari:whq/combat/apply_prismatic_pulse
particle minecraft:end_rod ~ ~1.0 ~ 1.2 0.4 1.2 0.05 24
playsound minecraft:block.amethyst_cluster.hit player @a[distance=..16] ~ ~ ~ 1.0 1.35
scoreboard players set @s tm.hud_alert_cd 2
title @s actionbar [{"text":"✦ Prismatic Pulse! ","color":"#E879F9","bold":true},{"text":"Xung năng lượng Lăng Kính bùng nổ!","color":"light_purple"}]
