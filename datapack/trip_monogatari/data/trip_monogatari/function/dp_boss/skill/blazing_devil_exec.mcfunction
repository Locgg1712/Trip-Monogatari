# Signature Skill Impact — Blazing Devil — Ác Quỷ Địa Ngục [Dungeon Boss]: Đinh Ba Địa Ngục & Hỏa Bạo
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.92,0.35,0.05]",accent:"minecraft:flame"}
function trip_monogatari:boss_vfx/devil_trident
execute as @a[gamemode=survival,distance=4.5..12.0] run damage @s 16 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=4.5..12.0] minecraft:weakness 3 0
execute as @a[gamemode=survival,distance=..12.0] run data modify entity @s Fire set value 80s
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
