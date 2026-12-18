# Interact with Eternal Flame (ZERO combat/damage — pure dialogue & Recognition Ritual!)
execute as @e[type=minecraft:marker,tag=tm.se_id.eternal_flame,distance=..8] run scoreboard players set @s tm.se_pose 1
playsound minecraft:block.bell.resonate player @s ~ ~ ~ 0.65 1.15
execute store result score @s tm.sp_alt_x run data get entity @s Pos[0] 1
execute store result score @s tm.sp_alt_y run data get entity @s Pos[1] 1
execute store result score @s tm.sp_alt_z run data get entity @s Pos[2] 1
execute unless score @s tm.elem_fire_state matches 2.. run scoreboard players set @s tm.elem_fire_state 2
execute if score @s tm.elem_fire_state matches 7.. run return run dialog show @s trip_monogatari:spirit_fire_blessed
execute if score @s tm.elem_fire_state matches 5..6 if entity @s[tag=tm.spirit_sentinel_confirmed.FIRE] run return run dialog show @s trip_monogatari:spirit_fire_recognize
execute if score @s tm.elem_fire_state matches 3..4 run return run dialog show @s trip_monogatari:spirit_fire_incomplete
dialog show @s trip_monogatari:spirit_fire_meet
