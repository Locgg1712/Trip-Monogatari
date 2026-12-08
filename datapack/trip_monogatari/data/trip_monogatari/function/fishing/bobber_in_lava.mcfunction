data merge entity @s {Invulnerable:1b,Fire:0s}
scoreboard players add @s tm.lava_bite 1
particle minecraft:lava ~ ~0.2 ~ 0.2 0.1 0.2 0.02 3 force
# Every ~5 seconds in lava, a Nether Lava Fish bites -> splashes & grants directly to the nearest Lava Rod angler!
execute if score @s tm.lava_bite matches 5.. run function trip_monogatari:fishing/lava_bite_catch
