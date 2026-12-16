scoreboard players add @s tm.fish_total 0
scoreboard players add @s tm.fish_best_cm 0
scoreboard players add @s tm.fish_epic 0
scoreboard players add @s tm.fish_crates 0
tellraw @s [{"text":"━━━━━━━━━ 🏆 KỶ LỤC CÂU CÁ CÁ NHÂN ━━━━━━━━━","color":"gold","bold":true}]
tellraw @s [{"text":"• Tổng số cá đã câu (V2): ","color":"gray"},{"score":{"name":"@s","objective":"tm.fish_total"},"color":"aqua","bold":true},{"text":" con","color":"gray"}]
tellraw @s [{"text":"• Kỷ lục kích thước lớn nhất: ","color":"gray"},{"score":{"name":"@s","objective":"tm.fish_best_cm"},"color":"yellow","bold":true},{"text":" cm","color":"yellow"}]
tellraw @s [{"text":"• Số cá Sử Thi / Huyền Thoại: ","color":"gray"},{"score":{"name":"@s","objective":"tm.fish_epic"},"color":"light_purple","bold":true},{"text":" con","color":"gray"}]
tellraw @s [{"text":"• Số Rương Kho Báu đã mở: ","color":"gray"},{"score":{"name":"@s","objective":"tm.fish_crates"},"color":"green","bold":true},{"text":" rương","color":"gray"}]
