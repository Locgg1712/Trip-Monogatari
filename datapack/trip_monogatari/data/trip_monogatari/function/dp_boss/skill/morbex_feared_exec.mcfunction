# Signature Skill Impact — Morbex — Tử Linh Pháp Sư [Dungeon Boss]: Gặt Hồn Tử Linh
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.58,0.20,0.92]",accent:"minecraft:soul"}
function trip_monogatari:boss_vfx/morbex_scythe_sweep
execute as @a[gamemode=survival,distance=..10.0] run damage @s 16 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=..10.0] minecraft:wither 4 0
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
