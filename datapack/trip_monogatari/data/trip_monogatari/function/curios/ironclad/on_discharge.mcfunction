execute unless score #curios_dp tm.cfg matches 1 run return run advancement revoke @s only trip_monogatari:event/ironclad_discharge
execute unless entity @s[tag=tm.curio.ironclad_gauntlets] run return run advancement revoke @s only trip_monogatari:event/ironclad_discharge
execute unless score @s tm.ic_stacks matches 3.. run return run advancement revoke @s only trip_monogatari:event/ironclad_discharge
execute store result score #now tm.misc run time query gametime
execute if score #now tm.misc >= @s tm.ic_exp run scoreboard players set @s tm.ic_stacks 0
execute unless score @s tm.ic_stacks matches 3.. run return run advancement revoke @s only trip_monogatari:event/ironclad_discharge
execute if score #now tm.misc < @s tm.ic_cd run return run advancement revoke @s only trip_monogatari:event/ironclad_discharge
scoreboard players set @s tm.ic_stacks 0
scoreboard players operation @s tm.ic_cd = #now tm.misc
scoreboard players add @s tm.ic_cd 200
tag @s add tm.atk_tmp
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] at @s run damage @s 3.0 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..3.5,limit=3] at @s run damage @s 2.0 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
tag @s remove tm.atk_tmp
particle minecraft:sonic_boom ~ ~1.0 ~ 0 0 0 0 1
particle minecraft:electric_spark ~ ~1.0 ~ 1.0 0.4 1.0 0.08 22
playsound minecraft:entity.warden.sonic_boom player @a[distance=..18] ~ ~ ~ 0.65 1.35
scoreboard players set @s tm.hud_alert_cd 2
title @s actionbar [{"text":"⚡ PHẢN CHẤN THIẾT KỴ! ","color":"#38BDF8","bold":true},{"text":"+3.0 Phép & Sóng 3b (CD 10s)","color":"yellow"}]
advancement revoke @s only trip_monogatari:event/ironclad_discharge
