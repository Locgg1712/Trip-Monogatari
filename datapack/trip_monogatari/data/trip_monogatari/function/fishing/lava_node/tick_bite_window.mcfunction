scoreboard players remove @s tm.lava_window 1
# Rapid bright pulsing ember beacon every 3 ticks while bite is ready
execute if score @s tm.lava_window matches 47 run particle minecraft:dust{color:[1.0,0.88,0.2],scale:1.5} ~ ~0.32 ~ 0.25 0.18 0.25 0.02 6 force @a[distance=..48]
execute if score @s tm.lava_window matches 40 run particle minecraft:flame ~ ~0.28 ~ 0.28 0.2 0.28 0.06 8 force @a[distance=..48]
execute if score @s tm.lava_window matches 32 run particle minecraft:dust{color:[1.0,0.88,0.2],scale:1.5} ~ ~0.32 ~ 0.25 0.18 0.25 0.02 6 force @a[distance=..48]
execute if score @s tm.lava_window matches 24 run particle minecraft:lava ~ ~0.28 ~ 0.25 0.2 0.25 0.06 6 force @a[distance=..48]
execute if score @s tm.lava_window matches 16 run particle minecraft:dust{color:[1.0,0.55,0.1],scale:1.4} ~ ~0.32 ~ 0.25 0.18 0.25 0.02 6 force @a[distance=..48]
execute if score @s tm.lava_window matches 8 run particle minecraft:flame ~ ~0.28 ~ 0.25 0.2 0.25 0.05 6 force @a[distance=..48]
# Missed bite -> puff of smoke & seamlessly wait for next fish!
execute if score @s tm.lava_window matches ..0 run particle minecraft:smoke ~ ~0.3 ~ 0.3 0.2 0.3 0.04 12 force @a[distance=..48]
execute if score @s tm.lava_window matches ..0 run playsound minecraft:block.fire.extinguish block @a[distance=..24] ~ ~ ~ 0.6 1.1
execute if score @s tm.lava_window matches ..0 run title @p[distance=..32] actionbar {"text":"Cá dung nham đã vuột mất... Chờ đợt tiếp theo!","color":"gray"}
execute if score @s tm.lava_window matches ..0 run function trip_monogatari:fishing/lava_node/roll_timer
