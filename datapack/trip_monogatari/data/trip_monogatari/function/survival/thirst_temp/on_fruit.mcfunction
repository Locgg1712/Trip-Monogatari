advancement revoke @s only trip_monogatari:event/thirst_fruit
execute unless score #thirst_temp tm.cfg matches 1 run return 0
scoreboard players add @s tm.thirst 2
execute if score @s tm.thirst matches 21.. run scoreboard players set @s tm.thirst 20
