# Hành Quyết Sóng Âm (The Forsaken)
particle minecraft:sonic_boom ~ ~1.1 ~ 0 0 0 0 1 force
particle minecraft:sculk_charge_pop ~ ~1 ~ 0.8 0.8 0.8 0.1 24 force
playsound minecraft:entity.warden.sonic_boom player @a[distance=..24] ~ ~ ~ 0.85 1.15
damage @s 7.0 trip_monogatari:rpg_pierce
effect give @p[distance=..7] minecraft:absorption 6 0 true
