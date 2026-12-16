# 20 steps x 2.0b = 40b beam; 3 dust particles/step = 60 particles (<= 72)
scoreboard players add #drg_step tm.drg_step 1
particle minecraft:dust{color:[0.75,0.2,0.95],scale:2.0} ^ ^ ^2 0.25 0.25 0.25 0 3 force @a[distance=..96]
execute positioned ^ ^ ^2 as @a[gamemode=survival,distance=..2.2,tag=!tm.drg_laser_hit] run function trip_monogatari:dragon_addon/laser_hit
execute if score #drg_step tm.drg_step matches ..19 positioned ^ ^ ^2 run function trip_monogatari:dragon_addon/laser_ray
