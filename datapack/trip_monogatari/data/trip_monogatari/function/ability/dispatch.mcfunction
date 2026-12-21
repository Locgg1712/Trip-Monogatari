scoreboard players set @s tm.used_bending 0
execute if score @s tm.b_fired_t matches 1.. run return 0
scoreboard players set @s tm.b_fired_t 2
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"torn_spirit_map"}] if predicate trip_monogatari:ability/is_sneaking run return run dialog show @s trip_monogatari:element_skill_config
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"torn_spirit_map"}] run return run dialog show @s trip_monogatari:spirit_journal
