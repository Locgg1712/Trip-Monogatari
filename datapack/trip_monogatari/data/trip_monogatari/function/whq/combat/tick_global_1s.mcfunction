# Tick Soul Decay ONCE per second per target globally (prevents N-player multiplier)
execute as @e[type=!#trip_monogatari:invalid_targets,tag=tm.whq.soul_decay] at @s run function trip_monogatari:whq/combat/tick_soul_decay
