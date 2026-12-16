# Signature Skill Impact — Warped Mosco — Quái Muỗi Hư Biến [World Boss]: Phun Huyết Tương & Cuồng Huyết
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.06,0.73,0.51]",accent:"minecraft:crimson_spore"}
execute as @a[gamemode=survival,distance=..10.5] run damage @s 18 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=..10.5] minecraft:wither 4 1
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
