# Combo 3/3: Phán Quyết Băng Vương (Fair Challenger)
scoreboard players set @p[distance=..7] tm.combo 0
particle minecraft:snowflake ~ ~1 ~ 1.0 1.0 1.0 0.08 32 force
playsound minecraft:entity.player.hurt_freeze player @a[distance=..20] ~ ~ ~ 0.9 0.9
effect give @s minecraft:slowness 3 3 true
damage @s 3.5 trip_monogatari:rpg_pierce
