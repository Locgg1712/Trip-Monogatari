scoreboard players set @s tm.cls_perk_cd 6
execute positioned ^ ^1 ^2 as @n[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,distance=..3.2] run effect give @s minecraft:poison 3 0 false
particle minecraft:item_slime ^ ^1.1 ^1.8 0.3 0.25 0.3 0.05 8 force @a[distance=..24]
