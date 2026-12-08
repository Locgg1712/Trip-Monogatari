execute store result score #tmp tm.misc run scoreboard players get #end_remastered tm.cfg
execute if score #tmp tm.misc matches 1 run scoreboard players set #end_remastered tm.cfg 0
execute if score #tmp tm.misc matches 0 run scoreboard players set #end_remastered tm.cfg 1
execute if score #end_remastered tm.cfg matches 1 run tellraw @s [{"text":"[Trip Monogatari] ","color":"gold"},{"text":"Hệ thống 12 Mắt Ender: BẬT","color":"green"}]
execute if score #end_remastered tm.cfg matches 0 run tellraw @s [{"text":"[Trip Monogatari] ","color":"gold"},{"text":"Hệ thống 12 Mắt Ender: TẮT","color":"red"}]
