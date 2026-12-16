$execute in $(dim) run forceload add $(bx) $(bz)
scoreboard players set #ws_valid tm.misc 0
$execute in $(dim) if block $(bx) $(by) $(bz) minecraft:lodestone run scoreboard players set #ws_valid tm.misc 1
$execute if score #ws_valid tm.misc matches 0 run data remove storage trip_monogatari:waystones players."p$(pid)"."s$(slot)"
execute if score #ws_valid tm.misc matches 0 run function trip_monogatari:survival/waystones/recount_slots
$execute if score #ws_valid tm.misc matches 0 in $(dim) run forceload remove $(bx) $(bz)
execute if score #ws_valid tm.misc matches 0 run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.9 0.8
execute if score #ws_valid tm.misc matches 0 run scoreboard players set @s tm.hud_alert_cd 4
$execute if score #ws_valid tm.misc matches 0 run title @s actionbar [{"text":"✖ Waystone #$(slot) đã bị phá hủy và tự động gỡ bỏ!","color":"red"}]
$execute if score #ws_valid tm.misc matches 0 run tellraw @s [{"text":"[Waystone] ","color":"red","bold":true},{"text":"Waystone #$(slot) tại ","color":"yellow"},{"text":"$(dim) ($(bx), $(by), $(bz))","color":"gray"},{"text":" đã bị phá hủy — đã tự động hủy liên kết (không tốn hồi chiêu).","color":"yellow"}]
execute if score #ws_valid tm.misc matches 0 run return 0
scoreboard players set #ws_landed tm.misc 0
$execute in $(dim) positioned $(bx) $(by) $(bz) run summon minecraft:marker ~ ~ ~ {Tags:["tm.ws_probe"]}
$execute in $(dim) positioned $(bx) $(by) $(bz) at @n[type=minecraft:marker,tag=tm.ws_probe,distance=..1] run function trip_monogatari:survival/waystones/try_land
$execute in $(dim) positioned $(bx) $(by) $(bz) run kill @e[type=minecraft:marker,tag=tm.ws_probe,distance=..2]
$execute in $(dim) run forceload remove $(bx) $(bz)
execute if score #ws_landed tm.misc matches 0 run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.9 0.8
execute if score #ws_landed tm.misc matches 0 run scoreboard players set @s tm.hud_alert_cd 4
$execute if score #ws_landed tm.misc matches 0 run title @s actionbar [{"text":"✖ Điểm đến Waystone #$(slot) bị chặn hoặc không an toàn!","color":"red"}]
$execute if score #ws_landed tm.misc matches 0 run tellraw @s [{"text":"[Waystone] ","color":"red","bold":true},{"text":"Không tìm thấy vị trí đáp an toàn quanh Waystone #$(slot) (bị lấp kín hoặc có dung nham/vực thẳm). Đã hủy dịch chuyển (không tốn hồi chiêu).","color":"yellow"}]
