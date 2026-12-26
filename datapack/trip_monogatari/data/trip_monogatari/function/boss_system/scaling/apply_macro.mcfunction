$attribute @s minecraft:max_health base set $(max)
execute store result score #new_hp tm.misc run attribute @s minecraft:max_health get 1
scoreboard players operation #new_hp tm.misc *= #hp_pct tm.misc
execute if score #new_hp tm.misc matches ..0 run scoreboard players set #new_hp tm.misc 1
execute store result entity @s Health float 0.0001 run scoreboard players get #new_hp tm.misc
