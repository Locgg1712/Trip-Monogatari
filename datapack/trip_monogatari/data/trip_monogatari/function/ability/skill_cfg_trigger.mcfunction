scoreboard players operation #sc tm.misc = @s tm_skill_cfg
scoreboard players set @s tm_skill_cfg 0
scoreboard players enable @s tm_skill_cfg
execute if score #sc tm.misc matches 1 run return run dialog show @s trip_monogatari:element_skill_config
execute if score #sc tm.misc matches 2 run tellraw @s [{"text":"━━━ Cấu Hình Kỹ Năng Nguyên Tố ━━━\n","color":"gold","bold":true},{"text":"• Ô đang ghim (Viền Vàng): Ô #","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_slot"},"color":"yellow","bold":true},{"text":" | Chế độ Cast (0=3 Ấn, 1=Tư Thế, 2=Xoay): ","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_mode"},"color":"green"},{"text":"\n• Kiểu HUD (0=Icon, 1=Gọn, 2=Ẩn): ","color":"gray"},{"score":{"name":"@s","objective":"tm.hud_mode"},"color":"aqua"},{"text":" | Sự kiện Thiên Văn (0=Không, 1=Nhật Thực, 2=Trăng Tròn, 3=Nguyệt Thực, 4=Sao Chổi): ","color":"gray"},{"score":{"name":"#cel_active","objective":"tm.cel"},"color":"light_purple"}]
execute if score #sc tm.misc matches 11 run scoreboard players set @s tm.skill_slot 1
execute if score #sc tm.misc matches 12 run scoreboard players set @s tm.skill_slot 2
execute if score #sc tm.misc matches 13 run scoreboard players set @s tm.skill_slot 3
execute if score #sc tm.misc matches 11..13 run tellraw @s [{"text":"[⚙ Kỹ Năng] ","color":"gold","bold":true},{"text":"Đã ghim Ô #","color":"white"},{"score":{"name":"@s","objective":"tm.skill_slot"},"color":"yellow","bold":true},{"text":" làm kỹ năng chủ lực!","color":"green"}]
execute if score #sc tm.misc matches 11..13 run playsound minecraft:ui.button.click player @s ~ ~ ~ 0.7 1.3
execute if score #sc tm.misc matches 11..13 run function trip_monogatari:survival/hud/render_actionbar
execute if score #sc tm.misc matches 20 run scoreboard players set @s tm.skill_mode 0
execute if score #sc tm.misc matches 21 run scoreboard players set @s tm.skill_mode 1
execute if score #sc tm.misc matches 22 run scoreboard players set @s tm.skill_mode 2
execute if score #sc tm.misc matches 20 run tellraw @s [{"text":"[⚙ Kiểu Cast] ","color":"green","bold":true},{"text":"Chế Độ 3 Ấn Hotbar + Ô Nhanh (Shift+Focus mở bảng chỉnh).","color":"white"}]
execute if score #sc tm.misc matches 21 run tellraw @s [{"text":"[⚙ Kiểu Cast] ","color":"green","bold":true},{"text":"Chế Độ Tư Thế Avatar (Cầm Focus: Đứng=Ô1 · Ngồi Shift=Ô2 · Chạy=Ô3)!","color":"white"}]
execute if score #sc tm.misc matches 22 run tellraw @s [{"text":"[⚙ Kiểu Cast] ","color":"green","bold":true},{"text":"Chế Độ Xoay Vòng Nhanh (Shift+Focus xoay Ô 1→2→3, Chuột Phải tung chiêu!).","color":"white"}]
execute if score #sc tm.misc matches 20..22 run playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.7 1.2
execute if score #sc tm.misc matches 30 run scoreboard players set @s tm.hud_mode 0
execute if score #sc tm.misc matches 31 run scoreboard players set @s tm.hud_mode 1
execute if score #sc tm.misc matches 32 run scoreboard players set @s tm.hud_mode 2
execute if score #sc tm.misc matches 30 run tellraw @s [{"text":"[🖼 HUD] ","color":"yellow","bold":true},{"text":"Đã bật HUD Icon Viền Vàng Đầy Đủ trên Hotbar!","color":"green"}]
execute if score #sc tm.misc matches 31 run tellraw @s [{"text":"[🖼 HUD] ","color":"yellow","bold":true},{"text":"Đã chuyển sang HUD Chữ Gọn.","color":"white"}]
execute if score #sc tm.misc matches 32 run tellraw @s [{"text":"[🖼 HUD] ","color":"gray","bold":true},{"text":"Đã ẩn thanh kỹ năng (chỉ hiện Nhiệt Độ & Khát Nước).","color":"white"}]
execute if score #sc tm.misc matches 30..32 run function trip_monogatari:survival/hud/render_actionbar
execute if score #sc tm.misc matches 40 run function trip_monogatari:spirit_realm/ritual/reissue_bending_gems
execute if score #sc tm.misc matches 40 if score @s tm.elem_id matches 1..4 run loot give @s loot trip_monogatari:item/element_focus
execute if score #sc tm.misc matches 50 run dialog show @s trip_monogatari:spirit_journal
