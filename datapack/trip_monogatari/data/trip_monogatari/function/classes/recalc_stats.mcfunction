# Recalculate all Class Skill Tree attribute modifiers with strict Boss V3 fairness caps
attribute @s minecraft:attack_damage modifier remove trip_monogatari:class_atk_dmg
attribute @s minecraft:attack_speed modifier remove trip_monogatari:class_atk_spd
attribute @s minecraft:max_health modifier remove trip_monogatari:class_max_hp
attribute @s minecraft:armor modifier remove trip_monogatari:class_armor
attribute @s minecraft:armor_toughness modifier remove trip_monogatari:class_toughness
attribute @s minecraft:knockback_resistance modifier remove trip_monogatari:class_kb_res
attribute @s minecraft:movement_speed modifier remove trip_monogatari:class_move_spd
attribute @s minecraft:luck modifier remove trip_monogatari:class_luck
attribute @s minecraft:entity_interaction_range modifier remove trip_monogatari:class_reach
attribute @s minecraft:safe_fall_distance modifier remove trip_monogatari:class_safe_fall
attribute @s minecraft:fall_damage_multiplier modifier remove trip_monogatari:class_fall_red
attribute @s minecraft:step_height modifier remove trip_monogatari:class_step
attribute @s minecraft:sneaking_speed modifier remove trip_monogatari:class_sneak
attribute @s minecraft:sweeping_damage_ratio modifier remove trip_monogatari:class_sweep
attribute @s minecraft:explosion_knockback_resistance modifier remove trip_monogatari:class_exp_kb
attribute @s minecraft:movement_efficiency modifier remove trip_monogatari:class_move_eff
# Fixed-point accumulators (x1000)
scoreboard players set #cs_attack_damage_mult tm.misc 0
scoreboard players set #cs_attack_speed_mult tm.misc 0
scoreboard players set #cs_max_health_add tm.misc 0
scoreboard players set #cs_armor_add tm.misc 0
scoreboard players set #cs_armor_toughness_add tm.misc 0
scoreboard players set #cs_knockback_resistance_add tm.misc 0
scoreboard players set #cs_movement_speed_mult tm.misc 0
scoreboard players set #cs_luck_add tm.misc 0
scoreboard players set #cs_entity_interaction_range_add tm.misc 0
scoreboard players set #cs_safe_fall_distance_add tm.misc 0
scoreboard players set #cs_fall_damage_mult_reduce tm.misc 0
scoreboard players set #cs_step_height_add tm.misc 0
scoreboard players set #cs_sneaking_speed_add tm.misc 0
scoreboard players set #cs_sweeping_damage_ratio_add tm.misc 0
scoreboard players set #cs_explosion_kb_res_add tm.misc 0
scoreboard players set #cs_movement_efficiency_add tm.misc 0
execute if entity @s[tag=tm.cn.war_sa_1] run scoreboard players add #cs_attack_speed_mult tm.misc 40
execute if entity @s[tag=tm.cn.war_sa_2] run scoreboard players add #cs_attack_speed_mult tm.misc 50
execute if entity @s[tag=tm.cn.war_sa_2] run scoreboard players add #cs_sweeping_damage_ratio_add tm.misc 120
execute if entity @s[tag=tm.cn.war_sa_3] run scoreboard players add #cs_attack_damage_mult tm.misc 50
execute if entity @s[tag=tm.cn.war_sa_3] run scoreboard players add #cs_entity_interaction_range_add tm.misc 350
execute if entity @s[tag=tm.cn.war_sa_4] run scoreboard players add #cs_sweeping_damage_ratio_add tm.misc 100
execute if entity @s[tag=tm.cn.war_un_1] run scoreboard players add #cs_max_health_add tm.misc 2000
execute if entity @s[tag=tm.cn.war_un_2] run scoreboard players add #cs_armor_add tm.misc 1500
execute if entity @s[tag=tm.cn.war_un_2] run scoreboard players add #cs_knockback_resistance_add tm.misc 100
execute if entity @s[tag=tm.cn.war_un_3] run scoreboard players add #cs_max_health_add tm.misc 2000
execute if entity @s[tag=tm.cn.war_un_4] run scoreboard players add #cs_knockback_resistance_add tm.misc 80
execute if entity @s[tag=tm.cn.war_ab_1] run scoreboard players add #cs_attack_damage_mult tm.misc 40
execute if entity @s[tag=tm.cn.war_ab_2] run scoreboard players add #cs_movement_speed_mult tm.misc 50
execute if entity @s[tag=tm.cn.war_ab_2] run scoreboard players add #cs_knockback_resistance_add tm.misc 100
execute if entity @s[tag=tm.cn.war_ab_3] run scoreboard players add #cs_attack_damage_mult tm.misc 60
execute if entity @s[tag=tm.cn.war_ab_3] run scoreboard players add #cs_sweeping_damage_ratio_add tm.misc 120
execute if entity @s[tag=tm.cn.war_ab_4] run scoreboard players add #cs_movement_speed_mult tm.misc 30
execute if entity @s[tag=tm.cn.mag_re_1] run scoreboard players add #cs_entity_interaction_range_add tm.misc 300
execute if entity @s[tag=tm.cn.mag_re_2] run scoreboard players add #cs_movement_speed_mult tm.misc 50
execute if entity @s[tag=tm.cn.mag_re_2] run scoreboard players add #cs_luck_add tm.misc 1000
execute if entity @s[tag=tm.cn.mag_re_3] run scoreboard players add #cs_attack_speed_mult tm.misc 60
execute if entity @s[tag=tm.cn.mag_re_4] run scoreboard players add #cs_max_health_add tm.misc 2000
execute if entity @s[tag=tm.cn.mag_wa_1] run scoreboard players add #cs_armor_add tm.misc 1500
execute if entity @s[tag=tm.cn.mag_wa_2] run scoreboard players add #cs_armor_toughness_add tm.misc 1500
execute if entity @s[tag=tm.cn.mag_wa_2] run scoreboard players add #cs_explosion_kb_res_add tm.misc 150
execute if entity @s[tag=tm.cn.mag_wa_3] run scoreboard players add #cs_max_health_add tm.misc 2000
execute if entity @s[tag=tm.cn.mag_wa_4] run scoreboard players add #cs_knockback_resistance_add tm.misc 80
execute if entity @s[tag=tm.cn.mag_as_1] run scoreboard players add #cs_attack_damage_mult tm.misc 40
execute if entity @s[tag=tm.cn.mag_as_2] run scoreboard players add #cs_entity_interaction_range_add tm.misc 200
execute if entity @s[tag=tm.cn.mag_as_2] run scoreboard players add #cs_luck_add tm.misc 1000
execute if entity @s[tag=tm.cn.mag_as_3] run scoreboard players add #cs_attack_damage_mult tm.misc 60
execute if entity @s[tag=tm.cn.mag_as_4] run scoreboard players add #cs_movement_speed_mult tm.misc 30
execute if entity @s[tag=tm.cn.rng_de_1] run scoreboard players add #cs_attack_damage_mult tm.misc 40
execute if entity @s[tag=tm.cn.rng_de_2] run scoreboard players add #cs_attack_speed_mult tm.misc 50
execute if entity @s[tag=tm.cn.rng_de_2] run scoreboard players add #cs_entity_interaction_range_add tm.misc 250
execute if entity @s[tag=tm.cn.rng_de_3] run scoreboard players add #cs_attack_damage_mult tm.misc 60
execute if entity @s[tag=tm.cn.rng_de_3] run scoreboard players add #cs_luck_add tm.misc 1000
execute if entity @s[tag=tm.cn.rng_de_4] run scoreboard players add #cs_movement_speed_mult tm.misc 30
execute if entity @s[tag=tm.cn.rng_sk_1] run scoreboard players add #cs_movement_speed_mult tm.misc 40
execute if entity @s[tag=tm.cn.rng_sk_2] run scoreboard players add #cs_step_height_add tm.misc 500
execute if entity @s[tag=tm.cn.rng_sk_2] run scoreboard players add #cs_safe_fall_distance_add tm.misc 2000
execute if entity @s[tag=tm.cn.rng_sk_3] run scoreboard players add #cs_movement_speed_mult tm.misc 60
execute if entity @s[tag=tm.cn.rng_sk_3] run scoreboard players add #cs_movement_efficiency_add tm.misc 150
execute if entity @s[tag=tm.cn.rng_sk_4] run scoreboard players add #cs_sneaking_speed_add tm.misc 80
execute if entity @s[tag=tm.cn.rng_tr_1] run scoreboard players add #cs_luck_add tm.misc 1000
execute if entity @s[tag=tm.cn.rng_tr_2] run scoreboard players add #cs_max_health_add tm.misc 2000
execute if entity @s[tag=tm.cn.rng_tr_2] run scoreboard players add #cs_sneaking_speed_add tm.misc 150
execute if entity @s[tag=tm.cn.rng_tr_3] run scoreboard players add #cs_luck_add tm.misc 2000
execute if entity @s[tag=tm.cn.rng_tr_3] run scoreboard players add #cs_attack_damage_mult tm.misc 40
execute if entity @s[tag=tm.cn.rng_tr_4] run scoreboard players add #cs_safe_fall_distance_add tm.misc 1000
execute if entity @s[tag=tm.cn.pal_ae_1] run scoreboard players add #cs_armor_add tm.misc 1500
execute if entity @s[tag=tm.cn.pal_ae_2] run scoreboard players add #cs_armor_toughness_add tm.misc 1500
execute if entity @s[tag=tm.cn.pal_ae_2] run scoreboard players add #cs_knockback_resistance_add tm.misc 150
execute if entity @s[tag=tm.cn.pal_ae_3] run scoreboard players add #cs_armor_add tm.misc 2500
execute if entity @s[tag=tm.cn.pal_ae_3] run scoreboard players add #cs_max_health_add tm.misc 2000
execute if entity @s[tag=tm.cn.pal_ae_4] run scoreboard players add #cs_explosion_kb_res_add tm.misc 100
execute if entity @s[tag=tm.cn.pal_vg_1] run scoreboard players add #cs_max_health_add tm.misc 2000
execute if entity @s[tag=tm.cn.pal_vg_3] run scoreboard players add #cs_armor_toughness_add tm.misc 1500
execute if entity @s[tag=tm.cn.pal_vg_4] run scoreboard players add #cs_movement_speed_mult tm.misc 30
execute if entity @s[tag=tm.cn.pal_rt_1] run scoreboard players add #cs_attack_damage_mult tm.misc 40
execute if entity @s[tag=tm.cn.pal_rt_2] run scoreboard players add #cs_knockback_resistance_add tm.misc 100
execute if entity @s[tag=tm.cn.pal_rt_2] run scoreboard players add #cs_explosion_kb_res_add tm.misc 200
execute if entity @s[tag=tm.cn.pal_rt_3] run scoreboard players add #cs_max_health_add tm.misc 2000
execute if entity @s[tag=tm.cn.pal_rt_4] run scoreboard players add #cs_attack_speed_mult tm.misc 40
execute if entity @s[tag=tm.cn.asn_ss_1] run scoreboard players add #cs_movement_speed_mult tm.misc 40
execute if entity @s[tag=tm.cn.asn_ss_1] run scoreboard players add #cs_sneaking_speed_add tm.misc 150
execute if entity @s[tag=tm.cn.asn_ss_2] run scoreboard players add #cs_safe_fall_distance_add tm.misc 2500
execute if entity @s[tag=tm.cn.asn_ss_2] run scoreboard players remove #cs_fall_damage_mult_reduce tm.misc 150
execute if entity @s[tag=tm.cn.asn_ss_3] run scoreboard players add #cs_movement_speed_mult tm.misc 60
execute if entity @s[tag=tm.cn.asn_ss_3] run scoreboard players add #cs_sneaking_speed_add tm.misc 100
execute if entity @s[tag=tm.cn.asn_ss_4] run scoreboard players add #cs_step_height_add tm.misc 250
execute if entity @s[tag=tm.cn.asn_le_1] run scoreboard players add #cs_attack_speed_mult tm.misc 50
execute if entity @s[tag=tm.cn.asn_le_2] run scoreboard players add #cs_attack_damage_mult tm.misc 50
execute if entity @s[tag=tm.cn.asn_le_2] run scoreboard players add #cs_attack_speed_mult tm.misc 50
execute if entity @s[tag=tm.cn.asn_le_3] run scoreboard players add #cs_attack_damage_mult tm.misc 60
execute if entity @s[tag=tm.cn.asn_le_4] run scoreboard players add #cs_movement_speed_mult tm.misc 30
execute if entity @s[tag=tm.cn.asn_vs_1] run scoreboard players add #cs_armor_add tm.misc 1000
execute if entity @s[tag=tm.cn.asn_vs_1] run scoreboard players add #cs_entity_interaction_range_add tm.misc 250
execute if entity @s[tag=tm.cn.asn_vs_2] run scoreboard players add #cs_luck_add tm.misc 1500
execute if entity @s[tag=tm.cn.asn_vs_3] run scoreboard players add #cs_max_health_add tm.misc 2000
execute if entity @s[tag=tm.cn.asn_vs_3] run scoreboard players add #cs_attack_speed_mult tm.misc 40
execute if entity @s[tag=tm.cn.asn_vs_3] run scoreboard players add #cs_step_height_add tm.misc 500
execute if entity @s[tag=tm.cn.asn_vs_4] run scoreboard players add #cs_safe_fall_distance_add tm.misc 1000
# Enforce hard attribute caps
execute if score #cs_attack_damage_mult tm.misc matches 151.. run scoreboard players set #cs_attack_damage_mult tm.misc 150
execute if score #cs_attack_damage_mult tm.misc matches ..-1 run scoreboard players set #cs_attack_damage_mult tm.misc 0
execute if score #cs_attack_speed_mult tm.misc matches 151.. run scoreboard players set #cs_attack_speed_mult tm.misc 150
execute if score #cs_attack_speed_mult tm.misc matches ..-1 run scoreboard players set #cs_attack_speed_mult tm.misc 0
execute if score #cs_max_health_add tm.misc matches 6001.. run scoreboard players set #cs_max_health_add tm.misc 6000
execute if score #cs_max_health_add tm.misc matches ..-1 run scoreboard players set #cs_max_health_add tm.misc 0
execute if score #cs_armor_add tm.misc matches 4001.. run scoreboard players set #cs_armor_add tm.misc 4000
execute if score #cs_armor_add tm.misc matches ..-1 run scoreboard players set #cs_armor_add tm.misc 0
execute if score #cs_armor_toughness_add tm.misc matches 3001.. run scoreboard players set #cs_armor_toughness_add tm.misc 3000
execute if score #cs_armor_toughness_add tm.misc matches ..-1 run scoreboard players set #cs_armor_toughness_add tm.misc 0
execute if score #cs_knockback_resistance_add tm.misc matches 251.. run scoreboard players set #cs_knockback_resistance_add tm.misc 250
execute if score #cs_knockback_resistance_add tm.misc matches ..-1 run scoreboard players set #cs_knockback_resistance_add tm.misc 0
execute if score #cs_movement_speed_mult tm.misc matches 121.. run scoreboard players set #cs_movement_speed_mult tm.misc 120
execute if score #cs_movement_speed_mult tm.misc matches ..-1 run scoreboard players set #cs_movement_speed_mult tm.misc 0
execute if score #cs_luck_add tm.misc matches 3001.. run scoreboard players set #cs_luck_add tm.misc 3000
execute if score #cs_luck_add tm.misc matches ..-1 run scoreboard players set #cs_luck_add tm.misc 0
execute if score #cs_entity_interaction_range_add tm.misc matches 501.. run scoreboard players set #cs_entity_interaction_range_add tm.misc 500
execute if score #cs_entity_interaction_range_add tm.misc matches ..-1 run scoreboard players set #cs_entity_interaction_range_add tm.misc 0
execute if score #cs_safe_fall_distance_add tm.misc matches 3001.. run scoreboard players set #cs_safe_fall_distance_add tm.misc 3000
execute if score #cs_safe_fall_distance_add tm.misc matches ..-1 run scoreboard players set #cs_safe_fall_distance_add tm.misc 0
execute if score #cs_fall_damage_mult_reduce tm.misc matches 1.. run scoreboard players set #cs_fall_damage_mult_reduce tm.misc 0
execute if score #cs_fall_damage_mult_reduce tm.misc matches ..-201 run scoreboard players set #cs_fall_damage_mult_reduce tm.misc -200
execute if score #cs_step_height_add tm.misc matches 501.. run scoreboard players set #cs_step_height_add tm.misc 500
execute if score #cs_step_height_add tm.misc matches ..-1 run scoreboard players set #cs_step_height_add tm.misc 0
execute if score #cs_sneaking_speed_add tm.misc matches 251.. run scoreboard players set #cs_sneaking_speed_add tm.misc 250
execute if score #cs_sneaking_speed_add tm.misc matches ..-1 run scoreboard players set #cs_sneaking_speed_add tm.misc 0
execute if score #cs_sweeping_damage_ratio_add tm.misc matches 251.. run scoreboard players set #cs_sweeping_damage_ratio_add tm.misc 250
execute if score #cs_sweeping_damage_ratio_add tm.misc matches ..-1 run scoreboard players set #cs_sweeping_damage_ratio_add tm.misc 0
execute if score #cs_explosion_kb_res_add tm.misc matches 251.. run scoreboard players set #cs_explosion_kb_res_add tm.misc 250
execute if score #cs_explosion_kb_res_add tm.misc matches ..-1 run scoreboard players set #cs_explosion_kb_res_add tm.misc 0
execute if score #cs_movement_efficiency_add tm.misc matches 201.. run scoreboard players set #cs_movement_efficiency_add tm.misc 200
execute if score #cs_movement_efficiency_add tm.misc matches ..-1 run scoreboard players set #cs_movement_efficiency_add tm.misc 0
data modify storage trip_monogatari:cls_tmp stats set value {attack_damage_mult:0.0d,attack_speed_mult:0.0d,max_health_add:0.0d,armor_add:0.0d,armor_toughness_add:0.0d,knockback_resistance_add:0.0d,movement_speed_mult:0.0d,luck_add:0.0d,entity_interaction_range_add:0.0d,safe_fall_distance_add:0.0d,fall_damage_mult_reduce:0.0d,step_height_add:0.0d,sneaking_speed_add:0.0d,sweeping_damage_ratio_add:0.0d,explosion_kb_res_add:0.0d,movement_efficiency_add:0.0d}
execute store result storage trip_monogatari:cls_tmp stats.attack_damage_mult double 0.001 run scoreboard players get #cs_attack_damage_mult tm.misc
execute store result storage trip_monogatari:cls_tmp stats.attack_speed_mult double 0.001 run scoreboard players get #cs_attack_speed_mult tm.misc
execute store result storage trip_monogatari:cls_tmp stats.max_health_add double 0.001 run scoreboard players get #cs_max_health_add tm.misc
execute store result storage trip_monogatari:cls_tmp stats.armor_add double 0.001 run scoreboard players get #cs_armor_add tm.misc
execute store result storage trip_monogatari:cls_tmp stats.armor_toughness_add double 0.001 run scoreboard players get #cs_armor_toughness_add tm.misc
execute store result storage trip_monogatari:cls_tmp stats.knockback_resistance_add double 0.001 run scoreboard players get #cs_knockback_resistance_add tm.misc
execute store result storage trip_monogatari:cls_tmp stats.movement_speed_mult double 0.001 run scoreboard players get #cs_movement_speed_mult tm.misc
execute store result storage trip_monogatari:cls_tmp stats.luck_add double 0.001 run scoreboard players get #cs_luck_add tm.misc
execute store result storage trip_monogatari:cls_tmp stats.entity_interaction_range_add double 0.001 run scoreboard players get #cs_entity_interaction_range_add tm.misc
execute store result storage trip_monogatari:cls_tmp stats.safe_fall_distance_add double 0.001 run scoreboard players get #cs_safe_fall_distance_add tm.misc
execute store result storage trip_monogatari:cls_tmp stats.fall_damage_mult_reduce double 0.001 run scoreboard players get #cs_fall_damage_mult_reduce tm.misc
execute store result storage trip_monogatari:cls_tmp stats.step_height_add double 0.001 run scoreboard players get #cs_step_height_add tm.misc
execute store result storage trip_monogatari:cls_tmp stats.sneaking_speed_add double 0.001 run scoreboard players get #cs_sneaking_speed_add tm.misc
execute store result storage trip_monogatari:cls_tmp stats.sweeping_damage_ratio_add double 0.001 run scoreboard players get #cs_sweeping_damage_ratio_add tm.misc
execute store result storage trip_monogatari:cls_tmp stats.explosion_kb_res_add double 0.001 run scoreboard players get #cs_explosion_kb_res_add tm.misc
execute store result storage trip_monogatari:cls_tmp stats.movement_efficiency_add double 0.001 run scoreboard players get #cs_movement_efficiency_add tm.misc
function trip_monogatari:classes/apply_stats_macro with storage trip_monogatari:cls_tmp stats
