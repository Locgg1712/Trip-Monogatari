# Identify held Curio item (strictly rejects Stellarity trinkets & non-Curio items!)
scoreboard players set #cur_id tm.misc 0
scoreboard players set #cur_slot_idx tm.misc 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"stellarity":1b}] run tellraw @s [{"text":"[Curios] ","color":"red"},{"text":"Không thể gắn Cổ Vật của Stellarity vào 6 ô Curios Trip Monogatari!","color":"yellow"}]
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"stellarity":1b}] run return 0
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_royal_boss_helm"}] run scoreboard players set #cur_id tm.misc 1
execute if score #cur_id tm.misc matches 1 run scoreboard players set #cur_slot_idx tm.misc 1
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_demon_horn_crown"}] run scoreboard players set #cur_id tm.misc 2
execute if score #cur_id tm.misc matches 2 run scoreboard players set #cur_slot_idx tm.misc 1
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_witch_coven_hat"}] run scoreboard players set #cur_id tm.misc 3
execute if score #cur_id tm.misc matches 3 run scoreboard players set #cur_slot_idx tm.misc 1
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_miner_lantern_hat"}] run scoreboard players set #cur_id tm.misc 4
execute if score #cur_id tm.misc matches 4 run scoreboard players set #cur_slot_idx tm.misc 1
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_scuba_goggles"}] run scoreboard players set #cur_id tm.misc 5
execute if score #cur_id tm.misc matches 5 run scoreboard players set #cur_slot_idx tm.misc 1
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_seraph_halo"}] run scoreboard players set #cur_id tm.misc 6
execute if score #cur_id tm.misc matches 6 run scoreboard players set #cur_slot_idx tm.misc 1
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_crystal_heart"}] run scoreboard players set #cur_id tm.misc 7
execute if score #cur_id tm.misc matches 7 run scoreboard players set #cur_slot_idx tm.misc 2
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_obsidian_skull"}] run scoreboard players set #cur_id tm.misc 8
execute if score #cur_id tm.misc matches 8 run scoreboard players set #cur_slot_idx tm.misc 2
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_lucky_scarf"}] run scoreboard players set #cur_id tm.misc 9
execute if score #cur_id tm.misc matches 9 run scoreboard players set #cur_slot_idx tm.misc 2
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_vampiric_ring"}] run scoreboard players set #cur_id tm.misc 10
execute if score #cur_id tm.misc matches 10 run scoreboard players set #cur_slot_idx tm.misc 3
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_scarab_amulet"}] run scoreboard players set #cur_id tm.misc 11
execute if score #cur_id tm.misc matches 11 run scoreboard players set #cur_slot_idx tm.misc 3
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_cloud_in_a_bottle"}] run scoreboard players set #cur_id tm.misc 12
execute if score #cur_id tm.misc matches 12 run scoreboard players set #cur_slot_idx tm.misc 4
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_power_glove"}] run scoreboard players set #cur_id tm.misc 13
execute if score #cur_id tm.misc matches 13 run scoreboard players set #cur_slot_idx tm.misc 5
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_digging_claws"}] run scoreboard players set #cur_id tm.misc 14
execute if score #cur_id tm.misc matches 14 run scoreboard players set #cur_slot_idx tm.misc 5
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_running_shoes"}] run scoreboard players set #cur_id tm.misc 15
execute if score #cur_id tm.misc matches 15 run scoreboard players set #cur_slot_idx tm.misc 6
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"artifact_steadfast_spikes"}] run scoreboard players set #cur_id tm.misc 16
execute if score #cur_id tm.misc matches 16 run scoreboard players set #cur_slot_idx tm.misc 6
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"weapon_hullbreaker_abyssal_blade"}] run scoreboard players set #cur_id tm.misc 17
execute if score #cur_id tm.misc matches 17 run scoreboard players set #cur_slot_idx tm.misc 2
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"weapon_morbex_magi_scythe"}] run scoreboard players set #cur_id tm.misc 18
execute if score #cur_id tm.misc matches 18 run scoreboard players set #cur_slot_idx tm.misc 3
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"weapon_farseer_watcher_claymore"}] run scoreboard players set #cur_id tm.misc 19
execute if score #cur_id tm.misc matches 19 run scoreboard players set #cur_slot_idx tm.misc 2
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"weapon_immortal_lichblade"}] run scoreboard players set #cur_id tm.misc 20
execute if score #cur_id tm.misc matches 20 run scoreboard players set #cur_slot_idx tm.misc 4
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"weapon_challenger_royal_greatsword"}] run scoreboard players set #cur_id tm.misc 21
execute if score #cur_id tm.misc matches 21 run scoreboard players set #cur_slot_idx tm.misc 3
execute if score #cur_id tm.misc matches 0 if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:item":"weapon_ironclad_counter_gauntlets"}] run scoreboard players set #cur_id tm.misc 22
execute if score #cur_id tm.misc matches 22 run scoreboard players set #cur_slot_idx tm.misc 5
execute if score #cur_id tm.misc matches 0 run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0
execute if score #cur_id tm.misc matches 0 run tellraw @s [{"text":"[Curios] ","color":"red"},{"text":"Vật phẩm trên tay chính không phải Cổ Vật / Di Vật Curios hợp lệ!","color":"yellow"}]
execute if score #cur_id tm.misc matches 0 run return 0
execute if score #cur_slot_idx tm.misc matches 1 run function trip_monogatari:curios/equip_into_slot {slot:"head",obj:"tm.cur_head"}
execute if score #cur_slot_idx tm.misc matches 2 run function trip_monogatari:curios/equip_into_slot {slot:"necklace",obj:"tm.cur_necklace"}
execute if score #cur_slot_idx tm.misc matches 3 run function trip_monogatari:curios/equip_into_slot {slot:"ring",obj:"tm.cur_ring"}
execute if score #cur_slot_idx tm.misc matches 4 run function trip_monogatari:curios/equip_into_slot {slot:"belt",obj:"tm.cur_belt"}
execute if score #cur_slot_idx tm.misc matches 5 run function trip_monogatari:curios/equip_into_slot {slot:"hands",obj:"tm.cur_hands"}
execute if score #cur_slot_idx tm.misc matches 6 run function trip_monogatari:curios/equip_into_slot {slot:"boots",obj:"tm.cur_boots"}
