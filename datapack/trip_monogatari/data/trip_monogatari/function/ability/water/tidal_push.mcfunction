scoreboard players set #req_el tm.b_ok 2
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 3
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/element_event_modifier
execute if score #el_weak tm.b_mod matches 1 run title @s actionbar {"text":"🌘 NGUYỆT THỰC (Lunar Eclipse) — Tidal Push đang bị khóa tạm thời!","color":"aqua"}
execute if score #el_weak tm.b_mod matches 1 run scoreboard players set @s tm.hud_alert_cd 2
execute if score #el_weak tm.b_mod matches 1 run return 0
function trip_monogatari:ability/validation/water_source_nearby
execute if score #water_ok tm.b_ok matches 0 run return 0

scoreboard players set @s tm.cd_b3 360
tag @s add tm.caster_tmp
playsound minecraft:entity.dolphin.splash player @a[distance=..20] ~ ~ ~ 1 0.8
particle minecraft:splash ^ ^1 ^3.0 1.8 0.7 1.8 0.12 36
# Push regular mobs away (Bosses resist knockback, stops before arena walls!)
execute anchored eyes positioned ^ ^ ^3.5 as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,tag=!tm.caster_tmp,tag=!trip_boss,distance=..4.2] run damage @s 6 minecraft:magic by @p[tag=tm.caster_tmp]
execute anchored eyes positioned ^ ^ ^3.5 as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,tag=!tm.caster_tmp,tag=!trip_boss,distance=..4.2] at @s facing entity @p[tag=tm.caster_tmp] eyes rotated ~ 0 if block ^ ^0 ^-0.4 #trip_monogatari:bending_replaceable if block ^ ^1 ^-0.4 #trip_monogatari:bending_replaceable if block ^ ^0 ^-0.8 #trip_monogatari:bending_replaceable if block ^ ^1 ^-0.8 #trip_monogatari:bending_replaceable if block ^ ^0 ^-1.2 #trip_monogatari:bending_replaceable if block ^ ^1 ^-1.2 #trip_monogatari:bending_replaceable if block ^ ^0 ^-1.6 #trip_monogatari:bending_replaceable if block ^ ^1 ^-1.6 #trip_monogatari:bending_replaceable if block ^ ^0 ^-2.0 #trip_monogatari:bending_replaceable if block ^ ^1 ^-2.0 #trip_monogatari:bending_replaceable if block ^ ^0 ^-2.4 #trip_monogatari:bending_replaceable if block ^ ^1 ^-2.4 #trip_monogatari:bending_replaceable positioned ^ ^ ^-2.4 run tp @s ~ ~0.2 ~
execute anchored eyes positioned ^ ^ ^3.5 as @e[type=!#trip_monogatari:invalid_targets,tag=trip_boss,distance=..4.2] run damage @s 4 minecraft:magic by @p[tag=tm.caster_tmp]
tag @s remove tm.caster_tmp
