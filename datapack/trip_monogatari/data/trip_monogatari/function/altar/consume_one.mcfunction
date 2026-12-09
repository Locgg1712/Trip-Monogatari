# Decrement dropped item entity count by 1 (MC 26.3 Item.count is int)
execute store result score #cnt tm.misc run data get entity @s Item.count 1
execute if score #cnt tm.misc matches ..1 run kill @s
execute if score #cnt tm.misc matches 2.. run scoreboard players remove #cnt tm.misc 1
execute if score #cnt tm.misc matches 2.. store result entity @s Item.count int 1 run scoreboard players get #cnt tm.misc
