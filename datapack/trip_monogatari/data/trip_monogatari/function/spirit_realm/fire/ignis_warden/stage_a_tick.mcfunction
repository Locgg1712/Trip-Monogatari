scoreboard players add @s tm.trial_phase 1
execute if score @s tm.trial_phase matches 4.. run scoreboard players set @s tm.trial_phase 0
scoreboard players operation #pid tm.pid = @s tm.pid
execute if score @s tm.trial_phase matches 2 at @e[type=minecraft:marker,tag=tm.fire_vent,distance=..26] run particle minecraft:ash ~ ~1.5 ~ 0.6 0.8 0.6 0.02 18
execute if score @s tm.trial_phase matches 2 run playsound minecraft:block.campfire.crackle player @s ~ ~ ~ 0.9 1.4
execute if score @s tm.trial_phase matches 2 run title @s actionbar {"text":"⚠ Lỗ Nhiệt Sắp Phun! Nấp vào Hốc Trú Ẩn!","color":"gold","bold":true}
execute if score @s tm.trial_phase matches 3 at @e[type=minecraft:marker,tag=tm.fire_vent,distance=..26] run particle minecraft:flame ~ ~1.0 ~ 0.8 1.4 0.8 0.06 24
execute if score @s tm.trial_phase matches 3 at @e[type=minecraft:marker,tag=tm.fire_vent,distance=..26] if entity @s[distance=..2.6] if score @n[type=minecraft:marker,tag=tm.fire_vent,distance=..0.01] tm.pid = #pid tm.pid at @s run tp @s ^ ^0.2 ^-2.5
execute if score @s tm.trial_phase matches 3 at @e[type=minecraft:marker,tag=tm.fire_vent,distance=..26] if entity @s[distance=..2.6] run playsound minecraft:entity.blaze.shoot player @s ~ ~ ~ 0.5 0.9
