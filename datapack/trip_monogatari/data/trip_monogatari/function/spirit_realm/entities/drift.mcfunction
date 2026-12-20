scoreboard players operation #se_uid tm.se_uid = @s tm.se_uid
scoreboard players add @s tm.se_frame 1
execute if score @s tm.se_frame matches 24.. run scoreboard players set @s tm.se_frame 0
execute if entity @s[tag=tm.se_id.eternal_flame] if score @s tm.se_pose matches 0 run function trip_monogatari:spirit_realm/entities/eternal_flame/drift_0
execute if entity @s[tag=tm.se_id.eternal_flame] if score @s tm.se_pose matches 1 run function trip_monogatari:spirit_realm/entities/eternal_flame/drift_1
execute if entity @s[tag=tm.se_id.eternal_flame] if score @s tm.se_pose matches 2 run function trip_monogatari:spirit_realm/entities/eternal_flame/drift_2
execute if entity @s[tag=tm.se_id.ignis_warden] if score @s tm.se_pose matches 0 run function trip_monogatari:spirit_realm/entities/ignis_warden/drift_0
execute if entity @s[tag=tm.se_id.ignis_warden] if score @s tm.se_pose matches 1 run function trip_monogatari:spirit_realm/entities/ignis_warden/drift_1
execute if entity @s[tag=tm.se_id.ignis_warden] if score @s tm.se_pose matches 2 run function trip_monogatari:spirit_realm/entities/ignis_warden/drift_2
execute if entity @s[tag=tm.se_id.nymara] if score @s tm.se_pose matches 0 run function trip_monogatari:spirit_realm/entities/nymara/drift_0
execute if entity @s[tag=tm.se_id.nymara] if score @s tm.se_pose matches 1 run function trip_monogatari:spirit_realm/entities/nymara/drift_1
execute if entity @s[tag=tm.se_id.nymara] if score @s tm.se_pose matches 2 run function trip_monogatari:spirit_realm/entities/nymara/drift_2
execute if entity @s[tag=tm.se_id.tideborn_warden] if score @s tm.se_pose matches 0 run function trip_monogatari:spirit_realm/entities/tideborn_warden/drift_0
execute if entity @s[tag=tm.se_id.tideborn_warden] if score @s tm.se_pose matches 1 run function trip_monogatari:spirit_realm/entities/tideborn_warden/drift_1
execute if entity @s[tag=tm.se_id.tideborn_warden] if score @s tm.se_pose matches 2 run function trip_monogatari:spirit_realm/entities/tideborn_warden/drift_2
execute if entity @s[tag=tm.se_id.zephyra] if score @s tm.se_pose matches 0 run function trip_monogatari:spirit_realm/entities/zephyra/drift_0
execute if entity @s[tag=tm.se_id.zephyra] if score @s tm.se_pose matches 1 run function trip_monogatari:spirit_realm/entities/zephyra/drift_1
execute if entity @s[tag=tm.se_id.zephyra] if score @s tm.se_pose matches 2 run function trip_monogatari:spirit_realm/entities/zephyra/drift_2
execute if entity @s[tag=tm.se_id.gale_sentinel] if score @s tm.se_pose matches 0 run function trip_monogatari:spirit_realm/entities/gale_sentinel/drift_0
execute if entity @s[tag=tm.se_id.gale_sentinel] if score @s tm.se_pose matches 1 run function trip_monogatari:spirit_realm/entities/gale_sentinel/drift_1
execute if entity @s[tag=tm.se_id.gale_sentinel] if score @s tm.se_pose matches 2 run function trip_monogatari:spirit_realm/entities/gale_sentinel/drift_2
execute if entity @s[tag=tm.se_id.terrava] if score @s tm.se_pose matches 0 run function trip_monogatari:spirit_realm/entities/terrava/drift_0
execute if entity @s[tag=tm.se_id.terrava] if score @s tm.se_pose matches 1 run function trip_monogatari:spirit_realm/entities/terrava/drift_1
execute if entity @s[tag=tm.se_id.terrava] if score @s tm.se_pose matches 2 run function trip_monogatari:spirit_realm/entities/terrava/drift_2
execute if entity @s[tag=tm.se_id.rootwarden] if score @s tm.se_pose matches 0 run function trip_monogatari:spirit_realm/entities/rootwarden/drift_0
execute if entity @s[tag=tm.se_id.rootwarden] if score @s tm.se_pose matches 1 run function trip_monogatari:spirit_realm/entities/rootwarden/drift_1
execute if entity @s[tag=tm.se_id.rootwarden] if score @s tm.se_pose matches 2 run function trip_monogatari:spirit_realm/entities/rootwarden/drift_2
