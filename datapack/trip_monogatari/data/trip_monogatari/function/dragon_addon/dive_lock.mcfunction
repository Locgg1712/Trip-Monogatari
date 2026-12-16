kill @e[type=minecraft:marker,tag=tm.drg_dive,distance=0..300]
execute at @p[gamemode=survival,distance=..96] run summon minecraft:marker ~ ~0.2 ~ {Tags:["tm.drg_anchor","tm.drg_dive"]}
execute at @e[type=minecraft:marker,tag=tm.drg_dive,distance=0..300] run particle minecraft:dust{color:[0.85,0.28,0.94],scale:1.6} ~ ~0.4 ~ 1.5 0.1 1.5 0 6 force @a[distance=..96]
