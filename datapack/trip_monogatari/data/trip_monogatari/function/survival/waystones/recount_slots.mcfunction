scoreboard players set #ws_active tm.misc 0
scoreboard players set #ws_free tm.misc 0
scoreboard players set #ws_last tm.misc 0
scoreboard players set #ws_dup tm.misc 1
data modify storage trip_monogatari:temp ws_scan set value {}
execute store result storage trip_monogatari:temp ws_scan.pid int 1 run scoreboard players get @s tm.pid
function trip_monogatari:survival/waystones/scan_slots with storage trip_monogatari:temp ws_scan
scoreboard players operation @s tm.ws_count = #ws_active tm.misc
