execute if score @s tm.ench_vamp_cd matches 1.. run return 0
scoreboard players set @s tm.ench_vamp_cd 2
effect give @s minecraft:regeneration 2 1 true
particle minecraft:heart ~ ~1.3 ~ 0.35 0.25 0.35 0 2 force @a[distance=..32]
