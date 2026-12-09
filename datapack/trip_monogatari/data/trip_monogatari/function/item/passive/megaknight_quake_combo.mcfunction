# Zero-Tick Signature Ability: Liên Hoàn Địa Chấn (Địa Chấn & Combo 3)
particle minecraft:crit ~ ~1 ~ 0.5 0.5 0.5 0.15 16 force
playsound minecraft:entity.ravager.attack player @a[distance=..16] ~ ~ ~ 0.55 1.1
effect give @s minecraft:slowness 2 1 true
effect give @s minecraft:mining_fatigue 3 0 true
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_megaknight_quake
