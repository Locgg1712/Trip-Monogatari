execute store result score #now tm.misc run time query gametime
scoreboard players operation @s tm.elem_cd_sec = @s tm.elem_cd_until
scoreboard players operation @s tm.elem_cd_sec -= #now tm.misc
execute if score @s tm.elem_cd_sec matches ..0 run scoreboard players set @s tm.elem_cd_sec 0
execute if score @s tm.elem_cd_sec matches 1.. run scoreboard players add @s tm.elem_cd_sec 19
scoreboard players set #c20 tm.misc 20
execute if score @s tm.elem_cd_sec matches 1.. run scoreboard players operation @s tm.elem_cd_sec /= #c20 tm.misc
