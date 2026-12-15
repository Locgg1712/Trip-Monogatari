execute if score @s tm.race_id matches 1.. run tellraw @s [{"text":"[Chủng Tộc] ","color":"red"},{"text":"Bạn đã chọn Chủng Tộc và đã khóa cố định (chỉ Admin mới ghi đè được)!","color":"yellow"}]
execute if score @s tm.race_id matches 1.. run return 0
$scoreboard players set @s tm.race_id $(race_id)
function trip_monogatari:character/apply_race_attributes
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.15
particle minecraft:end_rod ~ ~1.2 ~ 0.4 0.6 0.4 0.08 24
function trip_monogatari:character/show_profile
