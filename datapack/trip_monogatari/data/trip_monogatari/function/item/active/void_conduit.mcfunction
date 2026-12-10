playsound minecraft:entity.enderman.teleport player @a[distance=..28] ~ ~ ~ 1.2 1.15
execute positioned ^ ^0.8 ^6.5 run particle minecraft:portal ~ ~ ~ 1.5 0.8 1.5 0.25 45 force
execute positioned ^ ^0.8 ^6.5 run particle minecraft:dragon_breath ~ ~ ~ 1.2 0.5 1.2 0.04 20 force
execute positioned ^ ^0.1 ^6.5 run summon minecraft:marker ~ ~ ~ {Tags:["tm.wp_rift_pull"]}
execute positioned ^ ^0.1 ^6.5 as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=0.6..4.5] at @s facing entity @n[type=minecraft:marker,tag=tm.wp_rift_pull] feet run tp @s ^ ^0.1 ^1.3
execute positioned ^ ^0.1 ^6.5 run kill @n[type=minecraft:marker,tag=tm.wp_rift_pull]
execute anchored eyes if block ^ ^ ^5 #minecraft:replaceable run tp @s ^ ^0.2 ^4.5
