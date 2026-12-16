kill @n[type=minecraft:interaction,tag=tm.spirit_trial_node,distance=..4.5]
scoreboard players add @s tm.sr_trial_prog 1
playsound minecraft:block.note_block.chime player @s ~ ~ ~ 1 1.35
particle minecraft:end_rod ~ ~1 ~ 0.4 0.5 0.4 0.04 16

# Fire transitions (3, 3, 3)
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/fire_spawn_s2
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 2 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/fire_spawn_s3
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 3 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/reward_fire

# Water transitions (3, 4, 3)
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/water_spawn_s2
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 3 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/reward_water

# Air transitions (3, 3, 3)
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/air_spawn_s2
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 2 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/air_spawn_s3
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 3 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/reward_air

# Earth transitions (4, 3, 4)
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_prog matches 4.. run return run function trip_monogatari:spirit_realm/trials/earth_spawn_s2
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 2 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/earth_spawn_s3
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 3 if score @s tm.sr_trial_prog matches 4.. run return run function trip_monogatari:spirit_realm/trials/reward_earth
