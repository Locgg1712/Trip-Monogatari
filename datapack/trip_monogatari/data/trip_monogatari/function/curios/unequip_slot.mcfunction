$execute unless score @s $(obj) matches 1.. run tellraw @s [{"text":"[Curios] ","color":"yellow"},{"text":"Ô $(slot) đang trống.","color":"gray"}]
$execute unless score @s $(obj) matches 1.. run return 0
data modify storage trip_monogatari:temp cur_out set value {}
execute store result storage trip_monogatari:temp cur_out.pid int 1 run scoreboard players get @s tm.pid
$data modify storage trip_monogatari:temp cur_out.slot set value "$(slot)"
function trip_monogatari:curios/spawn_stored_item with storage trip_monogatari:temp cur_out
$scoreboard players set @s $(obj) 0
function trip_monogatari:curios/recalc_stats
playsound minecraft:item.armor.equip_leather player @s ~ ~ ~ 0.85 1.1
$tellraw @s [{"text":"✦ [Curios] ","color":"aqua","bold":true},{"text":"Đã tháo vật phẩm khỏi ô ","color":"yellow"},{"text":"$(slot)","color":"gold","bold":true},{"text":" và trả về túi đồ!","color":"green"}]
