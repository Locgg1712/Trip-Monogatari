execute store result score @s tm.cand1 run random value 1..9
execute store result score @s tm.cand2 run random value 1..9
execute if score @s tm.cand2 = @s tm.cand1 run scoreboard players add @s tm.cand2 1
execute if score @s tm.cand2 matches 10.. run scoreboard players set @s tm.cand2 1
execute store result score @s tm.cand3 run random value 1..9
execute if score @s tm.cand3 = @s tm.cand1 run scoreboard players add @s tm.cand3 1
execute if score @s tm.cand3 matches 10.. run scoreboard players set @s tm.cand3 1
execute if score @s tm.cand3 = @s tm.cand2 run scoreboard players add @s tm.cand3 1
execute if score @s tm.cand3 matches 10.. run scoreboard players set @s tm.cand3 1
execute if score @s tm.cand3 = @s tm.cand1 run scoreboard players add @s tm.cand3 1
execute if score @s tm.cand3 matches 10.. run scoreboard players set @s tm.cand3 1
