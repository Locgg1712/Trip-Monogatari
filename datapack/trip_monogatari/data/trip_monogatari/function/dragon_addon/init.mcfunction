# True Ending Ender Dragon Add-on (Stellarity 6.0.1 compatible)
scoreboard objectives add tm.drg_cd dummy
scoreboard objectives add tm.drg_move dummy
scoreboard objectives add tm.drg_step dummy
execute unless score #dragon_addon tm.cfg matches 0..1 run scoreboard players set #dragon_addon tm.cfg 1
execute unless score #drg_cd tm.drg_cd matches 0..99 run scoreboard players set #drg_cd tm.drg_cd 12
execute unless score #drg_move tm.drg_move matches 0..5 run scoreboard players set #drg_move tm.drg_move 0
