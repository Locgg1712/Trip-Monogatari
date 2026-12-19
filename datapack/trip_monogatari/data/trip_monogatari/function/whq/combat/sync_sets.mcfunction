# Count worn WHQ armor pieces per branch (prevents cross-branch stacking & swap exploits)
scoreboard players set @s tm.whq_w 0
scoreboard players set @s tm.whq_h 0
scoreboard players set @s tm.whq_q 0
execute if predicate trip_monogatari:whq/warden_head run scoreboard players add @s tm.whq_w 1
execute if predicate trip_monogatari:whq/warden_chest run scoreboard players add @s tm.whq_w 1
execute if predicate trip_monogatari:whq/warden_legs run scoreboard players add @s tm.whq_w 1
execute if predicate trip_monogatari:whq/warden_feet run scoreboard players add @s tm.whq_w 1
execute if predicate trip_monogatari:whq/hell_head run scoreboard players add @s tm.whq_h 1
execute if predicate trip_monogatari:whq/hell_chest run scoreboard players add @s tm.whq_h 1
execute if predicate trip_monogatari:whq/hell_legs run scoreboard players add @s tm.whq_h 1
execute if predicate trip_monogatari:whq/hell_feet run scoreboard players add @s tm.whq_h 1
execute if predicate trip_monogatari:whq/quartz_head run scoreboard players add @s tm.whq_q 1
execute if predicate trip_monogatari:whq/quartz_chest run scoreboard players add @s tm.whq_q 1
execute if predicate trip_monogatari:whq/quartz_legs run scoreboard players add @s tm.whq_q 1
execute if predicate trip_monogatari:whq/quartz_feet run scoreboard players add @s tm.whq_q 1
# Hell 2/4 Infernal Resistance: -15% Burning duration via native attribute
execute if score @s tm.whq_h matches 2.. unless entity @s[tag=tm.whq.hell2_burn] run attribute @s minecraft:burning_time modifier add trip_monogatari:whq_hell2_burn -0.15 add_multiplied_base
execute if score @s tm.whq_h matches 2.. unless entity @s[tag=tm.whq.hell2_burn] run tag @s add tm.whq.hell2_burn
execute if score @s tm.whq_h matches ..1 if entity @s[tag=tm.whq.hell2_burn] run attribute @s minecraft:burning_time modifier remove trip_monogatari:whq_hell2_burn
execute if score @s tm.whq_h matches ..1 if entity @s[tag=tm.whq.hell2_burn] run tag @s remove tm.whq.hell2_burn
# Quartz anti-swap Crystal Charge clamp (0 if <2/4, max 2 if 2..3/4, max 3 if 4/4)
execute if score @s tm.whq_q matches ..1 run scoreboard players set @s tm.cc_stacks 0
execute if score @s tm.whq_q matches 2..3 if score @s tm.cc_stacks matches 3.. run scoreboard players set @s tm.cc_stacks 2
