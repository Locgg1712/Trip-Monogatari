execute if entity @s[type=#trip_monogatari:invalid_targets] run return 0
execute store result score #now tm.misc run time query gametime
# Per-target cooldown blocks stacking during CD (prevents multi-player Boss burst spam)
execute if score #now tm.misc < @s tm.qmark_cd run return 0
execute if score @s tm.qmark matches 1.. if score #now tm.misc >= @s tm.qmark_exp run scoreboard players set @s tm.qmark 0
scoreboard players add @s tm.qmark 1
scoreboard players operation @s tm.qmark_exp = #now tm.misc
scoreboard players add @s tm.qmark_exp 120
particle minecraft:end_rod ~ ~1.1 ~ 0.25 0.35 0.25 0.02 6
playsound minecraft:block.amethyst_block.chime player @a[distance=..24] ~ ~ ~ 0.7 1.5
execute unless score @s tm.qmark matches 3.. run return 0
# Crystal Burst at 3 Marks (8s per-target CD; Boss 0.5x, zero stun/knockback)
scoreboard players set @s tm.qmark 0
scoreboard players operation @s tm.qmark_cd = #now tm.misc
scoreboard players add @s tm.qmark_cd 160
function trip_monogatari:whq/combat/check_is_boss
execute if score #is_boss tm.misc matches 0 if entity @p[distance=..80,predicate=trip_monogatari:whq/holding_quartz_bow] run damage @s 2.5 trip_monogatari:rpg_proc by @n[type=player,distance=..80,predicate=trip_monogatari:whq/holding_quartz_bow]
execute if score #is_boss tm.misc matches 0 unless entity @p[distance=..80,predicate=trip_monogatari:whq/holding_quartz_bow] run damage @s 2.5 trip_monogatari:rpg_proc
execute if score #is_boss tm.misc matches 1 if entity @p[distance=..80,predicate=trip_monogatari:whq/holding_quartz_bow] run damage @s 1.25 trip_monogatari:rpg_proc by @n[type=player,distance=..80,predicate=trip_monogatari:whq/holding_quartz_bow]
execute if score #is_boss tm.misc matches 1 unless entity @p[distance=..80,predicate=trip_monogatari:whq/holding_quartz_bow] run damage @s 1.25 trip_monogatari:rpg_proc
particle minecraft:end_rod ~ ~1.0 ~ 0.45 0.55 0.45 0.08 18
particle minecraft:crit ~ ~1.0 ~ 0.4 0.4 0.4 0.1 10
playsound minecraft:block.amethyst_cluster.break player @a[distance=..24] ~ ~ ~ 1.0 1.3
