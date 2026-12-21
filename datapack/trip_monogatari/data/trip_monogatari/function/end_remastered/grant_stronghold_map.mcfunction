execute unless score @s tm.eyes_count matches 6.. run return run tellraw @s {"text":"Cần thu thập ít nhất 6 mắt khác nhau.","color":"yellow"}
execute if items entity @s container.* *[minecraft:custom_data~{"trip_monogatari:item":"stronghold_map"}] run return run scoreboard players set @s tm.got_sh_map 1
execute if items entity @s weapon.offhand *[minecraft:custom_data~{"trip_monogatari:item":"stronghold_map"}] run return run scoreboard players set @s tm.got_sh_map 1
execute store result score #map tm.misc run loot give @s loot trip_monogatari:item/eye/stronghold_map
execute unless score #map tm.misc matches 1 run return run tellraw @s {"text":"Chưa nhận được bản đồ. Hãy dọn túi rồi nhận lại trong nhật ký.","color":"yellow"}
scoreboard players set @s tm.got_sh_map 1
playsound minecraft:item.book.page_turn master @s ~ ~ ~ 1 1
tellraw @s {"text":"Đã nhận bản đồ dẫn đường tới Stronghold.","color":"aqua"}
