execute unless entity @n[type=minecraft:interaction,tag=tm.spirit_npc.earth,distance=..6] run return run tellraw @s {"text":"Chưa tìm thấy sân hộ vệ. Hãy đến đền mới hoặc chờ khu vực tải xong.","color":"yellow"}
execute unless entity @n[type=minecraft:marker,tag=tm.court.earth,distance=..36] run return run tellraw @s {"text":"Chưa tìm thấy sân hộ vệ. Hãy đến đền mới hoặc chờ khu vực tải xong.","color":"yellow"}
execute at @n[type=minecraft:marker,tag=tm.court.earth,distance=..36] unless block ~-3 ~-1 ~ minecraft:shroomlight run return run tellraw @s {"text":"Bệ đáp bị chắn hoặc hỏng. Bạn vẫn ở vị trí an toàn.","color":"yellow"}
execute at @n[type=minecraft:marker,tag=tm.court.earth,distance=..36] unless block ~-3 ~0 ~ minecraft:air run return run tellraw @s {"text":"Bệ đáp bị chắn hoặc hỏng. Bạn vẫn ở vị trí an toàn.","color":"yellow"}
execute at @n[type=minecraft:marker,tag=tm.court.earth,distance=..36] unless block ~-3 ~1 ~ minecraft:air run return run tellraw @s {"text":"Bệ đáp bị chắn hoặc hỏng. Bạn vẫn ở vị trí an toàn.","color":"yellow"}
execute at @n[type=minecraft:marker,tag=tm.court.earth,distance=..36] unless function trip_monogatari:spirit_realm/earth/rootwarden/ensure run return run tellraw @s {"text":"Bệ đáp bị chắn hoặc hỏng. Bạn vẫn ở vị trí an toàn.","color":"yellow"}
execute at @n[type=minecraft:marker,tag=tm.court.earth,distance=..36] run tp @s ~-3 ~ ~ facing ~ ~1 ~
execute unless score @s tm.elem_earth_state matches 3.. run scoreboard players set @s tm.elem_earth_state 3
playsound minecraft:entity.enderman.teleport player @s ~ ~ ~ 0.5 1.3
dialog show @s trip_monogatari:sentinel_earth_hub
