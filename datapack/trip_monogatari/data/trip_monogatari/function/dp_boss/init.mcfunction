# Trip Monogatari Wave B — 100% Datapack Boss System Init (MC 26.3)
scoreboard objectives add tm.boss_uid dummy
scoreboard objectives add tm.boss_ai_cd dummy
scoreboard objectives add tm.boss_anim dummy
scoreboard objectives add tm.boss_state dummy
scoreboard objectives add tm.boss_cast dummy
scoreboard objectives add tm.boss_strike_t dummy
scoreboard objectives add tm.boss_hp dummy
scoreboard objectives add tm.boss_max_hp dummy
scoreboard objectives add tm.boss_pct dummy
scoreboard objectives add tm.boss_last_pos dummy
scoreboard objectives add tm.boss_cur_pos dummy
scoreboard objectives add tm.boss_moving dummy
scoreboard objectives add tm.boss_phase dummy
scoreboard objectives add tm.dp_t2 dummy
# Default backend = 1 (100% Datapack Boss Rigs); set to 0 for MythicMobs rollback
execute unless score #boss_backend tm.cfg matches 0..1 run scoreboard players set #boss_backend tm.cfg 1
execute unless score #next_uid tm.boss_uid matches 1.. run scoreboard players set #next_uid tm.boss_uid 100
