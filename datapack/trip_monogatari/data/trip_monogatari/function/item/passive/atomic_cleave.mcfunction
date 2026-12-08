# Zero-Tick Passive: Phóng Xạ Hạt Nhân
particle minecraft:happy_villager ~ ~1 ~ 0.6 0.6 0.6 0.1 16 force
playsound minecraft:entity.generic.explode player @a[distance=..16] ~ ~ ~ 0.45 1.5
effect give @s minecraft:poison 4 1 true
damage @s 2.0 trip_monogatari:rpg_magic
