scoreboard players remove @s tm.sd_ticks 1
particle minecraft:soul ~ ~1.0 ~ 0.3 0.4 0.3 0.02 4
execute unless entity @s[tag=trip_boss] run damage @s 0.5 trip_monogatari:rpg_magic
execute if entity @s[tag=trip_boss] run damage @s 0.25 trip_monogatari:rpg_magic
execute if score @s tm.sd_ticks matches ..0 run tag @s remove tm.whq.soul_decay
