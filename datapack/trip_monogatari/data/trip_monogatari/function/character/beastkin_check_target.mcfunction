execute store result score #t_hp tm.misc run data get entity @s Health 100
execute store result score #t_max tm.misc run attribute @s minecraft:max_health get 80
execute if score #t_hp tm.misc >= #t_max tm.misc run damage @s 1.2 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
