# Combo 4/4: Huyết Phong Bão Kiếm (Shogun)
scoreboard players set @p[distance=..7] tm.combo 0
particle minecraft:sweep_attack ~ ~1.1 ~ 1.2 0.3 1.2 0 6 force
particle minecraft:crimson_spore ~ ~1 ~ 1.4 0.5 1.4 0.08 30 force
playsound minecraft:entity.player.attack.crit player @a[distance=..20] ~ ~ ~ 1.0 0.9
playsound minecraft:entity.player.attack.sweep player @a[distance=..20] ~ ~ ~ 1.0 1.5
damage @s 5.5 trip_monogatari:rpg_pierce
effect give @p[distance=..7] minecraft:speed 3 1 true
