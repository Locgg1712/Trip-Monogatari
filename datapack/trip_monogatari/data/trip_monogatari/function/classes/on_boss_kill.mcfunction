advancement revoke @s only trip_monogatari:event/class_boss_kill
execute if score @s tm.cls_kill_cd matches 1.. run return 0
scoreboard players set @s tm.cls_kill_cd 30
function trip_monogatari:classes/grant_sp
