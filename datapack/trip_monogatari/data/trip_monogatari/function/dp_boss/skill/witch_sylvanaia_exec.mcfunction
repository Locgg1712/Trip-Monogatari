# Signature Skill Impact — Sylvanaia — Tam Muội Băng Thuật [Coven]: Hàn Băng Tế Lễ
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.22,0.74,0.97]",accent:"minecraft:snowflake"}
execute as @a[gamemode=survival,distance=..7.8] run damage @s 10 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=..7.8] minecraft:slowness 4 2
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
