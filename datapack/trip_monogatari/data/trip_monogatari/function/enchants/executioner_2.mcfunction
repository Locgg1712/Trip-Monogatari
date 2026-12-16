execute if entity @s[type=#trip_monogatari:invalid_targets] run return 0
execute store result score #hp tm.ench_tmp run data get entity @s Health 100
execute store result score #mhp tm.ench_tmp run attribute @s minecraft:max_health get 100
scoreboard players set #30 tm.ench_tmp 30
scoreboard players set #100 tm.ench_tmp 100
scoreboard players operation #mhp tm.ench_tmp *= #30 tm.ench_tmp
scoreboard players operation #mhp tm.ench_tmp /= #100 tm.ench_tmp
execute unless score #hp tm.ench_tmp <= #mhp tm.ench_tmp run return 0
damage @s 5 minecraft:magic
particle minecraft:dust{color:[0.86,0.15,0.15],scale:1.4} ~ ~1.0 ~ 0.4 0.5 0.4 0 10 force @a[distance=..32]
playsound minecraft:entity.player.attack.crit player @a[distance=..24] ~ ~ ~ 0.9 0.75
