advancement revoke @s only trip_monogatari:event/ench_soul_reap_kill
execute if score @s tm.ench_soul_cd matches 1.. run return 0
scoreboard players set @s tm.ench_soul_cd 6
effect give @s minecraft:absorption 5 0 true
particle minecraft:soul ~ ~1.1 ~ 0.4 0.4 0.4 0.04 10 force @a[distance=..32]
playsound minecraft:particle.soul_escape player @s ~ ~ ~ 0.9 1.15
