scoreboard players set @s tm.cls_perk_cd 4
execute positioned ^ ^1 ^2.5 as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,distance=..3.2,limit=3] at @s run damage @s 2 minecraft:magic
particle minecraft:end_rod ^ ^1.1 ^2.2 0.5 0.4 0.5 0.04 10 force @a[distance=..32]
playsound minecraft:block.amethyst_cluster.hit player @a[distance=..24] ~ ~ ~ 0.6 1.5
