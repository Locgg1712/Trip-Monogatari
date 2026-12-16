advancement revoke @s only trip_monogatari:event/waystone_interact
execute unless score #waystones tm.cfg matches 1 run return 0
execute unless score @s tm.pid matches 1.. run function trip_monogatari:survival/assign_pid
execute at @s run function trip_monogatari:survival/waystones/find_target_lodestone
execute unless score #ws_found tm.misc matches 1 run return 0
scoreboard players set #ws_dup tm.misc 0
scoreboard players set #ws_free tm.misc 0
scoreboard players set #ws_active tm.misc 0
scoreboard players set #ws_last tm.misc 0
data modify storage trip_monogatari:temp ws_scan set value {}
execute store result storage trip_monogatari:temp ws_scan.pid int 1 run scoreboard players get @s tm.pid
function trip_monogatari:survival/waystones/scan_slots with storage trip_monogatari:temp ws_scan
scoreboard players operation @s tm.ws_count = #ws_active tm.misc
execute if score #ws_dup tm.misc matches 0 if score #ws_free tm.misc matches 1..16 run function trip_monogatari:survival/waystones/register_new
execute if score #ws_dup tm.misc matches 0 if score #ws_free tm.misc matches 0 run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.7 1.0
execute if score #ws_dup tm.misc matches 0 if score #ws_free tm.misc matches 0 run scoreboard players set @s tm.hud_alert_cd 3
execute if score #ws_dup tm.misc matches 0 if score #ws_free tm.misc matches 0 run title @s actionbar [{"text":"✖ Đã đầy 16/16 Waystone! Hãy xóa bớt điểm trong menu để lưu thêm.","color":"red"}]
execute if score #ws_dup tm.misc matches 1.. run playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.45 1.35
dialog show @s trip_monogatari:waystones
