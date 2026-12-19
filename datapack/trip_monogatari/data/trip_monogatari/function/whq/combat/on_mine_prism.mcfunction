execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"prism_pickaxe"}] run return 0
execute if predicate trip_monogatari:whq/holding_silk_touch run return 0
execute if score #now tm.misc < @s tm.prism_cd run return 0
execute store result score #roll tm.misc run random value 1..100
execute unless score #roll tm.misc matches ..15 run return 0
scoreboard players operation @s tm.prism_cd = #now tm.misc
scoreboard players add @s tm.prism_cd 200
give @s minecraft:amethyst_shard 1
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.85 1.4
