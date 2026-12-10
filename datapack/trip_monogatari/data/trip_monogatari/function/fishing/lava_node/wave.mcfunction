# 24-ray 360-degree concentric molten shockwave ripple (3 radii: 0.9b, 1.7b, 2.5b)
scoreboard players add #lwave tm.misc 1
execute rotated ~15 0 run particle minecraft:flame ^ ^0.18 ^0.95 0.04 0.04 0.04 0.02 2 force @a[distance=..56]
execute rotated ~15 0 run particle minecraft:dust{color:[1.0,0.48,0.06],scale:1.45} ^ ^0.22 ^1.75 0.04 0.04 0.04 0.01 1 force @a[distance=..56]
execute rotated ~15 0 run particle minecraft:lava ^ ^0.2 ^2.5 0.05 0.05 0.05 0.02 1 force @a[distance=..56]
execute unless score #lwave tm.misc matches 24.. rotated ~15 0 run function trip_monogatari:fishing/lava_node/wave
execute if score #lwave tm.misc matches 24.. run scoreboard players reset #lwave tm.misc
