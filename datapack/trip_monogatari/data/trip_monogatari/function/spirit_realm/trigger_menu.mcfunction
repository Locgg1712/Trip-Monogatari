scoreboard players operation #act tm.misc = @s tm_spirit
scoreboard players set @s tm_spirit 0
scoreboard players enable @s tm_spirit
execute if score #act tm.misc matches 1 run tellraw @s [{"text":"━━━ Tiến Độ Linh Giới (Tứ Nguyên Tố V3) ━━━\n","color":"aqua","bold":true},{"text":"• Mảnh Linh Giới: ","color":"gray"},{"score":{"name":"@s","objective":"tm.sr_frags"},"color":"gold","bold":true},{"text":"/3  |  Checkpoint hiện tại: ","color":"gray"},{"score":{"name":"@s","objective":"tm.trial_cp"},"color":"green","bold":true},{"text":"/5\n• Hỏa (Eternal Flame): ","color":"gray"},{"score":{"name":"@s","objective":"tm.elem_fire_state"},"color":"#FF9638"},{"text":"/7  |  Thủy (Nymara): ","color":"gray"},{"score":{"name":"@s","objective":"tm.elem_water_state"},"color":"#6EE7F8"},{"text":"/7\n• Phong (Zephyra): ","color":"gray"},{"score":{"name":"@s","objective":"tm.elem_air_state"},"color":"#C8FFF2"},{"text":"/7  |  Thổ (Terrava): ","color":"gray"},{"score":{"name":"@s","objective":"tm.elem_earth_state"},"color":"#86EFAC"},{"text":"/7","color":"gray"}]
execute if score #act tm.misc matches 2 if score @s tm.elem_id matches 1..4 run tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn đã liên kết Nguyên Tố rồi — không cần khôi phục Spirit Soul.","color":"yellow"}]
execute if score #act tm.misc matches 2 unless score @s tm.elem_id matches 1..4 run function trip_monogatari:spirit_realm/ritual/recover_soul
execute if score #act tm.misc matches 3 run function trip_monogatari:spirit_realm/ritual/reissue_bending_gems
execute if score #act tm.misc matches 4 if score @s tm.sr_trial_id matches 1..4 run return run function trip_monogatari:spirit_realm/trials/reset_current
execute if score #act tm.misc matches 4 run function trip_monogatari:spirit_realm/gate/return_overworld
execute if score #act tm.misc matches 20 run dialog show @s trip_monogatari:spirit_fire_meet
execute if score #act tm.misc matches 21 run dialog show @s trip_monogatari:spirit_fire_turtles
execute if score #act tm.misc matches 22 run dialog show @s trip_monogatari:spirit_fire_philosophy
execute if score #act tm.misc matches 23 run function trip_monogatari:spirit_realm/fire/eternal_flame/goto_sentinel
execute if score #act tm.misc matches 24 run function trip_monogatari:spirit_realm/fire/ignis_warden/trial_start
execute if score #act tm.misc matches 25 run function trip_monogatari:spirit_realm/fire/ignis_warden/hint
execute if score #act tm.misc matches 26 run function trip_monogatari:spirit_realm/fire/ignis_warden/reset
execute if score #act tm.misc matches 27 run function trip_monogatari:spirit_realm/fire/eternal_flame/return_to_spirit
execute if score #act tm.misc matches 28 run function trip_monogatari:spirit_realm/fire/eternal_flame/ritual
execute if score #act tm.misc matches 29 run dialog show @s trip_monogatari:sentinel_fire_hub
execute if score #act tm.misc matches 30 run dialog show @s trip_monogatari:spirit_water_meet
execute if score #act tm.misc matches 31 run dialog show @s trip_monogatari:spirit_water_turtles
execute if score #act tm.misc matches 32 run dialog show @s trip_monogatari:spirit_water_philosophy
execute if score #act tm.misc matches 33 run function trip_monogatari:spirit_realm/water/nymara/goto_sentinel
execute if score #act tm.misc matches 34 run function trip_monogatari:spirit_realm/water/tideborn_warden/trial_start
execute if score #act tm.misc matches 35 run function trip_monogatari:spirit_realm/water/tideborn_warden/hint
execute if score #act tm.misc matches 36 run function trip_monogatari:spirit_realm/water/tideborn_warden/reset
execute if score #act tm.misc matches 37 run function trip_monogatari:spirit_realm/water/nymara/return_to_spirit
execute if score #act tm.misc matches 38 run function trip_monogatari:spirit_realm/water/nymara/ritual
execute if score #act tm.misc matches 39 run dialog show @s trip_monogatari:sentinel_water_hub
execute if score #act tm.misc matches 40 run dialog show @s trip_monogatari:spirit_air_meet
execute if score #act tm.misc matches 41 run dialog show @s trip_monogatari:spirit_air_turtles
execute if score #act tm.misc matches 42 run dialog show @s trip_monogatari:spirit_air_philosophy
execute if score #act tm.misc matches 43 run function trip_monogatari:spirit_realm/air/zephyra/goto_sentinel
execute if score #act tm.misc matches 44 run function trip_monogatari:spirit_realm/air/gale_sentinel/trial_start
execute if score #act tm.misc matches 45 run function trip_monogatari:spirit_realm/air/gale_sentinel/hint
execute if score #act tm.misc matches 46 run function trip_monogatari:spirit_realm/air/gale_sentinel/reset
execute if score #act tm.misc matches 47 run function trip_monogatari:spirit_realm/air/zephyra/return_to_spirit
execute if score #act tm.misc matches 48 run function trip_monogatari:spirit_realm/air/zephyra/ritual
execute if score #act tm.misc matches 49 run dialog show @s trip_monogatari:sentinel_air_hub
execute if score #act tm.misc matches 50 run dialog show @s trip_monogatari:spirit_earth_meet
execute if score #act tm.misc matches 51 run dialog show @s trip_monogatari:spirit_earth_turtles
execute if score #act tm.misc matches 52 run dialog show @s trip_monogatari:spirit_earth_philosophy
execute if score #act tm.misc matches 53 run function trip_monogatari:spirit_realm/earth/terrava/goto_sentinel
execute if score #act tm.misc matches 54 run function trip_monogatari:spirit_realm/earth/rootwarden/trial_start
execute if score #act tm.misc matches 55 run function trip_monogatari:spirit_realm/earth/rootwarden/hint
execute if score #act tm.misc matches 56 run function trip_monogatari:spirit_realm/earth/rootwarden/reset
execute if score #act tm.misc matches 57 run function trip_monogatari:spirit_realm/earth/terrava/return_to_spirit
execute if score #act tm.misc matches 58 run function trip_monogatari:spirit_realm/earth/terrava/ritual
execute if score #act tm.misc matches 59 run dialog show @s trip_monogatari:sentinel_earth_hub
