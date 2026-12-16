execute store result score #daytime tm.misc run time query daytime
execute unless score #daytime tm.misc matches 13500..13600 run return 0
execute store result score #day tm.misc run time query day
scoreboard players set #c8 tm.misc 8
scoreboard players operation #phase tm.misc = #day tm.misc
scoreboard players operation #phase tm.misc %= #c8 tm.misc
execute if score #phase tm.misc matches 0 run function trip_monogatari:celestial/full_moon
