execute if score #nid tm.sr_node_id matches 1 run tellraw @s [{"text":"[Gale Sentinel] ","color":"#A5F3FC","bold":true},{"text":"Ngươi chọn Lối Ngắn Gió Mạnh — dứt khoát và nhạy bén với từng nhịp gió. Tốt lắm!","color":"white"}]
execute if score #nid tm.sr_node_id matches 2 run tellraw @s [{"text":"[Gale Sentinel] ","color":"#A5F3FC","bold":true},{"text":"Ngươi chọn Lối Dài Êm Ả — tự do không phải lúc nào cũng là vội vã. Sự điềm tĩnh ấy rất đáng quý!","color":"white"}]
playsound minecraft:entity.breeze.wind_burst player @s ~ ~ ~ 0.6 1.25
function trip_monogatari:spirit_realm/air/gale_sentinel/stage_d_done
