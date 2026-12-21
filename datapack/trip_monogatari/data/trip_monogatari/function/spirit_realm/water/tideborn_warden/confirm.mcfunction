# Sentinel Confirmation (state=5, SENTINEL_CONFIRMED) — NEVER grants Spirit Soul!
function trip_monogatari:spirit_realm/trials/cleanup_player
scoreboard players set @s tm.elem_water_state 5
scoreboard players set @s tm.trial_cp 5
scoreboard players set @s tm.cp_water 5
scoreboard players set @s tm.sr_trial_id 0
scoreboard players set @s tm.sr_trial_stage 0
scoreboard players set @s tm.trial_fails 0
tag @s add tm.spirit_sentinel_confirmed.WATER
execute as @e[type=minecraft:marker,tag=tm.se_id.tideborn_warden,distance=..24] run scoreboard players set @s tm.se_pose 2
particle minecraft:bubble_pop ~ ~1.8 ~ 1.2 1.0 1.2 0.06 36
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.85 1.2
title @s title {"text":"◈ Hoàn Tất 5/5 Giai Đoạn!","color":"green","bold":true}
title @s subtitle {"text":"Hãy quay về gặp Nymara nhận Lễ Công Nhận","color":"#6EE7F8"}
dialog show @s trip_monogatari:sentinel_water_confirmed
