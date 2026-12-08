execute store result score #tmp tm.misc run scoreboard players get #fast_leaf_decay tm.cfg
execute if score #tmp tm.misc matches 1 run scoreboard players set #fast_leaf_decay tm.cfg 0
execute if score #tmp tm.misc matches 0 run scoreboard players set #fast_leaf_decay tm.cfg 1
execute if score #fast_leaf_decay tm.cfg matches 1 run tellraw @s [{"text":"[Trip Monogatari] ","color":"gold"},{"text":"Rụng Lá Nhanh: BẬT","color":"green"}]
execute if score #fast_leaf_decay tm.cfg matches 0 run tellraw @s [{"text":"[Trip Monogatari] ","color":"gold"},{"text":"Rụng Lá Nhanh: TẮT","color":"red"}]
