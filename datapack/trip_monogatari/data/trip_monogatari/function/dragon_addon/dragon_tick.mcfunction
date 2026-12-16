# Decrement 1s mutual-exclusion cooldown
execute if score #drg_cd tm.drg_cd matches 1.. run scoreboard players remove #drg_cd tm.drg_cd 1
execute if score #drg_cd tm.drg_cd matches 1.. run return 0
# Rotate cleanly across 5 signature moves (NEVER touches Dragon Health/DeathTime/DragonPhase)
scoreboard players add #drg_move tm.drg_move 1
execute if score #drg_move tm.drg_move matches 6.. run scoreboard players set #drg_move tm.drg_move 1
execute if score #drg_move tm.drg_move matches 1 run function trip_monogatari:dragon_addon/laser
execute if score #drg_move tm.drg_move matches 2 run function trip_monogatari:dragon_addon/ultra_fireball
execute if score #drg_move tm.drg_move matches 3 run function trip_monogatari:dragon_addon/shockwave
execute if score #drg_move tm.drg_move matches 4 run function trip_monogatari:dragon_addon/triple_dive
execute if score #drg_move tm.drg_move matches 5 run function trip_monogatari:dragon_addon/guard_phantoms
