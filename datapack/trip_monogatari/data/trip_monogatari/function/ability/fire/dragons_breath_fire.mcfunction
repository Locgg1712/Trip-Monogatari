scoreboard players set @s tm.cd_b3 440
tag @s add tm.caster_tmp
playsound minecraft:entity.ender_dragon.shoot player @a[distance=..24] ~ ~ ~ 1 0.9
scoreboard players set #req_el tm.b_ok 1
function trip_monogatari:ability/validation/element_event_modifier
execute anchored eyes positioned ^ ^ ^2.0 run function trip_monogatari:ability/fire/dragons_breath_hit
execute anchored eyes positioned ^ ^ ^4.5 run function trip_monogatari:ability/fire/dragons_breath_hit
execute anchored eyes positioned ^ ^ ^7.0 run function trip_monogatari:ability/fire/dragons_breath_hit
execute anchored eyes positioned ^ ^ ^9.5 run function trip_monogatari:ability/fire/dragons_breath_hit
tag @e[type=!minecraft:marker,tag=tm.hit_tmp,distance=..14] remove tm.hit_tmp
tag @s remove tm.caster_tmp
