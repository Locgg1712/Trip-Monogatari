$execute unless score #step tm.se_yaw matches 0 as @e[type=minecraft:item_display,tag=tm.se_part,tag=!tm.se_role.head,distance=..0.1] if score @s tm.se_uid = #se_uid tm.se_uid run tp @s ~ ~ ~ $(body) 0
$execute as @e[type=minecraft:item_display,tag=tm.se_part,tag=tm.se_role.head,distance=..0.1] if score @s tm.se_uid = #se_uid tm.se_uid run tp @s ~ ~ ~ $(head) 0
