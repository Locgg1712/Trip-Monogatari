execute if score @s tm.eyes_count matches 6.. run loot give @s loot trip_monogatari:item/eye/stronghold_map
execute if score @s tm.eyes_count matches 6.. run tellraw @s [{"text":"[12 Mắt Ender] ","color":"aqua"},{"text":"Đã cấp Bản Đồ Dẫn Đường Stronghold!","color":"green"}]
execute unless score @s tm.eyes_count matches 6.. run tellraw @s [{"text":"[12 Mắt Ender] ","color":"red"},{"text":"Bạn cần sưu tầm ít nhất 6/12 Mắt Ender để nhận Bản Đồ Stronghold!","color":"gray"}]
