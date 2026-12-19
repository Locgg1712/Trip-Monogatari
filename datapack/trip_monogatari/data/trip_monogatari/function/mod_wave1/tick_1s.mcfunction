execute unless score #qol_clumps tm.cfg matches 1 run return 0
execute as @a at @s if entity @e[type=minecraft:experience_orb,distance=..16] as @n[type=minecraft:experience_orb,distance=..16,tag=!tm.clumped] at @s run function trip_monogatari:mod_wave1/clump_anchor
