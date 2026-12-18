# Cast the skill in #cast_s tm.misc (1..3) for player's bound element tm.elem_id (1..4)
scoreboard players operation @s tm.skill_slot = #cast_s tm.misc
execute if score @s tm.elem_id matches 1 if score #cast_s tm.misc matches 1 run return run function trip_monogatari:ability/fire/fire_blast
execute if score @s tm.elem_id matches 1 if score #cast_s tm.misc matches 2 run return run function trip_monogatari:ability/fire/flame_wave
execute if score @s tm.elem_id matches 1 if score #cast_s tm.misc matches 3 run return run function trip_monogatari:ability/fire/dragons_breath_start
execute if score @s tm.elem_id matches 2 if score #cast_s tm.misc matches 1 run return run function trip_monogatari:ability/water/water_whip
execute if score @s tm.elem_id matches 2 if score #cast_s tm.misc matches 2 run return run function trip_monogatari:ability/water/water_shield
execute if score @s tm.elem_id matches 2 if score #cast_s tm.misc matches 3 run return run function trip_monogatari:ability/water/tidal_push
execute if score @s tm.elem_id matches 3 if score #cast_s tm.misc matches 1 run return run function trip_monogatari:ability/air/air_shield_start
execute if score @s tm.elem_id matches 3 if score #cast_s tm.misc matches 2 run return run function trip_monogatari:ability/air/gale_dash
execute if score @s tm.elem_id matches 3 if score #cast_s tm.misc matches 3 run return run function trip_monogatari:ability/air/repelling_gust
execute if score @s tm.elem_id matches 4 if score #cast_s tm.misc matches 1 run return run function trip_monogatari:ability/earth/stone_wall
execute if score @s tm.elem_id matches 4 if score #cast_s tm.misc matches 2 run return run function trip_monogatari:ability/earth/seismic_stomp
execute if score @s tm.elem_id matches 4 if score #cast_s tm.misc matches 3 run return run function trip_monogatari:ability/earth/boulder_shot
