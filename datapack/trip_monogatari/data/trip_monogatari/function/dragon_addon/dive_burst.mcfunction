# 12 particles/burst + 6 telegraph = 18/wave x 3 = 54 (<= 56)
playsound minecraft:entity.ender_dragon.flap hostile @a[distance=..96] ~ ~ ~ 2.0 1.25
particle minecraft:dragon_breath ~ ~0.6 ~ 1.8 0.4 1.8 0.08 8 force @a[distance=..96]
particle minecraft:cloud ~ ~0.5 ~ 1.6 0.3 1.6 0.06 4 force @a[distance=..96]
execute as @a[gamemode=survival,distance=..4.2] run damage @s 6 minecraft:dragon_breath
