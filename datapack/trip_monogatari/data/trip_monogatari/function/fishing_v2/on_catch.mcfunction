advancement revoke @s only trip_monogatari:event/fishing_catch
# CRITICAL: Strictly never interfere with Stellarity End Void Fishing!
execute if predicate trip_monogatari:dim/is_end run return 0
execute unless score #fishing_v2 tm.cfg matches 1 run return 0
# Determine Biome x Depth x Weather x Time pool
scoreboard players set #f_pool tm.misc 0
execute store result score #f_y tm.misc run data get entity @s Pos[1] 1
execute store result score #f_tod tm.misc run time query daytime
execute store result score #f_cond_roll tm.misc run random value 1..100
execute if predicate trip_monogatari:dim/is_nether run scoreboard players set #f_pool tm.misc 8
execute if score #f_pool tm.misc matches 0 if score #f_y tm.misc matches ..48 run scoreboard players set #f_pool tm.misc 5
execute if score #f_pool tm.misc matches 0 if predicate trip_monogatari:fishing_v2/is_thundering if score #f_cond_roll tm.misc matches 1..70 run scoreboard players set #f_pool tm.misc 7
execute if score #f_pool tm.misc matches 0 if score #f_tod tm.misc matches 13000..23000 if score #f_cond_roll tm.misc matches 1..45 run scoreboard players set #f_pool tm.misc 6
execute if score #f_pool tm.misc matches 0 if predicate trip_monogatari:fishing_v2/is_frozen run scoreboard players set #f_pool tm.misc 4
execute if score #f_pool tm.misc matches 0 if predicate trip_monogatari:biome/is_ocean run scoreboard players set #f_pool tm.misc 2
execute if score #f_pool tm.misc matches 0 if predicate trip_monogatari:biome/is_jungle run scoreboard players set #f_pool tm.misc 3
execute if score #f_pool tm.misc matches 0 run scoreboard players set #f_pool tm.misc 1
function trip_monogatari:fishing_v2/resolve_catch
