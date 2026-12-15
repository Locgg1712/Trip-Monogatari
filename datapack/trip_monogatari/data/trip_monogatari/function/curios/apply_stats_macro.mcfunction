$execute if score #c_hp tm.misc matches 1.. run attribute @s minecraft:max_health modifier add trip_monogatari:curios_hp $(hp) add_value
$execute if score #c_dmg tm.misc matches 1.. run attribute @s minecraft:attack_damage modifier add trip_monogatari:curios_dmg $(dmg) add_value
$execute if score #c_arm tm.misc matches 1.. run attribute @s minecraft:armor modifier add trip_monogatari:curios_armor $(arm) add_value
$execute if score #c_spd tm.misc matches 1.. run attribute @s minecraft:movement_speed modifier add trip_monogatari:curios_spd $(spd) add_multiplied_base
$execute if score #c_lck tm.misc matches 1.. run attribute @s minecraft:luck modifier add trip_monogatari:curios_luck $(lck) add_value
$execute if score #c_rch tm.misc matches 1.. run attribute @s minecraft:entity_interaction_range modifier add trip_monogatari:curios_reach $(rch) add_value
