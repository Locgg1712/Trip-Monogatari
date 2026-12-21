execute if entity @s[tag=tm.core_handled_bind] run tag @s remove tm.core_handled_bind
execute if score @s tm.elem_id matches 1..4 run scoreboard players set @s tm.sr_ritual_el 0
execute if score @s tm.elem_id matches 1..4 run return 0
scoreboard players set #empty tm.misc 0
execute unless items entity @s container.0 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.1 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.2 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.3 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.4 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.5 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.6 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.7 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.8 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.9 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.10 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.11 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.12 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.13 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.14 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.15 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.16 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.17 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.18 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.19 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.20 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.21 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.22 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.23 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.24 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.25 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.26 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.27 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.28 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.29 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.30 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.31 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.32 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.33 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.34 * run scoreboard players add #empty tm.misc 1
execute unless items entity @s container.35 * run scoreboard players add #empty tm.misc 1
execute if score #empty tm.misc matches ..1 run scoreboard players set @s tm.sr_ritual_el 0
execute if score #empty tm.misc matches ..1 run return run tellraw @s {"text":"Cần trống thêm 2 ô để nhận đủ 3 ấn. Linh hồn vẫn được giữ lại.","color":"yellow"}
execute if score @s tm.sr_ritual_el matches 1 if entity @s[tag=tm.spirit_trial_done.FIRE] if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.FIRE,distance=..5.5] if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"FIRE"}] run return run function trip_monogatari:spirit_realm/ritual/finish_fire
execute if score @s tm.sr_ritual_el matches 2 if entity @s[tag=tm.spirit_trial_done.WATER] if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.WATER,distance=..5.5] if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"WATER"}] run return run function trip_monogatari:spirit_realm/ritual/finish_water
execute if score @s tm.sr_ritual_el matches 3 if entity @s[tag=tm.spirit_trial_done.AIR] if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.AIR,distance=..5.5] if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"AIR"}] run return run function trip_monogatari:spirit_realm/ritual/finish_air
execute if score @s tm.sr_ritual_el matches 4 if entity @s[tag=tm.spirit_trial_done.EARTH] if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.EARTH,distance=..5.5] if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"EARTH"}] run return run function trip_monogatari:spirit_realm/ritual/finish_earth
scoreboard players set @s tm.sr_ritual_el 0
tellraw @s {"text":"Liên kết gián đoạn. Hãy đứng gần bệ và giữ đúng linh hồn trên tay.","color":"yellow"}
