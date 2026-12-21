execute if score @s tm.tap_time matches 1.. run scoreboard players remove @s tm.tap_time 1
execute unless predicate trip_monogatari:ability/input_sneak run return run tag @s remove tm.tap_down
execute if entity @s[tag=tm.tap_down] run return 0
tag @s add tm.tap_down
execute unless score @s tm.tap_time matches 1.. run return run scoreboard players set @s tm.tap_time 11
scoreboard players set @s tm.tap_time 0
scoreboard players set #cast_s tm.misc 1
execute if predicate trip_monogatari:ability/input_left run scoreboard players set #cast_s tm.misc 2
execute if predicate trip_monogatari:ability/input_right run scoreboard players set #cast_s tm.misc 3
function trip_monogatari:ability/hud_cast
