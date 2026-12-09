function trip_monogatari:altar/consume_one
execute positioned ~ ~0.35 ~ run function trip_monogatari:altar/place_entities
tellraw @a[distance=..16] [{"text":"✦ [BÀN TẾ RÈN THẦN BINH] ","color":"gold","bold":true},{"text":"Đã kích hoạt Bàn Tế Rèn 3D! Ném ","color":"gray"},{"text":"Sách (Book)","color":"light_purple","bold":true},{"text":" lên Bàn Tế sau khi hạ Boss để nhận ","color":"gray"},{"text":"Thần Binh Cổ Thư","color":"yellow","bold":true},{"text":", hoặc ném Vũ Khí Nền + Chiến Lợi Phẩm Boss để rèn!","color":"gray"}]
