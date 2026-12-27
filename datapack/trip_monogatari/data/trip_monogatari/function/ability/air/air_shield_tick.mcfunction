execute store result score #cx tm.misc run data get entity @s Pos[0] 1
execute store result score #cz tm.misc run data get entity @s Pos[2] 1
scoreboard players set #cancel tm.misc 0
execute unless score #cx tm.misc = @s tm.b_x run scoreboard players set #cancel tm.misc 1
execute unless score #cz tm.misc = @s tm.b_z run scoreboard players set #cancel tm.misc 1
execute if score #cancel tm.misc matches 1 run scoreboard players set @s tm.b_shield_t 0
execute if score #cancel tm.misc matches 1 run effect clear @s minecraft:resistance
execute if score #cancel tm.misc matches 1 run title @s actionbar {"text":"🌪 Air Shield đã tắt do rời thế đứng yên.","color":"gray"}
execute if score #cancel tm.misc matches 1 run return 0

scoreboard players remove @s tm.b_shield_t 1
execute if score #tick tm.clock matches 0 run particle minecraft:cloud ~ ~1.1 ~ 1.1 0.6 1.1 0.03 14
execute if score #tick tm.clock matches 10 run particle minecraft:white_ash ~ ~1.2 ~ 1.1 0.6 1.1 0.02 12
kill @e[type=minecraft:arrow,distance=..2.6,nbt={inGround:0b}]
# Gentle wind push on close non-boss mobs
tag @s add tm.caster_tmp
execute as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,tag=!tm.caster_tmp,tag=!trip_boss,distance=..2.6] at @s facing entity @p[tag=tm.caster_tmp] eyes rotated ~ 0 if block ^ ^0 ^-0.4 #trip_monogatari:bending_replaceable if block ^ ^1 ^-0.4 #trip_monogatari:bending_replaceable if block ^ ^0 ^-0.8 #trip_monogatari:bending_replaceable if block ^ ^1 ^-0.8 #trip_monogatari:bending_replaceable if block ^ ^0 ^-1.2 #trip_monogatari:bending_replaceable if block ^ ^1 ^-1.2 #trip_monogatari:bending_replaceable positioned ^ ^ ^-1.2 run tp @s ~ ~0.1 ~
tag @s remove tm.caster_tmp
