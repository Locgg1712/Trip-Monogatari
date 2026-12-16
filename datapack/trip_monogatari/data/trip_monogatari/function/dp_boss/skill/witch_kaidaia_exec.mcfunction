# Signature Skill Impact — Kaidaia — Trưởng Tỷ Phù Thủy [Coven]: Nghi Lễ Ngũ Mang Tinh
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.66,0.33,0.97]",accent:"minecraft:witch"}
function trip_monogatari:boss_vfx/witch_potion_drop
execute as @a[gamemode=survival,distance=4.5..10.5] run damage @s 12 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=4.5..10.5] minecraft:weakness 5 0
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
