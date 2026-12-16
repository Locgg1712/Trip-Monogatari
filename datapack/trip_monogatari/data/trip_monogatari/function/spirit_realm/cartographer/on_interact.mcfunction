playsound minecraft:item.book.page_turn player @s ~ ~ ~ 1 1.0
execute unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"torn_spirit_map"}] run loot give @s loot trip_monogatari:item/spirit/torn_spirit_map
tellraw @s [{"text":"[Spirit Cartographer] ","color":"#E9DFA5","bold":true},{"text":"Ta không thể trao Nguyên Tố cho ngươi — chỉ Bốn Linh Thể trong Spirit Realm mới có quyền đó. Hãy giữ lấy Bản Đồ Rách, tìm đủ 3 Mảnh Linh Giới từ các di tích cổ để mở Cổng!","color":"gray"}]
dialog show @s trip_monogatari:spirit_journal
