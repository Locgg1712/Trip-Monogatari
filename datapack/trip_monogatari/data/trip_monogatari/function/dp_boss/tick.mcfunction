# Trip Monogatari Wave B — Master DP Boss Clock (2t rig/hitbox/anim + 1s AI/BossBar/Phase)
scoreboard players add #dp_t2 tm.dp_t2 1
execute if score #dp_t2 tm.dp_t2 matches 2.. run scoreboard players set #dp_t2 tm.dp_t2 0
execute if score #dp_t2 tm.dp_t2 matches 0 run function trip_monogatari:dp_boss/tick_2t
execute if score #tick tm.clock matches 0 run function trip_monogatari:dp_boss/tick_1s
