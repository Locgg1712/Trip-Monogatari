playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 0.7 1.35
$execute if score #f_was_sweet tm.misc matches 1 run title @s actionbar [{"text":"★ TÂM VÀNG! ","color":"gold","bold":true},{"text":"$(rarity_icon) $(name) ","color":"$(rarity_color)","bold":true},{"text":"[$(cm) cm · $(rarity_vi)]","color":"green"}]
$execute if score #f_was_sweet tm.misc matches 0 run title @s actionbar [{"text":"🎣 Câu trúng: ","color":"aqua"},{"text":"$(rarity_icon) $(name) ","color":"$(rarity_color)","bold":true},{"text":"[$(cm) cm · $(rarity_vi)]","color":"gray"}]
