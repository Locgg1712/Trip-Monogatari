execute if score @s tm.elem_id matches 1.. run tellraw @s [{"text":"[Nguyên Tố] ","color":"aqua"},{"text":"Bạn đã thức tỉnh Nguyên Tố vĩnh viễn! Dùng /trigger tm_char để xem hồ sơ. ","color":"yellow"}]
execute if score @s tm.elem_id matches 1.. run return 0
execute unless score @s tm.cand1 matches 1..9 run function trip_monogatari:character/roll_3_candidates
function trip_monogatari:character/show_candidates
dialog show @s trip_monogatari:element_awaken
