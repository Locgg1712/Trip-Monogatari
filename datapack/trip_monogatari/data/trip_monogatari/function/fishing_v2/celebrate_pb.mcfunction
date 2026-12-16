playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.25
particle minecraft:totem_of_undying ~ ~1.2 ~ 0.5 0.5 0.5 0.12 20 force @a[distance=..32]
$title @s actionbar [{"text":"🏆 KỶ LỤC MỚI! ","color":"gold","bold":true},{"text":"$(rarity_icon) $(name) ","color":"$(rarity_color)","bold":true},{"text":"[$(cm) cm · $(rarity_vi)]","color":"yellow"}]
$tellraw @s [{"text":"🏆 [KỶ LỤC CÂU CÁ MỚI] ","color":"gold","bold":true},{"text":"$(rarity_icon) $(name) ","color":"$(rarity_color)","bold":true},{"text":"dài ","color":"gray"},{"text":"$(cm) cm","color":"yellow","bold":true},{"text":" ($(rarity_vi) · $(env_vi))!","color":"aqua"}]
