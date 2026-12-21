scoreboard players set @s tm.trial_cp 2
scoreboard players set @s tm.cp_air 2
scoreboard players set @s tm.trial_fails 0
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.7 1.35
tellraw @s [{"text":"[✦ Checkpoint 2/5 Đã Lưu!] ","color":"green","bold":true},{"text":"Gale Sentinel ghi nhận tiến bộ của ngươi.","color":"white"}]
function trip_monogatari:spirit_realm/air/gale_sentinel/stage_c_start
