# Unified marker tick for Boss Forge Altar (super lightweight!)
execute unless block ~ ~-0.6 ~ #trip_monogatari:altar_bases run function trip_monogatari:altar/break
execute if block ~ ~-0.6 ~ #trip_monogatari:altar_bases as @n[type=item_display,tag=tm.forge_altar_disp,distance=..1.5] at @s run tp @s ~ ~ ~ ~4 ~
execute if block ~ ~-0.6 ~ #trip_monogatari:altar_bases if score #tick tm.clock matches 0 run particle minecraft:enchant ~ ~0.55 ~ 0.45 0.25 0.45 0.02 3 normal
execute if block ~ ~-0.6 ~ #trip_monogatari:altar_bases if entity @e[type=item,distance=..1.6] run function trip_monogatari:altar/check_items
