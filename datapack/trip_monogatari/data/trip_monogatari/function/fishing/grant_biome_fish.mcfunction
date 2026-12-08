scoreboard players set #caught tm.misc 0
execute if predicate trip_monogatari:biome/is_ocean run loot give @s loot trip_monogatari:fishing/ocean
execute if predicate trip_monogatari:biome/is_ocean run scoreboard players set #caught tm.misc 1
execute if score #caught tm.misc matches 0 if predicate trip_monogatari:biome/is_jungle run loot give @s loot trip_monogatari:fishing/jungle
execute if score #caught tm.misc matches 0 if predicate trip_monogatari:biome/is_jungle run scoreboard players set #caught tm.misc 1
execute if score #caught tm.misc matches 0 run loot give @s loot trip_monogatari:fishing/freshwater
playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ 0.6 1.35
