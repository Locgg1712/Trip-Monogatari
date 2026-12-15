# If slot already occupied, safely return old item to player first (zero item loss!)
$execute if score @s $(obj) matches 1.. run function trip_monogatari:curios/unequip_slot {slot:"$(slot)",obj:"$(obj)"}
data modify storage trip_monogatari:temp cur_op set value {}
execute store result storage trip_monogatari:temp cur_op.pid int 1 run scoreboard players get @s tm.pid
$data modify storage trip_monogatari:temp cur_op.slot set value "$(slot)"
data modify storage trip_monogatari:temp cur_op.item set from entity @s SelectedItem
data modify storage trip_monogatari:temp cur_op.item.count set value 1b
function trip_monogatari:curios/store_item_macro with storage trip_monogatari:temp cur_op
item replace entity @s weapon.mainhand with minecraft:air
$scoreboard players operation @s $(obj) = #cur_id tm.misc
function trip_monogatari:curios/recalc_stats
playsound minecraft:item.armor.equip_diamond player @s ~ ~ ~ 0.9 1.25
$tellraw @s [{"text":"✦ [Curios] ","color":"aqua","bold":true},{"text":"Đã trang bị Cổ Vật vào ô ","color":"green"},{"text":"$(slot)","color":"gold","bold":true},{"text":"!","color":"green"}]
