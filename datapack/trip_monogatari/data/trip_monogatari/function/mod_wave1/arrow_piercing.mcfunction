tag @s add tm.w1_atk
scoreboard players set #w1_found tm.misc 0
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..64,nbt={HurtTime:10s}] at @s run scoreboard players set #w1_found tm.misc 1
execute if score #w1_found tm.misc matches 1 as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..64,nbt={HurtTime:10s}] at @s run function trip_monogatari:mod_wave1/hit_piercing
execute if score #w1_found tm.misc matches 0 as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..48] at @s run function trip_monogatari:mod_wave1/hit_piercing
tag @s remove tm.w1_atk
advancement revoke @s only trip_monogatari:event/wave1_hit_piercing
