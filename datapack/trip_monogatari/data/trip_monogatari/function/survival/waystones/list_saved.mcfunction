execute unless score @s tm.pid matches 1.. run function trip_monogatari:survival/assign_pid
execute unless score @s tm.ws_count matches 1.. run tellraw @s [{"text":"[Waystone] ","color":"aqua"},{"text":"Bạn chưa lưu điểm nào. Đứng cạnh Lodestone bấm Lưu hoặc dùng La Bàn chuột phải lên Lodestone!","color":"yellow"}]
execute unless score @s tm.ws_count matches 1.. run return 0
tellraw @s [{"text":"══════ 🌀 DANH SÁCH WAYSTONE (","color":"aqua","bold":true},{"score":{"name":"@s","objective":"tm.ws_count"},"color":"gold"},{"text":"/16) ══════","color":"aqua","bold":true}]
execute if score @s tm.ws_count matches 1.. run function trip_monogatari:survival/waystones/print_slot_req {slot:1}
execute if score @s tm.ws_count matches 2.. run function trip_monogatari:survival/waystones/print_slot_req {slot:2}
execute if score @s tm.ws_count matches 3.. run function trip_monogatari:survival/waystones/print_slot_req {slot:3}
execute if score @s tm.ws_count matches 4.. run function trip_monogatari:survival/waystones/print_slot_req {slot:4}
execute if score @s tm.ws_count matches 5.. run function trip_monogatari:survival/waystones/print_slot_req {slot:5}
execute if score @s tm.ws_count matches 6.. run function trip_monogatari:survival/waystones/print_slot_req {slot:6}
execute if score @s tm.ws_count matches 7.. run function trip_monogatari:survival/waystones/print_slot_req {slot:7}
execute if score @s tm.ws_count matches 8.. run function trip_monogatari:survival/waystones/print_slot_req {slot:8}
execute if score @s tm.ws_count matches 9.. run function trip_monogatari:survival/waystones/print_slot_req {slot:9}
execute if score @s tm.ws_count matches 10.. run function trip_monogatari:survival/waystones/print_slot_req {slot:10}
execute if score @s tm.ws_count matches 11.. run function trip_monogatari:survival/waystones/print_slot_req {slot:11}
execute if score @s tm.ws_count matches 12.. run function trip_monogatari:survival/waystones/print_slot_req {slot:12}
execute if score @s tm.ws_count matches 13.. run function trip_monogatari:survival/waystones/print_slot_req {slot:13}
execute if score @s tm.ws_count matches 14.. run function trip_monogatari:survival/waystones/print_slot_req {slot:14}
execute if score @s tm.ws_count matches 15.. run function trip_monogatari:survival/waystones/print_slot_req {slot:15}
execute if score @s tm.ws_count matches 16.. run function trip_monogatari:survival/waystones/print_slot_req {slot:16}
