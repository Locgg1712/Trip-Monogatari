# Phase 5 Boss Engine Scoreboards
scoreboard objectives add tm.boss_phase dummy
scoreboard objectives add tm.boss_dbg dummy
execute unless score #debug tm.boss_dbg matches 0..1 run scoreboard players set #debug tm.boss_dbg 0
