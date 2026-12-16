# Signature Skill Impact — Grimgar — Chiến Tướng Hung Tàn [Dungeon Boss]: Đập Khe Nứt Cuồng Nộ
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.85,0.47,0.02]",accent:"minecraft:campfire_cosy_smoke"}
execute as @a[gamemode=survival,distance=..7.8] run damage @s 16 minecraft:mob_attack by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
execute rotated ~ 0 positioned ^ ^0.6 ^4.0 as @a[gamemode=survival,distance=..2.5] run damage @s 16 minecraft:mob_attack by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
execute rotated ~ 0 positioned ^ ^0.6 ^7.0 as @a[gamemode=survival,distance=..2.5] run damage @s 16 minecraft:mob_attack by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
execute rotated ~ 0 positioned ^ ^0.6 ^10.0 as @a[gamemode=survival,distance=..2.5] run damage @s 16 minecraft:mob_attack by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=..7.8] minecraft:slowness 3 1
effect give @s minecraft:speed 4 1 true
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
