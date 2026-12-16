scoreboard players set @s tm.sr_f2 1
scoreboard players set @s tm.sr_frags 2
loot give @s loot trip_monogatari:item/spirit/spirit_fragment_2
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 1 1.35
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn tìm thấy Mảnh Linh Giới II (2/3)! Chỉ còn 1 mảnh nữa để kích hoạt Spirit Core.","color":"aqua"}]
