advancement revoke @s only trip_monogatari:event/class_on_hurt
execute if score @s tm.cls_perk_cd matches 1.. run return 0
# Warrior T3 Bất Khuất Phản Sinh: Regen I (3s, 12s CD) when HP <= 8
execute if entity @s[tag=tm.cn.war_un_3] store result score #chp tm.misc run data get entity @s Health 1
execute if entity @s[tag=tm.cn.war_un_3] if score #chp tm.misc matches ..8 run effect give @s minecraft:regeneration 3 0 true
execute if entity @s[tag=tm.cn.war_un_3] if score #chp tm.misc matches ..8 run scoreboard players set @s tm.cls_perk_cd 12
execute if entity @s[tag=tm.cn.war_un_3] if score #chp tm.misc matches ..8 run particle minecraft:heart ~ ~1.2 ~ 0.4 0.3 0.4 0.02 5 force @a[distance=..24]
# Paladin T3 Phán Quyết Phản Chấn: 2 magic pulse around 4b (5s CD)
execute if entity @s[tag=tm.cn.pal_rt_3] unless score @s tm.cls_perk_cd matches 1.. run function trip_monogatari:classes/perk_paladin_counter
