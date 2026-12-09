# Combo 3/3: Cuồng Huyết Tương (Warped Mosco)
scoreboard players set @p[distance=..7] tm.combo 0
particle minecraft:warped_spore ~ ~1 ~ 1.0 0.8 1.0 0.1 28 force
particle minecraft:heart ~ ~1.8 ~ 0.4 0.3 0.4 0.05 5 force
playsound minecraft:entity.ravager.roar player @a[distance=..20] ~ ~ ~ 0.45 1.4
damage @s 4.0 trip_monogatari:rpg_pierce
effect give @p[distance=..7] minecraft:instant_health 1 0 true
effect give @p[distance=..7] minecraft:strength 3 0 true
