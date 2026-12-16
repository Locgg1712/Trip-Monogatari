# Signature Skill Impact — Farseer — Kẻ Thấy Tương Lai [Mini-Boss]: Tia Tâm Linh & Vỡ Tâm Trí
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.75,0.52,0.99]",accent:"minecraft:end_rod"}
execute as @a[gamemode=survival,distance=4.0..11.0] run damage @s 13 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=4.0..11.0] minecraft:weakness 4 0
execute rotated ~ 0 positioned ^ ^1.2 ^3.0 as @a[gamemode=survival,distance=..2.6] run damage @s 9 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
execute rotated ~ 0 positioned ^ ^1.2 ^6.0 as @a[gamemode=survival,distance=..2.6] run damage @s 9 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
execute rotated ~ 0 positioned ^ ^1.2 ^9.0 as @a[gamemode=survival,distance=..2.6] run damage @s 9 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
execute rotated ~ 0 positioned ^ ^1.2 ^12.0 as @a[gamemode=survival,distance=..2.6] run damage @s 9 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
