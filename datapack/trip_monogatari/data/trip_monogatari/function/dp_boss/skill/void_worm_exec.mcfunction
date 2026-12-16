# Signature Skill Impact — Void Worm — Cự Xà Hư Vô [World Boss]: Tia Hư Vô & Sụp Đổ Khe Nứt
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.68,0.24,1.00]",accent:"minecraft:portal"}
function trip_monogatari:boss_vfx/void_rift_shards
execute as @a[gamemode=survival,distance=5.5..14.5] run damage @s 21 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=5.5..14.5] minecraft:levitation 1 1
execute rotated ~ 0 positioned ^ ^1.2 ^3.0 as @a[gamemode=survival,distance=..2.6] run damage @s 17 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
execute rotated ~ 0 positioned ^ ^1.2 ^6.0 as @a[gamemode=survival,distance=..2.6] run damage @s 17 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
execute rotated ~ 0 positioned ^ ^1.2 ^9.0 as @a[gamemode=survival,distance=..2.6] run damage @s 17 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
execute rotated ~ 0 positioned ^ ^1.2 ^12.0 as @a[gamemode=survival,distance=..2.6] run damage @s 17 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
