scoreboard players set #rem tm.misc 1395
scoreboard players operation #rem tm.misc -= @s tm.xptome_xp
execute if score #rem tm.misc matches ..0 run title @s actionbar [{"text":"✦ XP Tome: ","color":"#4ADE80","bold":true},{"text":"Đã đầy (1395/1395 XP)!","color":"yellow"}]
execute if score #rem tm.misc matches ..0 run return 0
execute store result score #lvl tm.misc run experience query @s levels
execute store result score #pts tm.misc run experience query @s points
# Exact vanilla level cost for (L-1 -> L)
scoreboard players set #cost tm.misc 0
execute if score #lvl tm.misc matches 1..16 run scoreboard players operation #cost tm.misc = #lvl tm.misc
execute if score #lvl tm.misc matches 1..16 run scoreboard players set #m tm.misc 2
execute if score #lvl tm.misc matches 1..16 run scoreboard players operation #cost tm.misc *= #m tm.misc
execute if score #lvl tm.misc matches 1..16 run scoreboard players add #cost tm.misc 5
execute if score #lvl tm.misc matches 17..31 run scoreboard players operation #cost tm.misc = #lvl tm.misc
execute if score #lvl tm.misc matches 17..31 run scoreboard players set #m tm.misc 5
execute if score #lvl tm.misc matches 17..31 run scoreboard players operation #cost tm.misc *= #m tm.misc
execute if score #lvl tm.misc matches 17..31 run scoreboard players remove #cost tm.misc 43
execute if score #lvl tm.misc matches 32.. run scoreboard players operation #cost tm.misc = #lvl tm.misc
execute if score #lvl tm.misc matches 32.. run scoreboard players set #m tm.misc 9
execute if score #lvl tm.misc matches 32.. run scoreboard players operation #cost tm.misc *= #m tm.misc
execute if score #lvl tm.misc matches 32.. run scoreboard players remove #cost tm.misc 167
# Fast path: deposit 1 full level if it fits inside remaining cap
execute if score #lvl tm.misc matches 1.. if score #cost tm.misc <= #rem tm.misc run experience add @s -1 levels
execute if score #lvl tm.misc matches 1.. if score #cost tm.misc <= #rem tm.misc run scoreboard players operation @s tm.xptome_xp += #cost tm.misc
execute if score #lvl tm.misc matches 1.. if score #cost tm.misc <= #rem tm.misc run playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.65 1.35
execute if score #lvl tm.misc matches 1.. if score #cost tm.misc <= #rem tm.misc run title @s actionbar [{"text":"✦ XP Tome: ","color":"#4ADE80","bold":true},{"score":{"name":"@s","objective":"tm.xptome_xp"},"color":"green"},{"text":"/1395 XP (Cất 1 cấp)","color":"gray"}]
execute if score #lvl tm.misc matches 1.. if score #cost tm.misc <= #rem tm.misc run return 0
# Fallback: deposit partial current-level points safely
execute unless score #pts tm.misc matches 1.. run title @s actionbar [{"text":"✦ XP Tome: ","color":"#4ADE80","bold":true},{"text":"Không còn điểm XP lẻ để cất!","color":"yellow"}]
execute unless score #pts tm.misc matches 1.. run return 0
scoreboard players operation #take tm.misc = #pts tm.misc
execute if score #take tm.misc > #rem tm.misc run scoreboard players operation #take tm.misc = #rem tm.misc
scoreboard players set #neg tm.misc -1
scoreboard players operation #neg tm.misc *= #take tm.misc
execute store result storage trip_monogatari:mod_wave1 xp.amt int 1 run scoreboard players get #neg tm.misc
function trip_monogatari:mod_wave1/xp_tome_add_macro with storage trip_monogatari:mod_wave1 xp
scoreboard players operation @s tm.xptome_xp += #take tm.misc
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.6 1.5
title @s actionbar [{"text":"✦ XP Tome: ","color":"#4ADE80","bold":true},{"score":{"name":"@s","objective":"tm.xptome_xp"},"color":"green"},{"text":"/1395 XP","color":"gray"}]
