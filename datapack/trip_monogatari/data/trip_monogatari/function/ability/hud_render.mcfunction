# Populate storage trip_monogatari:skill_hud with exact Zero-Shader bitmap glyphs & 0:XX countdown!
execute unless score @s tm.skill_slot matches 1..3 run scoreboard players set @s tm.skill_slot 1
scoreboard players set #c20 tm.misc 20
scoreboard players set #c60 tm.misc 60
scoreboard players operation @s tm.cd_s1 = @s tm.cd_b1
execute if score @s tm.cd_s1 matches 1.. run scoreboard players add @s tm.cd_s1 19
scoreboard players operation @s tm.cd_s1 /= #c20 tm.misc
scoreboard players operation @s tm.cd_s2 = @s tm.cd_b2
execute if score @s tm.cd_s2 matches 1.. run scoreboard players add @s tm.cd_s2 19
scoreboard players operation @s tm.cd_s2 /= #c20 tm.misc
scoreboard players operation @s tm.cd_s3 = @s tm.cd_b3
execute if score @s tm.cd_s3 matches 1.. run scoreboard players add @s tm.cd_s3 19
scoreboard players operation @s tm.cd_s3 /= #c20 tm.misc
scoreboard players set @s tm.cd_act 0
execute if score @s tm.skill_slot matches 1 run scoreboard players operation @s tm.cd_act = @s tm.cd_s1
execute if score @s tm.skill_slot matches 2 run scoreboard players operation @s tm.cd_act = @s tm.cd_s2
execute if score @s tm.skill_slot matches 3 run scoreboard players operation @s tm.cd_act = @s tm.cd_s3
execute if score @s tm.cd_act matches 0 if score @s tm.cd_s1 matches 1.. run scoreboard players operation @s tm.cd_act = @s tm.cd_s1
execute if score @s tm.cd_act matches 0 if score @s tm.cd_s2 matches 1.. run scoreboard players operation @s tm.cd_act = @s tm.cd_s2
execute if score @s tm.cd_act matches 0 if score @s tm.cd_s3 matches 1.. run scoreboard players operation @s tm.cd_act = @s tm.cd_s3
scoreboard players operation @s tm.cd_min = @s tm.cd_act
scoreboard players operation @s tm.cd_min /= #c60 tm.misc
scoreboard players operation @s tm.cd_sec = @s tm.cd_act
scoreboard players operation @s tm.cd_sec %= #c60 tm.misc
execute store result storage trip_monogatari:skill_hud m int 1 run scoreboard players get @s tm.cd_min
data modify storage trip_monogatari:skill_hud s_pad set value "00"
execute if score @s tm.cd_sec matches 0 run data modify storage trip_monogatari:skill_hud s_pad set value "00"
execute if score @s tm.cd_sec matches 1 run data modify storage trip_monogatari:skill_hud s_pad set value "01"
execute if score @s tm.cd_sec matches 2 run data modify storage trip_monogatari:skill_hud s_pad set value "02"
execute if score @s tm.cd_sec matches 3 run data modify storage trip_monogatari:skill_hud s_pad set value "03"
execute if score @s tm.cd_sec matches 4 run data modify storage trip_monogatari:skill_hud s_pad set value "04"
execute if score @s tm.cd_sec matches 5 run data modify storage trip_monogatari:skill_hud s_pad set value "05"
execute if score @s tm.cd_sec matches 6 run data modify storage trip_monogatari:skill_hud s_pad set value "06"
execute if score @s tm.cd_sec matches 7 run data modify storage trip_monogatari:skill_hud s_pad set value "07"
execute if score @s tm.cd_sec matches 8 run data modify storage trip_monogatari:skill_hud s_pad set value "08"
execute if score @s tm.cd_sec matches 9 run data modify storage trip_monogatari:skill_hud s_pad set value "09"
execute if score @s tm.cd_sec matches 10 run data modify storage trip_monogatari:skill_hud s_pad set value "10"
execute if score @s tm.cd_sec matches 11 run data modify storage trip_monogatari:skill_hud s_pad set value "11"
execute if score @s tm.cd_sec matches 12 run data modify storage trip_monogatari:skill_hud s_pad set value "12"
execute if score @s tm.cd_sec matches 13 run data modify storage trip_monogatari:skill_hud s_pad set value "13"
execute if score @s tm.cd_sec matches 14 run data modify storage trip_monogatari:skill_hud s_pad set value "14"
execute if score @s tm.cd_sec matches 15 run data modify storage trip_monogatari:skill_hud s_pad set value "15"
execute if score @s tm.cd_sec matches 16 run data modify storage trip_monogatari:skill_hud s_pad set value "16"
execute if score @s tm.cd_sec matches 17 run data modify storage trip_monogatari:skill_hud s_pad set value "17"
execute if score @s tm.cd_sec matches 18 run data modify storage trip_monogatari:skill_hud s_pad set value "18"
execute if score @s tm.cd_sec matches 19 run data modify storage trip_monogatari:skill_hud s_pad set value "19"
execute if score @s tm.cd_sec matches 20 run data modify storage trip_monogatari:skill_hud s_pad set value "20"
execute if score @s tm.cd_sec matches 21 run data modify storage trip_monogatari:skill_hud s_pad set value "21"
execute if score @s tm.cd_sec matches 22 run data modify storage trip_monogatari:skill_hud s_pad set value "22"
execute if score @s tm.cd_sec matches 23 run data modify storage trip_monogatari:skill_hud s_pad set value "23"
execute if score @s tm.cd_sec matches 24 run data modify storage trip_monogatari:skill_hud s_pad set value "24"
execute if score @s tm.cd_sec matches 25 run data modify storage trip_monogatari:skill_hud s_pad set value "25"
execute if score @s tm.cd_sec matches 26 run data modify storage trip_monogatari:skill_hud s_pad set value "26"
execute if score @s tm.cd_sec matches 27 run data modify storage trip_monogatari:skill_hud s_pad set value "27"
execute if score @s tm.cd_sec matches 28 run data modify storage trip_monogatari:skill_hud s_pad set value "28"
execute if score @s tm.cd_sec matches 29 run data modify storage trip_monogatari:skill_hud s_pad set value "29"
execute if score @s tm.cd_sec matches 30 run data modify storage trip_monogatari:skill_hud s_pad set value "30"
execute if score @s tm.cd_sec matches 31 run data modify storage trip_monogatari:skill_hud s_pad set value "31"
execute if score @s tm.cd_sec matches 32 run data modify storage trip_monogatari:skill_hud s_pad set value "32"
execute if score @s tm.cd_sec matches 33 run data modify storage trip_monogatari:skill_hud s_pad set value "33"
execute if score @s tm.cd_sec matches 34 run data modify storage trip_monogatari:skill_hud s_pad set value "34"
execute if score @s tm.cd_sec matches 35 run data modify storage trip_monogatari:skill_hud s_pad set value "35"
execute if score @s tm.cd_sec matches 36 run data modify storage trip_monogatari:skill_hud s_pad set value "36"
execute if score @s tm.cd_sec matches 37 run data modify storage trip_monogatari:skill_hud s_pad set value "37"
execute if score @s tm.cd_sec matches 38 run data modify storage trip_monogatari:skill_hud s_pad set value "38"
execute if score @s tm.cd_sec matches 39 run data modify storage trip_monogatari:skill_hud s_pad set value "39"
execute if score @s tm.cd_sec matches 40 run data modify storage trip_monogatari:skill_hud s_pad set value "40"
execute if score @s tm.cd_sec matches 41 run data modify storage trip_monogatari:skill_hud s_pad set value "41"
execute if score @s tm.cd_sec matches 42 run data modify storage trip_monogatari:skill_hud s_pad set value "42"
execute if score @s tm.cd_sec matches 43 run data modify storage trip_monogatari:skill_hud s_pad set value "43"
execute if score @s tm.cd_sec matches 44 run data modify storage trip_monogatari:skill_hud s_pad set value "44"
execute if score @s tm.cd_sec matches 45 run data modify storage trip_monogatari:skill_hud s_pad set value "45"
execute if score @s tm.cd_sec matches 46 run data modify storage trip_monogatari:skill_hud s_pad set value "46"
execute if score @s tm.cd_sec matches 47 run data modify storage trip_monogatari:skill_hud s_pad set value "47"
execute if score @s tm.cd_sec matches 48 run data modify storage trip_monogatari:skill_hud s_pad set value "48"
execute if score @s tm.cd_sec matches 49 run data modify storage trip_monogatari:skill_hud s_pad set value "49"
execute if score @s tm.cd_sec matches 50 run data modify storage trip_monogatari:skill_hud s_pad set value "50"
execute if score @s tm.cd_sec matches 51 run data modify storage trip_monogatari:skill_hud s_pad set value "51"
execute if score @s tm.cd_sec matches 52 run data modify storage trip_monogatari:skill_hud s_pad set value "52"
execute if score @s tm.cd_sec matches 53 run data modify storage trip_monogatari:skill_hud s_pad set value "53"
execute if score @s tm.cd_sec matches 54 run data modify storage trip_monogatari:skill_hud s_pad set value "54"
execute if score @s tm.cd_sec matches 55 run data modify storage trip_monogatari:skill_hud s_pad set value "55"
execute if score @s tm.cd_sec matches 56 run data modify storage trip_monogatari:skill_hud s_pad set value "56"
execute if score @s tm.cd_sec matches 57 run data modify storage trip_monogatari:skill_hud s_pad set value "57"
execute if score @s tm.cd_sec matches 58 run data modify storage trip_monogatari:skill_hud s_pad set value "58"
execute if score @s tm.cd_sec matches 59 run data modify storage trip_monogatari:skill_hud s_pad set value "59"
data modify storage trip_monogatari:skill_hud eb set value ""
execute if score @s tm.elem_id matches 1 run data modify storage trip_monogatari:skill_hud eb set value ""
execute if score @s tm.elem_id matches 2 run data modify storage trip_monogatari:skill_hud eb set value ""
execute if score @s tm.elem_id matches 3 run data modify storage trip_monogatari:skill_hud eb set value ""
execute if score @s tm.elem_id matches 4 run data modify storage trip_monogatari:skill_hud eb set value ""
data modify storage trip_monogatari:skill_hud cel set value ""
execute if score #cel_active tm.cel matches 1 run data modify storage trip_monogatari:skill_hud cel set value ""
execute if score #cel_active tm.cel matches 2 run data modify storage trip_monogatari:skill_hud cel set value ""
execute if score #cel_active tm.cel matches 3 run data modify storage trip_monogatari:skill_hud cel set value ""
execute if score #cel_active tm.cel matches 4 run data modify storage trip_monogatari:skill_hud cel set value ""
execute if score @s tm.elem_id matches 1 run data modify storage trip_monogatari:skill_hud s1 set value ""
execute if score @s tm.elem_id matches 1 if score @s tm.skill_slot matches 1 run data modify storage trip_monogatari:skill_hud s1 set value ""
execute if score @s tm.elem_id matches 1 if score @s tm.cd_s1 matches 1.. run data modify storage trip_monogatari:skill_hud s1 set value ""
execute if score @s tm.elem_id matches 1 run data modify storage trip_monogatari:skill_hud s2 set value ""
execute if score @s tm.elem_id matches 1 if score @s tm.skill_slot matches 2 run data modify storage trip_monogatari:skill_hud s2 set value ""
execute if score @s tm.elem_id matches 1 if score @s tm.cd_s2 matches 1.. run data modify storage trip_monogatari:skill_hud s2 set value ""
execute if score @s tm.elem_id matches 1 run data modify storage trip_monogatari:skill_hud s3 set value ""
execute if score @s tm.elem_id matches 1 if score @s tm.skill_slot matches 3 run data modify storage trip_monogatari:skill_hud s3 set value ""
execute if score @s tm.elem_id matches 1 if score @s tm.cd_s3 matches 1.. run data modify storage trip_monogatari:skill_hud s3 set value ""
execute if score @s tm.elem_id matches 2 run data modify storage trip_monogatari:skill_hud s1 set value ""
execute if score @s tm.elem_id matches 2 if score @s tm.skill_slot matches 1 run data modify storage trip_monogatari:skill_hud s1 set value ""
execute if score @s tm.elem_id matches 2 if score @s tm.cd_s1 matches 1.. run data modify storage trip_monogatari:skill_hud s1 set value ""
execute if score @s tm.elem_id matches 2 run data modify storage trip_monogatari:skill_hud s2 set value ""
execute if score @s tm.elem_id matches 2 if score @s tm.skill_slot matches 2 run data modify storage trip_monogatari:skill_hud s2 set value ""
execute if score @s tm.elem_id matches 2 if score @s tm.cd_s2 matches 1.. run data modify storage trip_monogatari:skill_hud s2 set value ""
execute if score @s tm.elem_id matches 2 run data modify storage trip_monogatari:skill_hud s3 set value ""
execute if score @s tm.elem_id matches 2 if score @s tm.skill_slot matches 3 run data modify storage trip_monogatari:skill_hud s3 set value ""
execute if score @s tm.elem_id matches 2 if score @s tm.cd_s3 matches 1.. run data modify storage trip_monogatari:skill_hud s3 set value ""
execute if score @s tm.elem_id matches 3 run data modify storage trip_monogatari:skill_hud s1 set value ""
execute if score @s tm.elem_id matches 3 if score @s tm.skill_slot matches 1 run data modify storage trip_monogatari:skill_hud s1 set value ""
execute if score @s tm.elem_id matches 3 if score @s tm.cd_s1 matches 1.. run data modify storage trip_monogatari:skill_hud s1 set value ""
execute if score @s tm.elem_id matches 3 run data modify storage trip_monogatari:skill_hud s2 set value ""
execute if score @s tm.elem_id matches 3 if score @s tm.skill_slot matches 2 run data modify storage trip_monogatari:skill_hud s2 set value ""
execute if score @s tm.elem_id matches 3 if score @s tm.cd_s2 matches 1.. run data modify storage trip_monogatari:skill_hud s2 set value ""
execute if score @s tm.elem_id matches 3 run data modify storage trip_monogatari:skill_hud s3 set value ""
execute if score @s tm.elem_id matches 3 if score @s tm.skill_slot matches 3 run data modify storage trip_monogatari:skill_hud s3 set value ""
execute if score @s tm.elem_id matches 3 if score @s tm.cd_s3 matches 1.. run data modify storage trip_monogatari:skill_hud s3 set value ""
execute if score @s tm.elem_id matches 4 run data modify storage trip_monogatari:skill_hud s1 set value ""
execute if score @s tm.elem_id matches 4 if score @s tm.skill_slot matches 1 run data modify storage trip_monogatari:skill_hud s1 set value ""
execute if score @s tm.elem_id matches 4 if score @s tm.cd_s1 matches 1.. run data modify storage trip_monogatari:skill_hud s1 set value ""
execute if score @s tm.elem_id matches 4 run data modify storage trip_monogatari:skill_hud s2 set value ""
execute if score @s tm.elem_id matches 4 if score @s tm.skill_slot matches 2 run data modify storage trip_monogatari:skill_hud s2 set value ""
execute if score @s tm.elem_id matches 4 if score @s tm.cd_s2 matches 1.. run data modify storage trip_monogatari:skill_hud s2 set value ""
execute if score @s tm.elem_id matches 4 run data modify storage trip_monogatari:skill_hud s3 set value ""
execute if score @s tm.elem_id matches 4 if score @s tm.skill_slot matches 3 run data modify storage trip_monogatari:skill_hud s3 set value ""
execute if score @s tm.elem_id matches 4 if score @s tm.cd_s3 matches 1.. run data modify storage trip_monogatari:skill_hud s3 set value ""
execute if score @s tm.cd_act matches 1.. run return run function trip_monogatari:ability/hud_draw_cd with storage trip_monogatari:skill_hud
function trip_monogatari:ability/hud_draw_ready with storage trip_monogatari:skill_hud
