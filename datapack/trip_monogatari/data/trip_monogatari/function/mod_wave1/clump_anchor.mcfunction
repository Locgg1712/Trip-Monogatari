execute unless entity @e[type=minecraft:experience_orb,distance=0.01..2.5] run return 0
execute store result score #cl_sum tm.misc run data get entity @s Value 1
execute as @e[type=minecraft:experience_orb,distance=0.01..2.5] run function trip_monogatari:mod_wave1/clump_absorb
execute if score #cl_sum tm.misc matches 32001.. run scoreboard players set #cl_sum tm.misc 32000
execute store result storage trip_monogatari:mod_wave1 cl.val int 1 run scoreboard players get #cl_sum tm.misc
function trip_monogatari:mod_wave1/clump_set_macro with storage trip_monogatari:mod_wave1 cl
tag @s add tm.clumped
