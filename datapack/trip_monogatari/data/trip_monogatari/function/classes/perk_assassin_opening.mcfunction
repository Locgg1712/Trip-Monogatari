scoreboard players set @s tm.cls_perk_cd 4
effect give @s minecraft:speed 2 0 true
execute positioned ^ ^1 ^2 as @n[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,distance=..3.2] run damage @s 2 minecraft:player_attack
particle minecraft:crit ^ ^1.1 ^1.8 0.35 0.3 0.35 0.08 8 force @a[distance=..24]
