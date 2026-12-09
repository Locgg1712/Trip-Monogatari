# Combo 3/3: Tia Tâm Linh Thấu Thị (Farseer)
scoreboard players set @p[distance=..7] tm.combo 0
particle minecraft:end_rod ~ ~1.1 ~ 0.8 0.8 0.8 0.08 26 force
playsound minecraft:entity.enderman.stare player @a[distance=..20] ~ ~ ~ 0.55 1.5
damage @s 4.5 trip_monogatari:rpg_pierce
effect give @p[distance=..7] minecraft:night_vision 8 0 true
