scoreboard players set @s tm.m_sculk 0
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"sculk_pickaxe"}] run return 0
execute if score #now tm.misc < @s tm.pick_cd run return 0
execute store result score #roll tm.misc run random value 1..100
execute unless score #roll tm.misc matches ..10 run return 0
scoreboard players operation @s tm.pick_cd = #now tm.misc
scoreboard players add @s tm.pick_cd 200
give @s minecraft:echo_shard 1
playsound minecraft:block.sculk_charge.spread player @s ~ ~ ~ 0.8 1.3
