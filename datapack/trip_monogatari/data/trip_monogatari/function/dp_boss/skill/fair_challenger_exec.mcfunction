# Signature Skill Impact — Fair Challenger — Vị Vua Sa Ngã [Mini-Boss]: Kiếm Phán Quyết Hoàng Gia
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.42,0.89,1.00]",accent:"minecraft:enchanted_hit"}
execute as @a[gamemode=survival,distance=..7.2] run damage @s 13 minecraft:mob_attack by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=..7.2] minecraft:glowing 8 0
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
