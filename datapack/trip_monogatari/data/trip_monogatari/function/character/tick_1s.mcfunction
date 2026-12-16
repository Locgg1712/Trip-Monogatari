# Beastkin unarmored +10% movement speed
execute if score @s tm.race_id matches 8 if predicate trip_monogatari:character/unarmored unless entity @s[tag=tm.beast_fast] run attribute @s minecraft:movement_speed modifier add trip_monogatari:race_beast_spd 0.10 add_multiplied_base
execute if score @s tm.race_id matches 8 if predicate trip_monogatari:character/unarmored run tag @s add tm.beast_fast
execute if entity @s[tag=tm.beast_fast] unless predicate trip_monogatari:character/unarmored run attribute @s minecraft:movement_speed modifier remove trip_monogatari:race_beast_spd
execute if entity @s[tag=tm.beast_fast] unless predicate trip_monogatari:character/unarmored run tag @s remove tm.beast_fast
# Re-apply Race & Curios attributes cleanly if player respawned
execute if score @s tm.deaths matches 1.. if score @s tm.race_id matches 1.. run function trip_monogatari:character/apply_race_attributes
execute if score #curios_dp tm.cfg matches 1 if score @s tm.deaths matches 1.. run function trip_monogatari:curios/recalc_stats
execute if score @s tm.awaken_t matches 2.. run scoreboard players remove @s tm.awaken_t 1
execute if score @s tm.awaken_t matches 1 run function trip_monogatari:character/finish_ceremony
