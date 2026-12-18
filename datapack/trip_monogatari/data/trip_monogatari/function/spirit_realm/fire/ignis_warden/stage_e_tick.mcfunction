scoreboard players add @s tm.trial_phase 1
execute if score @s tm.trial_phase matches 6.. run scoreboard players set @s tm.trial_phase 0
execute anchored eyes positioned ^ ^-0.3 ^1.3 run particle minecraft:small_flame ~ ~ ~ 0.08 0.1 0.08 0.005 4
execute if score @s tm.trial_phase matches 3..4 run playsound minecraft:entity.breeze.idle_air player @s ~ ~ ~ 0.7 1.2
execute if score @s tm.trial_phase matches 3..4 run title @s actionbar {"text":"💨 GIÓ TRO SẮP THỔI! GIỮ PHÍM SHIFT (SNEAK) CHE NGỌN LỬA!","color":"red","bold":true}
execute if score @s tm.trial_phase matches 5 run particle minecraft:ash ~ ~1.4 ~ 1.6 0.8 1.6 0.05 24
execute if score @s tm.trial_phase matches 5 unless predicate trip_monogatari:ability/is_sneaking run scoreboard players set @s tm.sr_trial_prog 0
execute if score @s tm.trial_phase matches 5 unless predicate trip_monogatari:ability/is_sneaking run scoreboard players add @s tm.trial_fails 1
execute if score @s tm.trial_phase matches 5 unless predicate trip_monogatari:ability/is_sneaking run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7
execute if score @s tm.trial_phase matches 5 unless predicate trip_monogatari:ability/is_sneaking run tellraw @s [{"text":"[Ignis Warden] ","color":"red","bold":true},{"text":"Cơn gió tro đã dập tắt Ngọn Lửa Mong Manh! Hãy giữ Shift khi gió nổi lên.","color":"yellow"}]
execute if score @s tm.trial_phase matches 5 unless predicate trip_monogatari:ability/is_sneaking run execute if score @s tm.trial_fails matches 2 run function trip_monogatari:spirit_realm/fire/ignis_warden/hint
execute if score @s tm.trial_phase matches 5 unless predicate trip_monogatari:ability/is_sneaking run execute if score @s tm.trial_fails matches 4 run function trip_monogatari:spirit_realm/fire/ignis_warden/hint
execute if score @s tm.trial_phase matches 5 if predicate trip_monogatari:ability/is_sneaking run title @s actionbar {"text":"✦ Bạn đã che chắn Ngọn Lửa an toàn qua cơn gió!","color":"green"}
