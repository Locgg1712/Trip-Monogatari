execute unless score @s tm.eye_cryptic_eye matches 1 store result score #roll tm.misc run random value 1..100
execute unless score @s tm.eye_cryptic_eye matches 1 if score #roll tm.misc matches 1..15 run loot give @s loot trip_monogatari:item/eye/cryptic_eye
