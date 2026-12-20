execute unless entity @s[tag=tm.se_flight_v3] if entity @s[tag=tm.se_id.eternal_flame] run function trip_monogatari:spirit_realm/entities/eternal_flame/upgrade
execute unless entity @s[tag=tm.se_flight_v3] if entity @s[tag=tm.se_id.ignis_warden] run function trip_monogatari:spirit_realm/entities/ignis_warden/upgrade
execute unless entity @s[tag=tm.se_flight_v3] if entity @s[tag=tm.se_id.nymara] run function trip_monogatari:spirit_realm/entities/nymara/upgrade
execute unless entity @s[tag=tm.se_flight_v3] if entity @s[tag=tm.se_id.tideborn_warden] run function trip_monogatari:spirit_realm/entities/tideborn_warden/upgrade
execute unless entity @s[tag=tm.se_flight_v3] if entity @s[tag=tm.se_id.zephyra] run function trip_monogatari:spirit_realm/entities/zephyra/upgrade
execute unless entity @s[tag=tm.se_flight_v3] if entity @s[tag=tm.se_id.gale_sentinel] run function trip_monogatari:spirit_realm/entities/gale_sentinel/upgrade
execute unless entity @s[tag=tm.se_flight_v3] if entity @s[tag=tm.se_id.terrava] run function trip_monogatari:spirit_realm/entities/terrava/upgrade
execute unless entity @s[tag=tm.se_flight_v3] if entity @s[tag=tm.se_id.rootwarden] run function trip_monogatari:spirit_realm/entities/rootwarden/upgrade
scoreboard players operation #se_uid tm.se_uid = @s tm.se_uid
scoreboard players add @s tm.se_anim 1
execute if score @s tm.se_anim matches 2.. run scoreboard players set @s tm.se_anim 0
scoreboard players operation #se_anim tm.se_anim = @s tm.se_anim
scoreboard players operation #se_pose tm.se_pose = @s tm.se_pose
execute if score @s tm.se_pose matches 1.. if score @s tm.se_anim matches 0 run scoreboard players set @s tm.se_pose 0
execute as @e[type=minecraft:item_display,tag=tm.se_part,tag=!tm.se_role.torso,tag=!tm.se_drift,distance=..0.1] if score @s tm.se_uid = #se_uid tm.se_uid run function trip_monogatari:spirit_realm/entities/anim_pose
execute if entity @s[tag=tm.se_id.eternal_flame] run particle minecraft:flame ~ ~2.2 ~ 0.9 1.3 0.9 0.015 7
execute if entity @s[tag=tm.se_id.ignis_warden] run particle minecraft:small_flame ~ ~2.2 ~ 0.9 1.3 0.9 0.015 7
execute if entity @s[tag=tm.se_id.nymara] run particle minecraft:bubble_pop ~ ~2.2 ~ 0.9 1.3 0.9 0.015 7
execute if entity @s[tag=tm.se_id.tideborn_warden] run particle minecraft:falling_water ~ ~2.2 ~ 0.9 1.3 0.9 0.015 7
execute if entity @s[tag=tm.se_id.zephyra] run particle minecraft:cloud ~ ~2.2 ~ 0.9 1.3 0.9 0.015 5
execute if entity @s[tag=tm.se_id.gale_sentinel] run particle minecraft:white_ash ~ ~2.2 ~ 0.9 1.3 0.9 0.015 8
execute if entity @s[tag=tm.se_id.terrava] run particle minecraft:happy_villager ~ ~2.2 ~ 0.9 1.3 0.9 0.015 6
execute if entity @s[tag=tm.se_id.rootwarden] run particle minecraft:spore_blossom_air ~ ~2.2 ~ 0.9 1.3 0.9 0.015 7
