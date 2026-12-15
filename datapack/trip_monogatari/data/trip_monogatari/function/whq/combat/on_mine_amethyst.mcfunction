scoreboard players set @s tm.m_amethyst 0
execute if score #now tm.misc < @s tm.geode_cd run return 0
execute store result score #roll tm.misc run random value 1..1000
execute unless score #roll tm.misc matches ..15 run return 0
scoreboard players operation @s tm.geode_cd = #now tm.misc
scoreboard players add @s tm.geode_cd 600
loot give @s loot trip_monogatari:item/whq/prismatic_smithing_template
playsound minecraft:block.amethyst_cluster.break player @s ~ ~ ~ 1.0 1.4
tellraw @s [{"text":"✦ [Hốc Thạch Anh] ","color":"light_purple","bold":true},{"text":"Bạn đã phát hiện một mảnh ","color":"gray"},{"text":"Prismatic Smithing Template","color":"#E879F9","bold":true},{"text":" ẩn trong tinh thể!","color":"green"}]
