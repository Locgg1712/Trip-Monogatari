# Attack 02: Blazing Spear — Phase A/B/C Charge & Telegraph (20t = 1.0s)
kill @e[type=minecraft:marker,tag=tm.fs_spear,distance=..32]
data merge entity @s {interpolation_duration:12,start_interpolation:0,transformation:{left_rotation:[0.06f,-0.16f,0f,0.98f],right_rotation:[0f,0f,0f,1f],translation:[0f,0.2f,0f],scale:[1.65f,1.65f,1.65f]}}
playsound minecraft:entity.blaze.ambient player @a[distance=..24] ~ ~ ~ 1.0 1.25
title @a[distance=..24] actionbar {"text":"☄ Flame Sentinel tụ Thương Lửa (Blazing Spear) — né ngang!","color":"#FFB52E"}
# Energy charge sphere at left hand + core flash
particle minecraft:end_rod ^1.1 ^0.9 ^1.2 0.2 0.2 0.2 0.04 10
particle minecraft:flame ^1.1 ^0.9 ^1.2 0.35 0.35 0.35 0.04 18
particle minecraft:flame ^0 ^0.9 ^0.7 0.25 0.3 0.25 0.02 10
summon minecraft:marker ^1.0 ^0.8 ^1.4 {Tags:["tm.fs_vfx","tm.fs_spear","smithed.entity"]}
execute as @n[type=minecraft:marker,tag=tm.fs_spear] run scoreboard players set @s tm.fs_step 8
schedule function trip_monogatari:spirit_realm/trials/flame_sentinel/spear_launch 20t replace
