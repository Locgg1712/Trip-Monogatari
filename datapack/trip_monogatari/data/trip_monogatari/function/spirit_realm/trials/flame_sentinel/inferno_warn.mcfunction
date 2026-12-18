# Attack 05: Eternal Inferno — Telegraph Sky Pillars & Ground Impact Markers (<= 16 particles/meteor)
execute as @e[type=minecraft:marker,tag=tm.fs_meteor] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..24] run particle minecraft:dust{color:[1.0,0.28,0.08],scale:1.6} ~ ~0.2 ~ 1.3 0.1 1.3 0 10
execute as @e[type=minecraft:marker,tag=tm.fs_meteor] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..24] run particle minecraft:flame ~ ~4.5 ~ 0.35 2.4 0.35 0.02 6
