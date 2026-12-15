execute unless score @s tm.elem_id matches 1.. run tellraw @s [{"text":"[Nguyên Tố] ","color":"red"},{"text":"Bạn cần Thức Tỉnh Nguyên Tố trước khi nhận Ấn Thức Tỉnh!","color":"yellow"}]
execute unless score @s tm.elem_id matches 1.. run return 0
loot give @s loot trip_monogatari:item/character/element_focus
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 0.9 1.25
tellraw @s [{"text":"✦ [Nguyên Tố] ","color":"aqua","bold":true},{"text":"Đã cấp Ấn Thức Tỉnh Nguyên Tố — cầm chuột phải để thi triển kỹ năng!","color":"green"}]
