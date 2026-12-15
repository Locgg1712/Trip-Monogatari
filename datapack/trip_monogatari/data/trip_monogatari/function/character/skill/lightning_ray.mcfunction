execute unless score #steps tm.misc matches 1.. run return 0
execute if score #hit_found tm.misc matches 1 run return 0
execute unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:water run return 0
particle minecraft:electric_spark ~ ~ ~ 0.1 0.1 0.1 0.02 4
execute if entity @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,type=!player,distance=..1.6] run function trip_monogatari:character/skill/lightning_hit
scoreboard players remove #steps tm.misc 1
execute if score #hit_found tm.misc matches 0 positioned ^ ^ ^1.0 run function trip_monogatari:character/skill/lightning_ray
