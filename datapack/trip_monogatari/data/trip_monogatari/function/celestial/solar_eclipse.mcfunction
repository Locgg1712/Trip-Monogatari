function trip_monogatari:celestial/stop
scoreboard players set #active_event tm.cel 1
scoreboard players set #solar_eclipse tm.cel 1
scoreboard players set #timer_s tm.cel 180
data merge storage trip_monogatari:celestial {"tm.event.solar_eclipse":1b}
title @a title {"text":"🌑 NHẬT THỰC (SOLAR ECLIPSE)","color":"dark_red","bold":true}
title @a subtitle {"text":"Hỏa Thuật bị phong ấn trong 3 phút!","color":"red"}
playsound minecraft:ambient.cave player @a ~ ~ ~ 1 0.6
tellraw @a [{"text":"[Thiên Văn] ","color":"red","bold":true},{"text":"Mặt Trăng che khuất Mặt Trời (Day of Black Sun)! Mọi kỹ năng Hỏa tạm thời bị phong ấn trong 180 giây.","color":"yellow"}]
