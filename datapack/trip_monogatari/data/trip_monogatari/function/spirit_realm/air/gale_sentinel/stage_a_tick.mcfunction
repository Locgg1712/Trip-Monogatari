execute if score @s tm.trial_sub matches 1 at @e[type=minecraft:interaction,tag=tm.tr_st_1,tag=tm.tr_idx_1,distance=..22] run particle minecraft:cloud ~ ~1.5 ~ 0.35 0.5 0.35 0.03 10
execute if score @s tm.trial_sub matches 2 at @e[type=minecraft:interaction,tag=tm.tr_st_1,tag=tm.tr_idx_2,distance=..22] run particle minecraft:cloud ~ ~1.5 ~ 0.35 0.5 0.35 0.03 10
execute if score @s tm.trial_sub matches 3 at @e[type=minecraft:interaction,tag=tm.tr_st_1,tag=tm.tr_idx_3,distance=..22] run particle minecraft:cloud ~ ~1.5 ~ 0.35 0.5 0.35 0.03 10
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.45 1.4
