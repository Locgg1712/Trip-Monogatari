$execute unless data storage trip_monogatari:waystones players."p$(pid)"."s$(slot)" run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0
$execute unless data storage trip_monogatari:waystones players."p$(pid)"."s$(slot)" run scoreboard players set @s tm.hud_alert_cd 3
$execute unless data storage trip_monogatari:waystones players."p$(pid)"."s$(slot)" run title @s actionbar [{"text":"✖ Ô Waystone #$(slot) chưa được kích hoạt!","color":"red"}]
$execute unless data storage trip_monogatari:waystones players."p$(pid)"."s$(slot)" run return 0
$data modify storage trip_monogatari:temp ws_tp_dst set from storage trip_monogatari:waystones players."p$(pid)"."s$(slot)"
execute unless data storage trip_monogatari:temp ws_tp_dst.bx run data modify storage trip_monogatari:temp ws_tp_dst.bx set from storage trip_monogatari:temp ws_tp_dst.x
execute unless data storage trip_monogatari:temp ws_tp_dst.by run data modify storage trip_monogatari:temp ws_tp_dst.by set from storage trip_monogatari:temp ws_tp_dst.y
execute unless data storage trip_monogatari:temp ws_tp_dst.bz run data modify storage trip_monogatari:temp ws_tp_dst.bz set from storage trip_monogatari:temp ws_tp_dst.z
$data modify storage trip_monogatari:temp ws_tp_dst.pid set value $(pid)
$data modify storage trip_monogatari:temp ws_tp_dst.slot set value $(slot)
function trip_monogatari:survival/waystones/teleport_exec with storage trip_monogatari:temp ws_tp_dst
