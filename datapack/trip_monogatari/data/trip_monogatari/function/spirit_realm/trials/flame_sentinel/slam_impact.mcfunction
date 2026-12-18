# Attack 03: Inferno Slam — Phase C/D Ground Impact & Shockwave (r=5.2b)
execute as @e[type=minecraft:marker,tag=tm.fs_slam] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run function trip_monogatari:spirit_realm/trials/flame_sentinel/slam_hit
kill @e[type=minecraft:marker,tag=tm.fs_slam]
