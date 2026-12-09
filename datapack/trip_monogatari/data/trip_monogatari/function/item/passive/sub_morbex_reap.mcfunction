# Hành Quyết Tử Linh (Morbex)
particle minecraft:soul_fire_flame ~ ~1 ~ 0.7 0.9 0.7 0.08 28 force
playsound minecraft:particle.soul_escape player @a[distance=..20] ~ ~ ~ 1.2 0.85
playsound minecraft:entity.vex.death player @a[distance=..20] ~ ~ ~ 0.7 0.7
damage @s 6.0 trip_monogatari:rpg_pierce
effect give @p[distance=..7] minecraft:regeneration 3 1 true
effect give @p[distance=..7] minecraft:speed 4 0 true
