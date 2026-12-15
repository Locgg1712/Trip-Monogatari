execute if score @s tm_char matches 1 run dialog show @s trip_monogatari:character
execute if score @s tm_char matches 10 run dialog show @s trip_monogatari:race_select
execute if score @s tm_char matches 20 run function trip_monogatari:character/open_awaken
execute if score @s tm_char matches 30 run function trip_monogatari:character/show_profile
execute if score @s tm_char matches 40 run function trip_monogatari:character/claim_focus
execute if score @s tm_char matches 50 at @s run function trip_monogatari:character/skill/cast
execute if score @s tm_char matches 101 run function trip_monogatari:character/select_race {race_id:1}
execute if score @s tm_char matches 102 run function trip_monogatari:character/select_race {race_id:2}
execute if score @s tm_char matches 103 run function trip_monogatari:character/select_race {race_id:3}
execute if score @s tm_char matches 104 run function trip_monogatari:character/select_race {race_id:4}
execute if score @s tm_char matches 105 run function trip_monogatari:character/select_race {race_id:5}
execute if score @s tm_char matches 106 run function trip_monogatari:character/select_race {race_id:6}
execute if score @s tm_char matches 107 run function trip_monogatari:character/select_race {race_id:7}
execute if score @s tm_char matches 108 run function trip_monogatari:character/select_race {race_id:8}
execute if score @s tm_char matches 201 run function trip_monogatari:character/pick_candidate_1
execute if score @s tm_char matches 202 run function trip_monogatari:character/pick_candidate_2
execute if score @s tm_char matches 203 run function trip_monogatari:character/pick_candidate_3
scoreboard players set @s tm_char 0
scoreboard players enable @s tm_char
