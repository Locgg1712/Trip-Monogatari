# Move 1: Ender Laser Sweep (1.5s telegraph -> beam ray, 15s CD)
scoreboard players set #drg_cd tm.drg_cd 15
execute unless entity @p[gamemode=survival,distance=..96] run return 0
title @a[distance=..96] actionbar {"text":"✦ Rồng Ender tụ Tia Hư Không (1.5s)! Né khỏi đường ngắm!","color":"#C084FC","bold":true}
playsound minecraft:block.beacon.power_select hostile @a[distance=..96] ~ ~ ~ 2.2 0.65
kill @e[type=minecraft:marker,tag=tm.drg_laser,distance=..160]
summon minecraft:marker ~ ~1.5 ~ {Tags:["tm.drg_anchor","tm.drg_laser"]}
execute as @n[type=minecraft:marker,tag=tm.drg_laser] at @s facing entity @p[gamemode=survival,distance=..96] eyes run tp @s ~ ~ ~ ~ ~
execute as @n[type=minecraft:marker,tag=tm.drg_laser] at @s run function trip_monogatari:dragon_addon/laser_telegraph
schedule function trip_monogatari:dragon_addon/laser_fire 30t replace
