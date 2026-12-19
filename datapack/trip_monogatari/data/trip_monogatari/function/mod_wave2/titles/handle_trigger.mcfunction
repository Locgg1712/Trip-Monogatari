scoreboard players set @s tm_titles 0
scoreboard players enable @s tm_titles
scoreboard players set #was_off tm.misc 0
execute if entity @s[tag=tm.titles_off] run scoreboard players set #was_off tm.misc 1
execute if score #was_off tm.misc matches 1 run tag @s remove tm.titles_off
execute if score #was_off tm.misc matches 1 run return run tellraw @s [{"text":"🗺 Traveler's Titles: ","color":"gold","bold":true},{"text":"Đã BẬT bảng tên vùng đất.","color":"green"}]
tag @s add tm.titles_off
tellraw @s [{"text":"🗺 Traveler's Titles: ","color":"gold","bold":true},{"text":"Đã TẮT bảng tên vùng đất (gõ lại /trigger tm_titles để bật).","color":"yellow"}]
