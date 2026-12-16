# /trigger tm_fish dispatcher for Sổ Tay Kỷ Lục Câu Cá
execute if score @s tm_fish matches 1 run function trip_monogatari:fishing_v2/show_record
execute if score @s tm_fish matches 2 run function trip_monogatari:fishing_v2/show_biomes
execute if score @s tm_fish matches 3 run function trip_monogatari:fishing_v2/show_tips
scoreboard players set @s tm_fish 0
scoreboard players enable @s tm_fish
