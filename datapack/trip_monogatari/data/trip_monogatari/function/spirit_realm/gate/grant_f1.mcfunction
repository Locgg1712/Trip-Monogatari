scoreboard players set @s tm.sr_f1 1
scoreboard players set @s tm.sr_frags 1
loot give @s loot trip_monogatari:item/spirit/spirit_fragment_1
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 1 1.2
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn tìm thấy Mảnh Linh Giới I (1/3)! Khám phá thêm di tích cổ để tìm đủ 3 mảnh mở Spirit Gate.","color":"gold"}]
