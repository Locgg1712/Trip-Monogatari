# Commit phase state once per boss encounter (late-joiner safe, anti-duplicate)
$tag @s add tm.p$(phase)_done
$tag @s add tm.phase.$(phase)
$tag @s add tm.bid.$(boss)
$scoreboard players set @s tm.boss_phase $(phase)
$function trip_monogatari:vfx/$(boss)/phase_$(phase)
$execute if score #debug tm.boss_dbg matches 1.. run tellraw @a[tag=tm.admin,distance=..64] [{"text":"[BossEngine] ","color":"gold"},{"text":"$(boss) -> PHASE $(phase) committed (one-shot)","color":"aqua"}]
