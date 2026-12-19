# Mod Recreation Wave 1 — Init (MC 26.3 Datapack-First)
scoreboard objectives add tm.xptome_xp dummy
scoreboard objectives add tm.w1_lit_cd dummy
scoreboard objectives add tm.w1_bm_cd dummy
scoreboard objectives add tm.w1_tmp dummy
execute unless score #dragon_kills tm.misc matches 0.. run scoreboard players set #dragon_kills tm.misc 0
execute unless score #qol_sleep tm.cfg matches 0..1 run scoreboard players set #qol_sleep tm.cfg 1
execute unless score #qol_clumps tm.cfg matches 0..1 run scoreboard players set #qol_clumps tm.cfg 1
# EasierSleeping: 35% players needed to skip night
execute if score #qol_sleep tm.cfg matches 1 run gamerule players_sleeping_percentage 35
