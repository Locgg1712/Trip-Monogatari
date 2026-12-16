# Roll bonus Fishing Treasure Crate (Base 17% total; Sweet Spot +20% total = 37%!)
execute store result score #f_crate tm.misc run random value 1..100
scoreboard players set #f_c_abyss tm.misc 1
scoreboard players set #f_c_rare tm.misc 5
scoreboard players set #f_c_comm tm.misc 17
execute if score #f_was_sweet tm.misc matches 1 run scoreboard players set #f_c_abyss tm.misc 4
execute if score #f_was_sweet tm.misc matches 1 run scoreboard players set #f_c_rare tm.misc 14
execute if score #f_was_sweet tm.misc matches 1 run scoreboard players set #f_c_comm tm.misc 37
execute if score @s tm.fish_rarity matches 4 run scoreboard players add #f_c_abyss tm.misc 4
execute if score #f_crate tm.misc <= #f_c_abyss tm.misc run loot give @s loot trip_monogatari:item/fishing_crate_abyssal
execute if score #f_crate tm.misc <= #f_c_abyss tm.misc run tellraw @s [{"text":"🎁 [KHO BÁU VỰC THẲM] ","color":"light_purple","bold":true},{"text":"Bạn vớt được Rương Vực Thẳm! Giữ Chuột Phải để mở!","color":"yellow"}]
execute if score #f_crate tm.misc <= #f_c_abyss tm.misc run return 0
execute if score #f_crate tm.misc <= #f_c_rare tm.misc run loot give @s loot trip_monogatari:item/fishing_crate_rare
execute if score #f_crate tm.misc <= #f_c_rare tm.misc run tellraw @s [{"text":"🎁 [KHO BÁU HIẾM] ","color":"aqua","bold":true},{"text":"Bạn vớt được Rương Hải Lưu! Giữ Chuột Phải để mở!","color":"green"}]
execute if score #f_crate tm.misc <= #f_c_rare tm.misc run return 0
execute if score #f_crate tm.misc <= #f_c_comm tm.misc run loot give @s loot trip_monogatari:item/fishing_crate_common
execute if score #f_crate tm.misc <= #f_c_comm tm.misc run tellraw @s [{"text":"🎁 [RƯƠNG CÂU CÁ] ","color":"gold","bold":true},{"text":"Bạn vớt được Rương Kho Báu Thường! Giữ Chuột Phải để mở!","color":"gray"}]
