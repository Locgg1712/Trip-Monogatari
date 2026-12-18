# Four Elements V3.0 — Multi-Part Spirit & Sentinel Rig Scoreboards
scoreboard objectives add tm.se_uid dummy
scoreboard objectives add tm.se_pose dummy
scoreboard objectives add tm.se_anim dummy
execute unless score #next_se_uid tm.se_uid matches 1.. run scoreboard players set #next_se_uid tm.se_uid 500
