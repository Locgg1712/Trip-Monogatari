scoreboard players set @s tm.trial_cp 1
scoreboard players set @s tm.cp_fire 1
scoreboard players set @s tm.trial_fails 0
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.7 1.35
tellraw @s [{"text":"[✦ Checkpoint 1/5 Đã Lưu!] ","color":"green","bold":true},{"text":"Ignis Warden ghi nhận tiến bộ của ngươi.","color":"white"}]
function trip_monogatari:spirit_realm/fire/ignis_warden/stage_b_start
