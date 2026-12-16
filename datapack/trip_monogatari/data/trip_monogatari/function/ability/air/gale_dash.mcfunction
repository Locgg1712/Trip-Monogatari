scoreboard players set #req_el tm.b_ok 3
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 2
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0

scoreboard players set @s tm.cd_b2 240
playsound minecraft:entity.breeze.wind_burst player @a[distance=..20] ~ ~ ~ 0.9 1.3
particle minecraft:cloud ~ ~0.8 ~ 0.4 0.4 0.4 0.08 18
# Step-by-step raycast dash up to 7b forward — STOPS immediately before any solid block/wall/door!
scoreboard players set @s tm.b_step 7
function trip_monogatari:ability/air/gale_dash_step
effect give @s minecraft:speed 2 1 true
effect give @s minecraft:slow_falling 2 0 true
