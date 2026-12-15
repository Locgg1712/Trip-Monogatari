scoreboard players operation @s tm.d_h5 = @s tm.d_h4
scoreboard players operation @s tm.d_h4 = @s tm.d_h3
scoreboard players operation @s tm.d_h3 = @s tm.d_h2
scoreboard players operation @s tm.d_h2 = @s tm.d_h1
execute store result score #hp tm.misc run data get entity @s Health 1
scoreboard players set #dmg1s tm.misc 100000
scoreboard players operation #dmg1s tm.misc -= #hp tm.misc
execute if score #dmg1s tm.misc matches ..-1 run scoreboard players set #dmg1s tm.misc 0
scoreboard players operation @s tm.d_h1 = #dmg1s tm.misc
execute if score #dmg1s tm.misc matches 1.. run data modify entity @s Health set value 100000.0f
scoreboard players operation #sum5 tm.misc = @s tm.d_h1
scoreboard players operation #sum5 tm.misc += @s tm.d_h2
scoreboard players operation #sum5 tm.misc += @s tm.d_h3
scoreboard players operation #sum5 tm.misc += @s tm.d_h4
scoreboard players operation #sum5 tm.misc += @s tm.d_h5
execute unless score #sum5 tm.misc matches 1.. run return 0
scoreboard players set #c5 tm.misc 5
scoreboard players operation #dps tm.misc = #sum5 tm.misc
scoreboard players operation #dps tm.misc /= #c5 tm.misc
execute if score #dps tm.misc matches ..0 run scoreboard players set #dps tm.misc 1
scoreboard players set #ttk tm.misc 2500
scoreboard players operation #ttk tm.misc /= #dps tm.misc
scoreboard players set @a[distance=..12] tm.hud_alert_cd 2
title @a[distance=..12] actionbar [{"text":"⚔ DPS (5s): ","color":"gold","bold":true},{"score":{"name":"#dps","objective":"tm.misc"},"color":"green","bold":true},{"text":"/s  |  Tổng 5s: ","color":"gray"},{"score":{"name":"#sum5","objective":"tm.misc"},"color":"aqua"},{"text":"  |  TTK T4 (2500 HP): ~","color":"gray"},{"score":{"name":"#ttk","objective":"tm.misc"},"color":"yellow"},{"text":"s","color":"yellow"}]
