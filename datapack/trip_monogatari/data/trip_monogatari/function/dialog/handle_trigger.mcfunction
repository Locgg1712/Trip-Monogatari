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
execute if score @s tm_dialog matches 80 run scoreboard players set @s tm.hud_alert_cd 4
execute if score @s tm_dialog matches 80 run title @s actionbar [{"text":"✦ Waystone: Đặt & chuột phải trực tiếp vào khối Lodestone trong thế giới!","color":"aqua"}]
execute if score @s tm_dialog matches 80 run tellraw @s [{"text":"[Waystone] ","color":"aqua","bold":true},{"text":"Waystone chỉ kích hoạt & dịch chuyển trực tiếp tại khối ","color":"gray"},{"text":"Lodestone","color":"gold","bold":true},{"text":" trong thế giới (tối đa 16 điểm, hồi chiêu 45s — không dịch chuyển từ xa).","color":"gray"}]
execute if score @s tm_dialog matches 85 if score #curios_dp tm.cfg matches 1 run dialog show @s trip_monogatari:curios
execute if score @s tm_dialog matches 85 unless score #curios_dp tm.cfg matches 1 run scoreboard players set @s tm.hud_alert_cd 4
execute if score @s tm_dialog matches 85 unless score #curios_dp tm.cfg matches 1 run title @s actionbar [{"text":"✦ Chuột phải Hộp Cổ Vật (Curios) để mở khoang 6 ô kéo-thả!","color":"light_purple"}]
execute if score @s tm_dialog matches 85 unless score #curios_dp tm.cfg matches 1 run tellraw @s [{"text":"[Hộp Cổ Vật] ","color":"light_purple","bold":true},{"text":"Hãy chuột phải vào ","color":"gray"},{"text":"Hộp Cổ Vật (Curios)","color":"gold","bold":true},{"text":" để mở khoang 6 ô kéo-thả Cổ Vật & Di Vật! (Chế lại: 4 Da thuộc + 1 Mảnh Thạch Anh Tím)","color":"gray"}]
execute if score @s tm_dialog matches 90 run dialog show @s trip_monogatari:spirit_journal
execute if score @s tm_dialog matches 92 run dialog show @s trip_monogatari:class_hub
execute if score @s tm_dialog matches 95 run dialog show @s trip_monogatari:altar_rank
scoreboard players set @s tm_dialog 0
scoreboard players enable @s tm_dialog
