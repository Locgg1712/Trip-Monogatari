# Attack 05: Eternal Inferno — Phase E Meteor Impacts & Energy Collapse
execute as @e[type=minecraft:marker,tag=tm.fs_meteor] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..26] run function trip_monogatari:spirit_realm/trials/flame_sentinel/inferno_meteor_hit
# Collapse guardian back to weakened hover
execute as @e[type=minecraft:item_display,tag=tm.guardian_fire] run data merge entity @s {interpolation_duration:14,start_interpolation:0,transformation:{left_rotation:[0.12f,0f,0f,0.99f],right_rotation:[0f,0f,0f,1f],translation:[0f,-0.25f,0f],scale:[1.55f,1.55f,1.55f]}}
kill @e[type=minecraft:marker,tag=tm.fs_meteor]
