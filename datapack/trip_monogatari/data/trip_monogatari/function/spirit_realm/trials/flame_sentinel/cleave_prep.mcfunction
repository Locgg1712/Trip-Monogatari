# Attack 01: Flame Cleave — Phase A/B Preparation & Telegraph (16t = 0.8s)
kill @e[type=minecraft:marker,tag=tm.fs_cleave,distance=..24]
# Wind-up pose: twist right shoulder backward
data merge entity @s {interpolation_duration:10,start_interpolation:0,transformation:{left_rotation:[0f,0.34f,0f,0.94f],right_rotation:[0f,0f,0f,1f],translation:[0f,0.1f,0f],scale:[1.6f,1.6f,1.6f]}}
playsound minecraft:item.firecharge.use player @a[distance=..22] ~ ~ ~ 0.9 0.75
title @a[distance=..22] actionbar {"text":"⚔ Flame Sentinel chuẩn bị Trảm Hỏa (Flame Cleave) — lùi hoặc vòng sau lưng!","color":"#FF7A24"}
# Telegraph arc preview in front of guardian
particle minecraft:flame ^-2.2 ^0.4 ^2.4 0.3 0.2 0.3 0.02 8
particle minecraft:flame ^0.0 ^0.4 ^3.2 0.4 0.2 0.4 0.02 10
particle minecraft:flame ^2.2 ^0.4 ^2.4 0.3 0.2 0.3 0.02 8
particle minecraft:small_flame ^0 ^0.6 ^1.6 0.6 0.3 0.6 0.04 10
summon minecraft:marker ^ ^ ^ {Tags:["tm.fs_vfx","tm.fs_cleave","smithed.entity"]}
execute as @n[type=minecraft:marker,tag=tm.fs_cleave] run tp @s ~ ~ ~ facing entity @p[distance=..22] feet
schedule function trip_monogatari:spirit_realm/trials/flame_sentinel/cleave_exec 16t replace
