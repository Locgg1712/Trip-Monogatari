# Combo 3/3: Núi Lửa Phun Trào (Luxtructosaurus)
scoreboard players set @p[distance=..7] tm.combo 0
particle minecraft:explosion_emitter ~ ~1 ~ 0.4 0.4 0.4 0 1 force
particle minecraft:lava ~ ~1 ~ 2.2 0.8 2.2 0.12 35 force
playsound minecraft:entity.generic.explode player @a[distance=..24] ~ ~ ~ 0.9 0.75
playsound minecraft:entity.blaze.shoot player @a[distance=..24] ~ ~ ~ 0.8 0.6
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run ignite @s 6
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run damage @s 6.0 trip_monogatari:rpg_magic
effect give @p[distance=..7] minecraft:fire_resistance 6 0 true
