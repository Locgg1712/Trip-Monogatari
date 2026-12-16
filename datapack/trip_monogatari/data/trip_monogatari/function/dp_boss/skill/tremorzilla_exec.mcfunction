# Signature Skill Impact — Tremorzilla — Kaiju Hạt Nhân [World Boss]: Hơi Thở Nguyên Tử & Tan Chảy Hạt Nhân
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.22,1.00,0.35]",accent:"minecraft:happy_villager"}
function trip_monogatari:boss_vfx/heaven_beam_charge
execute as @a[gamemode=survival,distance=7.2..15.5] run damage @s 22 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=7.2..15.5] minecraft:wither 4 1
execute rotated ~ 0 positioned ^ ^1.2 ^3.0 as @a[gamemode=survival,distance=..2.6] run damage @s 18 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
execute rotated ~ 0 positioned ^ ^1.2 ^6.0 as @a[gamemode=survival,distance=..2.6] run damage @s 18 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
execute rotated ~ 0 positioned ^ ^1.2 ^9.0 as @a[gamemode=survival,distance=..2.6] run damage @s 18 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
execute rotated ~ 0 positioned ^ ^1.2 ^12.0 as @a[gamemode=survival,distance=..2.6] run damage @s 18 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
