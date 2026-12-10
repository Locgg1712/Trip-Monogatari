execute store result score @s tm.relic_cd run time query gametime
effect give @s minecraft:speed 5 0 true
effect give @s minecraft:absorption 5 0 true
particle minecraft:soul ~ ~1 ~ 0.5 0.5 0.5 0.08 16 force
playsound minecraft:particle.soul_escape player @a[distance=..16] ~ ~ ~ 0.9 1.0
