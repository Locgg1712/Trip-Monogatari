# Attack 04: Ring of Cinders — Phase A/B/C 4 Corner Flame Nodes Telegraph (22t = 1.1s)
kill @e[type=minecraft:marker,tag=tm.fs_ring,distance=..24]
data merge entity @s {interpolation_duration:14,start_interpolation:0,transformation:{left_rotation:[-0.06f,0f,0f,0.99f],right_rotation:[0f,0f,0f,1f],translation:[0f,0.35f,0f],scale:[1.72f,1.72f,1.72f]}}
playsound minecraft:block.beacon.power_select player @a[distance=..24] ~ ~ ~ 0.9 1.4
title @a[distance=..24] actionbar {"text":"🔥 Vòng Tro Tàn (Ring of Cinders) — né vào tâm (<2.8b) hoặc ra xa!","color":"#FFB52E"}
# 4 distinct radial flame nodes from the 4 back appendages
particle minecraft:flame ~3.2 ~0.5 ~3.2 0.25 0.45 0.25 0.03 12
particle minecraft:flame ~-3.2 ~0.5 ~3.2 0.25 0.45 0.25 0.03 12
particle minecraft:flame ~3.2 ~0.5 ~-3.2 0.25 0.45 0.25 0.03 12
particle minecraft:flame ~-3.2 ~0.5 ~-3.2 0.25 0.45 0.25 0.03 12
particle minecraft:end_rod ~ ~0.8 ~ 0.4 0.4 0.4 0.04 10
summon minecraft:marker ~ ~-1.0 ~ {Tags:["tm.fs_vfx","tm.fs_ring","smithed.entity"]}
schedule function trip_monogatari:spirit_realm/trials/flame_sentinel/ring_pulse_1 22t replace
