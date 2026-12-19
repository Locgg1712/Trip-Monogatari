# Sum all 6 valid Sculk block mined counters and clear unconditionally
scoreboard players set #sculk_delta tm.misc 0
scoreboard players operation #sculk_delta tm.misc += @s tm.m_sculk
scoreboard players operation #sculk_delta tm.misc += @s tm.m_sculk_vein
scoreboard players operation #sculk_delta tm.misc += @s tm.m_sculk_sensor
scoreboard players operation #sculk_delta tm.misc += @s tm.m_sculk_csensor
scoreboard players operation #sculk_delta tm.misc += @s tm.m_sculk_cat
scoreboard players operation #sculk_delta tm.misc += @s tm.m_sculk_shr
scoreboard players set @s tm.m_sculk 0
scoreboard players set @s tm.m_sculk_vein 0
scoreboard players set @s tm.m_sculk_sensor 0
scoreboard players set @s tm.m_sculk_csensor 0
scoreboard players set @s tm.m_sculk_cat 0
scoreboard players set @s tm.m_sculk_shr 0
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"sculk_pickaxe"}] run return 0
execute if score #now tm.misc < @s tm.sculk_cd run return 0
scoreboard players operation @s tm.sculk_res += #sculk_delta tm.misc
execute if score @s tm.sculk_res matches 1..9 run scoreboard players set @s tm.hud_alert_cd 2
execute if score @s tm.sculk_res matches 1..9 run title @s actionbar [{"text":"✦ Echo Resonance: ","color":"#22D3EE","bold":true},{"score":{"name":"@s","objective":"tm.sculk_res"},"color":"aqua"},{"text":"/10 Sculk","color":"gray"}]
execute unless score @s tm.sculk_res matches 10.. run return 0
scoreboard players set @s tm.sculk_res 0
scoreboard players operation @s tm.sculk_cd = #now tm.misc
scoreboard players add @s tm.sculk_cd 600
give @s minecraft:echo_shard 1
playsound minecraft:block.sculk_charge.spread player @s ~ ~ ~ 0.8 1.3
scoreboard players set @s tm.hud_alert_cd 2
title @s actionbar [{"text":"✦ Echo Resonance: ","color":"#22D3EE","bold":true},{"text":"+1 Echo Shard! (CD 30s)","color":"green"}]
