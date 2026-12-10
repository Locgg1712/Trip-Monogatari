# Case 1: Bobber disappeared while bite is ready -> CATCH WITH 360-DEGREE MOLTEN SHOCKWAVE!
execute if entity @s[tag=tm.lava_bite_ready] unless entity @e[type=minecraft:fishing_bobber,tag=tm.lava_bobber,distance=..2.5,limit=1] run return run function trip_monogatari:fishing/lava_node/catch

# Case 2: Bobber disappeared before bite -> cancel cleanly
execute unless entity @s[tag=tm.lava_bite_ready] unless entity @e[type=minecraft:fishing_bobber,tag=tm.lava_bobber,distance=..2.5,limit=1] run return run kill @s

# Case 3: Bite window active (50 ticks = 2.5s) -> urgent pulsing molten beacon & countdown
execute if entity @s[tag=tm.lava_bite_ready] run return run function trip_monogatari:fishing/lava_node/tick_bite_window

# Stage A: Warm molten ambient aura around bobber (Stellarity-style gentle shimmer)
execute if score #tick tm.clock matches 0 run particle minecraft:lava ~ ~0.18 ~ 1.4 0.1 1.4 0.02 2 force @a[distance=..48]
execute if score #tick tm.clock matches 10 run particle minecraft:flame ~ ~0.18 ~ 1.5 0.1 1.5 0.015 2 force @a[distance=..48]
execute if score #tick tm.clock matches 5 run particle minecraft:campfire_cosy_smoke ~ ~0.22 ~ 0.9 0.15 0.9 0.01 1 force @a[distance=..48]
execute if score #tick tm.clock matches 0 run playsound minecraft:block.lava.ambient block @a[distance=..16] ~ ~ ~ 0.35 1.2

# Count down to bite
scoreboard players remove @s tm.lava_timer 1

# Stage B: Fish Approaching Trail (60 ticks down to 1 -> swims inward across lava surface!)
execute if score @s tm.lava_timer matches 1..60 run function trip_monogatari:fishing/lava_node/approach

# Stage C: Bite strikes at 0!
execute if score @s tm.lava_timer matches ..0 run function trip_monogatari:fishing/lava_node/bite
