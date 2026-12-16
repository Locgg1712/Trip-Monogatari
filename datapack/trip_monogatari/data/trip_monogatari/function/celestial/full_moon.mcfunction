function trip_monogatari:celestial/stop
scoreboard players set #active_event tm.cel 2
scoreboard players set #full_moon tm.cel 1
scoreboard players set #timer_s tm.cel 300
data merge storage trip_monogatari:celestial {"tm.event.full_moon":1b}
title @a title {"text":"🌕 TRĂNG TRÒN (FULL MOON)","color":"aqua","bold":true}
title @a subtitle {"text":"Nymara cộng hưởng — Thủy Thuật tăng cường (5 phút)!","color":"white"}
playsound minecraft:block.conduit.activate player @a ~ ~ ~ 0.9 1.15
tellraw @a [{"text":"[Thiên Văn] ","color":"aqua","bold":true},{"text":"Ánh Trăng Tròn chiếu rọi! Tầm và hiệu lực của Thủy Thuật được tăng cường trong 300 giây.","color":"white"}]
