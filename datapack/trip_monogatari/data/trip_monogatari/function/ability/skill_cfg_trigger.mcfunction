scoreboard players operation #sc tm.misc = @s tm_skill_cfg
scoreboard players set @s tm_skill_cfg 0
scoreboard players enable @s tm_skill_cfg
execute if score #sc tm.misc matches 1 run return run dialog show @s trip_monogatari:element_skill_config
execute if score #sc tm.misc matches 11..13 run scoreboard players operation #cast_s tm.misc = #sc tm.misc
execute if score #sc tm.misc matches 11..13 run scoreboard players remove #cast_s tm.misc 10
execute if score #sc tm.misc matches 11..13 run return run function trip_monogatari:ability/hud_cast
execute if score #sc tm.misc matches 20 run tag @s remove tm.tap_off
execute if score #sc tm.misc matches 21 run tag @s add tm.tap_off
execute if score #sc tm.misc matches 20..21 run scoreboard players set @s tm.tap_time 0
execute if score #sc tm.misc matches 20..21 run tag @s remove tm.tap_down
execute if score #sc tm.misc matches 30 run scoreboard players set @s tm.hud_mode 0
execute if score #sc tm.misc matches 31 run scoreboard players set @s tm.hud_mode 1
execute if score #sc tm.misc matches 32 run scoreboard players set @s tm.hud_mode 2
execute if score #sc tm.misc matches 30 run tellraw @s [{"text":"[🖼 HUD] ","color":"yellow","bold":true},{"text":"Đã bật HUD Icon Viền Vàng Đầy Đủ trên Hotbar!","color":"green"}]
execute if score #sc tm.misc matches 31 run tellraw @s [{"text":"[🖼 HUD] ","color":"yellow","bold":true},{"text":"Đã chuyển sang HUD Chữ Gọn.","color":"white"}]
execute if score #sc tm.misc matches 32 run tellraw @s [{"text":"[🖼 HUD] ","color":"gray","bold":true},{"text":"Đã ẩn thanh kỹ năng (chỉ hiện Nhiệt Độ & Khát Nước).","color":"white"}]
execute if score #sc tm.misc matches 30..32 run function trip_monogatari:survival/hud/render_actionbar
execute if score #sc tm.misc matches 50 run dialog show @s trip_monogatari:spirit_journal
