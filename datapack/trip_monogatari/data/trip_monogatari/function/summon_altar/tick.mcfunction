# Unified marker tick for the 6 Non-Craftable World Boss Summon Altars
execute if entity @s[tag=tm.sa_needs_visual,tag=tm.sa_tremorzilla] run function trip_monogatari:summon_altar/init_baked_tremorzilla
execute if score @s tm.sa_cd matches 1.. run scoreboard players remove @s tm.sa_cd 1
execute as @n[type=item_display,tag=tm.sa_disp,distance=..1.6] at @s run tp @s ~ ~ ~ ~3 ~
execute if score #tick tm.clock matches 0 run function trip_monogatari:summon_altar/ambient_fx
execute unless score @s tm.sa_cd matches 1.. if entity @e[type=item,distance=..1.8] run function trip_monogatari:summon_altar/check_item
