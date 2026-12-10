execute store result score @s tm.relic_cd run time query gametime
particle minecraft:enchant ~ ~1.2 ~ 0.8 0.5 0.8 0.25 18 force
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..14] run effect give @s minecraft:glowing 6 0 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..14] run effect give @s minecraft:weakness 4 0 true
