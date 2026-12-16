# Signature Skill Impact — Mega Knight [Raid Boss]: Cú Nhảy Địa Chấn
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.96,0.62,0.04]",accent:"minecraft:explosion"}
execute as @a[gamemode=survival,distance=..8.5] run damage @s 16 minecraft:mob_attack by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=..8.5] minecraft:slowness 3 1
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
