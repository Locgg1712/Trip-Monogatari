# Zero-Tick Passive: Hỏa Ngục Dung Nham
particle minecraft:lava ~ ~1 ~ 0.4 0.4 0.4 0.05 10 force
particle minecraft:flame ~ ~1 ~ 0.4 0.5 0.4 0.06 16 force
playsound minecraft:item.firecharge.use player @a[distance=..16] ~ ~ ~ 0.6 0.9
ignite @s 5
damage @s 2.5 trip_monogatari:rpg_magic
