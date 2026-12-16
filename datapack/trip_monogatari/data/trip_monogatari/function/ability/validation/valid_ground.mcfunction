scoreboard players set #ground_ok tm.b_ok 0
execute unless block ~ ~-1 ~ #trip_monogatari:bending_replaceable run scoreboard players set #ground_ok tm.b_ok 1
execute if score #ground_ok tm.b_ok matches 0 run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.6 0.75
execute if score #ground_ok tm.b_ok matches 0 run title @s actionbar {"text":"🪨 Cần đứng vững trên mặt đất hợp lệ — không trừ CD!","color":"yellow"}
execute if score #ground_ok tm.b_ok matches 0 run scoreboard players set @s tm.hud_alert_cd 2
