# Execute Shield Ability: Phản Xung Phalanx
execute store result score @s tm.shield_cd run time query gametime
particle minecraft:sweep_attack ~ ~1 ~ 1.4 0.3 1.4 0 5 force
particle minecraft:crit ~ ~1 ~ 1.6 0.5 1.6 0.15 24 force
playsound minecraft:item.shield.block player @a[distance=..16] ~ ~ ~ 1.0 0.8
playsound minecraft:entity.iron_golem.attack player @a[distance=..16] ~ ~ ~ 0.65 1.25
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.0] run effect give @s minecraft:slowness 3 1 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.0] run damage @s 4.0 trip_monogatari:rpg_magic
effect give @s minecraft:resistance 2 0 true
