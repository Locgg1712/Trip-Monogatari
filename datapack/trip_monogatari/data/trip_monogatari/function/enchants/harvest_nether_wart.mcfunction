scoreboard players set #rstep tm.ench_tmp 99
loot spawn ~ ~0.2 ~ loot minecraft:blocks/nether_wart
setblock ~ ~ ~ minecraft:nether_wart[age=0]
particle minecraft:happy_villager ~ ~0.3 ~ 0.25 0.2 0.25 0 6 force @a[distance=..24]
playsound minecraft:item.crop.plant block @a[distance=..16] ~ ~ ~ 0.8 1.0
