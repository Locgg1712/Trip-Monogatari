# Organic swimming wiggle (-3..+3 degrees yaw per tick)
execute store result score #wiggle tm.misc run random value -3..3
execute if score #wiggle tm.misc matches -3..-1 run tp @s ~ ~ ~ ~-2.5 0
execute if score #wiggle tm.misc matches 1..3 run tp @s ~ ~ ~ ~2.5 0
# Compute distance = tm.lava_timer * 0.085 blocks (5.1 blocks -> 0.085 blocks)
execute store result storage trip_monogatari:temp lava_fish.dist double 0.085 run scoreboard players get @s tm.lava_timer
function trip_monogatari:fishing/lava_node/approach_fx with storage trip_monogatari:temp lava_fish
# Escalating bubble audio as fish closes in
execute if score @s tm.lava_timer matches 45 run playsound minecraft:block.lava.pop block @a[distance=..24] ~ ~ ~ 0.65 0.9
execute if score @s tm.lava_timer matches 28 run playsound minecraft:block.lava.pop block @a[distance=..24] ~ ~ ~ 0.8 1.1
execute if score @s tm.lava_timer matches 12 run playsound minecraft:block.lava.pop block @a[distance=..24] ~ ~ ~ 1.0 1.35
