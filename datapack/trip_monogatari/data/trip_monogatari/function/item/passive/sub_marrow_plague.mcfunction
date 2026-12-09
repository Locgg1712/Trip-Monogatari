# Combo 3/3: Bão Ôn Dịch (Blighted Marrow)
scoreboard players set @p[distance=..7] tm.combo 0
particle minecraft:spore_blossom_air ~ ~1 ~ 2.2 0.8 2.2 0.05 40 force
particle minecraft:sneeze ~ ~1 ~ 2.0 0.6 2.0 0.08 26 force
playsound minecraft:entity.wither.shoot player @a[distance=..20] ~ ~ ~ 0.6 1.4
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run effect give @s minecraft:wither 4 0 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run effect give @s minecraft:poison 4 0 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run damage @s 3.5 trip_monogatari:rpg_magic
