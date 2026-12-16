# Signature Skill Impact — The Forsaken — Quỷ Mù Bóng Tối [Dungeon Boss]: Sóng Âm Hư Không
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.39,0.40,0.95]",accent:"minecraft:sonic_boom"}
execute as @a[gamemode=survival,distance=5.0..13.0] run damage @s 19 minecraft:sonic_boom by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=5.0..13.0] minecraft:blindness 2 0
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
