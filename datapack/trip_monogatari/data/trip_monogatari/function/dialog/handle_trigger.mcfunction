execute if score @s tm_dialog matches 1 run dialog show @s trip_monogatari:main
execute if score @s tm_dialog matches 10 run function trip_monogatari:dialog/toggle_fast_leaf_decay
execute if score @s tm_dialog matches 20 run function trip_monogatari:dialog/show_status
execute if score @s tm_dialog matches 30 run dialog show @s trip_monogatari:eyes_guide
execute if score @s tm_dialog matches 31 run function trip_monogatari:end_remastered/show_checklist
execute if score @s tm_dialog matches 32 run function trip_monogatari:end_remastered/claim_map_cmd
execute if score @s tm_dialog matches 33 at @s run function trip_monogatari:end_remastered/portal/scan_nearby
execute if score @s tm_dialog matches 33 run tellraw @s [{"text":"[Cổng The End] ","color":"light_purple"},{"text":"Đã quét khung Cổng End quanh bạn — hãy cầm từng Mắt Ender 3D chuột phải vào khung!","color":"green"}]
execute if score @s tm_dialog matches 35 if entity @s[tag=tm.admin] run function trip_monogatari:dialog/toggle_end_remastered
execute if score @s tm_dialog matches 40 run dialog show @s trip_monogatari:boss_guide
execute if score @s tm_dialog matches 41 at @s run function trip_monogatari:boss/summon_void_worm
execute if score @s tm_dialog matches 42 at @s run function trip_monogatari:boss/summon_warped_mosco
execute if score @s tm_dialog matches 43 at @s run function trip_monogatari:boss/summon_tremorzilla
execute if score @s tm_dialog matches 44 at @s run function trip_monogatari:boss/summon_hullbreaker
execute if score @s tm_dialog matches 45 at @s run function trip_monogatari:boss/summon_luxtructosaurus
execute if score @s tm_dialog matches 46 at @s run function trip_monogatari:boss/summon_witch_sister
execute if score @s tm_dialog matches 50 run dialog show @s trip_monogatari:forge_guide
execute if score @s tm_dialog matches 51 at @s run function trip_monogatari:forge/try_forge
execute if score @s tm_dialog matches 60 run dialog show @s trip_monogatari:sol_fishing_guide
execute if score @s tm_dialog matches 61 run function trip_monogatari:sol/show_progress
execute if score @s tm_dialog matches 70 run dialog show @s trip_monogatari:quest_book
execute if score @s tm_dialog matches 80 run dialog show @s trip_monogatari:waystones
execute if score @s tm_dialog matches 85 run dialog show @s trip_monogatari:curios
execute if score @s tm_dialog matches 90 run dialog show @s trip_monogatari:character
execute if score @s tm_dialog matches 95 run dialog show @s trip_monogatari:altar_rank
scoreboard players set @s tm_dialog 0
scoreboard players enable @s tm_dialog
