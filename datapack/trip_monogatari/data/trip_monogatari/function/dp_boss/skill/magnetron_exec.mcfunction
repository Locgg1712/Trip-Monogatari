# Signature Skill Impact — Magnetron — Người Máy Từ Trường [Mini-Boss]: Xung Cực Từ Trường
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.22,0.74,0.97]",accent:"minecraft:electric_spark"}
function trip_monogatari:boss_vfx/discharge_pulse
execute as @a[gamemode=survival,distance=..9.0] run damage @s 14 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=..9.0] minecraft:mining_fatigue 4 0
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
