execute unless entity @p[gamemode=!spectator,distance=0.8..6] if score @s tm.se_head matches 0 run return 0
scoreboard players operation #target tm.se_yaw = @s tm.se_yaw
execute if entity @p[gamemode=!spectator,distance=0.8..6] run rotate @s facing entity @p[gamemode=!spectator,distance=0.8..6] feet
execute if entity @p[gamemode=!spectator,distance=0.8..6] store result score #target tm.se_yaw run data get entity @s Rotation[0] 1
scoreboard players operation #delta tm.se_yaw = #target tm.se_yaw
scoreboard players operation #delta tm.se_yaw -= @s tm.se_yaw
execute if score #delta tm.se_yaw matches 181.. run scoreboard players remove #delta tm.se_yaw 360
execute if score #delta tm.se_yaw matches ..-181 run scoreboard players add #delta tm.se_yaw 360
# Turn 12 degrees per four ticks outside the resting cone. Eyes lead by up to 24 degrees.
scoreboard players set #step tm.se_yaw 0
execute if score #delta tm.se_yaw matches 13.. run scoreboard players set #step tm.se_yaw 12
execute if score #delta tm.se_yaw matches ..-13 run scoreboard players set #step tm.se_yaw -12
scoreboard players operation #delta tm.se_yaw -= #step tm.se_yaw
execute if score #delta tm.se_yaw matches 25.. run scoreboard players set #delta tm.se_yaw 24
execute if score #delta tm.se_yaw matches ..-25 run scoreboard players set #delta tm.se_yaw -24
scoreboard players operation #delta tm.se_yaw -= @s tm.se_head
execute if score #step tm.se_yaw matches 0 if score #delta tm.se_yaw matches 0 run return 0
execute if score #delta tm.se_yaw matches 11.. run scoreboard players set #delta tm.se_yaw 10
execute if score #delta tm.se_yaw matches ..-11 run scoreboard players set #delta tm.se_yaw -10
scoreboard players operation @s tm.se_head += #delta tm.se_yaw
scoreboard players operation @s tm.se_yaw += #step tm.se_yaw
execute if score @s tm.se_yaw matches 181.. run scoreboard players remove @s tm.se_yaw 360
execute if score @s tm.se_yaw matches ..-181 run scoreboard players add @s tm.se_yaw 360
scoreboard players operation #se_uid tm.se_uid = @s tm.se_uid
scoreboard players operation #head tm.se_yaw = @s tm.se_yaw
scoreboard players operation #head tm.se_yaw += @s tm.se_head
execute store result storage trip_monogatari:spirit_motion body int 1 run scoreboard players get @s tm.se_yaw
execute store result storage trip_monogatari:spirit_motion head int 1 run scoreboard players get #head tm.se_yaw
function trip_monogatari:spirit_realm/entities/orient with storage trip_monogatari:spirit_motion
