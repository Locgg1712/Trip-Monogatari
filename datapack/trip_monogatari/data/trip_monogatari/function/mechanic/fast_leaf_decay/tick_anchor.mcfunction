# Reserved anchor for targeted tree-felling decay bursts (self-cleans after 40 ticks)
scoreboard players add @s tm.fld_cd 1
execute if score @s tm.fld_cd matches 40.. run kill @s
