execute if score @s tm.elem_id matches 1.. run return 0
execute unless score @s tm.cand2 matches 1..9 run return 0
scoreboard players operation @s tm.elem_id = @s tm.cand2
scoreboard players set @s tm.awaken_t 3
playsound minecraft:block.beacon.activate master @s ~ ~ ~ 1.0 1.25
particle minecraft:end_rod ~ ~1.2 ~ 0.6 0.8 0.6 0.08 40 force
title @s title {"text":"✦ THỨC TỈNH NGUYÊN TỐ ✦","color":"gold","bold":true}
title @s subtitle {"text":"Đang cộng hưởng năng lượng...","color":"aqua"}
