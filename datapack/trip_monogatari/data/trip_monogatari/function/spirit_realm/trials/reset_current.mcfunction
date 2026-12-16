function trip_monogatari:spirit_realm/trials/cleanup_nearby
scoreboard players set @s tm.sr_trial_id 0
scoreboard players set @s tm.sr_trial_stage 0
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.sr_trial_t 0
tellraw @s [{"text":"[Spirit Trial] ","color":"aqua","bold":true},{"text":"Đã đặt lại thử thách an toàn — bạn có thể nói chuyện lại với Linh Thể bất cứ lúc nào!","color":"yellow"}]
