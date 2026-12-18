# Attack 03: Inferno Slam — Phase A/B Raise & Ground Warning Circle (24t = 1.2s)
kill @e[type=minecraft:marker,tag=tm.fs_slam,distance=..24]
# Elevate body & tilt slightly back for heavy overhead telegraph
data merge entity @s {interpolation_duration:14,start_interpolation:0,transformation:{left_rotation:[-0.14f,0f,0f,0.99f],right_rotation:[0f,0f,0f,1f],translation:[0f,0.85f,0f],scale:[1.68f,1.68f,1.68f]}}
playsound minecraft:entity.ravager.roar player @a[distance=..24] ~ ~ ~ 0.65 1.35
title @a[distance=..24] actionbar {"text":"💥 Flame Sentinel sắp Giáng Lửa (Inferno Slam) — lùi >5.5b!","color":"#F06423"}
# Ground warning ring (r=5.2b, 8 cardinal/diagonal points, <= 48 particles)
particle minecraft:dust{color:[1.0,0.42,0.12],scale:1.4} ~5.2 ~-1.0 ~ 0.2 0.1 0.2 0 6
particle minecraft:dust{color:[1.0,0.42,0.12],scale:1.4} ~-5.2 ~-1.0 ~ 0.2 0.1 0.2 0 6
particle minecraft:dust{color:[1.0,0.42,0.12],scale:1.4} ~ ~-1.0 ~5.2 0.2 0.1 0.2 0 6
particle minecraft:dust{color:[1.0,0.42,0.12],scale:1.4} ~ ~-1.0 ~-5.2 0.2 0.1 0.2 0 6
particle minecraft:dust{color:[1.0,0.42,0.12],scale:1.4} ~3.7 ~-1.0 ~3.7 0.2 0.1 0.2 0 6
particle minecraft:dust{color:[1.0,0.42,0.12],scale:1.4} ~-3.7 ~-1.0 ~3.7 0.2 0.1 0.2 0 6
particle minecraft:dust{color:[1.0,0.42,0.12],scale:1.4} ~3.7 ~-1.0 ~-3.7 0.2 0.1 0.2 0 6
particle minecraft:dust{color:[1.0,0.42,0.12],scale:1.4} ~-3.7 ~-1.0 ~-3.7 0.2 0.1 0.2 0 6
summon minecraft:marker ~ ~-1.2 ~ {Tags:["tm.fs_vfx","tm.fs_slam","smithed.entity"]}
schedule function trip_monogatari:spirit_realm/trials/flame_sentinel/slam_impact 24t replace
