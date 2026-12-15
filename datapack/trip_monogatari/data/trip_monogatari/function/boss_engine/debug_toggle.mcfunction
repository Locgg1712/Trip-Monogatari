# Toggle Phase 5 Boss Engine debug trace for admins
execute store result score #prev tm.misc run scoreboard players get #debug tm.boss_dbg
execute if score #prev tm.misc matches 0 run scoreboard players set #debug tm.boss_dbg 1
execute if score #prev tm.misc matches 1.. run scoreboard players set #debug tm.boss_dbg 0
execute if score #debug tm.boss_dbg matches 1 run tellraw @s [{"text":"[BossEngine] ","color":"gold"},{"text":"Debug Trace: ON","color":"green"}]
execute if score #debug tm.boss_dbg matches 0 run tellraw @s [{"text":"[BossEngine] ","color":"gold"},{"text":"Debug Trace: OFF","color":"gray"}]
