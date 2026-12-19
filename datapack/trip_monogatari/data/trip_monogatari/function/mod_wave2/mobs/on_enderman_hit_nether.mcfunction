advancement revoke @s only trip_monogatari:event/wave2_enderman_hit_nether
scoreboard players set #cf tm.misc 0
execute store result score #cf tm.misc run data get entity @s Fire 1
execute if score #cf tm.misc matches ..59 run data modify entity @s Fire set value 60s
particle minecraft:flame ~ ~1.0 ~ 0.35 0.45 0.35 0.04 12
