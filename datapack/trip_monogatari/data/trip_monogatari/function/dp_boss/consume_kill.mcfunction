$execute unless score #won.$(uid) tm.boss_uid matches 1 run return 0
$scoreboard players reset #won.$(uid) tm.boss_uid
return 1
