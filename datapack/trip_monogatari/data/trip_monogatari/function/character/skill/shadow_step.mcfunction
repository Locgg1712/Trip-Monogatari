execute unless score #steps tm.misc matches 1.. run return 0
execute positioned ^ ^ ^1.0 unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:water run return 0
execute positioned ^ ^ ^1.0 unless block ~ ~1 ~ #minecraft:air unless block ~ ~1 ~ minecraft:water run return 0
execute positioned ^ ^ ^1.0 run tp @s ~ ~ ~
scoreboard players remove #steps tm.misc 1
execute positioned ^ ^ ^1.0 run function trip_monogatari:character/skill/shadow_step
