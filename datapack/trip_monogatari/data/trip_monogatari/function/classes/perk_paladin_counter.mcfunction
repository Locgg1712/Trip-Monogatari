scoreboard players set @s tm.cls_perk_cd 5
execute as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,distance=..4.0,limit=4] run damage @s 2 minecraft:magic
particle minecraft:wax_on ~ ~1.0 ~ 1.2 0.3 1.2 0.05 14 force @a[distance=..32]
playsound minecraft:block.bell.use player @a[distance=..24] ~ ~ ~ 0.65 1.4
