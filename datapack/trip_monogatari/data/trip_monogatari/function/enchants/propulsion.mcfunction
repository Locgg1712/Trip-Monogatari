# Sneak-jump Elytra takeoff boost with 6s CD
execute if score @s tm.ench_prop_cd matches 1.. run return 0
scoreboard players set @s tm.ench_prop_cd 6
summon minecraft:wind_charge ~ ~0.15 ~ {Motion:[0.0,-1.2,0.0]}
effect give @s minecraft:jump_boost 1 4 true
particle minecraft:cloud ~ ~0.2 ~ 0.4 0.1 0.4 0.08 16 force @a[distance=..48]
playsound minecraft:entity.wind_charge.wind_burst player @a[distance=..32] ~ ~ ~ 0.9 1.15
