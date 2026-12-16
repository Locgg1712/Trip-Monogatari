# Signature Skill Impact — Redstone Golem [Raid Boss]: Quá Tải Lõi Redstone
tag @s add tm.dp_caster
function trip_monogatari:vfx/shared/burst/impact {y:1.3,rgb:"[0.94,0.27,0.27]",accent:"minecraft:lava"}
function trip_monogatari:boss_vfx/redstone_mines
execute as @a[gamemode=survival,distance=5.0..12.5] run damage @s 17 minecraft:magic by @n[type=#trip_monogatari:boss_entity_types,tag=tm.dp_caster,distance=..24]
effect give @a[gamemode=survival,distance=5.0..12.5] minecraft:slowness 3 1
tag @s remove tm.dp_caster
playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 1.1 0.8
function trip_monogatari:boss_engine/recovery_cue
