# Atomic Core Bridge:
# If TripMonogatariCore (SpiritSoulListener) already handled the atomic SQLite bind on interact, skip duplicate grant!
execute if entity @s[tag=tm.core_handled_bind] run tag @s remove tm.core_handled_bind
execute if score @s tm.elem_id matches 1..4 run scoreboard players set @s tm.sr_ritual_el 0
execute if score @s tm.elem_id matches 1..4 run return 0

# Verify player STILL holds the valid Spirit Soul (prevents drop/dupe exploit mid-animation!)
execute if score @s tm.sr_ritual_el matches 1 if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"FIRE"}] run return run function trip_monogatari:spirit_realm/ritual/finish_fire
execute if score @s tm.sr_ritual_el matches 2 if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"WATER"}] run return run function trip_monogatari:spirit_realm/ritual/finish_water
execute if score @s tm.sr_ritual_el matches 3 if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"AIR"}] run return run function trip_monogatari:spirit_realm/ritual/finish_air
execute if score @s tm.sr_ritual_el matches 4 if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"EARTH"}] run return run function trip_monogatari:spirit_realm/ritual/finish_earth

scoreboard players set @s tm.sr_ritual_el 0
tellraw @s [{"text":"[Heart of Spirits] ","color":"red","bold":true},{"text":"Nghi thức bị gián đoạn vì Spirit Soul không còn trên tay — không mất vật phẩm!","color":"yellow"}]
