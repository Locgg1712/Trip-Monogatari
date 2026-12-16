# Input: #req_el tm.b_ok (1=FIRE,2=WATER,3=AIR,4=EARTH) -> Output: #ok tm.b_ok (1/0)
scoreboard players set #ok tm.b_ok 0
execute if score @s tm.elem_id = #req_el tm.b_ok run scoreboard players set #ok tm.b_ok 1
execute if entity @s[tag=tm.admin] run scoreboard players set #ok tm.b_ok 1
execute if score #ok tm.b_ok matches 0 run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.6 0.7
execute if score #ok tm.b_ok matches 0 run title @s actionbar {"text":"✦ Bạn chưa liên kết đúng Nguyên Tố cho Ấn Kỹ Năng này!","color":"red"}
execute if score #ok tm.b_ok matches 0 run scoreboard players set @s tm.hud_alert_cd 2
