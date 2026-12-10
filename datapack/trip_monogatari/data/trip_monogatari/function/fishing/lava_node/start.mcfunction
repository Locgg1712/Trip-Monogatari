tag @s add tm.lava_bobber
data merge entity @s {Invulnerable:1b,Fire:0s,NoGravity:1b,Motion:[0.0d,0.0d,0.0d]}
# Initial molten splash when bobber hits lava
particle minecraft:lava ~ ~0.25 ~ 0.25 0.15 0.25 0.05 8 force @a[distance=..48]
particle minecraft:flame ~ ~0.25 ~ 0.28 0.15 0.28 0.04 10 force @a[distance=..48]
particle minecraft:campfire_cosy_smoke ~ ~0.35 ~ 0.15 0.1 0.15 0.02 4 force @a[distance=..48]
playsound minecraft:block.lava.extinguish block @a[distance=..24] ~ ~ ~ 0.55 1.35
playsound minecraft:block.lava.pop block @a[distance=..24] ~ ~ ~ 0.9 1.1
# Spawn single lightweight marker node (zero AreaEffectCloud overhead!)
summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.lava_fish_node","tm.lava_node_init","smithed.entity"]}
execute as @n[type=minecraft:marker,tag=tm.lava_node_init,distance=..1] at @s run function trip_monogatari:fishing/lava_node/roll_timer
