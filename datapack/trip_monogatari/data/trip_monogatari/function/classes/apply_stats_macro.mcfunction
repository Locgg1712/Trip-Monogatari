# Apply non-zero capped class attribute modifiers via MC 26.3 macro
$execute unless score #cs_attack_damage_mult tm.misc matches 0 run attribute @s minecraft:attack_damage modifier add trip_monogatari:class_atk_dmg $(attack_damage_mult) add_multiplied_base
$execute unless score #cs_attack_speed_mult tm.misc matches 0 run attribute @s minecraft:attack_speed modifier add trip_monogatari:class_atk_spd $(attack_speed_mult) add_multiplied_base
$execute unless score #cs_max_health_add tm.misc matches 0 run attribute @s minecraft:max_health modifier add trip_monogatari:class_max_hp $(max_health_add) add_value
$execute unless score #cs_armor_add tm.misc matches 0 run attribute @s minecraft:armor modifier add trip_monogatari:class_armor $(armor_add) add_value
$execute unless score #cs_armor_toughness_add tm.misc matches 0 run attribute @s minecraft:armor_toughness modifier add trip_monogatari:class_toughness $(armor_toughness_add) add_value
$execute unless score #cs_knockback_resistance_add tm.misc matches 0 run attribute @s minecraft:knockback_resistance modifier add trip_monogatari:class_kb_res $(knockback_resistance_add) add_value
$execute unless score #cs_movement_speed_mult tm.misc matches 0 run attribute @s minecraft:movement_speed modifier add trip_monogatari:class_move_spd $(movement_speed_mult) add_multiplied_base
$execute unless score #cs_luck_add tm.misc matches 0 run attribute @s minecraft:luck modifier add trip_monogatari:class_luck $(luck_add) add_value
$execute unless score #cs_entity_interaction_range_add tm.misc matches 0 run attribute @s minecraft:entity_interaction_range modifier add trip_monogatari:class_reach $(entity_interaction_range_add) add_value
$execute unless score #cs_safe_fall_distance_add tm.misc matches 0 run attribute @s minecraft:safe_fall_distance modifier add trip_monogatari:class_safe_fall $(safe_fall_distance_add) add_value
$execute unless score #cs_fall_damage_mult_reduce tm.misc matches 0 run attribute @s minecraft:fall_damage_multiplier modifier add trip_monogatari:class_fall_red $(fall_damage_mult_reduce) add_value
$execute unless score #cs_step_height_add tm.misc matches 0 run attribute @s minecraft:step_height modifier add trip_monogatari:class_step $(step_height_add) add_value
$execute unless score #cs_sneaking_speed_add tm.misc matches 0 run attribute @s minecraft:sneaking_speed modifier add trip_monogatari:class_sneak $(sneaking_speed_add) add_value
$execute unless score #cs_sweeping_damage_ratio_add tm.misc matches 0 run attribute @s minecraft:sweeping_damage_ratio modifier add trip_monogatari:class_sweep $(sweeping_damage_ratio_add) add_value
$execute unless score #cs_explosion_kb_res_add tm.misc matches 0 run attribute @s minecraft:explosion_knockback_resistance modifier add trip_monogatari:class_exp_kb $(explosion_kb_res_add) add_value
$execute unless score #cs_movement_efficiency_add tm.misc matches 0 run attribute @s minecraft:movement_efficiency modifier add trip_monogatari:class_move_eff $(movement_efficiency_add) add_value
