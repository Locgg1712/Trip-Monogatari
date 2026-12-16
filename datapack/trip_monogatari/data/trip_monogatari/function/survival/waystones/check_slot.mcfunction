$execute unless data storage trip_monogatari:waystones players."p$(pid)"."s$(slot)" if score #ws_free tm.misc matches 0 run scoreboard players set #ws_free tm.misc $(slot)
$execute unless data storage trip_monogatari:waystones players."p$(pid)"."s$(slot)" run return 0
scoreboard players add #ws_active tm.misc 1
$scoreboard players set #ws_last tm.misc $(slot)
execute if score #ws_dup tm.misc matches 1.. run return 0
data modify storage trip_monogatari:temp ws_cmp set from storage trip_monogatari:temp ws_cur
$execute store success score #ws_diff tm.misc run data modify storage trip_monogatari:temp ws_cmp merge from storage trip_monogatari:waystones players."p$(pid)"."s$(slot)"
$execute if score #ws_diff tm.misc matches 0 run scoreboard players set #ws_dup tm.misc $(slot)
