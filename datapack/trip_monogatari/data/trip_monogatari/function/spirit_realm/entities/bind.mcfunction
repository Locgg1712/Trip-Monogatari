# Bind all entities summoned in this synchronous function, including the elevated label.
execute unless score @s tm.se_uid matches 1.. run scoreboard players add #next_se_uid tm.se_uid 1
execute unless score @s tm.se_uid matches 1.. run scoreboard players operation @s tm.se_uid = #next_se_uid tm.se_uid
scoreboard players operation #se_uid tm.se_uid = @s tm.se_uid
execute as @e[tag=tm.se_new,distance=..8] run scoreboard players operation @s tm.se_uid = #se_uid tm.se_uid
tag @e[tag=tm.se_new,distance=..8] remove tm.se_new
scoreboard players add @s tm.se_pose 0
scoreboard players set @s tm.se_anim 0
scoreboard players set @s tm.se_yaw 0
scoreboard players set @s tm.se_head 0
scoreboard players set @s tm.se_frame 0
tag @s add tm.se_flight_v3
