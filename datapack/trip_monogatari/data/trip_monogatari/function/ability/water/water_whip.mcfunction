scoreboard players set #req_el tm.b_ok 2
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 1
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/water_source_nearby
execute if score #water_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/element_event_modifier

scoreboard players set @s tm.cd_b1 200
tag @s add tm.caster_tmp
playsound minecraft:entity.player.splash.high_speed player @a[distance=..20] ~ ~ ~ 0.9 1.3
execute anchored eyes positioned ^ ^ ^2.0 run function trip_monogatari:ability/water/water_whip_step
execute anchored eyes positioned ^ ^ ^4.0 run function trip_monogatari:ability/water/water_whip_step
execute anchored eyes positioned ^ ^ ^6.0 run function trip_monogatari:ability/water/water_whip_step
execute anchored eyes positioned ^ ^ ^8.0 run function trip_monogatari:ability/water/water_whip_step
execute if score #el_boost tm.b_mod matches 1 anchored eyes positioned ^ ^ ^10.0 run function trip_monogatari:ability/water/water_whip_step
tag @e[type=!minecraft:marker,tag=tm.hit_tmp,distance=..14] remove tm.hit_tmp
tag @s remove tm.caster_tmp
