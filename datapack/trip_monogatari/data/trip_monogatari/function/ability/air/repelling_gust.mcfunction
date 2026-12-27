scoreboard players set #req_el tm.b_ok 3
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 3
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0

scoreboard players set @s tm.cd_b3 280
tag @s add tm.caster_tmp
playsound minecraft:entity.breeze.wind_burst player @a[distance=..20] ~ ~ ~ 1 1.0
particle minecraft:gust_emitter_small ^ ^1 ^2.5 0.5 0.3 0.5 0 4
particle minecraft:cloud ^ ^1 ^3.0 1.4 0.6 1.4 0.12 24
execute anchored eyes positioned ^ ^ ^3.2 as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,tag=!tm.caster_tmp,tag=!trip_boss,distance=..3.8] run damage @s 5 minecraft:magic by @p[tag=tm.caster_tmp]
execute anchored eyes positioned ^ ^ ^3.2 as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,tag=!tm.caster_tmp,tag=!trip_boss,distance=..3.8] at @s facing entity @p[tag=tm.caster_tmp] eyes rotated ~ 0 if block ^ ^0 ^-0.4 #trip_monogatari:bending_replaceable if block ^ ^1 ^-0.4 #trip_monogatari:bending_replaceable if block ^ ^0 ^-0.8 #trip_monogatari:bending_replaceable if block ^ ^1 ^-0.8 #trip_monogatari:bending_replaceable if block ^ ^0 ^-1.2 #trip_monogatari:bending_replaceable if block ^ ^1 ^-1.2 #trip_monogatari:bending_replaceable if block ^ ^0 ^-1.6 #trip_monogatari:bending_replaceable if block ^ ^1 ^-1.6 #trip_monogatari:bending_replaceable if block ^ ^0 ^-2.0 #trip_monogatari:bending_replaceable if block ^ ^1 ^-2.0 #trip_monogatari:bending_replaceable if block ^ ^0 ^-2.4 #trip_monogatari:bending_replaceable if block ^ ^1 ^-2.4 #trip_monogatari:bending_replaceable if block ^ ^0 ^-2.8 #trip_monogatari:bending_replaceable if block ^ ^1 ^-2.8 #trip_monogatari:bending_replaceable positioned ^ ^ ^-2.8 run tp @s ~ ~0.25 ~
execute anchored eyes positioned ^ ^ ^3.2 as @e[type=!#trip_monogatari:invalid_targets,tag=trip_boss,distance=..3.8] run damage @s 3 minecraft:magic by @p[tag=tm.caster_tmp]
tag @s remove tm.caster_tmp
