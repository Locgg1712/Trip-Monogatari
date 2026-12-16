# Sync all item_display rig parts & interaction hitboxes to Boss Core + animate
scoreboard players operation #c_uid tm.boss_uid = @s tm.boss_uid
# Advance 8-step animation clock (0..7)
scoreboard players add @s tm.boss_anim 1
execute if score @s tm.boss_anim matches 8.. run scoreboard players set @s tm.boss_anim 0
# Detect walking vs idle via integer XZ coordinate hash
execute store result score #px tm.misc run data get entity @s Pos[0] 10
execute store result score #pz tm.misc run data get entity @s Pos[2] 10
scoreboard players operation @s tm.boss_cur_pos = #px tm.misc
scoreboard players operation @s tm.boss_cur_pos += #pz tm.misc
scoreboard players set @s tm.boss_moving 0
execute unless score @s tm.boss_cur_pos = @s tm.boss_last_pos run scoreboard players set @s tm.boss_moving 1
scoreboard players operation @s tm.boss_last_pos = @s tm.boss_cur_pos
# Handle post-strike pose cooldown
execute if score @s tm.boss_strike_t matches 1.. run scoreboard players remove @s tm.boss_strike_t 2
execute if score @s tm.boss_state matches 2 if score @s tm.boss_strike_t matches ..0 run scoreboard players set @s tm.boss_state 0
# Handle active skill telegraph countdown -> execute signature attack on 0
execute if score @s tm.boss_cast matches 1.. run scoreboard players remove @s tm.boss_cast 2
execute if score @s tm.boss_state matches 1 if score @s tm.boss_cast matches ..0 run function trip_monogatari:dp_boss/skill_exec_dispatch
# Smoothly teleport all rig item_displays to Boss Core with yaw-only facing (pitch=0)
execute rotated ~ 0 as @e[type=minecraft:item_display,tag=tm.dp_rig,distance=..24] if score @s tm.boss_uid = #c_uid tm.boss_uid run tp @s ~ ~ ~ ~ 0
# Sync multi-part interaction hitboxes (body/head/tail)
function trip_monogatari:dp_boss/hitbox_sync_dispatch
# Procedural keyframe update every 4 ticks (anim 0, 2, 4, 6) or immediately on state 1/2
scoreboard players operation #c_state tm.boss_state = @s tm.boss_state
scoreboard players operation #c_anim tm.boss_anim = @s tm.boss_anim
scoreboard players operation #c_move tm.boss_moving = @s tm.boss_moving
execute if score #c_state tm.boss_state matches 1..2 as @e[type=minecraft:item_display,tag=tm.dp_rig,distance=..24] if score @s tm.boss_uid = #c_uid tm.boss_uid run function trip_monogatari:dp_boss/anim_pose
execute if score #c_state tm.boss_state matches 0 if score #c_anim tm.boss_anim matches 0 as @e[type=minecraft:item_display,tag=tm.dp_rig,distance=..24] if score @s tm.boss_uid = #c_uid tm.boss_uid run function trip_monogatari:dp_boss/anim_pose
execute if score #c_state tm.boss_state matches 0 if score #c_anim tm.boss_anim matches 2 as @e[type=minecraft:item_display,tag=tm.dp_rig,distance=..24] if score @s tm.boss_uid = #c_uid tm.boss_uid run function trip_monogatari:dp_boss/anim_pose
execute if score #c_state tm.boss_state matches 0 if score #c_anim tm.boss_anim matches 4 as @e[type=minecraft:item_display,tag=tm.dp_rig,distance=..24] if score @s tm.boss_uid = #c_uid tm.boss_uid run function trip_monogatari:dp_boss/anim_pose
execute if score #c_state tm.boss_state matches 0 if score #c_anim tm.boss_anim matches 6 as @e[type=minecraft:item_display,tag=tm.dp_rig,distance=..24] if score @s tm.boss_uid = #c_uid tm.boss_uid run function trip_monogatari:dp_boss/anim_pose
