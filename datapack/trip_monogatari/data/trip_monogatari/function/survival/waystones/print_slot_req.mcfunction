data modify storage trip_monogatari:temp ws_print set value {}
execute store result storage trip_monogatari:temp ws_print.pid int 1 run scoreboard players get @s tm.pid
$data modify storage trip_monogatari:temp ws_print.slot set value $(slot)
function trip_monogatari:survival/waystones/print_slot_macro with storage trip_monogatari:temp ws_print
