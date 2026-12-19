advancement revoke @s only trip_monogatari:event/wave1_bone_meal
execute store result score #now tm.misc run time query gametime
execute if score #now tm.misc < @s tm.w1_bm_cd run return 0
scoreboard players operation @s tm.w1_bm_cd = #now tm.misc
scoreboard players add @s tm.w1_bm_cd 4
scoreboard players set #bm_done tm.misc 0
scoreboard players set #bm_steps tm.misc 12
execute anchored eyes positioned ^ ^ ^0.5 run function trip_monogatari:mod_wave1/bm_ray
execute if score #bm_done tm.misc matches 1 if entity @s[gamemode=survival] run clear @s minecraft:bone_meal 1
