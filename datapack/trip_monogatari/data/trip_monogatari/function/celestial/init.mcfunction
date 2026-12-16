scoreboard objectives add tm.cel dummy
execute unless score #active_event tm.cel matches 0..4 run scoreboard players set #active_event tm.cel 0
execute unless score #solar_eclipse tm.cel matches 0..1 run scoreboard players set #solar_eclipse tm.cel 0
execute unless score #full_moon tm.cel matches 0..1 run scoreboard players set #full_moon tm.cel 0
execute unless score #lunar_eclipse tm.cel matches 0..1 run scoreboard players set #lunar_eclipse tm.cel 0
execute unless score #sozin_comet tm.cel matches 0..1 run scoreboard players set #sozin_comet tm.cel 0
execute unless score #timer_s tm.cel matches 0.. run scoreboard players set #timer_s tm.cel 0
data merge storage trip_monogatari:celestial {"tm.event.solar_eclipse":0b,"tm.event.full_moon":0b,"tm.event.lunar_eclipse":0b,"tm.event.sozin_comet":0b}
