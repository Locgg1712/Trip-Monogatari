scoreboard players set #req_el tm.b_ok 3
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 1
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0

scoreboard players set @s tm.cd_b1 360
scoreboard players set @s tm.b_shield_t 80
execute store result score @s tm.b_x run data get entity @s Pos[0] 1
execute store result score @s tm.b_z run data get entity @s Pos[2] 1
effect give @s minecraft:resistance 4 1 true
playsound minecraft:entity.breeze.inhale player @a[distance=..18] ~ ~ ~ 0.9 1.2
title @s actionbar {"text":"🌪 Air Shield kích hoạt (Đứng yên tại chỗ 4s!)","color":"#E8F0E8"}
scoreboard players set @s tm.hud_alert_cd 2
