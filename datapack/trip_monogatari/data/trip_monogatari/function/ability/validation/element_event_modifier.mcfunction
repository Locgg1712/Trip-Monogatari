# Input: #req_el tm.b_ok (1=FIRE, 2=WATER, 3=AIR, 4=EARTH)
# Output: #el_sealed tm.b_mod (1=blocked), #el_boost tm.b_mod (1=boosted), #el_weak tm.b_mod (1=weakened)
scoreboard players set #el_sealed tm.b_mod 0
scoreboard players set #el_boost tm.b_mod 0
scoreboard players set #el_weak tm.b_mod 0
execute if score #req_el tm.b_ok matches 1 if score #solar_eclipse tm.cel matches 1 run scoreboard players set #el_sealed tm.b_mod 1
execute if score #req_el tm.b_ok matches 1 if score #sozin_comet tm.cel matches 1 run scoreboard players set #el_boost tm.b_mod 1
execute if score #req_el tm.b_ok matches 2 if score #full_moon tm.cel matches 1 run scoreboard players set #el_boost tm.b_mod 1
execute if score #req_el tm.b_ok matches 2 if score #lunar_eclipse tm.cel matches 1 run scoreboard players set #el_weak tm.b_mod 1
execute if score #el_sealed tm.b_mod matches 1 run playsound minecraft:block.fire.extinguish player @s ~ ~ ~ 0.8 0.7
execute if score #el_sealed tm.b_mod matches 1 run title @s actionbar {"text":"🌑 NHẬT THỰC (Solar Eclipse) — Hỏa Thuật đang bị phong ấn!","color":"red","bold":true}
execute if score #el_sealed tm.b_mod matches 1 run scoreboard players set @s tm.hud_alert_cd 2
