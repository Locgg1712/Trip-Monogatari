# Fire decoy puff
execute if entity @e[type=minecraft:interaction,tag=tm.tr_fire_decoy,distance=..4.5] run particle minecraft:smoke ~ ~1 ~ 0.3 0.3 0.3 0.02 12
execute if entity @e[type=minecraft:interaction,tag=tm.tr_fire_decoy,distance=..4.5] run playsound minecraft:block.fire.extinguish player @s ~ ~ ~ 0.8 1.2
execute if entity @e[type=minecraft:interaction,tag=tm.tr_fire_decoy,distance=..4.5] run tellraw @s [{"text":"[Trial] ","color":"gold"},{"text":"Đó là lõi than giả — hãy lắng nghe tiếng chuông & tìm ánh lửa thật!","color":"gray"}]
execute if entity @e[type=minecraft:interaction,tag=tm.tr_fire_decoy,distance=..4.5] run kill @n[type=minecraft:interaction,tag=tm.tr_fire_decoy,distance=..4.5]
execute if entity @e[type=minecraft:interaction,tag=tm.tr_fire_decoy,distance=..4.5] run return 1

# Water Stage 2 ordered puzzle (The Four Reflections: 1 -> 2 -> 3 -> 4, wrong resets gently without item loss!)
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 2 run return run function trip_monogatari:spirit_realm/trials/water_s2_click

# Standard Trial Node Progress
execute if score @s tm.sr_trial_id matches 1..4 run function trip_monogatari:spirit_realm/trials/advance_node
