execute store result score #now tm.misc run time query gametime
function trip_monogatari:whq/combat/sync_sets
scoreboard players operation @s tm.last_hurt = #now tm.misc
tag @s add tm.atk_tmp
execute if score @s tm.whq_w matches 4 if score #now tm.misc >= @s tm.ed_cd run function trip_monogatari:whq/combat/proc_echo_disruption
execute if score @s tm.whq_h matches 4 if score #now tm.misc >= @s tm.sd_cd run function trip_monogatari:whq/combat/proc_soul_decay
execute if score @s tm.whq_q matches 4 if score @s tm.cc_stacks matches 3.. if score #now tm.misc >= @s tm.pp_cd run function trip_monogatari:whq/combat/proc_prismatic_pulse
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"echo_greatsword"}] run function trip_monogatari:whq/combat/wp_echo_greatsword
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"sonic_hammer"}] run function trip_monogatari:whq/combat/wp_sonic_hammer
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"witherblade"}] run function trip_monogatari:whq/combat/wp_witherblade
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"soul_reaper"}] run function trip_monogatari:whq/combat/wp_soul_reaper
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"infernal_axe"}] run function trip_monogatari:whq/combat/wp_infernal_axe
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"prismatic_sword"}] run function trip_monogatari:whq/combat/wp_prismatic_sword
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"crystal_rapier"}] run function trip_monogatari:whq/combat/wp_crystal_rapier
tag @s remove tm.atk_tmp
advancement revoke @s only trip_monogatari:event/whq_on_hit
