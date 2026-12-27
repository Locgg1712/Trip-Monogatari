execute unless score @s tm.skill_slot matches 1..3 run scoreboard players set @s tm.skill_slot 1
scoreboard players set @s tm.elem_cd_sec 0
execute if score @s tm.skill_slot matches 1 if score @s tm.cd_b1 matches 1.. run scoreboard players operation @s tm.elem_cd_sec = @s tm.cd_b1
execute if score @s tm.skill_slot matches 2 if score @s tm.cd_b2 matches 1.. run scoreboard players operation @s tm.elem_cd_sec = @s tm.cd_b2
execute if score @s tm.skill_slot matches 3 if score @s tm.cd_b3 matches 1.. run scoreboard players operation @s tm.elem_cd_sec = @s tm.cd_b3
execute if score @s tm.elem_cd_sec matches 1.. run scoreboard players add @s tm.elem_cd_sec 19
scoreboard players set #c20 tm.misc 20
execute if score @s tm.elem_cd_sec matches 1.. run scoreboard players operation @s tm.elem_cd_sec /= #c20 tm.misc
