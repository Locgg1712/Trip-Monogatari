scoreboard players set @s tm.eyes_count 0
execute if score @s tm.eye_old_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_rogue_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_cold_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_lost_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_black_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_guardian_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_magical_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_witch_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_undead_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_nether_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_cursed_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_wither_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_corrupted_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_cryptic_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_evil_eye matches 1 run scoreboard players add @s tm.eyes_count 1
execute if score @s tm.eye_exotic_eye matches 1 run scoreboard players add @s tm.eyes_count 1
tellraw @s [{"text":"[16 Mắt Ender] ","color":"light_purple","bold":true},{"text":"Tiến độ sưu tầm: ","color":"gray"},{"score":{"name":"@s","objective":"tm.eyes_count"},"color":"gold","bold":true},{"text":"/16 Mắt (cần 12 để mở cổng)!","color":"gold"}]
execute if score @s tm.eyes_count matches 6.. unless score @s tm.got_sh_map matches 1 run function trip_monogatari:end_remastered/grant_stronghold_map
execute if score @s tm.eyes_count matches 12.. run advancement grant @s only trip_monogatari:end_remastered/all_12_eyes
