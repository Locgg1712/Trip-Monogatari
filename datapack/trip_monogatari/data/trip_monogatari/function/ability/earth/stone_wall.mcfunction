scoreboard players set #req_el tm.b_ok 4
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 1
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/valid_ground
execute if score #ground_ok tm.b_ok matches 0 run return 0

scoreboard players set @s tm.cd_b1 400
scoreboard players set #ttl tm.misc 100
playsound minecraft:block.deepslate.place player @a[distance=..20] ~ ~ ~ 1 0.7
particle minecraft:block{block_state:"minecraft:deepslate"} ^ ^0.6 ^3.0 1.5 0.6 0.5 0.1 28
# 5-wide x 3-tall temporary stone wall (5s TTL = 100t, 100% auto-restored!)
execute rotated ~ 0 positioned ^-2 ^0 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^-1 ^0 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^0 ^0 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^1 ^0 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^2 ^0 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^-2 ^1 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^-1 ^1 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^0 ^1 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^1 ^1 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^2 ^1 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^-1 ^2 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^0 ^2 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^1 ^2 ^3 run function trip_monogatari:ability/earth/place_temp_stone
