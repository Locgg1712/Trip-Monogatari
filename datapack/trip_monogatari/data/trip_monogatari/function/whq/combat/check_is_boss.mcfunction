scoreboard players set #is_boss tm.misc 0
execute if entity @s[tag=trip_boss] run scoreboard players set #is_boss tm.misc 1
execute if predicate trip_monogatari:whq/is_vanilla_boss run scoreboard players set #is_boss tm.misc 1
