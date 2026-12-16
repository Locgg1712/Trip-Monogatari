# Signature Skill Impact — Shogun — Kiếm Thánh [Raid Boss]: Cư Hợp Trảm & Huyết Bão Kiếm
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.98,0.20,0.25]",accent:"minecraft:sweep_attack"}
function trip_monogatari:boss_vfx/shogun_storm_blades
execute as @a[gamemode=survival,distance=..10.0] run damage @s 18 minecraft:mob_attack by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=..10.0] minecraft:weakness 3 0
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
