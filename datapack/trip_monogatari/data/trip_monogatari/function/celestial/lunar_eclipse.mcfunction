function trip_monogatari:celestial/stop
scoreboard players set #active_event tm.cel 3
scoreboard players set #lunar_eclipse tm.cel 1
scoreboard players set #timer_s tm.cel 180
data merge storage trip_monogatari:celestial {"tm.event.lunar_eclipse":1b}
title @a title {"text":"🌘 NGUYỆT THỰC (LUNAR ECLIPSE)","color":"dark_aqua","bold":true}
title @a subtitle {"text":"Thủy Thuật suy yếu & khóa tạm Tidal Push (3 phút)!","color":"gray"}
playsound minecraft:ambient.cave player @a ~ ~ ~ 1 0.75
tellraw @a [{"text":"[Thiên Văn] ","color":"dark_aqua","bold":true},{"text":"Nguyệt Thực bao phủ bầu trời! Thủy Thuật suy yếu và tạm khóa Tidal Push (vẫn giữ Water Shield) trong 180 giây.","color":"gray"}]
