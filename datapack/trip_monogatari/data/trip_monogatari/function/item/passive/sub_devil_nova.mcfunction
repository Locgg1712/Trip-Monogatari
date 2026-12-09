# Combo 3/3: Tân Tinh Lưu Huỳnh (Blazing Devil)
scoreboard players set @p[distance=..7] tm.combo 0
particle minecraft:soul_fire_flame ~ ~1 ~ 1.8 0.7 1.8 0.08 32 force
particle minecraft:lava ~ ~1 ~ 1.5 0.5 1.5 0.1 18 force
playsound minecraft:entity.blaze.shoot player @a[distance=..20] ~ ~ ~ 0.9 0.75
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.0] run ignite @s 5
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.0] run damage @s 4.5 trip_monogatari:rpg_magic
