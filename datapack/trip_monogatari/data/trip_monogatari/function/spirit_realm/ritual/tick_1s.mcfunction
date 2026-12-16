scoreboard players remove @s tm.sr_ritual_t 1
# 6-second Elemental Convergence VFX (<= 36 particles/s!)
execute if score @s tm.sr_ritual_el matches 1 run particle minecraft:flame ~ ~1.2 ~ 0.9 1.0 0.9 0.05 32
execute if score @s tm.sr_ritual_el matches 2 run particle minecraft:splash ~ ~1.2 ~ 0.9 1.0 0.9 0.08 32
execute if score @s tm.sr_ritual_el matches 3 run particle minecraft:cloud ~ ~1.2 ~ 0.9 1.0 0.9 0.05 26
execute if score @s tm.sr_ritual_el matches 4 run particle minecraft:happy_villager ~ ~1.2 ~ 0.9 1.0 0.9 0.05 28
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.8 1.2
execute if score @s tm.sr_ritual_t matches ..0 run function trip_monogatari:spirit_realm/ritual/commit
