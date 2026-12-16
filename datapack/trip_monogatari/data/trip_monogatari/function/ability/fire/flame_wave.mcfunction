scoreboard players set #req_el tm.b_ok 1
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 2
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/valid_ground
execute if score #ground_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/element_event_modifier
execute if score #el_sealed tm.b_mod matches 1 run return 0

scoreboard players set @s tm.cd_b2 280
tag @s add tm.caster_tmp
playsound minecraft:item.firecharge.use player @a[distance=..20] ~ ~ ~ 1 0.85
# 6-block fan raycast (stops at solid walls, 1 hit/target via tm.hit_tmp, zero block fire!)
execute anchored eyes positioned ^ ^-0.3 ^1.5 if block ~ ~ ~ #trip_monogatari:bending_replaceable run function trip_monogatari:ability/fire/flame_wave_step
execute anchored eyes positioned ^ ^-0.3 ^3.0 if block ~ ~ ~ #trip_monogatari:bending_replaceable run function trip_monogatari:ability/fire/flame_wave_step
execute anchored eyes positioned ^ ^-0.3 ^4.5 if block ~ ~ ~ #trip_monogatari:bending_replaceable run function trip_monogatari:ability/fire/flame_wave_step
execute anchored eyes positioned ^ ^-0.3 ^6.0 if block ~ ~ ~ #trip_monogatari:bending_replaceable run function trip_monogatari:ability/fire/flame_wave_step
tag @e[type=!minecraft:marker,tag=tm.hit_tmp,distance=..10] remove tm.hit_tmp
tag @s remove tm.caster_tmp
