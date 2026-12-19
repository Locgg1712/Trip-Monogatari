execute if score @s tm.w2_mob_cd matches 1.. run scoreboard players remove @s tm.w2_mob_cd 1
execute if entity @s[tag=tm.w2_cr_desert] run particle minecraft:ash ~ ~1.0 ~ 0.3 0.45 0.3 0.02 3
execute if entity @s[tag=tm.w2_cr_snow] run particle minecraft:snowflake ~ ~1.0 ~ 0.3 0.45 0.3 0.02 3
execute if entity @s[tag=tm.w2_cr_jungle] run particle minecraft:spore_blossom_air ~ ~1.0 ~ 0.35 0.45 0.35 0.02 3
execute if entity @s[tag=tm.w2_cr_cave] run particle minecraft:ash ~ ~0.9 ~ 0.25 0.4 0.25 0.01 3
execute if score @s tm.w2_mob_cd matches 1.. run return 0
execute if entity @s[tag=tm.w2_cr_desert] if entity @a[gamemode=survival,distance=..3.5] run effect give @a[gamemode=survival,distance=..3.5] minecraft:blindness 2 0 true
execute if entity @s[tag=tm.w2_cr_desert] if entity @a[gamemode=survival,distance=..3.5] run effect give @a[gamemode=survival,distance=..3.5] minecraft:slowness 3 0 true
execute if entity @s[tag=tm.w2_cr_desert] if entity @a[gamemode=survival,distance=..3.5] run scoreboard players set @s tm.w2_mob_cd 6
execute if entity @s[tag=tm.w2_cr_snow] if entity @a[gamemode=survival,distance=..3.5] run effect give @a[gamemode=survival,distance=..3.5] minecraft:slowness 2 0 true
execute if entity @s[tag=tm.w2_cr_snow] if entity @a[gamemode=survival,distance=..3.5] as @a[gamemode=survival,distance=..3.5] run data modify entity @s TicksFrozen set value 80
execute if entity @s[tag=tm.w2_cr_snow] if entity @a[gamemode=survival,distance=..3.5] run scoreboard players set @s tm.w2_mob_cd 4
execute if entity @s[tag=tm.w2_cr_jungle] if entity @a[gamemode=survival,distance=..3.5] run effect give @a[gamemode=survival,distance=..3.5] minecraft:poison 3 0 true
execute if entity @s[tag=tm.w2_cr_jungle] if entity @a[gamemode=survival,distance=..3.5] run scoreboard players set @s tm.w2_mob_cd 5
