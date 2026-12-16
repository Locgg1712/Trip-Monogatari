advancement revoke @s only trip_monogatari:event/ironclad_charge
execute unless score #curios_dp tm.cfg matches 1 run return 0
execute unless entity @s[tag=tm.curio.ironclad_gauntlets] run return 0
execute store result score #now tm.misc run time query gametime
execute if score #now tm.misc < @s tm.ic_cd run return 0
execute if score #now tm.misc < @s tm.ic_icd run return 0
execute if score #now tm.misc >= @s tm.ic_exp run scoreboard players set @s tm.ic_stacks 0
execute if score @s tm.ic_stacks matches ..2 run scoreboard players add @s tm.ic_stacks 1
scoreboard players operation @s tm.ic_icd = #now tm.misc
scoreboard players add @s tm.ic_icd 30
scoreboard players operation @s tm.ic_exp = #now tm.misc
scoreboard players add @s tm.ic_exp 200
playsound minecraft:block.anvil.place player @s ~ ~ ~ 0.4 1.6
scoreboard players set @s tm.hud_alert_cd 2
title @s actionbar [{"text":"✦ Chấn Lực Thiết Kỵ: ","color":"#38BDF8","bold":true},{"score":{"name":"@s","objective":"tm.ic_stacks"},"color":"gold","bold":true},{"text":"/3","color":"gray"}]
