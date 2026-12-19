execute store result score #now tm.misc run time query gametime
execute if score #now tm.misc < @s tm.w1_lit_cd run advancement revoke @s only trip_monogatari:event/wave1_hit_lightning
execute if score #now tm.misc < @s tm.w1_lit_cd run return 0
scoreboard players operation @s tm.w1_lit_cd = #now tm.misc
scoreboard players add @s tm.w1_lit_cd 80
tag @s add tm.w1_atk
scoreboard players set #w1_found tm.misc 0
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..64,nbt={HurtTime:10s}] at @s run scoreboard players set #w1_found tm.misc 1
execute if score #w1_found tm.misc matches 1 as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..64,nbt={HurtTime:10s}] at @s run function trip_monogatari:mod_wave1/hit_lightning
execute if score #w1_found tm.misc matches 0 as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..48] at @s run function trip_monogatari:mod_wave1/hit_lightning
tag @s remove tm.w1_atk
advancement revoke @s only trip_monogatari:event/wave1_hit_lightning
