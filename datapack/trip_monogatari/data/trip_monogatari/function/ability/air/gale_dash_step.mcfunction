execute if score @s tm.b_step matches ..0 run return 0
scoreboard players remove @s tm.b_step 1
execute anchored feet positioned ^ ^ ^1.0 if block ~ ~ ~ #trip_monogatari:bending_replaceable if block ~ ~1 ~ #trip_monogatari:bending_replaceable run tp @s ~ ~ ~
execute anchored feet positioned ^ ^ ^1.0 if block ~ ~ ~ #trip_monogatari:bending_replaceable if block ~ ~1 ~ #trip_monogatari:bending_replaceable run particle minecraft:cloud ~ ~0.5 ~ 0.2 0.2 0.2 0.02 3
execute at @s if block ^ ^ ^1.0 #trip_monogatari:bending_replaceable if block ^ ^1 ^1.0 #trip_monogatari:bending_replaceable run function trip_monogatari:ability/air/gale_dash_step
