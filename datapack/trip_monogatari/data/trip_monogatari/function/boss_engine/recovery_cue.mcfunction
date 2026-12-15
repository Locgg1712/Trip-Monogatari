# Phase 5 RECOVERY_ENGINE — Clear lingering telegraph markers & display recovery cue
execute as @e[type=minecraft:marker,tag=tm.vfx_telegraph,distance=..28] at @s run function trip_monogatari:boss_vfx/cleanup
function trip_monogatari:vfx/shared/recovery/cue
execute if score #debug tm.boss_dbg matches 1.. run tellraw @a[tag=tm.admin,distance=..64] [{"text":"[BossEngine] ","color":"gold"},{"text":"RECOVERY_WINDOW active — cleared stale telegraphs","color":"yellow"}]
