scoreboard players set #active_event tm.cel 0
scoreboard players set #solar_eclipse tm.cel 0
scoreboard players set #full_moon tm.cel 0
scoreboard players set #lunar_eclipse tm.cel 0
scoreboard players set #sozin_comet tm.cel 0
scoreboard players set #timer_s tm.cel 0
data merge storage trip_monogatari:celestial {"tm.event.solar_eclipse":0b,"tm.event.full_moon":0b,"tm.event.lunar_eclipse":0b,"tm.event.sozin_comet":0b}
tellraw @a [{"text":"[Thiên Văn] ","color":"aqua","bold":true},{"text":"Bầu trời đã trở lại cân bằng — dòng chảy bốn nguyên tố ổn định bình thường.","color":"gray"}]
