# Active bobber within 32b? Run oscillating tension bar; otherwise decay sweet-spot grace
execute unless entity @e[type=minecraft:fishing_bobber,distance=..32] run return run function trip_monogatari:fishing_v2/decay_grace
# Initialize direction & cursor cleanly on first cast
scoreboard players add @s tm.fish_bar 0
scoreboard players add @s tm.fish_step 0
execute unless score @s tm.fish_dir matches -1..1 run scoreboard players set @s tm.fish_dir 1
execute if score @s tm.fish_dir matches 0 run scoreboard players set @s tm.fish_dir 1
# Advance bar every 4 ticks (2 calls of 2t = 0.2s per notch -> crisp & lag-friendly)
scoreboard players add @s tm.fish_step 1
execute if score @s tm.fish_step matches 2.. run scoreboard players set @s tm.fish_step 0
execute if score @s tm.fish_step matches 0 if score @s tm.fish_dir matches 1 run scoreboard players add @s tm.fish_bar 1
execute if score @s tm.fish_step matches 0 if score @s tm.fish_dir matches -1 run scoreboard players remove @s tm.fish_bar 1
execute if score @s tm.fish_bar matches 6.. run scoreboard players set @s tm.fish_bar 6
execute if score @s tm.fish_bar matches 6.. run scoreboard players set @s tm.fish_dir -1
execute if score @s tm.fish_bar matches ..0 run scoreboard players set @s tm.fish_bar 0
execute if score @s tm.fish_bar matches ..0 run scoreboard players set @s tm.fish_dir 1
# Sweet spot center (notch 3) sets tm.fish_sweet=1 + 6t (0.3s) ping grace window
execute if score @s tm.fish_bar matches 3 run scoreboard players set @s tm.fish_sweet 1
execute if score @s tm.fish_bar matches 3 run scoreboard players set @s tm.fish_grace 3
execute unless score @s tm.fish_bar matches 3 if score @s tm.fish_grace matches 1.. run function trip_monogatari:fishing_v2/decay_grace
execute if score @s tm.fish_bar matches 0 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"aqua"},{"text":"[","color":"dark_gray"},{"text":"●","color":"red","bold":true},{"text":" ■ ■ ","color":"gray"},{"text":"| ★ |","color":"gold"},{"text":" ■ ■ ■","color":"gray"},{"text":"]","color":"dark_gray"}]
execute if score @s tm.fish_bar matches 1 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"aqua"},{"text":"[","color":"dark_gray"},{"text":"■ ","color":"gray"},{"text":"●","color":"yellow","bold":true},{"text":" ■ ","color":"gray"},{"text":"| ★ |","color":"gold"},{"text":" ■ ■ ■","color":"gray"},{"text":"]","color":"dark_gray"}]
execute if score @s tm.fish_bar matches 2 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"aqua"},{"text":"[","color":"dark_gray"},{"text":"■ ■ ","color":"gray"},{"text":"●","color":"green","bold":true},{"text":" ","color":"gray"},{"text":"| ★ |","color":"gold"},{"text":" ■ ■ ■","color":"gray"},{"text":"] ","color":"dark_gray"},{"text":"Sắp Tới!","color":"green"}]
execute if score @s tm.fish_bar matches 3 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"gold","bold":true},{"text":"[","color":"yellow"},{"text":"■ ■ ■ ","color":"dark_gray"},{"text":"| ✦ ★ ✦ |","color":"gold","bold":true},{"text":" ■ ■ ■","color":"dark_gray"},{"text":"] ","color":"yellow"},{"text":"★ TÂM VÀNG!","color":"green","bold":true}]
execute if score @s tm.fish_bar matches 4 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"aqua"},{"text":"[","color":"dark_gray"},{"text":"■ ■ ■ ","color":"gray"},{"text":"| ★ |","color":"gold"},{"text":" ","color":"gray"},{"text":"●","color":"green","bold":true},{"text":" ■ ■","color":"gray"},{"text":"] ","color":"dark_gray"},{"text":"Sắp Tới!","color":"green"}]
execute if score @s tm.fish_bar matches 5 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"aqua"},{"text":"[","color":"dark_gray"},{"text":"■ ■ ■ ","color":"gray"},{"text":"| ★ |","color":"gold"},{"text":" ■ ","color":"gray"},{"text":"●","color":"yellow","bold":true},{"text":" ■","color":"gray"},{"text":"]","color":"dark_gray"}]
execute if score @s tm.fish_bar matches 6 run title @s actionbar [{"text":"🎣 Căng Dây: ","color":"aqua"},{"text":"[","color":"dark_gray"},{"text":"■ ■ ■ ","color":"gray"},{"text":"| ★ |","color":"gold"},{"text":" ■ ■ ","color":"gray"},{"text":"●","color":"red","bold":true},{"text":"]","color":"dark_gray"}]
