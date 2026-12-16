# Input: #req_slot tm.b_ok (1..3) -> Output: #cd_ok tm.b_ok (1/0)
scoreboard players set #cd_ok tm.b_ok 1
scoreboard players set #rem tm.misc 0
execute if score #req_slot tm.b_ok matches 1 run scoreboard players operation #rem tm.misc = @s tm.cd_b1
execute if score #req_slot tm.b_ok matches 2 run scoreboard players operation #rem tm.misc = @s tm.cd_b2
execute if score #req_slot tm.b_ok matches 3 run scoreboard players operation #rem tm.misc = @s tm.cd_b3
execute if score #rem tm.misc matches 1.. run scoreboard players set #cd_ok tm.b_ok 0
execute if score #rem tm.misc matches 1.. run scoreboard players add #rem tm.misc 19
scoreboard players set #c20 tm.misc 20
execute if score #rem tm.misc matches 1.. run scoreboard players operation #rem tm.misc /= #c20 tm.misc
execute if score #cd_ok tm.b_ok matches 0 run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.5 0.8
execute if score #cd_ok tm.b_ok matches 0 run title @s actionbar [{"text":"⏳ Đang hồi chiêu: còn ","color":"red"},{"score":{"name":"#rem","objective":"tm.misc"},"color":"gold","bold":true},{"text":"s","color":"red"}]
execute if score #cd_ok tm.b_ok matches 0 run scoreboard players set @s tm.hud_alert_cd 2
