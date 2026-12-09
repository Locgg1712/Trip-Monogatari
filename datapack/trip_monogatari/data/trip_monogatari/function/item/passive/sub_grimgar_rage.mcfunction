# Combo 3/3: Cuồng Nộ Chiến Tướng (Grimgar)
scoreboard players set @p[distance=..7] tm.combo 0
particle minecraft:crit ~ ~1 ~ 0.8 0.8 0.8 0.15 24 force
playsound minecraft:entity.ravager.roar player @a[distance=..20] ~ ~ ~ 0.5 1.15
damage @s 3.5 trip_monogatari:rpg_magic
effect give @p[distance=..7] minecraft:strength 4 0 true
effect give @p[distance=..7] minecraft:speed 4 0 true
