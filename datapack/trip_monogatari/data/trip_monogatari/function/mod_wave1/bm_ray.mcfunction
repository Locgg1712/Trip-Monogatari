execute if score #bm_done tm.misc matches 1 run return 0
execute if block ~ ~ ~ minecraft:nether_wart[age=2] run setblock ~ ~ ~ minecraft:nether_wart[age=3] replace
execute if block ~ ~ ~ minecraft:nether_wart[age=2] run scoreboard players set #bm_done tm.misc 1
execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:nether_wart[age=1] run setblock ~ ~ ~ minecraft:nether_wart[age=2] replace
execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:nether_wart[age=1] run scoreboard players set #bm_done tm.misc 1
execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:nether_wart[age=0] run setblock ~ ~ ~ minecraft:nether_wart[age=1] replace
execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:nether_wart[age=0] run scoreboard players set #bm_done tm.misc 1
execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:sugar_cane if block ~ ~1 ~ minecraft:air unless block ~ ~-2 ~ minecraft:sugar_cane store success score #bm_done tm.misc run setblock ~ ~1 ~ minecraft:sugar_cane
execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:cactus if block ~ ~1 ~ minecraft:air unless block ~ ~-2 ~ minecraft:cactus if block ~1 ~1 ~ minecraft:air if block ~-1 ~1 ~ minecraft:air if block ~ ~1 ~1 minecraft:air if block ~ ~1 ~-1 minecraft:air store success score #bm_done tm.misc run setblock ~ ~1 ~ minecraft:cactus
execute if score #bm_done tm.misc matches 0 if block ~ ~ ~ minecraft:vine if block ~ ~-1 ~ minecraft:air store success score #bm_done tm.misc run setblock ~ ~-1 ~ minecraft:vine
execute if score #bm_done tm.misc matches 1 run particle minecraft:happy_villager ~ ~0.4 ~ 0.3 0.3 0.3 0.02 10
scoreboard players remove #bm_steps tm.misc 1
execute if score #bm_done tm.misc matches 0 if score #bm_steps tm.misc matches 1.. positioned ^ ^ ^0.5 run function trip_monogatari:mod_wave1/bm_ray
