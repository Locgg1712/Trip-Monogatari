scoreboard objectives add tm.se_uid dummy
scoreboard objectives add tm.se_pose dummy
scoreboard objectives add tm.se_frame dummy
scoreboard objectives add tm.se_anim dummy
scoreboard objectives add tm.se_yaw dummy
scoreboard objectives add tm.se_head dummy
execute unless score #next_se_uid tm.se_uid matches 1.. run scoreboard players set #next_se_uid tm.se_uid 500
