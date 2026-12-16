scoreboard players remove @s tm.temp_ttl 1
execute if score @s tm.temp_ttl matches 1.. run return 0
kill @s
