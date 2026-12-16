scoreboard players set #req_el tm.b_ok 1
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 1
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/element_event_modifier
execute if score #el_sealed tm.b_mod matches 1 run return 0

scoreboard players set @s tm.cd_b1 120
playsound minecraft:entity.blaze.shoot player @a[distance=..20] ~ ~ ~ 0.9 1.15
execute anchored eyes positioned ^ ^ ^1.0 run summon minecraft:marker ~ ~ ~ {Tags:["tm.bending_proj","tm.proj_fire","smithed.entity"]}
execute as @n[type=minecraft:marker,tag=tm.proj_fire] run tp @s ~ ~ ~ ~ ~
execute as @n[type=minecraft:marker,tag=tm.proj_fire] run scoreboard players set @s tm.proj_ttl 18
execute if score #el_boost tm.b_mod matches 1 as @n[type=minecraft:marker,tag=tm.proj_fire] run scoreboard players set @s tm.proj_ttl 24
execute if score #el_boost tm.b_mod matches 1 as @n[type=minecraft:marker,tag=tm.proj_fire] run tag @s add tm.proj_boosted
execute as @n[type=minecraft:marker,tag=tm.proj_fire] run scoreboard players operation @s tm.pid = @p[distance=..3] tm.pid
