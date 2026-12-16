# Execute signature boss attack after telegraph window completes
scoreboard players set @s tm.boss_state 2
scoreboard players set @s tm.boss_strike_t 6
execute if entity @s[tag=tm.bid.blazing_devil] run function trip_monogatari:dp_boss/skill/blazing_devil_exec
execute if entity @s[tag=tm.bid.blighted_marrow] run function trip_monogatari:dp_boss/skill/blighted_marrow_exec
execute if entity @s[tag=tm.bid.fair_challenger] run function trip_monogatari:dp_boss/skill/fair_challenger_exec
execute if entity @s[tag=tm.bid.farseer] run function trip_monogatari:dp_boss/skill/farseer_exec
execute if entity @s[tag=tm.bid.forsaken] run function trip_monogatari:dp_boss/skill/forsaken_exec
execute if entity @s[tag=tm.bid.grimgar_bugbear] run function trip_monogatari:dp_boss/skill/grimgar_bugbear_exec
execute if entity @s[tag=tm.bid.hullbreaker] run function trip_monogatari:dp_boss/skill/hullbreaker_exec
execute if entity @s[tag=tm.bid.luxtructosaurus] run function trip_monogatari:dp_boss/skill/luxtructosaurus_exec
execute if entity @s[tag=tm.bid.magnetron] run function trip_monogatari:dp_boss/skill/magnetron_exec
execute if entity @s[tag=tm.bid.master_samurai] run function trip_monogatari:dp_boss/skill/master_samurai_exec
execute if entity @s[tag=tm.bid.mega_knight] run function trip_monogatari:dp_boss/skill/mega_knight_exec
execute if entity @s[tag=tm.bid.mimic] run function trip_monogatari:dp_boss/skill/mimic_exec
execute if entity @s[tag=tm.bid.morbex_feared] run function trip_monogatari:dp_boss/skill/morbex_feared_exec
execute if entity @s[tag=tm.bid.redstone_golem] run function trip_monogatari:dp_boss/skill/redstone_golem_exec
execute if entity @s[tag=tm.bid.royal_guard] run function trip_monogatari:dp_boss/skill/royal_guard_exec
execute if entity @s[tag=tm.bid.the_immortal] run function trip_monogatari:dp_boss/skill/the_immortal_exec
execute if entity @s[tag=tm.bid.tremorzilla] run function trip_monogatari:dp_boss/skill/tremorzilla_exec
execute if entity @s[tag=tm.bid.void_worm] run function trip_monogatari:dp_boss/skill/void_worm_exec
execute if entity @s[tag=tm.bid.warped_mosco] run function trip_monogatari:dp_boss/skill/warped_mosco_exec
execute if entity @s[tag=tm.bid.witch_kaidaia] run function trip_monogatari:dp_boss/skill/witch_kaidaia_exec
execute if entity @s[tag=tm.bid.witch_malificaia] run function trip_monogatari:dp_boss/skill/witch_malificaia_exec
execute if entity @s[tag=tm.bid.witch_sylvanaia] run function trip_monogatari:dp_boss/skill/witch_sylvanaia_exec
