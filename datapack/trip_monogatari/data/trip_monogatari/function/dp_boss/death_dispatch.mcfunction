# Dispatch per-boss death drops & cleanup at anchor's last known boss position
function trip_monogatari:boss_engine/cleanup_boss
execute unless entity @s[type=minecraft:marker,tag=tm.dp_anchor,tag=!tm.dp_despawning] run return 0
execute unless score @s tm.boss_uid matches 1.. run return 0
execute store result storage trip_monogatari:dp_boss uid int 1 run scoreboard players get @s tm.boss_uid
scoreboard players set #paid tm.misc 0
execute store result score #paid tm.misc run function trip_monogatari:dp_boss/consume_kill with storage trip_monogatari:dp_boss
execute unless score #paid tm.misc matches 1 run return 0
execute if entity @s[tag=tm.bid.blazing_devil] run function trip_monogatari:dp_boss/death/blazing_devil
execute if entity @s[tag=tm.bid.blighted_marrow] run function trip_monogatari:dp_boss/death/blighted_marrow
execute if entity @s[tag=tm.bid.fair_challenger] run function trip_monogatari:dp_boss/death/fair_challenger
execute if entity @s[tag=tm.bid.farseer] run function trip_monogatari:dp_boss/death/farseer
execute if entity @s[tag=tm.bid.forsaken] run function trip_monogatari:dp_boss/death/forsaken
execute if entity @s[tag=tm.bid.grimgar_bugbear] run function trip_monogatari:dp_boss/death/grimgar_bugbear
execute if entity @s[tag=tm.bid.hullbreaker] run function trip_monogatari:dp_boss/death/hullbreaker
execute if entity @s[tag=tm.bid.luxtructosaurus] run function trip_monogatari:dp_boss/death/luxtructosaurus
execute if entity @s[tag=tm.bid.magnetron] run function trip_monogatari:dp_boss/death/magnetron
execute if entity @s[tag=tm.bid.master_samurai] run function trip_monogatari:dp_boss/death/master_samurai
execute if entity @s[tag=tm.bid.mega_knight] run function trip_monogatari:dp_boss/death/mega_knight
execute if entity @s[tag=tm.bid.mimic] run function trip_monogatari:dp_boss/death/mimic
execute if entity @s[tag=tm.bid.morbex_feared] run function trip_monogatari:dp_boss/death/morbex_feared
execute if entity @s[tag=tm.bid.redstone_golem] run function trip_monogatari:dp_boss/death/redstone_golem
execute if entity @s[tag=tm.bid.royal_guard] run function trip_monogatari:dp_boss/death/royal_guard
execute if entity @s[tag=tm.bid.the_immortal] run function trip_monogatari:dp_boss/death/the_immortal
execute if entity @s[tag=tm.bid.tremorzilla] run function trip_monogatari:dp_boss/death/tremorzilla
execute if entity @s[tag=tm.bid.void_worm] run function trip_monogatari:dp_boss/death/void_worm
execute if entity @s[tag=tm.bid.warped_mosco] run function trip_monogatari:dp_boss/death/warped_mosco
execute if entity @s[tag=tm.bid.witch_kaidaia] run function trip_monogatari:dp_boss/death/witch_kaidaia
execute if entity @s[tag=tm.bid.witch_malificaia] run function trip_monogatari:dp_boss/death/witch_malificaia
execute if entity @s[tag=tm.bid.witch_sylvanaia] run function trip_monogatari:dp_boss/death/witch_sylvanaia
