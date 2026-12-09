# Zero-Tick Signature Ability: Mưa Sao Trời Freya (Bắn Tên Trúng Đích)
particle minecraft:end_rod ~ ~1.2 ~ 1.4 0.9 1.4 0.08 28 force
particle minecraft:firework ~ ~1.2 ~ 1.0 0.6 1.0 0.1 18 force
playsound minecraft:block.amethyst_cluster.break player @a[distance=..24] ~ ~ ~ 1.0 1.4
playsound minecraft:entity.firework_rocket.twinkle player @a[distance=..24] ~ ~ ~ 0.7 1.3
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..3.5] run effect give @s minecraft:glowing 6 0 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..3.5] run damage @s 3.5 trip_monogatari:rpg_magic
