# Aim and launch 1 dragon_fireball toward nearest survival player (16 particles/shot, 48 total)
summon minecraft:marker ~ ~1.5 ~ {Tags:["tm.drg_anchor","tm.drg_aim"]}
execute as @n[type=minecraft:marker,tag=tm.drg_aim] at @s facing entity @p[gamemode=survival,distance=..96] eyes run tp @s ~ ~ ~ ~ ~
execute as @n[type=minecraft:marker,tag=tm.drg_aim] at @s run function trip_monogatari:dragon_addon/fireball_vec
kill @e[type=minecraft:marker,tag=tm.drg_aim,distance=..160]
