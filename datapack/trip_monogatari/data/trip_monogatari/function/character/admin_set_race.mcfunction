$scoreboard players set @s tm.race_id $(race_id)
function trip_monogatari:character/apply_race_attributes
tellraw @s [{"text":"[Admin] ","color":"gold"},{"text":"Đã ghi đè Chủng Tộc của bạn.","color":"green"}]
