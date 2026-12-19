execute unless score @s tm.xptome_xp matches 1.. run title @s actionbar [{"text":"✦ XP Tome: ","color":"#4ADE80","bold":true},{"text":"Đang trống (0/1395 XP)!","color":"yellow"}]
execute unless score @s tm.xptome_xp matches 1.. run return 0
scoreboard players operation #give tm.misc = @s tm.xptome_xp
execute if score #give tm.misc matches 101.. run scoreboard players set #give tm.misc 100
scoreboard players operation @s tm.xptome_xp -= #give tm.misc
execute store result storage trip_monogatari:mod_wave1 xp.amt int 1 run scoreboard players get #give tm.misc
function trip_monogatari:mod_wave1/xp_tome_add_macro with storage trip_monogatari:mod_wave1 xp
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 0.75 1.15
title @s actionbar [{"text":"✦ XP Tome: ","color":"#4ADE80","bold":true},{"score":{"name":"@s","objective":"tm.xptome_xp"},"color":"green"},{"text":"/1395 XP (Rút +","color":"gray"},{"score":{"name":"#give","objective":"tm.misc"},"color":"aqua"},{"text":" XP)","color":"gray"}]
