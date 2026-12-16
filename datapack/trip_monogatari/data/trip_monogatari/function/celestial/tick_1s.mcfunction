# Count down active celestial event
execute if score #active_event tm.cel matches 1.. run scoreboard players remove #timer_s tm.cel 1
execute if score #active_event tm.cel matches 1.. if score #timer_s tm.cel matches ..0 run function trip_monogatari:celestial/stop

# Periodic subtle ActionBar reminder every 10s when an event is active
execute if score #tick_5s tm.clock matches 0 if score #solar_eclipse tm.cel matches 1 run title @a[scores={tm.elem_id=1}] actionbar {"text":"🌑 NHẬT THỰC: Hỏa Thuật đang bị phong ấn!","color":"red"}
execute if score #tick_5s tm.clock matches 0 if score #full_moon tm.cel matches 1 run title @a[scores={tm.elem_id=2}] actionbar {"text":"🌕 TRĂNG TRÒN: Thủy Thuật đang được cộng hưởng!","color":"aqua"}
execute if score #tick_5s tm.clock matches 0 if score #lunar_eclipse tm.cel matches 1 run title @a[scores={tm.elem_id=2}] actionbar {"text":"🌘 NGUYỆT THỰC: Thủy Thuật suy yếu (giữ Water Shield)!","color":"dark_aqua"}
execute if score #tick_5s tm.clock matches 0 if score #sozin_comet tm.cel matches 1 run title @a[scores={tm.elem_id=1}] actionbar {"text":"☄ SAO CHỔI SOZIN: Hỏa Thuật bùng cháy mạnh mẽ!","color":"gold"}

# Natural automatic Full Moon check on night of Minecraft moon phase 0 (day % 8 == 0, daytime 13500..22500)
execute if score #active_event tm.cel matches 0 run function trip_monogatari:celestial/check_natural_moon
