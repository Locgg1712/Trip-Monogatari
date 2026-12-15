execute unless score @s tm.elem_id matches 1..9 run tellraw @s [{"text":"[Nguyên Tố] ","color":"red"},{"text":"Bạn chưa Thức Tỉnh Nguyên Tố! Mở /trigger tm_char để rút 3 chọn 1.","color":"yellow"}]
execute unless score @s tm.elem_id matches 1..9 run return 0
execute store result score #now tm.misc run time query gametime
scoreboard players operation #rem tm.misc = @s tm.elem_cd_until
scoreboard players operation #rem tm.misc -= #now tm.misc
execute if score #rem tm.misc matches 1.. run scoreboard players add #rem tm.misc 19
scoreboard players set #c20 tm.misc 20
execute if score #rem tm.misc matches 1.. run scoreboard players operation #rem tm.misc /= #c20 tm.misc
execute if score #rem tm.misc matches 1.. run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.6 0.8
execute if score #rem tm.misc matches 1.. run title @s actionbar [{"text":"✦ Đang hồi chiêu Nguyên Tố: còn ","color":"red"},{"score":{"name":"#rem","objective":"tm.misc"},"color":"gold","bold":true},{"text":"s","color":"red"}]
execute if score #rem tm.misc matches 1.. run scoreboard players set @s tm.hud_alert_cd 2
execute if score #rem tm.misc matches 1.. run return 0
scoreboard players set #skill_cd tm.misc 0
tag @s add tm.caster_tmp
execute if score @s tm.elem_id matches 1 run function trip_monogatari:character/skill/fire
execute if score @s tm.elem_id matches 2 run function trip_monogatari:character/skill/water
execute if score @s tm.elem_id matches 3 run function trip_monogatari:character/skill/wind
execute if score @s tm.elem_id matches 4 run function trip_monogatari:character/skill/earth
execute if score @s tm.elem_id matches 5 run function trip_monogatari:character/skill/lightning
execute if score @s tm.elem_id matches 6 run function trip_monogatari:character/skill/ice
execute if score @s tm.elem_id matches 7 run function trip_monogatari:character/skill/light
execute if score @s tm.elem_id matches 8 run function trip_monogatari:character/skill/shadow
execute if score @s tm.elem_id matches 9 run function trip_monogatari:character/skill/void
tag @s remove tm.caster_tmp
scoreboard players set #c85 tm.misc 85
scoreboard players set #c100 tm.misc 100
execute if score @s tm.race_id matches 3 run scoreboard players operation #skill_cd tm.misc *= #c85 tm.misc
execute if score @s tm.race_id matches 3 run scoreboard players operation #skill_cd tm.misc /= #c100 tm.misc
execute if score #skill_cd tm.misc matches 1..159 run scoreboard players set #skill_cd tm.misc 160
execute if score #skill_cd tm.misc matches 1.. run scoreboard players operation @s tm.elem_cd_until = #now tm.misc
execute if score #skill_cd tm.misc matches 1.. run scoreboard players operation @s tm.elem_cd_until += #skill_cd tm.misc
