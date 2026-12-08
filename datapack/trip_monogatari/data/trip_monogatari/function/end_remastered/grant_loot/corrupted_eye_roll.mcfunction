execute unless score @s tm.eye_corrupted_eye matches 1 store result score #roll tm.misc run random value 1..100
execute unless score @s tm.eye_corrupted_eye matches 1 if score #roll tm.misc matches 1..75 run loot give @s loot trip_monogatari:item/eye/corrupted_eye
