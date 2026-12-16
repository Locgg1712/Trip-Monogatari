# Runs once per second only when enabled and players are present in The End
execute unless score #dragon_addon tm.cfg matches 1 run return 0
execute in minecraft:the_end if entity @a[distance=0..300] run function trip_monogatari:dragon_addon/tick_end
