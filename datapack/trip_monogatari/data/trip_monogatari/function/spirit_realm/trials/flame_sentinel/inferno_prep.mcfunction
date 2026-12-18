# Attack 05: Eternal Inferno (Ultimate) — Phase A/B/C Core Overload & Meteor Telegraph (34t = 1.7s)
kill @e[type=minecraft:marker,tag=tm.fs_meteor,distance=..32]
# Ascension pose + enlarged overloaded silhouette
data merge entity @s {interpolation_duration:16,start_interpolation:0,transformation:{left_rotation:[-0.12f,0f,0f,0.99f],right_rotation:[0f,0f,0f,1f],translation:[0f,0.95f,0f],scale:[1.82f,1.82f,1.82f]}}
playsound minecraft:entity.wither.spawn player @a[distance=..26] ~ ~ ~ 0.55 1.45
title @a[distance=..26] actionbar {"text":"☀ ĐẠI HỎA VĨNH HẰNG (Eternal Inferno) — tránh 4 cột cảnh báo thiên thạch!","color":"#FFF0A0"}
# Core overload swirl VFX
particle minecraft:end_rod ~ ~1.2 ~ 0.5 0.6 0.5 0.08 16
particle minecraft:flame ~ ~1.2 ~ 0.9 0.9 0.9 0.08 26
# Spawn 4 telegraphed meteor impact markers: 1 at player's current spot + 3 spread across arena!
execute at @p[distance=..20] run summon minecraft:marker ~ ~ ~ {Tags:["tm.fs_vfx","tm.fs_meteor","smithed.entity"]}
summon minecraft:marker ~5.5 ~-1.2 ~-3.5 {Tags:["tm.fs_vfx","tm.fs_meteor","smithed.entity"]}
summon minecraft:marker ~-5.5 ~-1.2 ~-3.5 {Tags:["tm.fs_vfx","tm.fs_meteor","smithed.entity"]}
summon minecraft:marker ~ ~-1.2 ~5.5 {Tags:["tm.fs_vfx","tm.fs_meteor","smithed.entity"]}
function trip_monogatari:spirit_realm/trials/flame_sentinel/inferno_warn
schedule function trip_monogatari:spirit_realm/trials/flame_sentinel/inferno_warn 16t replace
schedule function trip_monogatari:spirit_realm/trials/flame_sentinel/inferno_impact 34t replace
