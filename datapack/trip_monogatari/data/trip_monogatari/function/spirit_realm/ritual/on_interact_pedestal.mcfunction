# Guard: already running ritual or already bound an element
execute if score @s tm.sr_ritual_t matches 1.. run return 0
execute if score @s tm.elem_id matches 1..4 run tellraw @s [{"text":"[Heart of Spirits] ","color":"aqua","bold":true},{"text":"Linh hồn của bạn đã liên kết vĩnh viễn với một Nguyên Tố (chỉ Admin mới được ghi đè).","color":"red"}]
execute if score @s tm.elem_id matches 1..4 run return 0

# Match pedestal element + held Spirit Soul + completed trial!
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.FIRE,distance=..5.5] if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"FIRE"}] if entity @s[tag=tm.spirit_trial_done.FIRE] run return run function trip_monogatari:spirit_realm/ritual/begin_fire
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.WATER,distance=..5.5] if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"WATER"}] if entity @s[tag=tm.spirit_trial_done.WATER] run return run function trip_monogatari:spirit_realm/ritual/begin_water
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.AIR,distance=..5.5] if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"AIR"}] if entity @s[tag=tm.spirit_trial_done.AIR] run return run function trip_monogatari:spirit_realm/ritual/begin_air
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.EARTH,distance=..5.5] if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"EARTH"}] if entity @s[tag=tm.spirit_trial_done.EARTH] run return run function trip_monogatari:spirit_realm/ritual/begin_earth

playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7
tellraw @s [{"text":"[Heart of Spirits] ","color":"aqua","bold":true},{"text":"Hãy cầm đúng Spirit Soul tương ứng (sau khi đã vượt qua Thử Thách của Linh Thể đó) trên tay chính để tiến hành Nghi Thức Liên Kết!","color":"yellow"}]
