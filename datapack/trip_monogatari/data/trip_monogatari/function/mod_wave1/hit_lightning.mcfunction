execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,type=!minecraft:villager,distance=..2.5] at @s run function trip_monogatari:mod_wave1/hit_lightning_aoe
particle minecraft:electric_spark ~ ~2.0 ~ 0.15 2.0 0.15 0.08 26
particle minecraft:flash ~ ~1.0 ~ 0 0 0 0 1
playsound minecraft:entity.lightning_bolt.thunder weather @a[distance=..32] ~ ~ ~ 0.45 1.35
playsound minecraft:entity.lightning_bolt.impact weather @a[distance=..32] ~ ~ ~ 0.55 1.25
