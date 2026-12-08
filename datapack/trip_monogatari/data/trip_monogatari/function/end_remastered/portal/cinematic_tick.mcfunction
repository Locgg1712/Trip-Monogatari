# Track Stellarity's 130-tick opening sequence (swaps orbiting eyes at tick 131)
scoreboard players add @s tm.clock 1

# Gentle energy swirl from the 12 socketed eyes toward the portal center during buildup
execute if score @s tm.clock matches 1..129 run particle minecraft:portal ~ ~0.8 ~ 1.8 0.3 1.8 0.1 8 force

# At tick 131 (1 tick after Stellarity finish.mcfunction spawns eye_1..eye_12):
execute if score @s tm.clock matches 131 run function trip_monogatari:end_remastered/portal/swap_orbiting_eyes
execute if score @s tm.clock matches 135.. run kill @s
