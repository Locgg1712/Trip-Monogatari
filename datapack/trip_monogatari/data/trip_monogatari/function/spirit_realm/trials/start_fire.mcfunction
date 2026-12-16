execute if score @s tm.sr_cinder_done matches 1.. run tellraw @s [{"text":"[Cinderheart] ","color":"#F07824","bold":true},{"text":"Ngươi đã vượt qua The Trial of Resolve. Nếu làm mất Spirit Soul trước khi liên kết, hãy mở Bản Đồ Linh Giới để khôi phục.","color":"gray"}]
execute if score @s tm.sr_cinder_done matches 1.. run return 0
execute if score @s tm.sr_trial_id matches 1 run tellraw @s [{"text":"[Cinderheart] ","color":"#F07824","bold":true},{"text":"Thử thách đang diễn ra (Giai đoạn ","color":"yellow"},{"score":{"name":"@s","objective":"tm.sr_trial_stage"},"color":"gold"},{"text":"/3). Hãy hoàn thành các điểm phát sáng xung quanh!","color":"yellow"}]
execute if score @s tm.sr_trial_id matches 1 run return 0

# Clean previous trial nodes nearby and save safe checkpoint
function trip_monogatari:spirit_realm/trials/cleanup_nearby
execute store result score @s tm.sr_chk_x run data get entity @s Pos[0] 1
execute store result score @s tm.sr_chk_y run data get entity @s Pos[1] 1
execute store result score @s tm.sr_chk_z run data get entity @s Pos[2] 1
scoreboard players set @s tm.sr_trial_id 1
scoreboard players set @s tm.sr_trial_stage 1
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.sr_trial_t 240
title @s title {"text":"✦ The Trial of Resolve","color":"#F07824","bold":true}
title @s subtitle {"text":"Giai đoạn 1/3","color":"white"}
tellraw @s [{"text":"[Cinderheart] ","color":"#F07824","bold":true},{"text":"Walk Through Ash: Kích hoạt 3 Dấu Ấn Tro Tàn trong lúc né đợt lửa nhịp!","color":"white"}]
playsound minecraft:block.bell.resonate player @s ~ ~ ~ 1 1.0
function trip_monogatari:spirit_realm/trials/fire_spawn_s1
