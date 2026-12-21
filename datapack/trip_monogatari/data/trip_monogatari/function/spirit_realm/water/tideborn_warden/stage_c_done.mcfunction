scoreboard players set @s tm.trial_cp 3
scoreboard players set @s tm.cp_water 3
scoreboard players set @s tm.trial_fails 0
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.7 1.35
tellraw @s [{"text":"[✦ Checkpoint 3/5 Đã Lưu!] ","color":"green","bold":true},{"text":"Tideborn Warden ghi nhận tiến bộ của ngươi.","color":"white"}]
function trip_monogatari:spirit_realm/water/tideborn_warden/stage_d_start
