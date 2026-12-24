# Cancel charge cleanly (no full CD penalty) if player moves after initial 3-tick release grace!
execute if score @s tm.b_charge matches 17 run execute store result score @s tm.b_x run data get entity @s Pos[0] 1
execute if score @s tm.b_charge matches 17 run execute store result score @s tm.b_z run data get entity @s Pos[2] 1
execute store result score #cx tm.misc run data get entity @s Pos[0] 1
execute store result score #cz tm.misc run data get entity @s Pos[2] 1
scoreboard players set #moved tm.misc 0
execute if score @s tm.b_charge matches ..16 unless score #cx tm.misc = @s tm.b_x run scoreboard players set #moved tm.misc 1
execute if score @s tm.b_charge matches ..16 unless score #cz tm.misc = @s tm.b_z run scoreboard players set #moved tm.misc 1
execute if score #moved tm.misc matches 1 run scoreboard players set @s tm.b_charge 0
execute if score #moved tm.misc matches 1 run title @s actionbar {"text":"🔥 Đã hủy tụ lực Dragon's Breath!","color":"gray"}
execute if score #moved tm.misc matches 1 run return 0

particle minecraft:flame ~ ~1.3 ~ 0.5 0.4 0.5 0.03 6
scoreboard players remove @s tm.b_charge 1
execute if score @s tm.b_charge matches ..0 run function trip_monogatari:ability/fire/dragons_breath_fire
